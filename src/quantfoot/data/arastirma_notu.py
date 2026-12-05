"""Kupon öncesi maç araştırma notu: şema, saklama, doğrulama ve bacak kararı (t190u).

Dosya: ``tahminler/<QUANTFOOT_AI>/arastirma/<YYYY-AA-GG>/<kod>_<ev>_<dep>.json``.

Otomatik toplanan alanlar (ücretsiz, herkese açık kaynaklar: ``web_research``) doldurulur; toplanamayanlar ``null`` / boş
liste kalır ve ``bos_alanlar`` listesinde görünür. Yapay zekâ (WebSearch) kalanları ``scripts/mac_web_arastirma.py --not-yaz``
ile doldurur. Her bacak için ``bacak_kararlari``: ``onay`` / ``uyari`` / ``veto`` (+ gerekçe; uyarı ve veto için zorunlu).

KURAL (KURALLAR.md ile uyumlu): not bir bacağın olasılığını ASLA yükseltmez ve bir bacağı eşiğin üstüne taşımaz; yalnız
eleyebilir (``veto``) ya da işaretleyebilir (``uyari``). ``onay`` hiçbir eşiği gevşetmez.
"""

from __future__ import annotations

import copy
import datetime as dt
import json
import re
import unicodedata
from pathlib import Path
from typing import Any

from quantfoot.data.disabled_sources import discard_fotmob_research, note_has_fotmob_source, without_fotmob_note
from quantfoot.paths import ai_area

SCHEMA_VERSION = 1
DECISIONS = ("onay", "uyari", "veto")
ALL_LEGS = "*"
ROTATION_RISK = ("dusuk", "orta", "yuksek")
SQUAD_STATUS = ("aciklandi", "tahmini")
MOTIVATION = ("sampiyonluk", "avrupa", "dusme", "kupa", "onemsiz", "normal")
SIDES = ("ev", "dep")
TSI = dt.timezone(dt.timedelta(hours=3))


def slug(text: str) -> str:
    s = unicodedata.normalize("NFKD", str(text or "")).encode("ascii", "ignore").decode("ascii").lower()
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-") or "x"


def default_root() -> Path:
    """tahminler/<QUANTFOOT_AI>/arastirma (grokbottahmin için tahminler/grokbottahmin/arastirma); her AI kendi klasörüne yazar."""
    return ai_area() / "arastirma"


def day_dir(day: str, root: Path | None = None) -> Path:
    return (root or default_root()) / day


def note_filename(code: Any, home: str, away: str) -> str:
    return f"{code}_{slug(home)}_{slug(away)}.json"


def note_path(day: str, code: Any, home: str, away: str, root: Path | None = None) -> Path:
    return day_dir(day, root) / note_filename(code, home, away)


def find_note_path(day: str, code: Any, root: Path | None = None) -> Path | None:
    """Nesine koduna göre dosya (ad takım adından türetildiği için kod ön eki aranır)."""
    d = day_dir(day, root)
    hits = sorted(d.glob(f"{code}_*.json")) if d.exists() else []
    return hits[0] if hits else None


def _now() -> str:
    return dt.datetime.now(TSI).isoformat(timespec="seconds")


def _team_template(name: str) -> dict[str, Any]:
    return {
        "ad": name,
        "kesin_eksik": [],     # [{"oyuncu", "rol", "onem" (1-3), "kaynak"}]
        "supheli": [],         # aynı biçim
        "muhtemel_11": {"durum": None, "kaynak": None, "oyuncular": []},   # durum: aciklandi | tahmini
        "rotasyon": {"risk": None, "avrupa_maci": None, "dinlenme_gun": None, "gerekce": None},
        "motivasyon": {"durum": None, "aciklama": None},
        "hoca_degisikligi": {"var": None, "aciklama": None, "kaynak": None},
    }


def empty_note(day: str, code: Any, home: str, away: str, kickoff: str | None, league: str | None) -> dict[str, Any]:
    return {
        "surum": SCHEMA_VERSION,
        "tarih": day,
        "mac": {"kod": code, "ev": home, "dep": away, "saat": kickoff, "lig": league},
        "takimlar": {"ev": _team_template(home), "dep": _team_template(away)},
        "hava_zemin": {"hava": None, "zemin": None, "kaynak": None},
        "hakem": {"ad": None, "not": None, "kaynak": None},
        "haber_ozeti": None,
        "kaynaklar": [],       # [{"url", "baslik", "tarih", "not"}]
        "bacak_kararlari": [],  # [{"secim", "karar", "gerekce", "kaynak"}]
        "olusturma": _now(),
        "guncelleme": _now(),
    }


# ---------------------------------------------------------------- otomatik doldurma (web_research / nesine_global kaydı)
def _player_rows(rows: list[dict] | None) -> list[dict[str, Any]]:
    out = []
    for r in rows or []:
        imp = str(r.get("importance") or "")
        onem = 3 if ("GK1" in imp or "TOP_SCORER" in imp) else (2 if "CORE" in imp else 1)
        out.append({"oyuncu": r.get("name"), "rol": r.get("pos") or imp or None, "onem": onem,
                    "kaynak": r.get("source") or "web-arastirma", "neden": r.get("reason")})
    return out


def _coach_text(c: Any) -> str:
    if isinstance(c, dict):
        return ", ".join(f"{k}: {v}" for k, v in c.items() if k != "kaynak" and v not in (None, ""))
    return str(c)


def from_match(m: dict, day: str) -> dict[str, Any]:
    """``nesine_global`` maç kaydı (+ ``research`` / ``research["web"]``) -> not. Bilinmeyen alan boş kalır."""
    note = empty_note(day, m.get("code"), m.get("home", ""), m.get("away", ""), m.get("kickoff_iso") or m.get("kickoff"),
                      m.get("league"))
    res = discard_fotmob_research(m).get("research") or {}
    web = res.get("web") or {}
    wteams = web.get("takimlar") or {}
    for side, key in (("home", "ev"), ("away", "dep")):
        t = note["takimlar"][key]
        wt = wteams.get(side) or {}
        ab = wt.get("sakat_cezali")
        if isinstance(ab, dict):
            t["kesin_eksik"] = _player_rows([x for x in ab.get("injuries", []) if x.get("state", "out") == "out"]) + \
                _player_rows(ab.get("suspensions"))
            t["supheli"] = _player_rows([x for x in ab.get("injuries", []) if x.get("state") == "doubt"])
            seen = set()
            t["kesin_eksik"] = [x for x in t["kesin_eksik"] if not (x["oyuncu"] in seen or seen.add(x["oyuncu"]))]
            if ab.get("lineup_confirmed"):
                t["muhtemel_11"] = {"durum": "aciklandi", "kaynak": ab.get("source"), "oyuncular": []}
        rt = (res.get("teams") or {}).get(side) or {}
        tm_side = (res.get("tm_absences") or {}).get(side) or {}
        if not t["kesin_eksik"] and isinstance(tm_side, dict):
            tm_rows = _player_rows(tm_side.get("critical_absences") or tm_side.get("injuries") or [])
            if tm_rows:
                seen_tm = set()
                t["kesin_eksik"] = [x for x in tm_rows if x.get("oyuncu") and not (x["oyuncu"] in seen_tm or seen_tm.add(x["oyuncu"]))]
        if rt.get("rest_days") is not None:
            t["rotasyon"]["dinlenme_gun"] = rt["rest_days"]
        mot = (res.get("motivation") or {}).get(side)
        if mot:
            t["motivasyon"]["aciklama"] = str(mot)
        hd = wt.get("hoca_degisikligi")
        if isinstance(hd, list) and hd:
            t["hoca_degisikligi"] = {"var": True, "aciklama": "; ".join(_coach_text(c) for c in hd)[:400],
                                     "kaynak": hd[0].get("kaynak") if isinstance(hd[0], dict) else None}
        elif isinstance(hd, str) and hd.startswith("son 90"):
            t["hoca_degisikligi"] = {"var": False, "aciklama": hd, "kaynak": "Wikipedia"}
    w = res.get("weather")
    if isinstance(w, dict):
        note["hava_zemin"]["hava"] = {k: w.get(k) for k in ("temp_c", "rain_mm", "wind_kmh", "snow_cm", "severe", "flag") if k in w}
        note["hava_zemin"]["kaynak"] = "open-meteo (nesine_global weather)"
    if res.get("referee"):
        note["hakem"] = {"ad": res["referee"], "not": None, "kaynak": "ESPN"}
    news = web.get("haber")
    if isinstance(news, list):
        heads = [(n.get("baslik") or str(n)) if isinstance(n, dict) else str(n) for n in news[:6]]
        note["haber_ozeti"] = " | ".join(h for h in heads if h)[:600] or None
    seen_u = set()
    for k in web.get("kaynaklar") or []:
        u = k.get("url")
        if u and k.get("ok") and u not in seen_u:
            seen_u.add(u)
            note["kaynaklar"].append({"url": u, "baslik": k.get("kaynak"), "tarih": k.get("zaman"), "not": "otomatik toplama"})
    return note


# ---------------------------------------------------------------- doğrulama
def validate(note: dict[str, Any]) -> list[str]:
    """Şema ihlalleri (boş liste = geçerli). Karar kuralları burada kilitlenir."""
    errs: list[str] = []
    if not isinstance(note, dict):
        return ["not bir nesne olmalı"]
    mac = note.get("mac") or {}
    if mac.get("kod") in (None, ""):
        errs.append("mac.kod yok")
    for side in SIDES:
        t = (note.get("takimlar") or {}).get(side)
        if not isinstance(t, dict):
            errs.append(f"takimlar.{side} yok")
            continue
        for fld in ("kesin_eksik", "supheli"):
            for i, p in enumerate(t.get(fld) or []):
                if not p.get("oyuncu"):
                    errs.append(f"{side}.{fld}[{i}].oyuncu yok")
                if p.get("onem") not in (1, 2, 3):
                    errs.append(f"{side}.{fld}[{i}].onem 1-3 olmalı")
        rot = (t.get("rotasyon") or {}).get("risk")
        if rot is not None and rot not in ROTATION_RISK:
            errs.append(f"{side}.rotasyon.risk {ROTATION_RISK} olmalı")
        mot = (t.get("motivasyon") or {}).get("durum")
        if mot is not None and mot not in MOTIVATION:
            errs.append(f"{side}.motivasyon.durum {MOTIVATION} olmalı")
        st = (t.get("muhtemel_11") or {}).get("durum")
        if st is not None and st not in SQUAD_STATUS:
            errs.append(f"{side}.muhtemel_11.durum {SQUAD_STATUS} olmalı")
    for i, d in enumerate(note.get("bacak_kararlari") or []):
        if d.get("karar") not in DECISIONS:
            errs.append(f"bacak_kararlari[{i}].karar {DECISIONS} olmalı")
        if not str(d.get("secim") or "").strip():
            errs.append(f"bacak_kararlari[{i}].secim yok")
        if d.get("karar") in ("uyari", "veto") and not str(d.get("gerekce") or "").strip():
            errs.append(f"bacak_kararlari[{i}]: {d.get('karar')} için gerekçe zorunlu")
        if any(k in d for k in ("p", "olasilik", "p_yeni", "oran")):
            errs.append(f"bacak_kararlari[{i}]: not olasılık/oran taşıyamaz")
    if note_has_fotmob_source(note):
        errs.append("FotMob kaynaklı yeni araştırma girdileri kabul edilmez.")
    for i, s in enumerate(note.get("kaynaklar") or []):
        if not str(s.get("url") or "").startswith(("http://", "https://")):
            errs.append(f"kaynaklar[{i}].url geçersiz")
    return errs


def empty_fields(note: dict[str, Any]) -> list[str]:
    """Hâlâ boş (otomatik toplanamamış) alanlar: yapay zekânın doldurması gerekenler."""
    out: list[str] = []
    for side in SIDES:
        t = note["takimlar"][side]
        if not t["kesin_eksik"] and not t["supheli"]:
            out.append(f"{side}.eksikler")
        if t["muhtemel_11"].get("durum") is None:
            out.append(f"{side}.muhtemel_11")
        r = t["rotasyon"]
        if r.get("risk") is None:
            out.append(f"{side}.rotasyon")
        if t["motivasyon"].get("durum") is None:
            out.append(f"{side}.motivasyon")
        if t["hoca_degisikligi"].get("var") is None:
            out.append(f"{side}.hoca_degisikligi")
    if not (note["hava_zemin"].get("hava") or note["hava_zemin"].get("zemin")):
        out.append("hava_zemin")
    elif note["hava_zemin"].get("zemin") is None:
        out.append("zemin")
    if not note["hakem"].get("ad"):
        out.append("hakem")
    if not note.get("haber_ozeti"):
        out.append("haber_ozeti")
    if not note.get("kaynaklar"):
        out.append("kaynaklar")
    if not note.get("bacak_kararlari"):
        out.append("bacak_kararlari")
    return out


AUTO_WRITERS = frozenset({"", "auto", "otomatik"})


def is_researched(note: dict[str, Any] | None) -> bool:
    """Boş kabuk not araştırılmış sayılmaz.

    ``--not-uret`` yalnızca otomatik alanları doldurur. Not, ancak ``bacak_kararlari``
    doluysa ya da otomatik olmayan bir yazar (``--not-yaz`` / ``dolduran``) işlediyse
    araştırılmış kabul edilir. Dosyanın varlığı yetmez.
    """
    if not note:
        return False
    note = without_fotmob_note(note)
    if any(d.get("karar") in DECISIONS for d in (note.get("bacak_kararlari") or [])):
        return True
    writers = {str(x).strip() for x in (note.get("dolduran") or []) if str(x).strip()}
    return bool(writers - AUTO_WRITERS)


def research_summary(notes: dict[str, dict[str, Any]], matches: list[dict[str, Any]] | None = None) -> dict[str, Any]:
    """Gün notlarını araştırılmış / boş kabuk diye ayırır; ``matches`` verilirse önceliğe göre sıralar."""
    tier_map: dict[str, str] = {}
    for m in matches or []:
        if not isinstance(m, dict) or m.get("code") is None:
            continue
        t = str(m.get("price_tier") or "")
        if t == "keskin":
            tier_map[str(m["code"])] = "keskin"
        elif t == "global_buro" or m.get("status") == "fiyatlandı":
            tier_map[str(m["code"])] = "orta"
        elif t == "dusuk_guven":
            tier_map[str(m["code"])] = "dusuk"
        else:
            tier_map[str(m["code"])] = "fiyatsiz"
    tier_rank = {"keskin": 0, "orta": 1, "dusuk": 2, "fiyatsiz": 3, "genel": 4}
    researched: list[dict[str, Any]] = []
    empty: list[dict[str, Any]] = []
    for code, n in notes.items():
        mac = n.get("mac") or {}
        oncelik = tier_map.get(str(code), "genel") if matches is not None else "genel"
        row = {"kod": str(code), "mac": f"{mac.get('ev') or ''} - {mac.get('dep') or ''}".strip(" -"),
               "oncelik": oncelik, "bos_alanlar": empty_fields(n)}
        (researched if is_researched(n) else empty).append(row)
    empty.sort(key=lambda r: (tier_rank.get(r.get("oncelik", "genel"), 4), r["kod"]))
    return {"toplam": len(notes), "arastirilan": len(researched), "bos_kabuk": len(empty),
            "arastirilan_notlar": researched, "bos_notlar": empty}


def checklist_markdown(day: str, summary: dict[str, Any]) -> str:
    """Günlük kontrol listesi: öncelikli fiyatlı maçlar üstte, boş kabuklar --not-yaz ister."""
    lines = [f"# Araştırma notu özeti — {day}", "",
             f"Toplam not: **{summary['toplam']}** · araştırılmış: **{summary['arastirilan']}** · "
             f"boş kabuk (araştırılmış sayılmaz): **{summary['bos_kabuk']}**", ""]
    if summary["bos_notlar"]:
        lines += ["Boş kabuklar `--not-yaz` ile doldurulmalı; sonra "
                  "`python scripts/gunluk_analiz.py --tarih "
                  f"{day}` ve `python scripts/gunluk_tahmin.py --tarih "
                  f"{day} --yalniz tahmin kupon denetim dogrula` yeniden çalıştırılsın.", ""]
        priority = [r for r in summary["bos_notlar"] if r.get("oncelik") in ("keskin", "orta")]
        other = [r for r in summary["bos_notlar"] if r.get("oncelik") not in ("keskin", "orta")]
        if priority:
            lines += [f"## Öncelikli boş kabuklar (keskin + global büro: {len(priority)})", ""]
            for r in priority:
                bos = ", ".join(r["bos_alanlar"]) or "-"
                lines.append(f"- [{r.get('oncelik')}] `{r['kod']}` {r['mac']} — boş: {bos}")
                lines.append(f"  `python scripts/mac_web_arastirma.py --tarih {day} --not-yaz --mac {r['kod']} --json '...'`")
            lines.append("")
        if other:
            if priority:
                lines += [f"## Diğer boş kabuklar ({len(other)} düşük güven / fiyatsız — sınırsız erişim için `arastirma/{day}/` altında hazır)", ""]
                for r in other[:25]:
                    bos = ", ".join(r["bos_alanlar"]) or "-"
                    lines.append(f"- `{r['kod']}` {r['mac']} — boş: {bos}")
                if len(other) > 25:
                    lines.append(f"- ... ve {len(other) - 25} maç daha (`python scripts/mac_web_arastirma.py --tarih {day} --not-oku` ile listelenir)")
            else:
                for r in other:
                    bos = ", ".join(r["bos_alanlar"]) or "-"
                    lines.append(f"- `{r['kod']}` {r['mac']} — boş: {bos}")
                    lines.append(f"  `python scripts/mac_web_arastirma.py --tarih {day} --not-yaz --mac {r['kod']} --json '...'`")
            lines.append("")
    if summary["arastirilan_notlar"]:
        lines.append("Araştırılmış notlar:")
        for r in summary["arastirilan_notlar"]:
            lines.append(f"- `{r['kod']}` {r['mac']}")
        lines.append("")
    if summary["toplam"] == 0:
        lines.append("Bu gün için araştırma notu yok (önce `--not-uret`).")
        lines.append("")
    return "\n".join(lines)


# ---------------------------------------------------------------- birleştirme / saklama
def _merge(dst: Any, patch: Any) -> Any:
    if isinstance(dst, dict) and isinstance(patch, dict):
        out = dict(dst)
        for k, v in patch.items():
            out[k] = _merge(dst.get(k), v) if k in dst else copy.deepcopy(v)
        return out
    return copy.deepcopy(patch)


def merge_patch(note: dict[str, Any], patch: dict[str, Any], who: str = "yapay_zeka") -> dict[str, Any]:
    """Yama ile birleştirir: sözlükler alan alan; ``kesin_eksik`` / ``supheli`` / ``kaynaklar`` listeleri değiştirilir;
    ``bacak_kararlari`` secim bazında güncellenir (yenisi eskinin yerine). Kimlik alanları (mac.kod/ev/dep) değişmez."""
    patch = copy.deepcopy(patch)
    patch.pop("surum", None)
    decisions = patch.pop("bacak_kararlari", None)
    mac = patch.pop("mac", None) or {}
    out = _merge(note, patch)
    for k in ("saat", "lig"):
        if mac.get(k):
            out["mac"][k] = mac[k]
    if decisions is not None:
        cur: dict[str, dict[str, Any]] = {}
        for old_d in out.get("bacak_kararlari") or []:
            k_old = normalize_selection(old_d.get("secim"))
            if k_old:
                cur[k_old] = {**old_d, "secim": k_old}
        for d in decisions:
            k_new = normalize_selection(d.get("secim"))
            if k_new:
                cur[k_new] = {**d, "secim": k_new, "kaynak": d.get("kaynak") or who, "zaman": _now()}
        out["bacak_kararlari"] = list(cur.values())
    for side in SIDES:
        for fld in ("kesin_eksik", "supheli"):
            for p in out["takimlar"][side].get(fld) or []:
                p.setdefault("kaynak", who)
    for s in out.get("kaynaklar") or []:
        s.setdefault("not", None)
    out["guncelleme"] = _now()
    out["dolduran"] = sorted(set((note.get("dolduran") or []) + [who]))
    return out


def normalize_selection(name: Any) -> str:
    n = str(name or "").strip()
    if n == ALL_LEGS:
        return n
    from quantfoot.markets.market_diagnosis import canonical_name

    return canonical_name(n)


def save(note: dict[str, Any], day: str, root: Path | None = None) -> Path:
    errs = validate(note)
    if errs:
        raise ValueError("; ".join(errs))
    note["bos_alanlar"] = empty_fields(note)
    m = note["mac"]
    from quantfoot.paths import atomic_write_json
    p = note_path(day, m["kod"], m["ev"], m["dep"], root)
    atomic_write_json(p, note, indent=1, trailing_newline=True)
    return p


def load(path: Path) -> dict[str, Any] | None:
    try:
        return json.loads(Path(path).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None


def matches_fixture(note: dict | None, match: dict) -> bool:
    """A pre-match veto belongs to the same code, teams and absolute kickoff."""
    from quantfoot.data.fixture_time import fixture_time, recorded_kickoff

    mac = note.get("mac") if isinstance(note, dict) else None
    if not isinstance(mac, dict) or mac.get("kod") is None or match.get("code") is None:
        return False

    def team(value):
        return " ".join(unicodedata.normalize("NFKC", value).casefold().split()) if isinstance(value, str) else ""

    ko = recorded_kickoff(match)
    return (str(mac["kod"]) == str(match["code"]) and ko is not None
            and fixture_time(mac.get("saat"), legacy_istanbul=True) == ko
            and all(team(mac.get(a)) and team(mac.get(a)) == team(match.get(b))
                    for a, b in (("ev", "home"), ("dep", "away"))))


def load_day(day: str, root: Path | None = None, *, matches: list[dict] | None = None,
             ortak_root: Path | None = None) -> dict[str, dict[str, Any]]:
    """Readable notes, optionally restricted to the actual current fixtures.

    ``matches`` verilince (hat kullanımı) ortak araştırma alanındaki doğrulanmış olgular da nota bindirilir
    (``ortak_arastirma.overlay_day``): yalnız veto/uyarı alanları, P değişmez."""
    by_code = {str(m["code"]): m for m in matches} if matches is not None else None
    d = day_dir(day, root)
    out: dict[str, dict[str, Any]] = {}
    for p in sorted(d.glob("*.json")) if d.exists() else []:
        n = load(p)
        if not isinstance(n, dict) or not isinstance(n.get("mac"), dict) or n["mac"].get("kod") in (None, ""):
            continue
        code = str(n["mac"]["kod"])
        if by_code is None or (code in by_code and matches_fixture(n, by_code[code])):
            out[code] = n
    if matches is not None:
        from quantfoot.data import ortak_arastirma as ORT

        out = ORT.overlay_day(out, day, matches, ortak_root)
    return out


# ---------------------------------------------------------------- bacak kararı
def leg_verdict(note: dict[str, Any] | None, leg_name: str) -> dict[str, Any]:
    """Bir bacak için not kararı: ``{"durum": "onay"|"uyari"|"veto"|"karar_yok"|"not_yok", "gerekce": str|None}``.

    Öncelik: veto > uyari > onay (kesin ad ya da ``*``). Not yoksa ``not_yok``; not var ama bu bacak için karar yoksa
    ``karar_yok`` (davranış değişmez). Bu fonksiyon olasılığa/orana dokunmaz."""
    if not is_researched(note):
        return {"durum": "not_yok", "gerekce": None}
    note = without_fotmob_note(note)
    name = normalize_selection(leg_name)
    hits = [d for d in note.get("bacak_kararlari") or []
            if d.get("karar") in DECISIONS and normalize_selection(d.get("secim")) in (name, ALL_LEGS)]
    for level in ("veto", "uyari", "onay"):
        for d in hits:
            if d["karar"] == level:
                return {"durum": level, "gerekce": d.get("gerekce") or None}
    return {"durum": "karar_yok", "gerekce": None}


# ---------------------------------------------------------------- yeniden toplama (yapay zekâ girdisi korunur)
def _prune(x: Any) -> Any:
    if isinstance(x, dict):
        d = {k: _prune(v) for k, v in x.items()}
        return {k: v for k, v in d.items() if v not in (None, "", [], {})}
    return x


def refresh(auto: dict[str, Any], existing: dict[str, Any] | None) -> dict[str, Any]:
    """Yeni otomatik toplama ``auto``; daha önce dolu (AI'nin yazdığı) alanlar ``existing``'den korunur, boşlar yenilenir."""
    if not existing:
        return auto
    keep = _prune(without_fotmob_note(existing))
    keep.pop("bos_alanlar", None)
    out = _merge(auto, keep)
    out["olusturma"] = existing.get("olusturma") or auto["olusturma"]
    out["guncelleme"] = _now()
    return out


AUTO_SOURCE_NOTE = "otomatik toplama"
MIN_SOURCE_DOMAINS = 2   # aynı haberi okuyan iki yapay zekâ ikinci kanıt değildir: iki ayrı site gerekir
MAX_NOTE_AGE_H = 48.0    # not, maçtan en fazla 48 saat önce yazılmış olmalı


def source_domains(note: dict[str, Any] | None) -> set[str]:
    """Yapay zekânın eklediği (otomatik toplanmamış ve FotMob dışı) geçerli http(s) kaynaklarının farklı alan adları."""
    from urllib.parse import urlparse

    clean = without_fotmob_note(note) if isinstance(note, dict) else {}
    out: set[str] = set()
    for s in (clean or {}).get("kaynaklar") or []:
        if not isinstance(s, dict) or s.get("not") == AUTO_SOURCE_NOTE:
            continue
        url = str(s.get("url") or "").strip()
        if not url.lower().startswith(("http://", "https://")):
            continue
        host = (urlparse(url).hostname or "").lower()
        host = host[4:] if host.startswith("www.") else host
        if "." in host:
            out.add(host)
    return out


def is_sourced_research(note: dict[str, Any] | None, match: dict) -> bool:
    """Orta büro kapısını açabilecek not: araştırılmış, en az iki farklı sitede kaynaklı ve maçtan önceki 48 saatte yazılmış."""
    if not is_researched(note) or len(source_domains(note)) < MIN_SOURCE_DOMAINS:
        return False
    try:
        written = dt.datetime.fromisoformat(str(note.get("guncelleme")))
        kickoff = dt.datetime.fromisoformat(str(match.get("kickoff_iso")))
    except ValueError:
        return False
    if written.utcoffset() is None or kickoff.utcoffset() is None:
        return False
    return dt.timedelta(0) <= kickoff - written <= dt.timedelta(hours=MAX_NOTE_AGE_H)


def has_full_research(m: dict, note: dict[str, Any] | None = None) -> bool:
    """ESPN, Transfermarkt, kullanıcı dosyası veya kaynaklı yapay zekâ araştırma notu varsa True.

    Kaynaksız, tek siteye dayanan ya da bayat bir yapay zekâ notu kapıyı açmaz (bilgi olarak işlenmeye devam eder)."""
    r = discard_fotmob_research(m).get("research") or {}
    teams = r.get("teams") or {}
    tm = r.get("tm_absences") or {}
    if (teams.get("home") and teams.get("away")) or (tm.get("home") and tm.get("away")) or r.get("user_absences") or r.get("ai_note_researched"):
        return True
    return bool(note is not None and matches_fixture(note, m) and is_sourced_research(note, m))


def apply_note_to_match(m: dict, note: dict[str, Any] | None) -> bool:
    """Doğrulanmış AI araştırma notundaki eksik/hakem/motivasyon bilgisini ``m['research']`` içine işler.

    Olasılık veya oranları asla artırmaz; yalnızca araştırma kapsamasını ve risk/kadro kalkanlarını besler.
    """
    if note is None or not matches_fixture(note, m) or not is_researched(note):
        return False
    note = without_fotmob_note(note)
    res = m.setdefault("research", {"teams": {}, "flags": [], "motivation": {}})
    if is_sourced_research(note, m):
        res["ai_note_researched"] = True
    else:
        res["ai_note_unsourced"] = True  # eksik/hakem bilgisi işlenir ama orta büro kapısını açmaz
    ai_abs: dict[str, dict[str, Any]] = {}
    takimlar = note.get("takimlar") or {}
    for ai_side, side in (("ev", "home"), ("dep", "away")):
        t = takimlar.get(ai_side) or {}
        gk1_out = False
        top_scorer_out = False
        def_core_out = 0
        mid_core_out = 0
        att_core_out = 0
        crit: list[dict[str, Any]] = []
        for p in t.get("kesin_eksik") or []:
            if not isinstance(p, dict) or not p.get("oyuncu"):
                continue
            rol = str(p.get("rol") or "").upper()
            neden = str(p.get("neden") or "").lower()
            onem = p.get("onem")
            is_gk = rol in ("GK", "GK1", "KALECI") or "gk1" in rol.lower() or (onem == 3 and "kaleci" in neden)
            is_def = rol in ("DEF", "CB", "LB", "RB", "DF", "WB", "SAVUNMA", "STOPER", "BEK")
            is_mid = rol in ("MID", "CDM", "CM", "CAM", "MF", "ORTA")
            is_att = rol in ("ATT", "FW", "ST", "CF", "LW", "RW", "FORVET", "HÜCUM")
            if is_gk:
                gk1_out = True
            elif "golcü" in neden or "top scorer" in neden or (onem == 3 and (is_att or not (is_def or is_mid))):
                top_scorer_out = True
            if onem in (2, 3) or is_gk:
                crit.append({"name": p.get("oyuncu"), "pos": p.get("rol"), "importance": "GK1" if is_gk else f"P{onem}"})
                if not is_gk:
                    if is_def:
                        def_core_out += 1
                    elif is_mid:
                        mid_core_out += 1
                    elif is_att:
                        att_core_out += 1
        muh = t.get("muhtemel_11") or {}
        ai_abs[side] = {
            "gk1_out": gk1_out,
            "top_scorer_out": top_scorer_out,
            "def_core_out": def_core_out,
            "mid_core_out": mid_core_out,
            "att_core_out": att_core_out,
            "critical_absences": crit,
            "lineup_confirmed": muh.get("durum") == "aciklandi",
        }
        mot_durum = (t.get("motivasyon") or {}).get("durum")
        if mot_durum == "onemsiz":
            mr = res.get("motivation_regime")
            if isinstance(mr, dict):
                mr.setdefault("dead_rubber", True)
            else:
                res["motivation_regime"] = {"dead_rubber": True}
    res["ai_absences"] = ai_abs
    hakem_ad = (note.get("hakem") or {}).get("ad")
    if hakem_ad and not res.get("referee"):
        res["referee"] = hakem_ad
    return True
