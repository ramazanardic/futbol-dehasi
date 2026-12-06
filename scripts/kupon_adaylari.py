"""Non-publishing per-market ranking from the common pre-match analysis."""
from __future__ import annotations

from collections import Counter
from datetime import datetime
import json
import math
import re
from pathlib import Path

from quantfoot.data import arastirma_notu as research
from quantfoot.data.disabled_sources import discard_fotmob_snapshot
from quantfoot.evaluation.forecast_timing import aware_timestamp
from quantfoot.evaluation.research_binding import match_basis, selection_basis
from quantfoot.paths import atomic_write_text


def read(path, default):
    try:
        return json.loads(path.read_text(encoding="utf-8-sig"))
    except (FileNotFoundError, ValueError):
        return default


def real(value):
    return isinstance(value, (float, int)) and not isinstance(value, bool) and math.isfinite(value)


def evidence_index(rows):
    counts = Counter(str(r.get("code")) for r in rows if isinstance(r, dict))
    return {str(r["code"]): r for r in rows if isinstance(r, dict) and r.get("code") is not None
            and counts[str(r["code"])] == 1}


def rank_inputs(snapshot, day: Path, as_of: datetime):
    """Bind evidence to the exact fixture/market; never assign probabilities to missing observations."""
    if not isinstance(snapshot, dict):
        snapshot = {}
    observed = aware_timestamp(snapshot.get("generated_at"))
    matches = snapshot.get("matches") or []
    unique = evidence_index(matches)
    deep = evidence_index(read(day / "derin_tahminler.json", []) or [])
    sims = evidence_index(read(day / "simulasyon.json", []) or [])
    notes = research.load_day(day.name, root=day.parent / "arastirma", matches=list(unique.values()))
    import nesine_kupon as nk
    from nesine_global import is_synthetic_special
    from derin_arastirma import leg_history

    market_cal, live_cal = nk.load_market_calibration(), nk.load_live_calibration()
    scope, ranked = [], []
    for code, match in sorted(unique.items()):
        kickoff = aware_timestamp(match.get("kickoff_iso"))
        note = notes.get(code)
        got_note = bool(research.matches_fixture(note, match) and research.is_researched(note))
        note_at = aware_timestamp((note or {}).get("guncelleme"))
        sourced = bool(got_note and note_at and note_at <= as_of and research.is_sourced_research(note, match))
        deep_row = deep.get(code) or {}
        basis = match_basis(match)
        deep_bound = bool(basis and deep_row.get("analiz_parmak_izi") == basis)
        hist = {leg.get("key"): leg for leg in deep_row.get("legs", []) if isinstance(leg, dict)} if deep_bound else {}
        games = {}
        if deep_bound and kickoff:
            for side, past in (deep_row.get("games") or {}).items():
                games[side] = [g for g in past if isinstance(g, dict) and isinstance(g.get("date"), str)
                               and g["date"] < min(as_of.date(), kickoff.date()).isoformat()
                               and all(isinstance(g.get(k), (list, tuple)) and len(g[k]) == 2
                                       and all(type(v) is int and v >= 0 for v in g[k])
                                       for k in ("for", "against"))]
        calculated = {}
        sim_row = sims.get(code) or {}
        sim_at = aware_timestamp(sim_row.get("evaluated_at"))
        sim_bets = {leg.get("key"): leg for leg in sim_row.get("bets", []) if isinstance(leg, dict)} if (
            deep_bound and sim_row.get("analiz_parmak_izi") == basis and sim_at and kickoff
            and sim_at <= as_of < kickoff) else {}
        name = f"{match.get('home', '?')} – {match.get('away', '?')}"
        status = "maç önü"
        if is_synthetic_special(match.get("league", ""), match.get("home", "")):
            status = "özel bahis; gerçek maç değil"
        elif kickoff is None or not observed or observed > as_of or not basis:
            status = "zaman doğrulanamadı"
        elif kickoff <= as_of:
            status = "başlama saati geçti; maç önü dışı"
        elif match.get("status") != "fiyatlandı":
            status = "bağımsız dış fiyat yok"
        flags = (match.get("research") or {}).get("flags") or []
        scope.append({"kod": code, "mac": name, "baslama": match.get("kickoff_iso"), "durum": status,
                      "eslesen_derin_analiz": deep_bound, "kaynakli_mac_notu": sourced,
                      "not_doldurulmus": got_note, "notta_eksik_alanlar": research.empty_fields(note) if got_note else [],
                      "not_kaynaklari": sorted(research.source_domains(note)) if got_note else []})
        if status != "maç önü":
            continue
        offered = {s.get("key") for s in match.get("offered_selections", []) if isinstance(s, dict)}
        blocked = set(nk.btts_conflicts(match.get("selections") or []))
        for selection in match.get("selections", []):
            key, label, p, odds = (selection.get(f) for f in ("key", "name", "fair_prob", "odds"))
            if (not isinstance(label, str) or not key or key not in offered
                    or not (real(p) and 0 < p <= 1 and real(odds) and odds > 1)
                    or nk.canonical_btts(label) in blocked):
                continue
            ref_at = aware_timestamp(selection.get("ref_fetched_utc") or match.get("ref_fetched_utc"))
            if ref_at is None or ref_at > observed or (as_of - ref_at).total_seconds() > 3600 * nk.MAX_PRICE_AGE_H:
                continue
            direct = selection.get("direct") is True
            adjusted = nk.calibrate_market_probability(
                label, nk.calibrated_probability(p, direct, live_cal), match.get("league"), market_cal, direct=direct)
            if not real(adjusted) or not 0 < adjusted <= 1:
                continue
            h = hist.get(key)
            if games and not h:
                if label not in calculated:
                    calculated[label] = leg_history(label, games.get("home", []), games.get("away", []))
                h = calculated[label]
            h = h or {}
            sims_for_key = sim_bets.get(key) or {}
            sim_basis = sims_for_key.get("selection_basis")
            sim = sims_for_key.get("sim") if sim_basis and sim_basis == selection_basis(match, key) else None
            enough_history = all(isinstance(h.get(k), int) and h[k] >= 6 for k in ("home_n", "away_n"))
            backed = sourced and enough_history and direct and not str(h.get("verdict", "")).startswith("⚠") and not flags
            mu_a, mu_h = match.get("mu_away"), match.get("mu_home")
            expected = (mu_a + mu_h) if all(real(v) and v > 0 for v in (mu_a, mu_h)) else None
            ranked.append({"code": code, "name": name, "label": label, "p": adjusted, "odds": odds,
                           "time": match.get("kickoff"), "direct": direct, "ref": match.get("reference"),
                           "ref_at": ref_at.isoformat(), "sourced": sourced, "backed": backed, "history": h,
                           "flags": flags, "sim": sim if real(sim) else None, "goals": expected})
    return ranked, scope, len(matches) - len(unique)


def shortlist(rows, family, limit=5):
    from nesine_kupon import in_family

    eligible = [r for r in rows if in_family(r["label"], family)
                and (family != "yuksek_gol" or r["goals"] is not None)]
    eligible.sort(key=lambda r: (not r["backed"], -r["goals"] if family == "yuksek_gol" else 0,
                                 -r["p"], not r["direct"], -(r["p"] * r["odds"] - 1), r["code"], r["label"]))
    out, seen = [], set()
    for row in eligible:
        if row["code"] not in seen:
            out.append(row)
            seen.add(row["code"])
        if len(out) == limit:
            break
    return out


def exact_score_candidates(snapshot, scope, rows, limit=5):
    """Highest single FT score per corroborated, still-upcoming match."""
    valid = {r["code"] for r in rows if r["direct"] and not r["flags"]}
    fixtures = evidence_index((snapshot.get("matches") or []) if isinstance(snapshot, dict) else [])
    out = []
    for item in scope:
        code = item["kod"]
        if item["durum"] != "maç önü" or code not in valid:
            continue
        dist = fixtures[code].get("score_dist")
        matrix = dist.get("ft") if isinstance(dist, dict) else None
        if not isinstance(matrix, dict):
            continue
        clean = [(p, score) for score, p in matrix.items()
                 if isinstance(score, str) and re.fullmatch(r"\d+-\d+", score) and real(p) and 0 < p <= 1]
        if clean:
            p, score = max(clean)
            out.append((p, fixtures[code].get("kickoff"), item["mac"], score))
    return sorted(out, key=lambda r: (-r[0], r[2], r[3]))[:limit]


def render_candidates(day: Path, as_of: datetime):
    from kupon_paketi import PACKAGE, ordinary_leg_ok

    snapshot = read(day / "nesine_global.json", {})
    rows, scope, unmatched = rank_inputs(snapshot, day, as_of)
    counts = Counter(x["durum"] for x in scope)
    stamp = snapshot.get("generated_at") if isinstance(snapshot, dict) else None
    lines = ["# Maç önü aday sıralaması", "",
             f"Model görüntüsü: {stamp or 'yok'} · sıralama: {as_of.isoformat(timespec='seconds')}.",
             "Sadece analiz; onaylı kupon veya canlı oran değildir. Başlama saati geçen maçlar sıralanmaz.",
             "Önce doğrudan fiyat + kaynaklı maç notu + yeterli geçmişle desteklenenler, sonra düzeltilmiş olasılık. "
             "Yüksek gol bölümünde aynı kanıt düzeyinde toplam gol beklentisi önce gelir.", "",
             f"Kapsam: {len(scope)} tekil maç · {unmatched} eşleştirilemeyen satır. "
             + " · ".join(f"{k}: {v}" for k, v in sorted(counts.items())) + ".",
             f"Eşleşen derin analiz: {sum(x['eslesen_derin_analiz'] for x in scope)}"
             f" · kaynaklı maç notu: {sum(bool(x['kaynakli_mac_notu']) for x in scope)}.", ""]
    for family, target, strict, _, label in PACKAGE:
        lines.extend([f"## {label}", ""])
        if strict:
            lines.append("Her tercih bu oranın kesin üstünde ve kalibre P ≥ %60. Anlık kayıt; canlı kupon onayı değil.")
        selected = shortlist([r for r in rows if ordinary_leg_ok(r["odds"], r["p"], target)] if strict else rows, family)
        if not selected:
            lines.extend(["Bu tür için bağımsız ve zamanında doğrulanabilen tahmin bulunamadı. Yüzde üretilmedi.", ""])
        for i, r in enumerate(selected, 1):
            note = "kaynaklı maç notu" if r["sourced"] else "maç notu kaynak teyidi eksik"
            h = r["history"]
            model = "doğrudan pazar" if r["direct"] else "model türevi"
            history = (f" · ev/dep takım örneklemi {h['home_n']}/{h['away_n']} maç"
                       if isinstance(h.get("home_n"), int) and isinstance(h.get("away_n"), int) else " · pazar geçmişi eksik")
            if all(real(h.get(k)) for k in ("home_rate", "away_rate")):
                history += f", geçmiş gerçekleşme %{100*h['home_rate']:.0f}/%{100*h['away_rate']:.0f}"
            if str(h.get("verdict", "")).startswith("⚠"):
                history += " · geçmiş veride çelişki"
            sim = f" · simülasyon %{100*r['sim']:.1f}" if r["sim"] is not None else ""
            goals = f" · beklenen gol {r['goals']:.2f}" if family == "yuksek_gol" else ""
            risk = " · araştırma uyarısı var" if r["flags"] else ""
            lines.append(f"{i}. {r['time']} · {r['name']} · {r['label']} · P %{100*r['p']:.1f} "
                         f"· oran anlık kaydı {r['odds']:.2f} · {model} · {r['ref']} ({r['ref_at']}) "
                         f"· {note}{history}{sim}{goals}{risk}")
        lines.append("")
    lines.extend(["## Özel analiz: maçın net skoru", "",
                  "Tam maç skor dağılımı; %60 normal kupon tabanı uygulanmaz.", ""])
    scores = exact_score_candidates(snapshot, scope, rows)
    lines.extend([f"- {time} · {name} · **{score}** · P %{p * 100:.1f}" for p, time, name, score in scores]
                 or ["Geçerli skor dağılımı bulunmadı."])
    lines.extend(["", "## Özel analiz: 6+ gol (5,5 Üst)", "",
                  "Yalnız bu olayın kendi olasılığı kullanılır; %60 normal kupon tabanı uygulanmaz.", ""])
    six_plus = shortlist([r for r in rows if r["label"] in {"6+ Gol", "5.5 Üst"}], "karma")
    lines.extend([f"- {r['time']} · {r['name']} · {r['label']} · P %{r['p'] * 100:.1f}"
                  for r in six_plus] or ["Doğrulanabilir 6+ gol adayı yok."])
    lines.append("")
    atomic_write_text(day / "bahis_turu_adaylari.md", "\n".join(lines) + "\n")
    atomic_write_text(day / "bahis_turu_arastirma_kapsami.json",
                      json.dumps({"anlik": stamp, "as_of": as_of.isoformat(), "eslesmeyen_satir": unmatched,
                                  "maclar": scope}, ensure_ascii=False, indent=2) + "\n")
