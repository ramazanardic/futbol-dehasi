"""Çok günlük öz-geliştirme ve kalibrasyon denetçisi (yalnız aktif yapay zekânın kendi klasörünü okur).

AGENTS.md / GEMINI.md izolasyon kuralına sıkı biçimde uyar:
  * Yalnız ``tahminler/<QUANTFOOT_AI>/YYYY-MM-DD/`` altındaki kendi gün dosyalarını okur.
  * Başka hiçbir yapay zekânın klasörüne dokunmaz, listelemez, okumaz.

Her bitmiş maçtaki kupon bölgesi seçimleri (``oran >= 1.20`` ve ``P >= 0.60``) ile ana tahminleri
ESPN sonuçlarıyla (ad + başlama saati eşlemesi, ``fetch_results`` + ``settle_selection``) çözer ve:
  1. Alt-pazar (exact selection name) bazında James-Stein büzüştürülmüş artık (``shrunk_residual``)
  2. Olasılık dilimleri (``%60-65``, ``%65-70``, ``%70-75``, ``%75-85``, ``%85+``)
  3. Fiyat kaynağı (doğrudan keskin piyasa vs türetilmiş model)
  4. Keskin borsa steam kırılımı (``steam yok`` vs ``orta 3–6p`` vs ``sert >=6p``)
  5. ``market_diagnosis`` v3 ayrıştırma başarımı (``REHAB`` vs ``OK`` vs ``TUZAK``)
  6. Zehirli alt-pazar alarmları ve altın havuz önerileri

çıktılarını ``oz_gelistirme_raporu.md`` ve ``oz_gelistirme_raporu.json`` olarak üretir.
"""

from __future__ import annotations

from collections.abc import Mapping, Sequence
import csv
import datetime as dt
import json
import math
from pathlib import Path
import re
from typing import Any

from quantfoot.data.fixture_time import result_matches_fixture as _fixture_ok
from quantfoot.data.match_results import confirmed_result_scores as _confirmed_scores


from quantfoot.data.fixture_time import fixture_time, recorded_kickoff
from quantfoot.evaluation.auto_learn import market_family
from quantfoot.evaluation.settlement import settle_selection
from quantfoot.markets.market_diagnosis import canonical_name, diagnose_selection, parse_steam_pp
from quantfoot.paths import REPO_ROOT

TSI = dt.timezone(dt.timedelta(hours=3))
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")

DEFAULT_PRIOR_N = 150.0
DEFAULT_MIN_N = 20
DEFAULT_MIN_P = 0.60
DEFAULT_MIN_ODDS = 1.20
PROB_BANDS = (
    (0.60, 0.65, "60-65%"),
    (0.65, 0.70, "65-70%"),
    (0.70, 0.75, "70-75%"),
    (0.75, 0.85, "75-85%"),
    (0.85, 1.01, "85-100%"),
)


# ---------------------------------------------------------------------------
# Sonuç kaynağı: ESPN herkese açık scoreboard + maç özeti (ücretsiz, anahtarsız).
# Nesine sonuç uç noktası depodan çıkarıldığı için sonuçlar takım adı + başlama saatiyle eşlenir.
# ---------------------------------------------------------------------------
ESPN_SCOREBOARD = "https://site.api.espn.com/apis/site/v2/sports/soccer/all/scoreboard"
ESPN_UA = {"User-Agent": "QuantFoot/3.0 (kisisel futbol arastirmasi; dusuk hizli okuma)"}
RESULT_CACHE = REPO_ROOT / "data" / "cache" / "oz_denetim"
KICKOFF_TOLERANCE = dt.timedelta(minutes=20)
MIN_NAME_SCORE = 0.80
AMBIGUITY_MARGIN = 0.02


def parse_day_events(payload: Mapping[str, Any]) -> list[dict[str, Any]]:
    """ESPN ``all/scoreboard`` yanıtı -> bitmiş görünen maçlar (kimlik, ad alternatifleri, başlama saati)."""
    from quantfoot.data.arsiv import espn_completed_phase

    out: list[dict[str, Any]] = []
    for e in payload.get("events") or []:
        try:
            comp = (e.get("competitions") or [{}])[0]
            if espn_completed_phase((comp.get("status") or {}).get("type") or {}) is None:
                continue
            sides = {c.get("homeAway"): c for c in comp.get("competitors") or []}
            names = {}
            for side in ("home", "away"):
                team = sides[side]["team"]
                names[side] = [n for n in dict.fromkeys(
                    team.get(k) for k in ("displayName", "shortDisplayName", "name")) if isinstance(n, str) and n]
            if not names["home"] or not names["away"] or not str(e.get("id", "")).isdigit():
                continue
            out.append({"id": str(e["id"]), "kickoff": e.get("date"),
                        "home_names": names["home"], "away_names": names["away"]})
        except (KeyError, TypeError, AttributeError, IndexError):
            continue
    return out


def espn_day_events(day: str) -> list[dict[str, Any]] | None:
    """Bir günün ESPN scoreboard'u (tek istek). Hata durumunda None."""
    import requests

    try:
        r = requests.get(ESPN_SCOREBOARD, params={"dates": day.replace("-", ""), "limit": 1000},
                         headers=ESPN_UA, timeout=30)
        if r.status_code != 200:
            return None
        return parse_day_events(r.json())
    except (requests.RequestException, ValueError):
        return None


def match_event(fixture: Mapping[str, Any], events: Sequence[Mapping[str, Any]]) -> Mapping[str, Any] | None:
    """Ev/deplasman adları ve başlama saati tutan tek ESPN maçını seç; belirsizse hiçbirini seçme."""
    from quantfoot.data.match_dossier import name_similarity

    ko = recorded_kickoff(fixture)
    home, away = fixture.get("home"), fixture.get("away")
    if ko is None or not isinstance(home, str) or not isinstance(away, str):
        return None
    scored = []
    for ev in events:
        ev_ko = fixture_time(ev.get("kickoff"))
        if ev_ko is None or abs(ev_ko - ko) > KICKOFF_TOLERANCE:
            continue
        sh = max((name_similarity(home, n) for n in ev["home_names"]), default=0.0)
        sa = max((name_similarity(away, n) for n in ev["away_names"]), default=0.0)
        if min(sh, sa) >= MIN_NAME_SCORE:
            scored.append((min(sh, sa), ev))
    if not scored:
        return None
    scored.sort(key=lambda t: -t[0])
    if len(scored) > 1 and scored[1][0] >= scored[0][0] - AMBIGUITY_MARGIN:
        return None
    return scored[0][1]


def _cached_event(event_id: str, fetch_event, cache_dir: Path | None) -> dict[str, Any]:
    from quantfoot.evaluation.espn_score_cache import espn_cache_needs_refresh, refresh_cached_espn_score

    path = cache_dir / f"{event_id}.json" if cache_dir is not None else None
    cached = None
    if path is not None and path.exists():
        try:
            cached = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            cached = None
    if isinstance(cached, dict) and not espn_cache_needs_refresh(cached):
        return cached
    rec = refresh_cached_espn_score(cached, fetch_event(event_id))
    if path is not None and isinstance(rec, dict) and rec.get("completed") is True:
        try:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(json.dumps(rec, ensure_ascii=False), encoding="utf-8")
        except OSError:
            pass
    return rec if isinstance(rec, dict) else {}


def fetch_results(
    dates: Sequence[str],
    fixtures: Mapping[int, Mapping[str, Any]] | None = None,
    *,
    day_events=None,
    fetch_event=None,
    cache_dir: Path | None | str = "auto",
    stats: dict[str, Any] | None = None,
) -> dict[int, dict[str, Any]]:
    """Nesine maç kodu -> doğrulanmış ESPN sonucu.

    Her maç, başlama saati ±20 dk içinde ve iki takım adı da tutan tek bir ESPN maçına eşlenir. Eşleşme
    belirsizse maç atlanır. Skorlar ESPN maç özetinden okunur (``fetch_espn_result``); yarı skoru
    doğrulanamayan maçlar denetime girmez. ``stats`` verilirse eşleşme sayıları içine yazılır.
    """
    stats = stats if stats is not None else {}
    stats.update(source="ESPN", fixtures=len(fixtures or {}), matched=0, settled=0, failed_days=[])
    if not fixtures:
        return {}
    if day_events is None:
        day_events = espn_day_events
    if cache_dir == "auto":
        cache_dir = RESULT_CACHE
    if fetch_event is None:
        from quantfoot.evaluation.settlement import fetch_espn_result

        fetch_event = fetch_espn_result

    query: set[str] = set(dates)
    for f in fixtures.values():
        ko = recorded_kickoff(f)
        if ko is not None:
            query.update((ko.date() + dt.timedelta(days=k)).isoformat() for k in (-1, 0, 1))
    events: dict[str, Mapping[str, Any]] = {}
    for day in sorted(query):
        got = day_events(day)
        if got is None:
            stats["failed_days"].append(day)
            continue
        for ev in got:
            events.setdefault(ev["id"], ev)
    pool = list(events.values())

    out: dict[int, dict[str, Any]] = {}
    for code, f in fixtures.items():
        ev = match_event(f, pool)
        if ev is None:
            continue
        stats["matched"] += 1
        rec = _cached_event(ev["id"], fetch_event, cache_dir)
        if _confirmed_scores(rec) is None:
            continue
        stats["settled"] += 1
        # Eşleşme ad + saatle doğrulandı; ESPN adları ve saati ayrı alanlarda kanıt olarak kalır.
        out[int(code)] = {**rec, "home": f["home"], "away": f["away"],
                          "home_aliases": list(ev["home_names"]), "away_aliases": list(ev["away_names"]),
                          "kickoff_iso": recorded_kickoff(f).isoformat(), "espn_event": ev["id"],
                          "espn_kickoff": ev.get("kickoff")}
    return out


def _flt(val: Any) -> float | None:
    if val is None or val == "":
        return None
    try:
        v = float(str(val).replace(",", "."))
        return v if math.isfinite(v) else None
    except (TypeError, ValueError):
        return None


def _shrink(raw_residual: float, n: int, prior_n: float = DEFAULT_PRIOR_N) -> float:
    if n <= 0:
        return 0.0
    return raw_residual * (n / (n + prior_n))


def _steam_pp(match: Mapping[str, Any]) -> float:
    return parse_steam_pp(match)


def _steam_bucket(pp: float) -> str:
    if pp >= 6.0:
        return "sert_steam (>=6p)"
    if pp >= 3.0:
        return "orta_steam (3-6p)"
    return "steam_yok (<3p)"


def _prob_band(p: float) -> str:
    for lo, hi, label in PROB_BANDS:
        if lo <= p < hi:
            return label
    return "<60%"


def _build_diag_ctx(match: Mapping[str, Any], sel: Mapping[str, Any]) -> dict[str, Any]:
    res = match.get("research") or {}
    tm = res.get("tm_absences") or {}
    ua = res.get("user_absences") or {}
    f1x2 = match.get("fair_1x2")
    mot_reg = res.get("motivation_regime") or {}
    dead_rubber = bool(mot_reg.get("dead_rubber"))
    if not dead_rubber and isinstance(res.get("motivation"), Mapping):
        from quantfoot.markets.lineup_xg import assess_motivation_risk
        dead_rubber = assess_motivation_risk(
            res["motivation"].get("home"),
            res["motivation"].get("away"),
        ).dead_rubber
    ref_prof = res.get("referee_profile")
    ref_card_z = (
        ref_prof.get("card_zscore")
        if isinstance(ref_prof, Mapping)
        else res.get("referee_card_zscore")
    )
    cons_disp = match.get("consensus_dispersion") or {}
    ctx: dict[str, Any] = {
        "mu_home": match.get("mu_home"),
        "mu_away": match.get("mu_away"),
        "fair_1x2": f1x2,
        "reference": match.get("reference"),
        "league": match.get("league"),
        "direct": bool(sel.get("direct")),
        "flags": res.get("flags") or match.get("flags") or [],
        "steam_1x2": match.get("steam_1x2"),
        "consensus_kl": cons_disp.get("max_kl_divergence") if isinstance(cons_disp, Mapping) else None,
        "home_gk1_out": bool((tm.get("home") or {}).get("gk1_out") or (ua.get("home") or {}).get("gk_out")),
        "away_gk1_out": bool((tm.get("away") or {}).get("gk1_out") or (ua.get("away") or {}).get("gk_out")),
        "home_top_scorer_out": bool((tm.get("home") or {}).get("top_scorer_out")),
        "away_top_scorer_out": bool((tm.get("away") or {}).get("top_scorer_out")),
        "dead_rubber": dead_rubber,
        "referee_card_zscore": ref_card_z,
    }
    return ctx


class _Acc:
    __slots__ = ("n", "hits", "sum_p", "sum_brier", "sum_ret", "n_ret")

    def __init__(self) -> None:
        self.n = 0
        self.hits = 0
        self.sum_p = 0.0
        self.sum_brier = 0.0
        self.sum_ret = 0.0
        self.n_ret = 0

    def add(self, p: float, won: bool, odds: float | None = None) -> None:
        y = 1.0 if won else 0.0
        self.n += 1
        self.hits += int(won)
        self.sum_p += p
        self.sum_brier += (p - y) ** 2
        if odds is not None and odds > 1.0:
            self.n_ret += 1
            self.sum_ret += (odds - 1.0) if won else -1.0

    def summarize(self, prior_n: float = DEFAULT_PRIOR_N) -> dict[str, Any]:
        if self.n == 0:
            return {
                "n": 0, "hits": 0, "hit_rate": 0.0, "mean_p": 0.0,
                "raw_residual": 0.0, "shrunk_residual": 0.0, "brier": 0.0, "flat_roi": None,
            }
        hr = self.hits / self.n
        mp = self.sum_p / self.n
        raw = hr - mp
        return {
            "n": self.n,
            "hits": self.hits,
            "hit_rate": round(hr, 4),
            "mean_p": round(mp, 4),
            "raw_residual": round(raw, 4),
            "shrunk_residual": round(_shrink(raw, self.n, prior_n), 4),
            "brier": round(self.sum_brier / self.n, 4),
            "flat_roi": round(self.sum_ret / self.n_ret, 4) if self.n_ret > 0 else None,
        }


def list_ai_dates(ai_dir: Path) -> list[str]:
    """Yalnız bu yapay zekânın kendi klasöründeki YYYY-MM-DD günlerini listeler."""
    if not ai_dir.exists() or not ai_dir.is_dir():
        return []
    return sorted(
        p.name
        for p in ai_dir.iterdir()
        if p.is_dir() and DATE_RE.match(p.name) and (p / "nesine_global.json").exists()
    )


def _priced_fixtures(ai_path: Path, dates: Sequence[str]) -> dict[int, dict[str, Any]]:
    fixtures: dict[int, dict[str, Any]] = {}
    for d in dates:
        ng_path = ai_path / d / "nesine_global.json"
        if not ng_path.exists():
            continue
        for m in json.loads(ng_path.read_text(encoding="utf-8")).get("matches") or []:
            if m.get("status") != "fiyatlandı":
                continue
            try:
                code = int(m["code"])
            except (KeyError, TypeError, ValueError):
                continue
            fixtures.setdefault(code, {k: m.get(k) for k in ("home", "away", "kickoff_iso", "kickoff")})
    return fixtures


def run_self_audit(
    ai_dir: Path,
    *,
    dates: Sequence[str] | None = None,
    results_by_code: Mapping[int, Mapping[str, Any]] | None = None,
    min_p: float = DEFAULT_MIN_P,
    min_odds: float = DEFAULT_MIN_ODDS,
    prior_n: float = DEFAULT_PRIOR_N,
    min_n: int = DEFAULT_MIN_N,
) -> dict[str, Any]:
    """Aktif yapay zekânın kendi bitmiş günlerini çok boyutlu olarak denetler."""
    ai_path = Path(ai_dir).resolve()
    available = list_ai_dates(ai_path)
    target_dates = [d for d in (dates or available) if d in available]

    source: dict[str, Any] = {}
    if results_by_code is None:
        fixtures = _priced_fixtures(ai_path, target_dates)
        results = fetch_results(target_dates, fixtures, stats=source) if fixtures else {}
        if not fixtures:
            source.update(source="ESPN", fixtures=0, matched=0, settled=0, failed_days=[])
    else:
        results = {int(k): dict(v) for k, v in results_by_code.items()}
        source.update(source="verilen", fixtures=None, matched=None, settled=len(results), failed_days=[])

    overall = _Acc()
    main_picks_acc = _Acc()
    by_selection: dict[str, _Acc] = {}
    by_family: dict[str, _Acc] = {}
    by_band: dict[str, _Acc] = {}
    by_price_kind: dict[str, _Acc] = {}
    by_steam: dict[str, _Acc] = {}
    by_steam_market: dict[str, _Acc] = {}
    by_diag_bucket: dict[str, _Acc] = {}
    day_summaries: list[dict[str, Any]] = []
    corp_probs: list[float] = []
    corp_outcomes: list[float] = []

    settled_match_codes: set[int] = set()

    for d in target_dates:
        day_dir = ai_path / d
        ng_path = day_dir / "nesine_global.json"
        if not ng_path.exists():
            continue
        ng = json.loads(ng_path.read_text(encoding="utf-8"))
        day_acc = _Acc()
        day_matches = 0

        for m in ng.get("matches") or []:
            if m.get("status") != "fiyatlandı":
                continue
            try:
                code = int(m["code"])
            except (KeyError, TypeError, ValueError):
                continue
            res = results.get(code)
            scores = _confirmed_scores(res)
            if scores is None or not _fixture_ok(m, res):
                continue
            ht, ft90 = scores
            day_matches += 1
            settled_match_codes.add(code)

            sp = _steam_pp(m)
            sb = _steam_bucket(sp)

            for sel in m.get("selections") or []:
                odds = _flt(sel.get("odds"))
                p = _flt(sel.get("fair_prob"))
                if odds is None or p is None or odds < min_odds or p < min_p:
                    continue
                cname = canonical_name(sel.get("name"))
                if not cname:
                    continue
                try:
                    won = settle_selection(cname, ht, ft90, stats=res)
                except (ValueError, KeyError, IndexError):
                    won = None
                if won is None:
                    continue

                fam = market_family(cname)
                pkind = "direct" if sel.get("direct") else "derived"
                band = _prob_band(p)

                overall.add(p, won, odds)
                corp_probs.append(float(p))
                corp_outcomes.append(1.0 if won else 0.0)
                day_acc.add(p, won, odds)
                by_selection.setdefault(cname, _Acc()).add(p, won, odds)
                by_family.setdefault(fam, _Acc()).add(p, won, odds)
                by_band.setdefault(band, _Acc()).add(p, won, odds)
                by_price_kind.setdefault(pkind, _Acc()).add(p, won, odds)
                by_steam.setdefault(sb, _Acc()).add(p, won, odds)

                if cname in ("MS 1", "MS 2"):
                    by_steam_market.setdefault(f"MS 1/2 | {sb}", _Acc()).add(p, won, odds)
                elif cname in ("İY 1.5 Alt", "2.5 Alt", "3.5 Alt", "4.5 Alt"):
                    by_steam_market.setdefault(f"ALT | {sb}", _Acc()).add(p, won, odds)

                diag = diagnose_selection(cname, p, _build_diag_ctx(m, sel), for_coupon=True)
                bucket = "REHAB" if (diag.ok and diag.rehabilitated) else ("OK" if diag.ok else "TUZAK_RED")
                by_diag_bucket.setdefault(bucket, _Acc()).add(p, won, odds)

        # Ana tahminler (mac_tahminleri.csv) kontrolü
        csv_path = day_dir / "mac_tahminleri.csv"
        day_main = _Acc()
        if csv_path.exists():
            with csv_path.open(encoding="utf-8-sig", newline="") as fh:
                for row in csv.DictReader(fh):
                    code_s = str(row.get("nesine_kodu") or "").strip()
                    if not code_s.isdigit():
                        continue
                    res = results.get(int(code_s))
                    scores = _confirmed_scores(res)
                    if scores is None or not _fixture_ok(row, res):
                        continue
                    cname = canonical_name(row.get("secim_adi") or row.get("secim"))
                    p = _flt(row.get("olasilik"))
                    odds = _flt(row.get("nesine_oran"))
                    if not cname or p is None:
                        continue
                    try:
                        won = settle_selection(cname, scores[0], scores[1], stats=res)
                    except (ValueError, KeyError, IndexError):
                        won = None
                    if won is None:
                        continue
                    main_picks_acc.add(p, won, odds)
                    day_main.add(p, won, odds)

        day_summaries.append({
            "date": d,
            "settled_matches": day_matches,
            "coupon_zone": day_acc.summarize(prior_n),
            "main_picks": day_main.summarize(prior_n),
        })

    sel_stats = {k: v.summarize(prior_n) for k, v in by_selection.items()}
    fam_stats = {k: v.summarize(prior_n) for k, v in by_family.items()}
    band_stats = {label: by_band[label].summarize(prior_n) for _, _, label in PROB_BANDS if label in by_band}
    pkind_stats = {k: v.summarize(prior_n) for k, v in by_price_kind.items()}
    steam_stats = {k: v.summarize(prior_n) for k, v in sorted(by_steam.items())}
    steam_mkt_stats = {k: v.summarize(prior_n) for k, v in sorted(by_steam_market.items())}
    diag_stats = {k: by_diag_bucket[k].summarize(prior_n) for k in ("REHAB", "OK", "TUZAK_RED") if k in by_diag_bucket}

    toxic_alarms = sorted(
        [
            {"selection": k, **st}
            for k, st in sel_stats.items()
            if st["n"] >= min_n and (st["shrunk_residual"] <= -0.020 or st["raw_residual"] <= -0.060)
        ],
        key=lambda x: (x["raw_residual"], -x["n"]),
    )
    golden_pools = sorted(
        [
            {"selection": k, **st}
            for k, st in sel_stats.items()
            if st["n"] >= min_n and (st["shrunk_residual"] >= 0.012 or (st["hit_rate"] >= 0.70 and st["raw_residual"] >= 0.03))
        ],
        key=lambda x: (-x["hit_rate"], -x["raw_residual"], -x["n"]),
    )
    calibration_suggestions = [
        {
            "pattern": f"^{re.escape(item['selection'])}$",
            "n": item["n"],
            "hit_rate": item["hit_rate"],
            "mean_p": item["mean_p"],
            "residual": item["raw_residual"],
            "shrunk_residual": item["shrunk_residual"],
        }
        for item in toxic_alarms[:10]
    ]

    corp_calibration: dict[str, Any] | None = None
    if len(corp_probs) >= 5:
        from quantfoot.evaluation.clv_tracker import corp_reliability_decomposition
        c_res = corp_reliability_decomposition(corp_outcomes, corp_probs)
        corp_calibration = {
            "n": c_res.n,
            "brier": round(c_res.brier, 5),
            "corp_ece": round(c_res.corp_ece, 5),
            "mcb": round(c_res.mcb, 5),
            "dsc": round(c_res.dsc, 5),
            "unc": round(c_res.unc, 5),
            "skill_vs_climo": round(c_res.dsc - c_res.mcb, 5),
            "n_isotonic_levels": c_res.n_isotonic_levels,
        }

    clv_summary: dict[str, Any] | None = None
    ledger_path = ai_path / "clv_defteri.jsonl"
    if ledger_path.exists():
        try:
            from quantfoot.evaluation.clv_ledger import summarize_clv_ledger
            clv_summary = summarize_clv_ledger(ledger_path)
        except Exception:  # noqa: BLE001 — CLV özeti isteğe bağlı
            clv_summary = None

    return {
        "ai": ai_path.name,
        "generated_at": dt.datetime.now(TSI).isoformat(timespec="minutes"),
        "dates": target_dates,
        "settled_matches": len(settled_match_codes),
        "result_source": source,
        "filters": {"min_p": min_p, "min_odds": min_odds, "prior_n": prior_n, "min_n": min_n},
        "overall_coupon_zone": overall.summarize(prior_n),
        "corp_calibration": corp_calibration,
        "clv_summary": clv_summary,
        "main_picks": main_picks_acc.summarize(prior_n),
        "days": day_summaries,
        "by_diagnosis_v3": diag_stats,
        "by_band": band_stats,
        "by_price_kind": pkind_stats,
        "by_steam": steam_stats,
        "by_steam_market": steam_mkt_stats,
        "by_family": fam_stats,
        "by_selection": sel_stats,
        "toxic_alarms": toxic_alarms,
        "golden_pools": golden_pools,
        "calibration_suggestions": calibration_suggestions,
    }


def _source_lines(src: Mapping[str, Any]) -> list[str]:
    if not src or src.get("source") != "ESPN":
        return []
    lines = [f"- **Sonuç kaynağı:** ESPN — {src.get('fixtures', 0)} fiyatlı maçtan {src.get('matched', 0)} eşleşti, "
             f"{src.get('settled', 0)} doğrulanmış skorla çözüldü"]
    if src.get("failed_days"):
        lines.append(f"- **Uyarı:** ESPN'e ulaşılamayan günler: {', '.join(src['failed_days'])}")
    if not src.get("settled"):
        lines.append("- **Uyarı:** Hiç sonuç bulunamadı; aşağıdaki tablolar boş ve bir isabet ölçüsü değil.")
    return lines


def render_markdown(report: Mapping[str, Any]) -> str:
    """Öz-geliştirme denetim raporunu okunaklı Türkçe Markdown olarak biçimlendir."""
    ov = report["overall_coupon_zone"]
    mp = report["main_picks"]
    lines = [
        f"# Öz-Geliştirme ve Kalibrasyon Denetim Raporu — `{report['ai']}`",
        "",
        f"- **Oluşturulma:** {report['generated_at']}",
        f"- **Denetlenen günler:** {', '.join(report['dates']) or '-'} ({report['settled_matches']} bitmiş fiyatlı maç)",
        f"- **Kupon bölgesi (P ≥ %{100*report['filters']['min_p']:.0f}, oran ≥ {report['filters']['min_odds']:.2f}):** "
        f"**{ov['hits']}/{ov['n']} (%{100*ov['hit_rate']:.1f})** vs beklenen %{100*ov['mean_p']:.1f} "
        f"(artık **{100*ov['raw_residual']:+.1f}p**, Brier `{ov['brier']:.4f}`)",
        f"- **Ana tahminler (`mac_tahminleri.csv`):** "
        f"**{mp['hits']}/{mp['n']} (%{100*mp['hit_rate']:.1f})** vs beklenen %{100*mp['mean_p']:.1f} "
        f"(artık **{100*mp['raw_residual']:+.1f}p**)",
        *_source_lines(report.get("result_source") or {}),
        "",
        "## 1. `market_diagnosis` v3 Ayrıştırma Başarımı",
        "",
        "| Sınıf | Adet | İsabet | Gerçek % | Beklenen % | Artık | Brier | Düz 1u ROI |",
        "|---|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for k, st in (report.get("by_diagnosis_v3") or {}).items():
        roi_s = f"%{100*st['flat_roi']:+.1f}" if st["flat_roi"] is not None else "-"
        lines.append(
            f"| **{k}** | {st['n']} | {st['hits']} | %{100*st['hit_rate']:.1f} | %{100*st['mean_p']:.1f} | "
            f"{100*st['raw_residual']:+.1f}p | {st['brier']:.4f} | {roi_s} |"
        )

    lines += [
        "",
        "## 2. Keskin Borsa Steam Kırılımı (v3 Kalkan Doğrulaması)",
        "",
        "| Pazar / Steam Dilimi | Adet | İsabet | Gerçek % | Beklenen % | Artık |",
        "|---|---:|---:|---:|---:|---:|",
    ]
    for k, st in (report.get("by_steam_market") or {}).items():
        k_md = str(k).replace("|", "·")
        lines.append(
            f"| {k_md} | {st['n']} | {st['hits']} | %{100*st['hit_rate']:.1f} | %{100*st['mean_p']:.1f} | {100*st['raw_residual']:+.1f}p |"
        )

    lines += [
        "",
        "## 3. Altın Havuzlar (En Yüksek İsabet & Pozitif Artık)",
        "",
        "| Alt-Pazar | Adet | İsabet | Gerçek % | Beklenen % | Artık | Büzüştürülmüş | Düz 1u ROI |",
        "|---|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for item in (report.get("golden_pools") or [])[:12]:
        roi_s = f"%{100*item['flat_roi']:+.1f}" if item["flat_roi"] is not None else "-"
        lines.append(
            f"| **{item['selection']}** | {item['n']} | {item['hits']} | %{100*item['hit_rate']:.1f} | "
            f"%{100*item['mean_p']:.1f} | {100*item['raw_residual']:+.1f}p | {100*item['shrunk_residual']:+.1f}p | {roi_s} |"
        )
    if not report.get("golden_pools"):
        lines.append("| _Eşiği geçen örnek yok_ | - | - | - | - | - | - | - |")

    lines += [
        "",
        "## 4. Zehirli Alt-Pazar Alarmları (Aksiyon Gerektirenler)",
        "",
        "| Alt-Pazar | Adet | İsabet | Gerçek % | Beklenen % | Artık | Büzüştürülmüş | Düz 1u ROI |",
        "|---|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for item in (report.get("toxic_alarms") or [])[:12]:
        roi_s = f"%{100*item['flat_roi']:+.1f}" if item["flat_roi"] is not None else "-"
        lines.append(
            f"| **{item['selection']}** | {item['n']} | {item['hits']} | %{100*item['hit_rate']:.1f} | "
            f"%{100*item['mean_p']:.1f} | {100*item['raw_residual']:+.1f}p | {100*item['shrunk_residual']:+.1f}p | {roi_s} |"
        )
    if not report.get("toxic_alarms"):
        lines.append("| _Zehirli alarm yok_ | - | - | - | - | - | - | - |")

    lines += [
        "",
        "## 5. Olasılık Dilimleri ve Fiyat Kaynağı",
        "",
        "| Dilim / Kaynak | Adet | İsabet | Gerçek % | Beklenen % | Artık | Brier |",
        "|---|---:|---:|---:|---:|---:|---:|",
    ]
    for k, st in (report.get("by_band") or {}).items():
        lines.append(
            f"| {k} | {st['n']} | {st['hits']} | %{100*st['hit_rate']:.1f} | %{100*st['mean_p']:.1f} | {100*st['raw_residual']:+.1f}p | {st['brier']:.4f} |"
        )
    for k, st in (report.get("by_price_kind") or {}).items():
        lines.append(
            f"| kaynak: `{k}` | {st['n']} | {st['hits']} | %{100*st['hit_rate']:.1f} | %{100*st['mean_p']:.1f} | {100*st['raw_residual']:+.1f}p | {st['brier']:.4f} |"
        )

    corp = report.get("corp_calibration")
    if isinstance(corp, Mapping) and corp.get("n", 0) > 0:
        lines += [
            "",
            "## 6. CORP Kutusuz Kalibrasyon Ayrıştırması (Dimitriadis et al. 2021)",
            "",
            f"- **Brier:** `{corp['brier']:.5f}` = **MCB (Yanlış Kalibrasyon):** `{corp['mcb']:.5f}` "
            f"− **DSC (Ayırt Etme):** `{corp['dsc']:.5f}` + **UNC (Belirsizlik):** `{corp['unc']:.5f}` "
            f"· **CORP ECE:** `{corp['corp_ece']:.5f}` · **Beceri (DSC − MCB):** `{corp['skill_vs_climo']:+.5f}` "
            f"(`{corp['n_isotonic_levels']}` PAVA düzeyi)",
        ]

    clv = report.get("clv_summary")
    if isinstance(clv, Mapping) and clv.get("n_unverified", 0):
        lines += ["", f"- **CLV Defteri:** {clv['n_unverified']} eski/kanıtsız satır ölçüme katılmadı."]
    if isinstance(clv, Mapping) and clv.get("n_with_closing_clv", 0) > 0:
        clv_rep = clv.get("clv_report") or {}
        lines += [
            "",
            "## 7. Kapanış Çizgisi Değeri (CLV Defteri)",
            "",
            f"- **CLV ölçülen seçim:** {clv['n_with_closing_clv']} · "
            f"**Ortalama CLV:** `%{100*float(clv_rep.get('mean_clv', 0.0)):+.2f}` · "
            f"**Pozitif CLV oranı:** `%{100*float(clv_rep.get('positive_rate', 0.0)):.1f}`",
        ]
    lines.append("")
    return "\n".join(lines)


def write_self_audit(
    ai_dir: Path,
    *,
    dates: Sequence[str] | None = None,
    results_by_code: Mapping[int, Mapping[str, Any]] | None = None,
    min_p: float = DEFAULT_MIN_P,
    min_odds: float = DEFAULT_MIN_ODDS,
    prior_n: float = DEFAULT_PRIOR_N,
    min_n: int = DEFAULT_MIN_N,
) -> tuple[dict[str, Any], Path, Path]:
    """Öz-geliştirme denetimini çalıştır ve kendi klasörüne .md / .json yaz."""
    report = run_self_audit(
        ai_dir,
        dates=dates,
        results_by_code=results_by_code,
        min_p=min_p,
        min_odds=min_odds,
        prior_n=prior_n,
        min_n=min_n,
    )
    ai_path = Path(ai_dir).resolve()
    ai_path.mkdir(parents=True, exist_ok=True)
    md_path = ai_path / "oz_gelistirme_raporu.md"
    json_path = ai_path / "oz_gelistirme_raporu.json"
    md_path.write_text(render_markdown(report), encoding="utf-8")
    json_path.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    return report, md_path, json_path
