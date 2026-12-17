"""Forward-only evaluation of goal-market selections from a frozen prematch forecast."""
from __future__ import annotations

import datetime as dt
import math
import re
from collections import defaultdict
from dataclasses import replace

import numpy as np

from quantfoot.evaluation import ileri_kayit as ik
from quantfoot.evaluation.settlement import BetResult, _pair, needs_halftime_score, settle_bet, settle_selection
from quantfoot.markets.goal_markets import GoalGrid, goal_event_mask, price_asian_markets, price_goal_markets
from quantfoot.models import yari_motoru as ym


def _canonical(label: str) -> str:
    if label.startswith("İY/MS "):
        return label.replace("X", "0")
    return label.replace(" + ", " & ").replace("MS 0", "MS X")


def _bounded(prob: float) -> float:
    return round(min(1.0, max(0.0, float(prob))), 6)


REFERENCE = "Sabit devre referansı"
_REFERENCE_SHARE = 0.45
_REFERENCE_TABLE = ym.binomial_table(_REFERENCE_SHARE)
_DRAW_MARKETS = ("MS X", "İY X", "2Y X", "İY/MS 0/0")


ASIAN_STATES = (BetResult.WIN, BetResult.HALF_WIN, BetResult.PUSH, BetResult.HALF_LOSS, BetResult.LOSS)
ASIAN_NAMES = ("tuttu", "yarım tuttu", "iade", "yarım yattı", "yattı")


def _half_grid(j: np.ndarray) -> np.ndarray:
    """Convert [full home, full away, half home, half away] into the two half scores."""
    fh, fa, h1, a1 = np.nonzero(j)
    valid = (fh >= h1) & (fa >= a1)
    fh, fa, h1, a1 = (x[valid] for x in (fh, fa, h1, a1))
    grid = np.zeros_like(j)
    grid[h1, a1, fh - h1, fa - a1] = j[fh, fa, h1, a1]
    return grid


def _reference_forecasts(raw: np.ndarray, closing: dict) -> dict:
    """Same score market inputs; no Yarı fitted score factors or league-specific split."""
    grid = GoalGrid(_half_grid(ym.joint(raw, _REFERENCE_TABLE)))
    keys = set(_DRAW_MARKETS)
    keys.update(f"{scope}Skor {h}-{a}" for scope in ("", "İY ", "2Y ") for h in range(7) for a in range(7))
    out = {k: _bounded(grid.prob(goal_event_mask(k, grid))) for k in sorted(keys)}
    if "MS X" in closing:
        out["MS X"] = closing["MS X"]  # both use the same de-vigged 1X2 anchor
    return out


def forecasts(x12, ou25, division, full, half) -> dict:
    """Preserve production forecasts and independently grade the common Yarı goal distribution."""
    closing = {_canonical(k): _bounded(p) for k, p in full.items() if math.isfinite(p)}
    yari = {_canonical(k): _bounded(p) for k, p in half.items() if math.isfinite(p)}
    out = {"Kapanış": closing, "Yarı": yari}
    if ou25 is None:
        return out  # same no-goal-data restriction as the production motors
    params = ym.load_params()
    raw = ym.score_grid(x12, ou25, replace(params, score_factors=None))
    fit = ym.apply_score_factors(raw, params.score_factors)
    grid = _half_grid(ym.joint(fit, params.table(division)))
    g = GoalGrid(grid)
    standard = {_canonical(k) for f in price_goal_markets(grid).values() for k in f}
    out[REFERENCE] = _reference_forecasts(raw, closing)
    for scope, limit in (("", 15), ("İY ", 10), ("2Y ", 10), ("Ev ", 10), ("Dep ", 10),
                         ("Ev İY ", 8), ("Dep İY ", 8), ("Ev 2Y ", 8), ("Dep 2Y ", 8)):
        standard.update(f"{scope}{i}.5 {side}" for i in range(limit) for side in ("Alt", "Üst"))
    # Distinguishable outcomes beyond the usual 0-3 half-score dashboard.
    standard.update(f"{scope}Skor {h}-{a}" for scope in ("", "İY ", "2Y ")
                    for h in range(7) for a in range(7))
    standard.update(("MS 1", "MS X", "MS 2", "2Y Tek", "2Y Çift"))
    standard.discard("Skor Diğer")  # compute as a complement, not an exact-score alias
    for label in sorted(standard - yari.keys()):
        yari[label] = _bounded(g.prob(goal_event_mask(label, g)))
    yari["Skor Diğer"] = _bounded(1.0 - sum(yari[f"Skor {h}-{a}"] for h in range(7) for a in range(7)))
    asian = {}
    for family, selections in price_asian_markets(grid).items():
        for label, p in selections.items():
            prefix = "Asya " if family == "Asya Alt/Üst" else "AH " if family == "Asya Handikabı" else ""
            asian[prefix + label] = [_bounded(v) for v in (p.win, p.half_win, p.push, p.half_lose, p.lose)]
    out["Yarı / Asya"] = asian
    return out


def corner_card_forecaster(archive, before: dt.date):
    """Existing trained model; team/league inputs are reconstructed using only earlier results."""
    import pandas as pd
    from functools import lru_cache

    from quantfoot.data.fixture_identity import fixture_similarity
    from quantfoot.markets import hakem_kart as HK
    from quantfoot.markets import korner_kart_piyasa as kk

    model = kk.load()
    hakem_tablo = HK.yukle(once=before)
    # train() persists its exclusive upper bound (MatchDate < until). The same bound is safe.
    if dt.date.fromisoformat(model.trained_until) > before:
        raise ValueError("Korner/kart modelinin eğitim kesimi tahmin tarihinden sonra")
    cols = ["MatchDate", "MatchTime", "Division", "HomeTeam", "AwayTeam",
            "HomeCorners", "AwayCorners", "HomeYellow", "AwayYellow", "HomeRed", "AwayRed"]
    header = set(pd.read_csv(archive, nrows=0).columns)
    usecols = cols + [c for c in kk.OPTIONAL_STAT_COLS if c in header]
    df = pd.read_csv(archive, usecols=usecols, parse_dates=["MatchDate"], low_memory=False)
    df = df[(df.MatchDate >= "2018-07-01") & (df.MatchDate < pd.Timestamp(before))].dropna(subset=cols[5:9])
    df = df.sort_values(["MatchDate", "MatchTime"], kind="stable")
    df = df.assign(hc=df.HomeCorners, ac=df.AwayCorners, hk=df.HomeYellow + df.HomeRed.fillna(0),
                   ak=df.AwayYellow + df.AwayRed.fillna(0))
    state = kk.team_state(df)
    by_league = {name: set(g.HomeTeam) | set(g.AwayTeam) for name, g in df.groupby("Division")}

    @lru_cache(maxsize=2048)
    def match_team(name, league):
        names = by_league.get(league, ())
        if name in names:
            return name
        rank = sorted(((fixture_similarity(name, n), n) for n in names), reverse=True)
        if rank and rank[0][0] >= .90 and (len(rank) == 1 or rank[0][0] > rank[1][0]):
            return rank[0][1]
        return None

    def predict(home, away, league, x12, ou25, tarih: dt.date | None = None):
        h, a = match_team(home, league), match_team(away, league)
        if not h or not a or h == a:
            return {}
        row = kk.live_row(state, h, a, league, x12, ou25)
        # Hakem çarpanı: fixtures.csv atamasından; bilinmeyen hakemde 1 (eski davranış).
        hakem = HK.fikstur_hakemi(league, h, tarih) if hakem_tablo and tarih else ""
        raw = model.line_probs(row, kart_carpani=HK.carpan(hakem_tablo, league, hakem) if hakem else 1.0
                               ).iloc[0].to_dict()
        out = {k: _bounded(v) for k, v in raw.items() if not k.startswith("Beklenen") and math.isfinite(v)}
        out.update({k.removesuffix("Üst") + "Alt": _bounded(1.0 - v) for k, v in list(out.items()) if k.endswith("Üst")})
        if "Korner 1" in out and "Korner 2" in out:
            out["Korner X"] = _bounded(1.0 - out["Korner 1"] - out["Korner 2"])
        return out
    return predict


def _slice(result):
    ft, ht = _pair(result.get("ft")), _pair(result.get("ht"))
    if ft is None or (ht is not None and any(h > f for h, f in zip(ht, ft))):
        return None
    first = ht or (0, 0)
    second = tuple(f - h for h, f in zip(first, ft))
    side = max(*first, *second) + 1
    if side > 30:
        return None
    grid = np.zeros((side,) * 4)
    grid[(*first, *second)] = 1.0
    return GoalGrid(grid), ht is not None


def _result(label, actual, has_ht):
    if not has_ht and needs_halftime_score(label):
        return None
    if label == "İki Yarıda KG Yok":
        return actual.prob(goal_event_mask("İki Yarıda KG Var", actual)) < 0.5
    if label.endswith("Skor Diğer"):
        h, a, bound = ((actual.h1, actual.a1, 3) if label.startswith("İY ")
                      else (actual.h2, actual.a2, 3) if label.startswith("2Y ")
                      else (actual.fh, actual.fa, 6))
        return bool(((h > bound) | (a > bound))[actual.p > 0].any())
    try:
        return actual.prob(goal_event_mask(label, actual)) > 0.5
    except KeyError:
        return None


def _accumulate(agg, p, won):
    agg[0] += 1
    agg[1] += int(won)
    agg[2] += p
    agg[3] += (p - won) ** 2
    agg[4] -= math.log(max(1e-9, p if won else 1 - p))
    agg[5] += int((p >= .5) == won)


def _verified_pairs(records, results):
    """Join the first verifiable prematch row to the verified regulation result."""
    first = ik.prematch(r for r in records if r.get("markets"))
    reported = []
    for result in results:
        if result.get("result_conflict"):
            reported.append(result)
            continue
        try:
            if ik.utc(result["kayit_utc"]) > ik.utc(result["kickoff_utc"]):
                reported.append(result)
        except (ValueError, TypeError, KeyError):
            continue
    results_by_id = ik.verified_results(reported, first)
    for row in sorted(first.values(), key=lambda r: (ik.utc(r["kayit_utc"]), r["id"])):
        result = results_by_id.get(row["id"])
        try:
            if (result is None or ik.utc(result["kickoff_utc"]) != ik.utc(row["kickoff_utc"])
                    or ik.utc(row["kayit_utc"]) - ik.utc(row["fetched_utc"]) > dt.timedelta(hours=2)):
                continue
            goal_stamp = row.get("ou25_fetched_utc")
            stamp = ik.utc(row["kayit_utc"])
            if goal_stamp is not None and not dt.timedelta(0) <= stamp - ik.utc(goal_stamp) <= dt.timedelta(hours=2):
                continue
        except (ValueError, TypeError, KeyError):
            continue
        yield row, result


def score(records, results) -> tuple[int, list[dict]]:
    """Each match/motor/selection is read once, from its first verifiable prematch row."""
    totals = defaultdict(lambda: [0, 0, 0.0, 0.0, 0.0, 0])
    verified = 0
    for row, result in _verified_pairs(records, results):
        sliced = _slice(result)
        if sliced is None:
            continue
        actual, has_ht = sliced
        verified += 1
        seen = {}
        for motor, selections in row["markets"].items():
            if motor == REFERENCE:
                continue  # independently paired below rather than blended into the general tally
            for label, p in selections.items():
                if motor == "Yarı / Asya":
                    grade = settle_bet(label, result.get("ht"), result["ft"])
                    if grade is not None and isinstance(p, list) and len(p) == len(ASIAN_STATES):
                        for chance, state, name in zip(p, ASIAN_STATES, ASIAN_NAMES):
                            if isinstance(chance, (int, float)) and math.isfinite(chance) and 0 <= chance <= 1:
                                _accumulate(totals[motor, f"{label} — {name}"], chance, grade == state)
                    continue
                if isinstance(p, bool) or not isinstance(p, (int, float)) or not math.isfinite(p) or not 0 <= p <= 1:
                    continue
                if label not in seen:
                    if "Korner" in label or "Kart" in label:
                        stats = result.get("stats")
                        seen[label] = (settle_selection(label, result.get("ht"), result["ft"], stats=stats)
                                       if isinstance(stats, dict) else None)
                    else:
                        seen[label] = _result(label, actual, has_ht)
                won = seen[label]
                if won is None:
                    continue
                _accumulate(totals[motor, label], p, won)
    return verified, [
        {"motor": m, "secim": k, "n": n, "oldu": w, "p": ps / n, "brier": bs / n, "logloss": ls / n,
         "dogru": acc}
        for (m, k), (n, w, ps, bs, ls, acc) in sorted(totals.items())
    ]


_EXACT = re.compile(r"(?:(İY|2Y) )?Skor ([0-9]+)-([0-9]+)")
_EXACT_SCOPES = ("MS", "İY", "2Y")


def _exact_rankings(probs):
    buckets = defaultdict(dict)
    for label, p in probs.items():
        match = _EXACT.fullmatch(label)
        if (match is not None and isinstance(p, (int, float)) and not isinstance(p, bool)
                and math.isfinite(p) and 0 <= p <= 1):
            scope, h, a = match.groups()
            spot = (int(h), int(a))
            current = buckets[scope or "MS"].get(spot, 0.0)
            buckets[scope or "MS"][spot] = max(current, float(p))
    rankings = {scope: sorted(book.items(), key=lambda pair: (-pair[1], pair[0]))
                for scope, book in buckets.items()}
    return {scope: ranking[:3] for scope, ranking in rankings.items()
            if len(ranking) >= 3 and ranking[0][1] > 0}


def exact_score_summary(records, results, *, paired_motors: tuple[str, str] | None = None) -> list[dict]:
    """Evaluate numeric score rankings, optionally on the same fixture and scope for both motors."""
    totals = defaultdict(lambda: [0, 0, 0, 0.0, 0.0])
    for row, result in _verified_pairs(records, results):
        ft, ht = _pair(result.get("ft")), _pair(result.get("ht"))
        if ft is None or (ht is not None and any(h > f for h, f in zip(ht, ft))):
            continue
        actual = {"MS": ft}
        if ht is not None:
            actual.update({"İY": ht, "2Y": tuple(f - h for f, h in zip(ft, ht))})
        motors = paired_motors or tuple(row["markets"])
        rankings = {motor: _exact_rankings(row["markets"].get(motor, {})) for motor in motors}
        for scope, target in actual.items():
            if paired_motors and any(scope not in rankings[motor] for motor in motors):
                continue
            for motor in motors:
                top = rankings[motor].get(scope)
                if top is None:
                    continue
                a = totals[motor, scope]
                a[0] += 1
                a[1] += int(target == top[0][0])
                a[2] += int(any(target == k for k, _ in top))
                a[3] += top[0][1]
                a[4] += sum(p for _, p in top)
    return [
        {"motor": motor, "devre": scope, "n": n, "ilk1": one, "ilk3": three,
         "p1": p1 / n, "p3": p3 / n}
        for (motor, scope), (n, one, three, p1, p3) in
        sorted(totals.items(), key=lambda item: (item[0][0], _EXACT_SCOPES.index(item[0][1])))
    ]


def _render_exact(rows) -> list[str]:
    lines = ["## Kesin skor: ilk tahmin ve ilk üç", "",
             "Sıralama yalnız maç öncesinde kaydedilen olasılıklara göre yapılır. "
             "Eşitlikte sayısal skor sırası kullanılır. «Diğer» tam skor değildir.",
             "İkinci yarı skoru, yalnız ikinci yarıda atılan golleri sayar. "
             "Devre skoru doğrulanamayan maç yalnız maç sonu satırına girebilir.", ""]
    if not rows:
        return lines + ["Henüz bu ölçüm için doğrulanmış ortak maç yok.", ""]
    lines += ["| Motor | Bölüm | Maç | İlk tahmin doğru | İlk tahmin yanlış | İlk üçte | Ortalama tahmin: ilk / ilk üç |",
              "|---|---|---:|---:|---:|---:|---:|"]
    for row in rows:
        m, scope, n = row["motor"], row["devre"], row["n"]
        one, three = row["ilk1"], row["ilk3"]
        lines.append(f"| {m} | {scope} | {n} | {one} (%{100*one/n:.1f}) | {n-one} | "
                     f"{three} (%{100*three/n:.1f}) | %{100*row['p1']:.1f} / %{100*row['p3']:.1f} |")
    return lines + [""]


def paired_draw_summary(records, results) -> list[dict]:
    """Only compare forecasts frozen in the same row before the same fixture."""
    totals = defaultdict(lambda: [[0, 0, 0., 0., 0., 0], [0, 0, 0., 0., 0., 0]])
    for row, result in _verified_pairs(records, results):
        main = row["markets"].get("Yarı") or {}
        ref = row["markets"].get(REFERENCE) or {}
        if not ref or (observed := _slice(result)) is None:
            continue
        for key in _DRAW_MARKETS:
            a, b = main.get(key), ref.get(key)
            if not all(isinstance(p, (int, float)) and not isinstance(p, bool) and 0 <= p <= 1
                       for p in (a, b)):
                continue
            outcome = _result(key, *observed)
            if outcome is None:
                continue
            _accumulate(totals[key][0], a, outcome)
            _accumulate(totals[key][1], b, outcome)
    return [{"pazar": key, "n": a[0], "oldu": a[1], "y_beklenen": a[2], "r_beklenen": b[2],
             "y_brier": a[3]/a[0], "r_brier": b[3]/a[0], "fark": (a[4]-b[4])/a[0]}
            for key in _DRAW_MARKETS if key in totals for a, b in (totals[key],)]


def _render_paired(records, results) -> list[str]:
    lines = ["## Aynı maçlarda beraberlik ve tam skor", "",
             "Sabit referans aynı oranları alır ve her takımın gollerini %45 ilk devre payıyla böler. "
             "Lig, devre skoru ve özel uyarlama katsayılarını öğrenmez. MS X aynı fiyata bağlıdır; "
             "bu kalemde iki bağımsız tahmin yoktur.", "",
             "Yalnız aynı maç önü kaydında iki tahmini de olan maçlar. "
             "Beklenen adet = olasılıkların toplamı. Brier ve log-loss farkında düşük daha iyi.", ""]
    draws = paired_draw_summary(records, results)
    if draws:
        lines += ["| Pazar | Maç | Gerçekleşen | Beklenen Yarı / referans | Brier Yarı / referans | Log-loss farkı |",
                  "|---|---:|---:|---:|---:|---:|"]
    else:
        lines += ["Henüz doğrulanmış ortak beraberlik tahmini yok.", ""]
    for r in draws:
        label = "İY/MS X/X" if r["pazar"] == "İY/MS 0/0" else r["pazar"]
        lines.append(f"| {label} | {r['n']} | {r['oldu']} | {r['y_beklenen']:.1f} / {r['r_beklenen']:.1f} | "
                     f"{r['y_brier']:.4f} / {r['r_brier']:.4f} | {r['fark']:+.4f} |")
    exact = {(r["motor"], r["devre"]): r for r in exact_score_summary(
        records, results, paired_motors=("Yarı", REFERENCE))}
    if not exact:
        return lines + ["Henüz doğrulanmış ortak tam skor tahmini yok.", ""]
    lines += ["", "| Tam skor | Ortak maç | İlk skor Yarı / referans | İlk üç Yarı / referans |",
              "|---|---:|---:|---:|"]
    for scope in _EXACT_SCOPES:
        a, b = exact.get(("Yarı", scope)), exact.get((REFERENCE, scope))
        if a and b and a["n"] == b["n"]:
            lines.append(f"| {scope} | {a['n']} | {a['ilk1']} / {b['ilk1']} | {a['ilk3']} / {b['ilk3']} |")
    return lines + [""]


def render(records, results) -> str:
    records, results = list(records), list(results)
    frozen = len(ik.prematch(r for r in records if r.get("markets")))
    verified, rows = score(records, results)
    lines = ["# Pazar pazar kör test", "",
             f"Maç öncesi dondurulan: **{frozen}**. Zamanı ve sonucu doğrulanan: **{verified}**.",
             f"Ölçülen motor-seçim satırı: **{len(rows)}**.", "",
             "Yalnız ilk uygun maç önü kayıtları kullanılır; aynı ESPN maçı iki kez sayılmaz. Eski maçlara tahmin yazılmaz.",
             "Gol ve skor pazarları 90 dakika üzerinden; ilk yarı doğrulanmadıysa İY, 2Y ve İY/MS sayılmaz.",
             "Bir motorun olasılık üretmesi o pazarın Nesine'de açık olduğunu veya oynanabilir fiyat olduğunu göstermez.",
             "Bu rapor bahis getirisi ya da Nesine üstünlüğü ölçmez; [eşzamanlı fiyat kıyası](PIYASA.md) ayrıdır.",
             "Korner ve kart yalnız maç önü model kaydı ve doğrulanmış 90 dakika sayımı varsa ölçülür.",
             "Asya çizgilerinde iade, yarım sonuç ve tam sonuç ayrı olaylar olarak ölçülür.",
             "Oyuncu olayları ve gol dakikası henüz bu raporda ölçülmez.",
             "Nadir seçimlerde gerçekleşen adet ve Brier/log-loss, 0,50 eşikli doğruluk sayısından daha önemlidir.", ""]
    lines.extend(_render_exact([r for r in exact_score_summary(records, results) if r["motor"] != REFERENCE]))
    lines.extend(_render_paired(records, results))
    if rows:
        lines += ["## Seçim bazında olasılıkların ölçümü", ""]
        lines += ["| Motor | Seçim | Maç | Gerçekleşti | ≥%50 kararı doğru | Ortalama P | Brier | Log-loss |",
                  "|---|---|---:|---:|---:|---:|---:|---:|"]
        lines += [f"| {r['motor']} | {r['secim']} | {r['n']} | {r['oldu']} | {r['dogru']} | "
                  f"{100*r['p']:.2f}% | {r['brier']:.4f} | {r['logloss']:.4f} |" for r in rows]
    return "\n".join(lines) + "\n"
