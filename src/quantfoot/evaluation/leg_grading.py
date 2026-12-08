"""Bacak notlama — Nesine tarzı seçim adlarını İY/MS skoruyla karara bağlar (21 Kasım denetiminden repoya taşındı).

``grade(leg, result)`` maç bittiğinde True/False/None, ``early_decide`` canlıda matematiksel olarak kesinleşmiş
bacaklar için. ``leg``: market / sel / name alanları (Nesine pazar adı, seçim, kısa ad). ``result``: state ('bitti',
'canlı', 'başlamadı', 'eşleşmedi'), ht/ft [ev, dep], score, minute. Sonuç uydurulmaz: belirlenemeyen None döner.

``fetch_result`` ESPN arşivinden sonucu çeker (FotMob KURALLAR.md gereği devre dışıdır; API-Football kullanılmaz);
``market_family`` kalibrasyon defteri için aile.
"""

from __future__ import annotations

import datetime as dt
import re
from typing import Any

from quantfoot.data.arsiv import espn_score_status
from quantfoot.data.fixture_time import fixture_time, recorded_kickoff
from quantfoot.evaluation.settlement import BetResult, _pair, _stake_market, settle_result

TSI = dt.timezone(dt.timedelta(hours=3))


def market_family(leg: dict) -> str:
    """Kalibrasyon ailesi (defter ve karışım ağırlıkları için kaba sınıflama)."""
    name = f"{leg.get('market') or ''} | {leg.get('sel') or ''} | {leg.get('name') or ''}"
    nm = leg.get("name") or ""
    if leg.get("live") or "Canlı" in name:
        return "canli"
    if nm in {"KGKG", "İki Yarıda KG Var"} or "Evet/Evet" in name:
        return "kg_iki_yari"
    if nm.startswith("İYMS") or "İlk Yarı / Maç Sonucu" in name:
        return "iyms"
    if "&" in name or " ve " in (leg.get("sel") or ""):
        return "kombine"
    if "Handikap" in name:
        return "handikap"
    if re.search(r"İY|1\. Yarı|2Y|İlk Yarı", name):
        return "yari"
    if "Çifte" in name or nm.startswith("ÇŞ"):
        return "cifte_sans"
    if re.search(r"Maç Sonucu|^MS [102X]$", name) or re.fullmatch(r"MS [102X]", nm):
        return "ms"
    if "Karşılıklı" in name or nm.startswith("KG"):
        return "kg"
    if re.search(r"Ev |Deplasman|Dep |Ev Sahibi", name):
        return "takim_gol"
    if "Alt" in name or "Üst" in name:
        return "alt_ust"
    return "diger"


def _line(s):
    lines = {float(value.replace(',', '.')) for value in re.findall(r'(?<![\d.,])\d+[.,]5(?!\d)', s)}
    return next(iter(lines)) if len(lines) == 1 else None


def _total_text(sel, nm, mk):
    sides = set(re.findall(r'\b(?:Alt|Üst)\b', sel)) or set(re.findall(r'\b(?:Alt|Üst)\b', nm))
    if len(sides) != 1:
        return ''
    line = _line(sel) if re.search(r'\d+[.,]\d+', sel) else _line(f'{nm} {mk}')
    return f'{line} {next(iter(sides))}' if line is not None else ''

def _extra_time_market(text: str) -> bool:
    name = text.upper().replace("İ", "I").replace("̇", "")
    return bool(re.search(r"\bUZT\b|UZATMA|EXTRA TIME", name))


def _half_scopes(text: str) -> set[int]:
    name = text.upper().replace("İ", "I").replace("̇", "")
    scopes = set()
    if re.search(r"\b(?:IY|1Y)\b|1\.\s*YARI|ILK YARI", name):
        scopes.add(1)
    if re.search(r"\b(?:2Y)\b|2\.\s*YARI|IKINCI YARI", name):
        scopes.add(2)
    return scopes


_HALF_BTTS_CHOICES = {
    "Evet/Evet": "İki Yarıda KG Var",
    "Evet/Hayır": "İY KG Var & 2Y KG Yok",
    "Hayır/Evet": "İY KG Yok & 2Y KG Var",
    "Hayır/Hayır": "İY KG Yok & 2Y KG Yok",
}


def _split_btts_label(market: str, selection: str, name: str) -> tuple[bool, str | None]:
    from quantfoot.data.probability_consistency import canonical_btts

    normalized = market.upper().replace("İ", "I").replace("Ş", "S").replace("Ğ", "G")
    is_split = _half_scopes(market) == {1, 2} and bool(re.search(r"KARSILIKLI GOL|\bKG\b", normalized))
    labels = set(_HALF_BTTS_CHOICES.values())
    canonical, neg = canonical_btts(name)
    if neg:
        canonical = name
    if not is_split:
        return False, None
    chosen = _HALF_BTTS_CHOICES.get(re.sub(r"\s*/\s*", "/", selection))
    if name and canonical not in labels and name != selection:
        return True, None
    if chosen and canonical in labels and canonical != chosen:
        return True, None
    if selection and not chosen and selection != name:
        return True, None
    return True, chosen or (canonical if canonical in labels else None)


def _stake_labels(leg: dict) -> dict[tuple[str, int, int], str]:
    labels = {}
    for value in (leg.get("name"), leg.get("sel")):
        label = str(value or "").strip()
        parsed = _stake_market(label)
        if parsed:
            labels.setdefault(parsed, label)
    return labels


def stake_sensitive_leg(leg: dict) -> bool:
    return bool(_stake_labels(leg))


def regulation_phase(status) -> str | None:
    tag = " ".join(str(status or "").upper().split())
    if tag == "MS":
        return "FT"
    if tag == "UZT":
        return "AET"
    if tag in {"AP", "AFTER PENALTIES", "AFTER PENALTY SHOOTOUT"}:
        return "PEN"
    return espn_score_status(tag)


def regulation_score(result: dict) -> tuple[int, int] | None:
    """Read only phase-qualified scores. AET/PEN always need explicit regulation FT."""
    phase = regulation_phase(result.get("status"))
    if phase is None:
        return None
    return _pair(result.get("ft90", result.get("ft") if phase == "FT" else None))


def _line_disagreement(leg: dict) -> bool:
    """For a single total, structured label, raw outcome and title must agree."""
    fields = [str(leg.get(k) or "") for k in ("name", "sel", "market")]
    if any("&" in text or " ve " in text for text in fields):
        return False  # combined markets have per-component lines, not a single line
    if not any(re.search(r"\b(?:Alt|Üst)\b", text) for text in fields):
        return False
    values = {float(v.replace(",", ".")) for text in fields
              for v in re.findall(r"(?<![\d.,])\d+[.,]\d+(?!\d)", text)}
    sides = [set(re.findall(r"\b(?:Alt|Üst)\b", text)) for text in fields[:2]]
    return len(values) > 1 or (all(len(side) == 1 for side in sides) and sides[0] != sides[1])


def grade_outcome(leg: dict, result: dict) -> BetResult | None:
    """Financial result of a final leg; live decisions remain provisional and separate."""
    if _line_disagreement(leg):
        return None
    labels = _stake_labels(leg)
    if not labels:
        verdict = grade(leg, result)
        return BetResult.WIN if verdict is True else BetResult.LOSS if verdict is False else None
    scope = " ".join(str(leg.get(k) or "") for k in ("market", "name", "sel"))
    if len(labels) != 1 or _extra_time_market(scope) or _half_scopes(scope) or result.get("state") != "bitti":
        return None
    return settle_result(next(iter(labels.values())), {**result, "completed": True, "ft90": regulation_score(result)})


def recorded_leg_result(leg: dict) -> BetResult | None:
    """Read saved final grades only; do not use historical boolean rows for Asian/DNB."""
    if leg.get("state") != "bitti" or leg.get("result_conflict") or _pair(leg.get("ft")) is None:
        return None
    raw = leg.get("settlement")
    if raw is not None:
        try:
            outcome = BetResult(raw)
        except (TypeError, ValueError):
            return None
        if outcome.binary is None and not stake_sensitive_leg(leg):
            return None
        return outcome
    if stake_sensitive_leg(leg):
        return None
    won = leg.get("won")
    return BetResult.WIN if won is True else BetResult.LOSS if won is False else None


def grade(p: dict, r: dict) -> bool | None:
    """True/False/None (None = belirlenemez/bekliyor). Kapanmış yarı marketleri canlıda karara bağlanabilir."""
    if _line_disagreement(p):
        return None
    nm = (p.get('name') or '').strip()
    mk = (p.get('market') or '').strip()
    sel = str(p.get('sel') or '').strip()
    if nm.startswith('DEĞİL(') and nm.endswith(')'):
        inner = grade({**p, 'name': nm[6:-1].strip()}, r)
        return None if inner is None else (not inner)
    name = f"{mk} | {sel} | {nm}"
    if r.get("state") != "bitti" or r.get("result_conflict") or _extra_time_market(name):
        return None
    from quantfoot.evaluation.settlement import needs_halftime_score, settle_selection
    ft = regulation_score(r)
    ht = _pair(r.get("ht"))
    if ft is None or (r.get("ht") is not None and ht is None) or (ht and any(h > f for h, f in zip(ht, ft))):
        return None
    split_btts, split_label = _split_btts_label(mk, sel, nm)
    if split_btts:
        return settle_selection(split_label, ht, ft, stats=r) if split_label else None
    canonical = nm or sel
    raw_scopes, short_scopes = _half_scopes(mk), _half_scopes(canonical)
    if raw_scopes and short_scopes and raw_scopes.isdisjoint(short_scopes):
        return None
    if canonical and (not raw_scopes or raw_scopes <= short_scopes):
        verdict = settle_selection(canonical, ht, ft, stats=r)
        if verdict is not None:
            return verdict
        if "Korner" in name or "Kart" in name or canonical.startswith("İlk Gol"):
            return None
    if ht is None and needs_halftime_score(name):
        return None
    h, a = ft; h1, a1 = ht if ht else (None, None)
    h2, a2 = (h - h1, a - a1) if ht else (None, None)

    def ou(goals, s):
        ln = _line(s)
        if ln is None:
            return None
        if 'Üst' in s:
            return goals > ln
        if 'Alt' in s:
            return goals < ln
        return None

    def ms(x, hh, aa):
        return {'1': hh > aa, '2': aa > hh, '0': hh == aa, 'X': hh == aa}.get(x)

    def dc(code_str, hh, aa):
        chars = [c for c in code_str if c in '102X']
        if not chars:
            return None
        return any(ms(c, hh, aa) for c in chars)

    def btts(hh, aa, s_text):
        if 'Yok' in s_text or 'Hayır' in s_text:
            return not (hh > 0 and aa > 0)
        if 'Var' in s_text or 'Evet' in s_text:
            return hh > 0 and aa > 0
        return None

    if nm == 'KGKG':
        return None if ht is None else h1 > 0 and a1 > 0 and h2 > 0 and a2 > 0
    # Yarı özel pazarlar (28 Kas post-mortem: önceden None dönüyordu, notlanmıyordu)
    m_half = re.fullmatch(r'(Ev|Dep) (Her İki Yarıyı Kazanır|En Az Bir Yarıyı Kazanır|Herhangi Bir Yarıyı Kazanır|İki Yarıda Gol)', nm)
    if m_half and ht is None:
        return None
    if m_half:
        own1, opp1, own2, opp2 = (h1, a1, h2, a2) if m_half.group(1) == 'Ev' else (a1, h1, a2, h2)
        kind = m_half.group(2)
        if kind == 'Her İki Yarıyı Kazanır':
            return own1 > opp1 and own2 > opp2
        if kind == 'İki Yarıda Gol':
            return own1 > 0 and own2 > 0
        return own1 > opp1 or own2 > opp2
    if nm.startswith('İYMS') or nm.startswith('İY/MS'):
        code_src = sel if '/' in sel else nm.split()[-1]
        if '/' not in code_src:
            return None
        a_, b_ = code_src.split('/', 1)
        r1, r2 = ms(a_.strip(), h1, a1), ms(b_.strip(), h, a)
        return None if (r1 is None or r2 is None) else (r1 and r2)
    if '&' in sel or ' ve ' in sel or '&' in mk or '&' in nm:
        combo_src = sel if ('&' in sel or ' ve ' in sel) else nm
        if '&' in nm and combo_src is sel and not re.search(r'MS |\d[.,]5|KG|İY|2Y', sel):
            combo_src = nm  # Nesine seçimi "1 & Üst" gibi kısa: çizgi ve pazar kısa adda (MS 1 & 1.5 Üst)
        parts = re.split(r'\s*&\s*|\s+ve\s+', combo_src.replace('MS ', 'MS '))
        out = True
        for part in parts:
            part = part.strip()
            if part.startswith('MS '):
                v = ms(part.split()[1], h, a)
            elif part.startswith('İY KG'):
                v = btts(h1, a1, part)
            elif part.startswith('2Y KG'):
                v = btts(h2, a2, part)
            elif re.search(r'\b(?:Alt|Üst)\b', part):
                tokens = part.split()
                phase = next((t for t in ('İY', '2Y') if t in tokens), None)
                hh, aa = {'İY': (h1, a1), '2Y': (h2, a2), None: (h, a)}[phase]
                if hh is None or aa is None:
                    return None
                v = ou(hh if 'Ev' in tokens else aa if 'Dep' in tokens else hh + aa, part)
            elif part.startswith('İY '):
                v = ms(part.split()[1], h1, a1)
            elif part.startswith('2Y '):
                v = ms(part.split()[1], h2, a2)
            elif part.startswith('KG'):
                v = btts(h, a, part)
            else:
                return None
            if v is None:
                return None
            out &= v
        return out

    # Half-scoped Double Chance BEFORE full-time Double Chance
    if nm.startswith('İY ÇŞ') or ('1. Yarı' in mk and 'Çifte' in mk):
        s = nm.replace('İY ÇŞ', '').strip().replace('-', '') or sel.replace('-', '')
        return dc(s, h1, a1)
    if nm.startswith('2Y ÇŞ') or ('2. Yarı' in mk and 'Çifte' in mk):
        s = nm.replace('2Y ÇŞ', '').strip().replace('-', '') or sel.replace('-', '')
        return dc(s, h2, a2)

    # Half-scoped BTTS BEFORE full-time BTTS and 2Y result
    if nm.startswith('İY KG') or ('1. Yarı' in mk and 'Karşılıklı' in mk):
        return btts(h1, a1, f"{sel} {nm}")
    if nm.startswith('2Y KG') or ('2. Yarı' in mk and 'Karşılıklı' in mk):
        return btts(h2, a2, f"{sel} {nm}")

    # Half-scoped Odd/Even (Tek/Çift) BEFORE FT parity or 2Y result
    if re.search(r'\b(?:Tek|Çift)\b', f'{sel} {nm}'):
        is_odd = 'Tek' in (sel + ' ' + nm) and 'Çift' not in sel
        if 'Çift' in sel or (not sel and 'Çift' in nm) or nm.endswith('Çift'):
            is_odd = False
        if '1. Yarı' in mk or nm.startswith('İY '):
            return ((h1 + a1) % 2 == 1) if is_odd else ((h1 + a1) % 2 == 0)
        if '2. Yarı' in mk or nm.startswith('2Y '):
            return ((h2 + a2) % 2 == 1) if is_odd else ((h2 + a2) % 2 == 0)
        return ((h + a) % 2 == 1) if is_odd else ((h + a) % 2 == 0)

    # Half-scoped team goals BEFORE general half totals or FT team goals
    if 'Deplasman 1. Yarı' in mk or nm.startswith('Dep İY'):
        return ou(a1, _total_text(sel, nm, mk))
    if 'Ev Sahibi 1. Yarı' in mk or nm.startswith('Ev İY'):
        return ou(h1, _total_text(sel, nm, mk))
    if 'Deplasman 2. Yarı' in mk or nm.startswith('Dep 2Y'):
        return ou(a2, _total_text(sel, nm, mk))
    if 'Ev Sahibi 2. Yarı' in mk or nm.startswith('Ev 2Y'):
        return ou(h2, _total_text(sel, nm, mk))

    # Half-scoped total goals BEFORE 1Y/2Y match result
    if (mk.startswith('1. Yarı') or nm.startswith('İY ')) and ('Alt' in sel or 'Üst' in sel or 'Alt' in nm or 'Üst' in nm):
        return ou(h1 + a1, _total_text(sel, nm, mk))
    if (mk.startswith('2. Yarı') or nm.startswith('2Y ')) and ('Alt' in sel or 'Üst' in sel or 'Alt' in nm or 'Üst' in nm):
        return ou(h2 + a2, _total_text(sel, nm, mk))

    if mk == 'Maç Sonucu' or mk == 'Canlı Maç Sonucu' or re.fullmatch(r'MS [102X]', nm):
        tok = sel if sel in ('1', '0', '2', 'X') else nm.split()[-1]
        return ms(tok, h, a)
    if 'Çifte' in mk or nm.startswith('ÇŞ'):
        s = nm.replace('ÇŞ', '').strip().replace('-', '') or sel.replace('-', '')
        return dc(s, h, a)
    if 'Handikap' in mk or nm.startswith('Hnd('):
        m_hc = re.search(r'\(([+-]?\d+)\)', nm)
        if not m_hc:
            return None
        hc = int(m_hc.group(1)); hh = h + hc
        return ms(nm.split()[-1], hh, a)
    if mk.startswith('1. Yarı Sonucu') or re.fullmatch(r'İY [102X]', nm):
        tok = sel if sel in ('1', '0', '2', 'X') else nm.split()[-1]
        return ms(tok, h1, a1)
    if mk.startswith('2. Yarı Sonucu') or re.fullmatch(r'2Y [102X]', nm):
        tok = sel if sel in ('1', '0', '2', 'X') else nm.split()[-1]
        return ms(tok, h2, a2)
    if mk.startswith('Deplasman') or 'Ev Sahibi' in mk or mk.startswith('Canlı Ev') or nm.startswith(('Dep ', 'Ev ')):
        g = a if (mk.startswith('Deplasman') or nm.startswith('Dep')) else h
        return ou(g, _total_text(sel, nm, mk))
    if 'Karşılıklı' in mk or nm.startswith('KG'):
        return btts(h, a, f"{sel} {nm}")
    if 'Alt' in sel or 'Üst' in sel or 'Alt' in nm or 'Üst' in nm:
        return ou(h + a, _total_text(sel, nm, mk))
    return None


def early_decide(p: dict, r: dict) -> bool | None:
    """Canlı maçta zaten kesinleşmiş bacaklar (ör. Üst geçti, ya da İY bitmiş).
    Yalnız matematiksel olarak kesin sonuç döner; aksi halde None."""
    market_text = " ".join(str(p.get(k) or "") for k in ("market", "name", "sel"))
    if (r.get("state") != "canlı" or r.get("result_conflict") or stake_sensitive_leg(p)
            or _extra_time_market(market_text) or _line_disagreement(p)
            or re.search(r"korner|kart|şut", market_text, re.IGNORECASE)):
        return None
    nm = (p.get('name') or '').strip()
    if nm.startswith('DEĞİL(') and nm.endswith(')'):
        inner = early_decide({**p, 'name': nm[6:-1].strip()}, r)
        return None if inner is None else (not inner)
    sc = _pair(r.get("score"))
    if sc is None:
        return None
    h, a = sc
    sel = str(p.get('sel') or '').strip()
    mk = (p.get('market') or '').strip()
    ht = _pair(r.get("ht"))
    if r.get("ht") is not None and (ht is None or any(x > y for x, y in zip(ht, sc))):
        return None
    if '&' in f'{mk} {sel} {nm}' or ' ve ' in sel:
        return None
    split_btts, split_label = _split_btts_label(mk, sel, nm)
    if split_btts and split_label != "İki Yarıda KG Var":
        return None
    if split_btts or nm in {"KGKG", "İki Yarıda KG Var"}:
        if ht is None:
            return None
        if 0 in ht:
            return False
        return True if h > ht[0] and a > ht[1] else None
    # 1. yarı skoru: devre bittiyse HT, aksi halde (hâlâ ilk yarıdaysak) anlık skor
    h1 = a1 = None
    if ht:
        h1, a1 = ht
    elif r.get('minute') is not None and r['minute'] <= 45:
        h1, a1 = h, a

    def ou_decided(goals, s):
        ln = _line(s)
        if ln is None:
            return None
        if 'Üst' in s and goals > ln:
            return True
        if 'Alt' in s and goals > ln:
            return False
        return None  # çizgi aşılmadı; Alt ancak yarı/maç bitince kazanır

    def ou_final(goals, s):
        ln = _line(s)
        if ln is None:
            return None
        return (goals > ln) if 'Üst' in s else (goals < ln)

    is_half_market = bool(re.search(r'İY|1\. Yarı|2Y|2\. Yarı|İlk Yarı|İkinci Yarı', f"{mk} {nm}"))

    if not is_half_market:
        if mk in ('1,5 Gol Alt/Üst', '2,5 Gol Alt/Üst', '3,5 Gol Alt/Üst', '4,5 Gol Alt/Üst') or re.fullmatch(r'\d\.5 (Alt|Üst)', nm):
            s = _total_text(sel, nm, mk)
            g = ou_decided(h + a, s)
            if g is not None:
                return g
        if ('3,5 Alt' in sel or '3.5 Alt' in nm or '3,5 Alt' in nm) and h + a > 3.5:
            return False
        if ('2,5 Alt' in sel or '2.5 Alt' in nm or '2,5 Alt' in nm) and h + a > 2.5:
            return False

        # Team full-time totals: always parse exact line (never assume 0.5 for Ev Sahibi 1,5 Üst!)
        if mk.startswith('Deplasman') or nm.startswith('Dep '):
            s = _total_text(sel, nm, mk)
            g = ou_decided(a, s)
            if g is not None:
                return g
        if mk.startswith('Ev Sahibi') or mk.startswith('Canlı Ev') or nm.startswith('Ev '):
            s = _total_text(sel, nm, mk)
            g = ou_decided(h, s)
            if g is not None:
                return g

        if ('Karşılıklı' in mk or nm.startswith('KG')) and ('Var' in (sel + nm) or 'Evet' in sel) and h > 0 and a > 0:
            return True
        if ('Karşılıklı' in mk or nm.startswith('KG')) and ('Yok' in (sel + nm) or 'Hayır' in sel) and h > 0 and a > 0:
            return False

    if ht and (mk.startswith('1. Yarı Sonucu') or re.fullmatch(r'İY [102X]', nm)):
        x = sel if sel in ('1', '0', '2', 'X') else nm.split()[-1]
        if x in ('1', '0', '2', 'X'):
            return {'1': ht[0] > ht[1], '2': ht[1] > ht[0], '0': ht[0] == ht[1], 'X': ht[0] == ht[1]}[x]
    if ht and (nm.startswith('İY ÇŞ') or ('1. Yarı' in mk and 'Çifte' in mk)):
        s = nm.replace('İY ÇŞ', '').strip().replace('-', '') or sel.replace('-', '')
        chars = [c for c in s if c in '102X']
        if chars:
            return any({'1': ht[0] > ht[1], '2': ht[1] > ht[0], '0': ht[0] == ht[1], 'X': ht[0] == ht[1]}[c] for c in chars)
    if ht and (nm.startswith('İYMS') or nm.startswith('İY/MS')):
        src_part = sel if '/' in sel else (nm.split()[-1] if '/' in nm else '')
        x = (src_part.split('/')[0].strip() if '/' in src_part else '')
        if x in ('1', '0', '2', 'X') and not {'1': ht[0] > ht[1], '2': ht[1] > ht[0], '0': ht[0] == ht[1], 'X': ht[0] == ht[1]}[x]:
            return False

    if h1 is not None:
        iy_s = _total_text(sel, nm, mk)
        if mk.startswith('1. Yarı 0,5') or nm.startswith('İY 0.5'):
            g = ou_decided(h1 + a1, iy_s)
            if g is not None:
                return g
            if ht:
                return ou_final(h1 + a1, iy_s)
        if mk.startswith('1. Yarı 1,5') or '1. Yarı 1,5' in mk or nm.startswith('İY 1.5'):
            g = ou_decided(h1 + a1, iy_s)
            if g is not None:
                return g
            if ht:
                return ou_final(h1 + a1, iy_s)
        if 'Deplasman 1. Yarı' in mk or nm.startswith('Dep İY'):
            g = ou_decided(a1, iy_s)
            if g is not None:
                return g
            if ht:
                return ou_final(a1, iy_s)
        if 'Ev Sahibi 1. Yarı' in mk or nm.startswith('Ev İY'):
            g = ou_decided(h1, iy_s)
            if g is not None:
                return g
            if ht:
                return ou_final(h1, iy_s)
        if nm.startswith('İY KG') or ('1. Yarı' in mk and 'Karşılıklı' in mk):
            if ('Var' in (sel + nm) or 'Evet' in sel) and h1 > 0 and a1 > 0:
                return True
            if ('Yok' in (sel + nm) or 'Hayır' in sel) and h1 > 0 and a1 > 0:
                return False
            if ht:
                both = h1 > 0 and a1 > 0
                return both if ('Var' in (sel + nm) or 'Evet' in sel) else (not both)
    return None


def _fotmob_final_phase(status: dict) -> str | None:
    if any(status.get(k) is True for k in ("cancelled", "awarded", "abandoned", "postponed")):
        return "VOID"
    reason = status.get("reason")
    reason = reason if isinstance(reason, dict) else {}
    tag = str(reason.get("short") or "").strip().upper()
    details = " ".join(str(reason.get(k) or "").upper() for k in ("shortKey", "longKey", "long"))
    if tag in {"ABD", "CANC", "PST", "AWD", "WO"} or re.search(r"CANCEL|ABANDON|POSTPON|AWARD", details):
        return "VOID"
    penalty_loser = status.get("whoLostOnPenalties")
    if (tag in {"PEN", "AP", "FT_PEN"} or "PENALT" in details
            or (not isinstance(penalty_loser, bool) and penalty_loser not in (None, ""))):
        return "PEN"
    halves = status.get("halfs") or {}
    if (tag in {"AET", "ET", "FT_ET"} or re.search(r"EXTRA[ _-]?TIME", details)
            or (isinstance(halves, dict) and (halves.get("firstExtraHalfStarted") or halves.get("secondExtraHalfStarted")))):
        return "AET"
    if tag in {"FT", "MS"}:
        return "FT"
    return None


def fetch_result(leg: dict, fotmob: Any, fm_list: list[dict], overrides: dict | None = None,
                 cache: dict | None = None, window_h: float = 3.0) -> dict:
    """FotMob sonucu: maç listesinde kickoff ±window_h ve takım adı benzerliğiyle eşleştir, ayrıntıdan İY/MS al."""
    from quantfoot.data.fotmob import details_match_fixture, find_match, parse_details
    cache = {} if cache is None else cache
    code = leg.get("code")
    ko = recorded_kickoff(leg)
    home, away = leg.get("home"), leg.get("away")
    if (not home or not away) and leg.get("match") and " - " in leg["match"]:
        home, away = leg["match"].split(" - ", 1)
    key = (code, ko, home, away)
    if key in cache:
        return cache[key]
    r_unmatched = {"fotmob_id": None, "state": "eşleşmedi"}
    if ko is None:
        return r_unmatched  # explicit time is needed for course of a specific match
    cand = [m for m in fm_list if (when := fixture_time(m.get("utc"))) is not None
            and abs((when - ko).total_seconds()) <= window_h * 3600]
    ov = (overrides or {}).get(code) or (overrides or {}).get(str(code))
    if ov:
        matches = [m for m in cand if str(m["id"]) == str(ov)]
        distinct = {(m.get("utc"), m.get("home"), m.get("away")) for m in matches}
        mm = (find_match(matches[:1], home or "", away or "", 0.72, kickoff=ko)
              if len(distinct) == 1 else None)
    else:
        mm = find_match(cand, home or "", away or "", 0.72, kickoff=ko)
    r: dict = dict(fotmob_id=None, state="eşleşmedi")
    if mm:
        r.update(fotmob_id=mm["id"], fm_match=f"{mm['home']} - {mm['away']}",
                 state="bitti" if mm["finished"] else ("canlı" if mm["ongoing"] else "başlamadı"),
                 minute=mm.get("minute"), score=[mm["hg"], mm["ag"]])
        if mm["finished"] or mm["ongoing"]:
            enabled_fn = getattr(fotmob, "enabled", None)
            if fotmob is None or (callable(enabled_fn) and not enabled_fn()):
                cache[key] = r
                return r
            d = fotmob.details(mm["id"], ttl_s=None if mm["finished"] else 300) or {}
            verified = details_match_fixture(d, mm)
            st = ((d.get("header") or {}).get("status") or {}) if verified else {}
            if not verified or (mm["finished"] and st.get("ongoing") and not st.get("finished")):
                d = fotmob.details(mm["id"], ttl_s=0) or {}
                if not details_match_fixture(d, mm):
                    return {**r_unmatched, "result_conflict": True}
                st = (d.get("header") or {}).get("status") or {}
            ev = ((d.get("content") or {}).get("matchFacts") or {}).get("events", {}).get("events") or []
            from quantfoot.evaluation.settlement import _pair
            phase = _fotmob_final_phase(st)
            r["status"] = phase
            reason = st.get("reason")
            r["reason"] = reason.get("short") if isinstance(reason, dict) else None
            if phase == "VOID":
                r["state"] = "iptal"
                cache[key] = r
                return r

            def marker(tags):
                scores = {
                    score for e in ev if isinstance(e, dict) and e.get("type") == "Half"
                    and e.get("halfStrShort") in tags and (score := _pair([e.get("homeScore"), e.get("awayScore")]))
                }
                return (next(iter(scores)) if len(scores) == 1 else None), len(scores) > 1

            ht, ht_conflict = marker({"HT"})
            ft90, ft_conflict = marker({"90", "90M", "FT90"} if phase in {"AET", "PEN"} else {"FT", "90", "90M", "FT90"})
            pd = parse_details(d)
            r["ht"] = list(ht) if ht else None
            explicitly_live = st.get("ongoing") is True and st.get("finished") is not True
            fallback = _pair(pd.get("score") if st.get("finished") and pd.get("score") else [mm["hg"], mm["ag"]])
            if explicitly_live or ht_conflict or ft_conflict:
                ft90 = None
            elif ft90 is None and phase == "FT":
                ft90 = fallback
            if ht_conflict or ft_conflict:
                r["result_conflict"] = True
            r["ft"] = r["ft90"] = list(ft90) if ft90 else None
            hs, aws = (pd.get("stats") or {}).get("home") or {}, (pd.get("stats") or {}).get("away") or {}
            if hs.get("corners") is not None and aws.get("corners") is not None:
                r["corners"] = [int(hs["corners"]), int(aws["corners"])]
            if hs.get("yellows") is not None and aws.get("yellows") is not None:
                r["yellows"] = [int(hs["yellows"]), int(aws["yellows"])]
            if (rc := _pair([st.get("numberOfHomeRedCards"), st.get("numberOfAwayRedCards")])) is not None:
                r["reds"] = list(rc)
            if r.get("corners") is not None or r.get("yellows") is not None or r.get("reds") is not None:
                r["stats_source"] = "fotmob"
            if not explicitly_live and (st.get("finished") or mm["finished"]):
                r["state"], r["score"], r["minute"] = "bitti", r.get("ft") or r["score"], None
            elif st.get("ongoing") or mm["ongoing"]:
                r["state"], r["score"] = "canlı", pd.get("score") or r["score"]
    cache[key] = r
    return r


def decide(leg: dict, result: dict) -> bool | None:
    """Bitmiş maçta ``grade``, canlıda kesinleşmişse ``early_decide``."""
    g = grade(leg, result)
    return early_decide(leg, result) if g is None else g
