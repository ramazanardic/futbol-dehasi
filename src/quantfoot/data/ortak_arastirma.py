"""Ortak maç araştırma alanı: yapay zekâların bulduğu OLGULAR (tercih/yüzde/oran DEĞİL).

Dosya: ``arastirma/ortak/<YYYY-AA-GG>/<nesine_kodu>/<ai>.json`` (ai = ``QUANTFOOT_AI``). Her yapay zekâ yalnız kendi
dosyasını yazar (``write_own``); başkasının dosyası reddedilir. Protokol: ``docs/ORTAK_ARASTIRMA.md``.

Uydurma kalkanı: her olgu gerçekten açılmış bir sayfanın adresi (``kaynak_url``) ve o sayfadaki birebir metin
(``alinti``) ile gelir. ``scripts/ortak_arastirma_dogrula.py`` sayfayı indirip alıntıyı arar ve sonucu
``arastirma/ortak/<gün>/dogrulama.json`` dosyasına yazar. Birleştirme (``merge_match``) yalnız ``dogrulandi`` olguları
kullanır; ``erisilemedi`` olgular ayrı (düşük ağırlık, tek başına veto üretmez) tutulur; ``alinti_bulunamadi``
(uydurma şüphesi) hiç alınmaz.

Hatta bağlama (``overlay_note``): birleşik özet araştırma notuna (``arastirma_notu``) şüpheli/eksik/kaleci/rotasyon/
çelişki olarak işlenir. Olasılık ve orana dokunulmaz; yalnız veto/uyarı kalkanlarını besler.
"""

from __future__ import annotations

import copy
import datetime as dt
import difflib
import hashlib
import html
import json
import os
import re
import time
import unicodedata
from pathlib import Path
from typing import Any, Callable
from urllib.parse import urlparse

from quantfoot.paths import REPO_ROOT, VALID_AIS, ai_name, atomic_write_json

SCHEMA_VERSION = 1
TSI = dt.timezone(dt.timedelta(hours=3))

ALANLAR = (
    "eksik_oyuncu", "supheli_oyuncu", "kaleci_durumu", "tahmini_ilk11", "kesin_ilk11", "takim_istatistik",
    "son_maclar", "puan_durumu_motivasyon", "avrupa_kupa_yuku", "teknik_direktor", "hakem", "hava_zemin",
    "iki_ayak_ilk_mac", "mac_onemi", "diger",
)
TAKIMLAR = ("ev", "dep", "mac")
OYUNCU_ALANLARI = ("eksik_oyuncu", "supheli_oyuncu", "kaleci_durumu")
OYUNCU_DURUM = ("oynamiyor", "supheli", "oynuyor")
VARSAYILAN_DURUM = {"eksik_oyuncu": "oynamiyor", "supheli_oyuncu": "supheli"}
ILK11_ALANLARI = ("tahmini_ilk11", "kesin_ilk11")
# "Araştırıldı" için bu gruplar ya doğrulanmış olguyla ya da açık "bulunamadı" ile kapsanmalı.
CEKIRDEK_GRUPLAR = (
    ("eksik_oyuncu",), ("supheli_oyuncu",), ("kaleci_durumu",), ILK11_ALANLARI, ("avrupa_kupa_yuku",),
)
# Ortak alanlara tahmin yazılmaz: bu anahtarlar belgenin hiçbir yerinde (maç kimliğindeki ``ev`` hariç) bulunamaz.
YASAK_ANAHTARLAR = frozenset({
    "tercih", "olasilik", "olasılık", "oran", "oranlar", "ev_kazanir", "dep_kazanir", "beraberlik", "tahmin",
    "tahminler", "p", "p_cal", "prob", "probability", "odds", "pick", "secim", "seçim", "kupon", "ev", "ev_yuzde",
    "beklenen_deger", "skor_tahmini", "fair_prob", "guven", "yuzde", "yüzde",
})
ALINTI_MIN, ALINTI_MAX = 20, 400
ERISIM_GERI_GUN = 7          # erişim zamanı maç gününden en çok ~7 gün önce olabilir
CELISKI_PENCERE_SAAT = 6.0   # bu pencere içinde çelişen durumlar "celiski"; daha eski haber yenisine yenilir
BULANIK_ESIK = 0.90          # tam eşleşme yoksa alıntı ile sayfa penceresi benzerliği
MIN_SAYFA_METNI = 400        # bundan kısa metin: JS/boş sayfa -> erisilemedi
ONBELLEK_SAAT = 24.0
DOMAIN_ARALIK_SN = 1.0
USER_AGENT = "Mozilla/5.0 (compatible; quantfoot-dogrulayici/1.0)"

DURUMLAR = ("dogrulandi", "alinti_bulunamadi", "erisilemedi", "dogrulanmadi")


def default_root() -> Path:
    env = os.environ.get("QUANTFOOT_ORTAK_ARASTIRMA")
    return Path(env) if env else REPO_ROOT / "arastirma" / "ortak"


def day_dir(day: str, root: Path | None = None) -> Path:
    return (Path(root) if root is not None else default_root()) / day


def doc_path(day: str, code: Any, ai: str, root: Path | None = None) -> Path:
    return day_dir(day, root) / str(code) / f"{ai}.json"


def _now() -> str:
    return dt.datetime.now(TSI).isoformat(timespec="seconds")


def _parse_ts(value: Any) -> dt.datetime | None:
    try:
        t = dt.datetime.fromisoformat(str(value).replace("Z", "+00:00"))
    except (TypeError, ValueError):
        return None
    return t if t.tzinfo else t.replace(tzinfo=TSI)


# ---------------------------------------------------------------- metin normalizasyonu
_TR = str.maketrans({"ı": "i", "İ": "i", "ş": "s", "Ş": "s", "ğ": "g", "Ğ": "g", "ç": "c", "Ç": "c",
                     "ö": "o", "Ö": "o", "ü": "u", "Ü": "u"})


def normalize_text(text: Any) -> str:
    s = str(text or "").translate(_TR)
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode("ascii").casefold()
    return " ".join(re.sub(r"[^a-z0-9]+", " ", s).split())


def html_to_text(raw: str) -> str:
    s = re.sub(r"(?is)<(script|style|noscript|svg)[^>]*>.*?</\1>", " ", raw or "")
    s = re.sub(r"(?s)<[^>]+>", " ", s)
    return html.unescape(s)


def quote_found(quote: str, page_text: str) -> tuple[bool, float]:
    """Alıntı normalize sayfa metninde geçiyor mu? (tam eşleşme ya da ≥ ``BULANIK_ESIK`` benzer pencere)."""
    q = normalize_text(quote)
    p = normalize_text(page_text)
    if not q:
        return False, 0.0
    if q in p:
        return True, 1.0
    qt, pt = q.split(), p.split()
    n = len(qt)
    if not n or not pt:
        return False, 0.0
    heads = set(qt[:3])
    best = 0.0
    seen: set[int] = set()
    for i, tok in enumerate(pt):
        if tok not in heads:
            continue
        start = max(0, i - qt.index(tok))
        if start in seen:
            continue
        seen.add(start)
        for size in (n - 1, n, n + 1, n + 2):
            win = pt[start:start + max(1, size)]
            r = difflib.SequenceMatcher(None, " ".join(win), q, autojunk=False).ratio()
            best = max(best, r)
        if best >= BULANIK_ESIK or len(seen) > 3000:
            break
    return best >= BULANIK_ESIK, round(best, 3)


# ---------------------------------------------------------------- şema
def _forbidden_keys(obj: Any, path: str, out: list[str], allow_ev: bool = False) -> None:
    if isinstance(obj, dict):
        for k, v in obj.items():
            key = str(k).strip().casefold()
            if key in YASAK_ANAHTARLAR and not (allow_ev and key == "ev"):
                out.append(f"{path}.{k}: yasak anahtar (ortak alanlara tahmin/olasılık/oran yazılmaz)")
            _forbidden_keys(v, f"{path}.{k}", out)
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            _forbidden_keys(v, f"{path}[{i}]", out)


_BLOCKED_HOST_SUFFIXES = (".local", ".internal", ".localhost", ".arpa")
_BLOCKED_HOSTS = frozenset({"localhost", "metadata.google.internal", "metadata"})


def _is_non_public_ip(raw_ip: str) -> bool:
    import ipaddress

    try:
        ip = ipaddress.ip_address(raw_ip.split("%", 1)[0])
    except ValueError:
        return True
    if isinstance(ip, ipaddress.IPv6Address) and ip.ipv4_mapped is not None:
        ip = ip.ipv4_mapped
    return (
        ip.is_private
        or ip.is_loopback
        or ip.is_link_local
        or ip.is_multicast
        or ip.is_reserved
        or ip.is_unspecified
        or not ip.is_global
    )


def _url_ok(url: Any) -> bool:
    u = urlparse(str(url or "").strip())
    if u.scheme not in ("http", "https") or not u.hostname:
        return False
    if u.username or u.password:
        return False
    host = u.hostname.strip().lower().rstrip(".")
    if not host or "." not in host:
        return False
    if host in _BLOCKED_HOSTS or host.endswith(_BLOCKED_HOST_SUFFIXES):
        return False
    import ipaddress

    try:
        ipaddress.ip_address(host.split("%", 1)[0])
        return not _is_non_public_ip(host)
    except ValueError:
        return True


def _assert_public_url(url: str) -> str:
    """Validate URL scheme/host and resolve DNS to ensure all target IPs are globally routable."""
    import socket

    if not _url_ok(url):
        raise ValueError("güvensiz veya geçersiz URL")
    u = urlparse(url)
    host = (u.hostname or "").strip().lower().rstrip(".")
    port = u.port or (443 if u.scheme == "https" else 80)
    infos = socket.getaddrinfo(host, port, type=socket.SOCK_STREAM)
    if not infos:
        raise ValueError("host çözümlenemedi")
    for _fam, _type, _proto, _canon, sockaddr in infos:
        if _is_non_public_ip(str(sockaddr[0])):
            raise ValueError("özel veya yerel ağ adresine erişim engellendi")
    return url


def validate_fact(f: Any, i: int, day: str | None = None, now: dt.datetime | None = None) -> list[str]:
    errs: list[str] = []
    w = f"olgular[{i}]"
    if not isinstance(f, dict):
        return [f"{w} nesne olmalı"]
    alan = f.get("alan")
    if alan not in ALANLAR:
        errs.append(f"{w}.alan {ALANLAR} içinden olmalı")
    if f.get("takim") not in TAKIMLAR:
        errs.append(f"{w}.takim {TAKIMLAR} olmalı")
    deger = f.get("deger")
    if deger in (None, "", [], {}):
        errs.append(f"{w}.deger boş")
    if not _url_ok(f.get("kaynak_url")):
        errs.append(f"{w}.kaynak_url http/https adresi olmalı")
    else:
        from quantfoot.data.disabled_sources import is_fotmob
        if is_fotmob(f.get("kaynak_url")):
            errs.append(f"{w}.kaynak_url FotMob proje genelinde kapalı")
    q = f.get("alinti")
    if not isinstance(q, str) or not (ALINTI_MIN <= len(q.strip()) <= ALINTI_MAX):
        errs.append(f"{w}.alinti kaynaktan birebir {ALINTI_MIN}-{ALINTI_MAX} karakter olmalı")
    ts = _parse_ts(f.get("erisim_zamani"))
    if ts is None:
        errs.append(f"{w}.erisim_zamani ISO zaman olmalı")
    else:
        now = now or dt.datetime.now(TSI)
        if ts > now + dt.timedelta(minutes=5):
            errs.append(f"{w}.erisim_zamani gelecekte")
        if day:
            first = dt.datetime.fromisoformat(day).replace(tzinfo=TSI) - dt.timedelta(days=ERISIM_GERI_GUN)
            if ts < first:
                errs.append(f"{w}.erisim_zamani maç gününden {ERISIM_GERI_GUN} günden eski")
    if alan in OYUNCU_ALANLARI:
        if not isinstance(deger, dict) or not str(deger.get("oyuncu") or "").strip():
            errs.append(f"{w}.deger.oyuncu zorunlu")
        else:
            durum = deger.get("durum", VARSAYILAN_DURUM.get(alan))
            if durum not in OYUNCU_DURUM:
                errs.append(f"{w}.deger.durum {OYUNCU_DURUM} olmalı")
            if deger.get("onem") is not None and deger.get("onem") not in (1, 2, 3):
                errs.append(f"{w}.deger.onem 1-3 olmalı")
            if deger.get("dakika_payi") is not None:
                try:
                    if not 0 <= float(deger["dakika_payi"]) <= 100:
                        raise ValueError
                except (TypeError, ValueError):
                    errs.append(f"{w}.deger.dakika_payi 0-100 olmalı")
    elif alan in ILK11_ALANLARI:
        oy = deger.get("oyuncular") if isinstance(deger, dict) else None
        if not isinstance(oy, list) or not oy or not all(isinstance(x, str) and x.strip() for x in oy):
            errs.append(f"{w}.deger.oyuncular metin listesi olmalı")
    elif alan == "avrupa_kupa_yuku":
        if not isinstance(deger, dict) or not str(deger.get("yarisma") or "").strip():
            errs.append(f"{w}.deger.yarisma zorunlu")
        elif deger.get("mac_tarihi") is not None:
            try:
                dt.date.fromisoformat(str(deger["mac_tarihi"]))
            except ValueError:
                errs.append(f"{w}.deger.mac_tarihi YYYY-AA-GG olmalı")
    return errs


def validate_doc(doc: Any, day: str | None = None, *, now: dt.datetime | None = None) -> list[str]:
    """Şema ihlalleri (boş liste = geçerli)."""
    if not isinstance(doc, dict):
        return ["belge bir nesne olmalı"]
    errs: list[str] = []
    mac = doc.get("mac")
    if not isinstance(mac, dict):
        errs.append("mac yok")
        mac = {}
    for k in ("nesine_kodu", "ev", "deplasman", "kickoff_iso"):
        if mac.get(k) in (None, ""):
            errs.append(f"mac.{k} zorunlu")
    if doc.get("ai") not in VALID_AIS:
        errs.append(f"ai {sorted(VALID_AIS)} içinden olmalı")
    if day and doc.get("tarih") != day:
        errs.append(f"tarih {day} olmalı")
    if _parse_ts(doc.get("olusturma_zamani")) is None:
        errs.append("olusturma_zamani ISO zaman olmalı")
    olgular = doc.get("olgular")
    if not isinstance(olgular, list):
        errs.append("olgular liste olmalı")
        olgular = []
    for i, f in enumerate(olgular):
        errs += validate_fact(f, i, day or doc.get("tarih"), now)
    bul = doc.get("bulunamayan_alanlar", [])
    if not isinstance(bul, list) or any(x not in ALANLAR for x in bul):
        errs.append(f"bulunamayan_alanlar {ALANLAR} içinden liste olmalı")
    forb: list[str] = []
    _forbidden_keys(mac, "mac", forb, allow_ev=True)
    _forbidden_keys({k: v for k, v in doc.items() if k != "mac"}, "belge", forb)
    return errs + forb


def fact_hash(f: dict) -> str:
    key = json.dumps([f.get("alan"), f.get("takim"), f.get("deger"), f.get("kaynak_url"), f.get("alinti")],
                     ensure_ascii=False, sort_keys=True, default=str)
    return hashlib.sha1(key.encode("utf-8")).hexdigest()[:16]


# ---------------------------------------------------------------- yazma / okuma
def write_own(doc: dict, root: Path | None = None, environ: dict[str, str] | None = None) -> Path:
    """Belgeyi doğrulayıp YALNIZ çağıran yapay zekânın kendi dosyasına yazar (başkasınınki reddedilir)."""
    from filelock import FileLock

    me = ai_name(environ)
    if not isinstance(doc, dict):
        raise ValueError("belge bir nesne olmalı")
    doc = copy.deepcopy(doc)
    doc.setdefault("ai", me)
    if doc["ai"] != me:
        raise PermissionError(f"{me} yalnız kendi dosyasını yazabilir; belge ai={doc['ai']!r}")
    doc.setdefault("surum", SCHEMA_VERSION)
    doc.setdefault("olusturma_zamani", _now())
    doc.setdefault("bulunamayan_alanlar", [])
    day = str(doc.get("tarih") or "")
    try:
        dt.date.fromisoformat(day)
    except ValueError as exc:
        raise ValueError("tarih YYYY-AA-GG olmalı") from exc
    errs = validate_doc(doc, day)
    if errs:
        raise ValueError("; ".join(errs))
    code = str(doc["mac"]["nesine_kodu"])
    if not re.fullmatch(r"[0-9A-Za-z_-]+", code):
        raise ValueError("mac.nesine_kodu geçersiz")
    p = doc_path(day, code, me, root)
    p.parent.mkdir(parents=True, exist_ok=True)
    import tempfile

    lock_dir = Path(tempfile.gettempdir()) / "quantfoot_ortak_locks"
    lock_dir.mkdir(parents=True, exist_ok=True)
    lock_key = hashlib.sha1(str(p.resolve()).encode("utf-8")).hexdigest()
    with FileLock(str(lock_dir / f"{lock_key}.lock"), timeout=10):
        atomic_write_json(p, doc, indent=1, trailing_newline=True)
    return p


def load_docs(day: str, root: Path | None = None, code: Any = None) -> dict[str, dict[str, dict]]:
    """``{kod: {ai: belge}}``; dosya adı (ai) ve klasör (kod) belgeyle uyuşmayanlar alınmaz."""
    base = day_dir(day, root)
    out: dict[str, dict[str, dict]] = {}
    dirs = [base / str(code)] if code is not None else (sorted(x for x in base.iterdir() if x.is_dir()) if base.exists() else [])
    for d in dirs:
        for p in sorted(d.glob("*.json")) if d.exists() else []:
            if p.stem not in VALID_AIS:
                continue
            try:
                doc = json.loads(p.read_text(encoding="utf-8"))
            except (OSError, ValueError):
                continue
            if (isinstance(doc, dict) and doc.get("ai") == p.stem
                    and str((doc.get("mac") or {}).get("nesine_kodu")) == d.name):
                out.setdefault(d.name, {})[p.stem] = doc
    return out


# ---------------------------------------------------------------- doğrulama (uydurma kalkanı)
Fetcher = Callable[[str], tuple[int, str]]


def _cache_dir() -> Path:
    return REPO_ROOT / "data" / "cache" / "ortak_arastirma"


_last_hit: dict[str, float] = {}


def http_fetch(url: str, timeout: float = 15.0) -> tuple[int, str]:
    """Sayfayı indirir: (HTTP durumu, düz metin). Hata -> (0 ya da kod, ""). Kişisel bilgi göndermez."""
    import gzip
    import urllib.error
    import urllib.parse
    import urllib.request
    import zlib

    try:
        _assert_public_url(url)
    except (ValueError, OSError):
        return 0, ""

    class _SafeRedirectHandler(urllib.request.HTTPRedirectHandler):
        max_redirections = 5

        def redirect_request(self, req, fp, code, msg, headers, newurl):
            resolved = urllib.parse.urljoin(req.full_url, newurl)
            _assert_public_url(resolved)
            return super().redirect_request(req, fp, code, msg, headers, resolved)

    host = urlparse(url).netloc
    wait = _last_hit.get(host, 0.0) + DOMAIN_ARALIK_SN - time.monotonic()
    if wait > 0:
        time.sleep(wait)
    _last_hit[host] = time.monotonic()
    req = urllib.request.Request(
        url,
        headers={
            "User-Agent": USER_AGENT,
            "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
            "Accept-Language": "tr,en;q=0.8",
            "Accept-Encoding": "gzip, deflate",
        },
    )
    opener = urllib.request.build_opener(_SafeRedirectHandler)
    try:
        with opener.open(req, timeout=timeout) as r:  # noqa: S310 (public http/https + redirect denetlendi)
            raw = r.read(3_000_000)
            enc = str(r.headers.get("Content-Encoding") or "").lower()
            if "gzip" in enc:
                try:
                    raw = gzip.decompress(raw)
                except OSError:
                    pass
            elif "deflate" in enc:
                try:
                    raw = zlib.decompress(raw)
                except zlib.error:
                    try:
                        raw = zlib.decompress(raw, -zlib.MAX_WBITS)
                    except zlib.error:
                        pass
            charset = r.headers.get_content_charset() or "utf-8"
            return int(getattr(r, "status", 200) or 200), html_to_text(raw.decode(charset, "replace"))
    except urllib.error.HTTPError as e:
        return int(e.code), ""
    except Exception:  # noqa: BLE001 (zaman aşımı, DNS, TLS, engelli yönlendirme ...)
        return 0, ""


def cached_fetch(url: str, fetch: Fetcher = http_fetch, cache_dir: Path | None = None) -> tuple[int, str]:
    d = Path(cache_dir) if cache_dir is not None else _cache_dir()
    p = d / (hashlib.sha1(url.encode("utf-8")).hexdigest() + ".json")
    try:
        c = json.loads(p.read_text(encoding="utf-8"))
        if c.get("url") == url and time.time() - float(c["zaman"]) < ONBELLEK_SAAT * 3600 and c.get("durum") == 200:
            return 200, c.get("metin") or ""
    except (OSError, ValueError, KeyError, TypeError):
        pass
    status, text = fetch(url)
    if status == 200 and text:
        atomic_write_json(p, {"url": url, "zaman": time.time(), "durum": status, "metin": text})
    return status, text


def verify_fact(f: dict, fetch: Fetcher) -> dict[str, Any]:
    status, text = fetch(str(f.get("kaynak_url")))
    if status != 200 or len(normalize_text(text)) < MIN_SAYFA_METNI:
        found, score = quote_found(str(f.get("alinti") or ""), text) if text else (False, 0.0)
        if found:
            return {"durum": "dogrulandi", "benzerlik": score, "http": status}
        why = f"HTTP {status}" if status not in (0, 200) else ("bağlantı/zaman aşımı" if status == 0 else "sayfa metni yok (JS?)")
        return {"durum": "erisilemedi", "ayrinti": why, "http": status}
    found, score = quote_found(str(f.get("alinti") or ""), text)
    return {"durum": "dogrulandi" if found else "alinti_bulunamadi", "benzerlik": score, "http": status}


def verification_path(day: str, root: Path | None = None) -> Path:
    return day_dir(day, root) / "dogrulama.json"


def load_verification(day: str, root: Path | None = None) -> dict[str, Any]:
    try:
        v = json.loads(verification_path(day, root).read_text(encoding="utf-8"))
        return v if isinstance(v, dict) else {}
    except (OSError, ValueError):
        return {}


def run_verification(day: str, root: Path | None = None, *, ai: str | None = None, online: bool = True,
                     fetch: Fetcher | None = None, now: dt.datetime | None = None) -> dict[str, Any]:
    """Günün belgelerini doğrular; ``dogrulama.json`` (+ md) yazar. ``ai`` verilirse yalnız o AI yeniden denetlenir."""
    fetch = fetch or (lambda u: cached_fetch(u))
    prev = load_verification(day, root)
    prev_files = {f"{r['kod']}/{r['ai']}": r for r in prev.get("dosyalar") or [] if isinstance(r, dict)}
    rows: dict[str, dict] = {} if ai is None else {k: v for k, v in prev_files.items() if v.get("ai") != ai}
    for code, by_ai in load_docs(day, root).items():
        for who, doc in by_ai.items():
            if ai is not None and who != ai:
                continue
            errs = validate_doc(doc, day, now=now)
            old = {o.get("hash"): o for o in (prev_files.get(f"{code}/{who}") or {}).get("olgular") or []}
            facts = []
            for i, f in enumerate(doc.get("olgular") or []):
                if not isinstance(f, dict):
                    continue
                h = fact_hash(f)
                base = {"sira": i, "hash": h, "alan": f.get("alan"), "takim": f.get("takim"), "kaynak_url": f.get("kaynak_url")}
                if errs:
                    facts.append({**base, "durum": "dogrulanmadi", "ayrinti": "şema hatası"})
                elif online:
                    facts.append({**base, **verify_fact(f, fetch)})
                else:
                    o = old.get(h) or {}
                    facts.append({**base, "durum": o.get("durum", "dogrulanmadi"),
                                  "ayrinti": o.get("ayrinti", "çevrimdışı: sayfa indirilmedi")})
            rows[f"{code}/{who}"] = {"kod": code, "ai": who, "sema_hatalari": errs, "olgular": facts}
    files = sorted(rows.values(), key=lambda r: (str(r["kod"]), r["ai"]))
    counts = {d: 0 for d in DURUMLAR}
    for r in files:
        for f in r["olgular"]:
            counts[f["durum"]] = counts.get(f["durum"], 0) + 1
    report = {"tarih": day, "olusturma": _now(), "cevrimici": online, "ozet": {
        "dosya": len(files), "sema_hatali_dosya": sum(1 for r in files if r["sema_hatalari"]), **counts},
        "dosyalar": files}
    p = verification_path(day, root)
    atomic_write_json(p, report, indent=1, trailing_newline=True)
    p.with_suffix(".md").write_text(verification_markdown(report), encoding="utf-8")
    return report


def verification_markdown(rep: dict) -> str:
    o = rep["ozet"]
    lines = [f"# Ortak araştırma doğrulaması — {rep['tarih']}", "",
             f"Mod: **{'çevrimiçi' if rep['cevrimici'] else 'çevrimdışı (yalnız şema)'}** · dosya {o['dosya']} · "
             f"şema hatalı {o['sema_hatali_dosya']} · doğrulandı {o.get('dogrulandi', 0)} · "
             f"**alıntı bulunamadı {o.get('alinti_bulunamadi', 0)}** · erişilemedi {o.get('erisilemedi', 0)} · "
             f"doğrulanmadı {o.get('dogrulanmadi', 0)}", ""]
    bad = [(r, f) for r in rep["dosyalar"] for f in r["olgular"] if f["durum"] == "alinti_bulunamadi"]
    if bad:
        lines += ["## KIRMIZI: Alıntı kaynakta yok (uydurma şüphesi — birleştirmeye ALINMAZ)", ""]
        lines += [f"- `{r['kod']}` {r['ai']} · {f['alan']}/{f['takim']} · {f['kaynak_url']}" for r, f in bad]
        lines.append("")
    for r in rep["dosyalar"]:
        if r["sema_hatalari"]:
            lines.append(f"- `{r['kod']}` {r['ai']} şema hatası: {'; '.join(r['sema_hatalari'][:5])}")
    unreach = [(r, f) for r in rep["dosyalar"] for f in r["olgular"] if f["durum"] == "erisilemedi"]
    if unreach:
        lines += ["", "## Doğrulanamadı (erişilemedi — düşük ağırlık, tek başına veto üretmez)", ""]
        lines += [f"- `{r['kod']}` {r['ai']} · {f['alan']} · {f['kaynak_url']} ({f.get('ayrinti')})" for r, f in unreach]
    return "\n".join(lines) + "\n"


# ---------------------------------------------------------------- birleştirme
def _domain(url: Any) -> str:
    h = urlparse(str(url or "")).netloc.lower()
    return h[4:] if h.startswith("www.") else h


def _player_key(name: Any) -> str:
    return normalize_text(name)


def _fact_time(f: dict) -> dt.datetime:
    return _parse_ts(f.get("yayin_zamani")) or _parse_ts(f.get("erisim_zamani")) or dt.datetime.min.replace(tzinfo=TSI)


def _identity(f: dict) -> tuple:
    d = f.get("deger")
    if f.get("alan") in OYUNCU_ALANLARI and isinstance(d, dict):
        return ("oyuncu", f.get("takim"), _player_key(d.get("oyuncu")))
    return (f.get("alan"), f.get("takim"), normalize_text(json.dumps(d, ensure_ascii=False, sort_keys=True)
                                                          if isinstance(d, (dict, list)) else d))


def merge_match(docs: dict[str, dict], verification: dict[str, Any], code: Any) -> dict[str, Any]:
    """Bir maçın tüm AI belgelerini birleştirir. Yalnız ``dogrulandi`` olgular; ``erisilemedi`` ayrı listede."""
    status = {}
    for r in verification.get("dosyalar") or []:
        if str(r.get("kod")) == str(code) and not r.get("sema_hatalari"):
            for f in r.get("olgular") or []:
                status[(r.get("ai"), f.get("hash"))] = f.get("durum")
    verified: list[dict] = []
    unreachable: list[dict] = []
    rejected = 0
    unchecked = 0
    bulunamadi: set[str] = set()
    for who, doc in sorted(docs.items()):
        if validate_doc(doc, doc.get("tarih")):
            continue
        bulunamadi |= set(doc.get("bulunamayan_alanlar") or [])
        for f in doc.get("olgular") or []:
            st = status.get((who, fact_hash(f)), "dogrulanmadi")
            row = {**f, "ai": who, "dogrulama": st}
            if st == "dogrulandi":
                verified.append(row)
            elif st == "erisilemedi":
                unreachable.append(row)
            elif st == "alinti_bulunamadi":
                rejected += 1
            else:
                unchecked += 1
    groups: dict[tuple, list[dict]] = {}
    for f in verified:
        groups.setdefault(_identity(f), []).append(f)
    facts: list[dict] = []
    celiski: list[dict] = []
    for key, rows in groups.items():
        rows.sort(key=_fact_time)
        if key[0] == "oyuncu":
            def st(r):
                return r["deger"].get("durum", VARSAYILAN_DURUM.get(r["alan"]))
            newest = rows[-1]
            cutoff = _fact_time(newest) - dt.timedelta(hours=CELISKI_PENCERE_SAAT)
            recent = [r for r in rows if _fact_time(r) >= cutoff]
            states = {st(r) for r in recent}
            agree = [r for r in recent if st(r) == st(newest)]
            if len(states) > 1:
                celiski.append({"takim": key[1], "oyuncu": newest["deger"].get("oyuncu"),
                                "durumlar": sorted(states), "alan": newest["alan"],
                                "kaynaklar": sorted({r["kaynak_url"] for r in recent})})
                etiket = "celiski"
                agree = recent
            else:
                etiket = None
            support = agree
        else:
            newest, support, etiket = rows[-1], rows, None
        domains = {_domain(r["kaynak_url"]) for r in support}
        ais = {r["ai"] for r in support}
        if etiket is None:
            etiket = "teyitli" if len(domains) >= 2 or len(ais) >= 2 else "tek_kaynak"
        facts.append({**{k: v for k, v in newest.items() if k != "dogrulama"}, "etiket": etiket,
                      "kaynak_sayisi": len(domains), "ai_sayisi": len(ais),
                      "kaynak_urlleri": sorted({str(r["kaynak_url"]).strip() for r in support if r.get("kaynak_url")})})
    found = {f["alan"] for f in verified}
    covered = found | bulunamadi
    core_ok = all(any(a in covered for a in grp) for grp in CEKIRDEK_GRUPLAR)
    kapsam = {
        "arastirilan": sorted(found, key=ALANLAR.index),
        "bulunamadi": sorted(bulunamadi - found, key=ALANLAR.index),
        "hic_bakilmadi": [a for a in ALANLAR if a not in covered],
        "cekirdek_tamam": core_ok,
    }
    arastirildi = bool(verified) and core_ok
    if not docs:
        durum = "arastirilmadi"
    elif celiski:
        durum = "celiski"
    elif arastirildi:
        durum = "tam"
    elif verified or bulunamadi or unreachable or unchecked:
        durum = "kismen"
    else:
        durum = "arastirilmadi"
    return {"kod": str(code), "ai": sorted(docs), "olgular": facts, "dogrulanamayan": unreachable,
            "celiski": celiski, "kapsam": kapsam, "arastirildi": arastirildi, "durum": durum,
            "sayilar": {"dogrulandi": len(verified), "erisilemedi": len(unreachable),
                        "alinti_bulunamadi": rejected, "dogrulanmadi": unchecked}}


def _match_of(doc: dict) -> dict:
    m = doc.get("mac") or {}
    return {"code": m.get("nesine_kodu"), "home": m.get("ev"), "away": m.get("deplasman"),
            "kickoff_iso": m.get("kickoff_iso"), "league": m.get("lig")}


def day_summaries(day: str, matches: list[dict] | None = None, root: Path | None = None) -> dict[str, dict]:
    """``{kod: merge_match(...)}``; ``matches`` verilirse yalnız aynı kod + takım + başlama anındaki belgeler."""
    from quantfoot.data import arastirma_notu as AN

    by_code = {str(m.get("code")): m for m in matches or []} if matches is not None else None
    ver = load_verification(day, root)
    out: dict[str, dict] = {}
    for code, docs in load_docs(day, root).items():
        if by_code is not None:
            m = by_code.get(code)
            docs = {a: d for a, d in docs.items() if m is not None and AN.matches_fixture(
                {"mac": {"kod": code, "ev": d["mac"].get("ev"), "dep": d["mac"].get("deplasman"),
                         "saat": d["mac"].get("kickoff_iso")}}, m)}
            if not docs:
                continue
        out[code] = merge_match(docs, ver, code)
        out[code]["mac"] = _match_of(next(iter(docs.values())))
    return out


# ---------------------------------------------------------------- hatta bağlama (araştırma notu)
WRITER = "ortak_arastirma"


def _onem(d: dict, alan: str) -> int:
    if d.get("onem") in (1, 2, 3):
        return d["onem"]
    if alan == "kaleci_durumu":
        return 3
    try:
        return 2 if float(d.get("dakika_payi")) >= 50 else 1
    except (TypeError, ValueError):
        return 1


def overlay_note(note: dict | None, summary: dict, match: dict, day: str) -> dict:
    """Birleşik özeti araştırma notuna işler (kopya döner). P/orana dokunmaz; yalnız veto/uyarı alanları.

    - doğrulanmış ``oynamiyor`` -> ``kesin_eksik``; ``supheli`` ya da çelişkili durum -> ``supheli``
    - kaleci -> rol ``GK`` (önem 3); ``avrupa_kupa_yuku`` -> ``rotasyon.avrupa_maci`` / ``dinlenme_gun``
    - ilk 11 kaynakları -> ``muhtemel_11`` (+ ``kaynaklar``; mevcut çelişki denetimi bunları karşılaştırır)
    - ``erisilemedi`` olgular yalnız ``ortak_arastirma.uyarilar``; tek başına veto üretmez.
    Not, ortak alan gerçekten araştırılmışsa (``summary['arastirildi']``) "araştırıldı" sayılır.
    """
    from quantfoot.data import arastirma_notu as AN
    from quantfoot.data.disabled_sources import is_fotmob

    if note is None:
        note = AN.empty_note(day, match.get("code"), match.get("home", ""), match.get("away", ""),
                             match.get("kickoff_iso") or match.get("kickoff"), match.get("league"))
    out = copy.deepcopy(note)
    if not isinstance(out.get("kaynaklar"), list):
        out["kaynaklar"] = []
    seen_urls = {str(s.get("url") or "").strip() for s in out["kaynaklar"] if isinstance(s, dict)}
    latest_fact_ts: dt.datetime | None = None
    for f in summary.get("olgular") or []:
        urls = [str(u).strip() for u in (f.get("kaynak_urlleri") or []) if u]
        primary_url = str(f.get("kaynak_url") or "").strip()
        if primary_url and primary_url not in urls:
            urls.append(primary_url)
        for url in urls:
            if url and _url_ok(url) and not is_fotmob(url) and url not in seen_urls:
                seen_urls.add(url)
                out["kaynaklar"].append({
                    "url": url,
                    "baslik": f"ortak:{f.get('ai')} {f.get('alan')}",
                    "not": f"ortak:{f.get('ai')}",
                })
        fts = _parse_ts(f.get("erisim_zamani"))
        if fts is not None and (latest_fact_ts is None or fts > latest_fact_ts):
            latest_fact_ts = fts
        side = f.get("takim")
        if f.get("alan") == "hakem" and isinstance(f.get("deger"), dict) and not (out.get("hakem") or {}).get("ad"):
            out["hakem"] = {"ad": f["deger"].get("ad"), "not": None, "kaynak": f.get("kaynak_url")}
        if side not in ("ev", "dep"):
            continue
        team = out["takimlar"][side]
        d = f.get("deger") if isinstance(f.get("deger"), dict) else {}
        src = f"ortak:{f.get('ai')} {f.get('kaynak_url')}"
        if f["alan"] in OYUNCU_ALANLARI:
            durum = "supheli" if f.get("etiket") == "celiski" else d.get("durum", VARSAYILAN_DURUM.get(f["alan"]))
            if durum == "oynuyor":
                continue
            fld = "kesin_eksik" if durum == "oynamiyor" else "supheli"
            names = {_player_key(p.get("oyuncu")) for k in ("kesin_eksik", "supheli") for p in team.get(k) or []}
            if _player_key(d.get("oyuncu")) in names:
                continue
            rol = "GK" if f["alan"] == "kaleci_durumu" else (d.get("rol") or None)
            team.setdefault(fld, []).append({"oyuncu": d.get("oyuncu"), "rol": rol, "onem": _onem(d, f["alan"]),
                                             "kaynak": src, "neden": d.get("neden") or ("kaleci" if rol == "GK" else None)})
        elif f["alan"] == "avrupa_kupa_yuku":
            rot = team.setdefault("rotasyon", {})
            if not rot.get("avrupa_maci"):
                rot["avrupa_maci"] = d.get("yarisma")
            if rot.get("dinlenme_gun") is None and d.get("mac_tarihi"):
                rot["dinlenme_gun"] = (dt.date.fromisoformat(day) - dt.date.fromisoformat(str(d["mac_tarihi"]))).days
        elif f["alan"] in ILK11_ALANLARI:
            muh = team.setdefault("muhtemel_11", {"durum": None, "kaynak": None, "oyuncular": []})
            entry = {"kaynak": src, "oyuncular": list(d.get("oyuncular") or [])}
            if f["alan"] == "kesin_ilk11" and f.get("etiket") == "teyitli":
                muh.update({"durum": "aciklandi", "kaynak": src, "oyuncular": entry["oyuncular"]})
            elif muh.get("durum") is None and not muh.get("oyuncular"):
                muh.update({"durum": "tahmini", "kaynak": src, "oyuncular": entry["oyuncular"]})
            elif muh.get("durum") != "aciklandi":
                muh.setdefault("kaynaklar", []).append(entry)
    out["ortak_arastirma"] = {
        "durum": summary.get("durum"), "kapsam": summary.get("kapsam"), "celiski": summary.get("celiski"),
        "sayilar": summary.get("sayilar"), "ai": summary.get("ai"),
        "uyarilar": [f"doğrulanamadı ({f.get('kaynak_url')}): {f.get('alan')} {json.dumps(f.get('deger'), ensure_ascii=False)[:120]}"
                     for f in summary.get("dogrulanamayan") or []],
    }
    if summary.get("arastirildi"):
        out["dolduran"] = sorted(set(out.get("dolduran") or []) | {WRITER})
        if latest_fact_ts is not None:
            existing_ts = _parse_ts(out.get("guncelleme"))
            if existing_ts is None or latest_fact_ts > existing_ts:
                out["guncelleme"] = latest_fact_ts.isoformat(timespec="seconds")
    return out


def overlay_day(notes: dict[str, dict], day: str, matches: list[dict], root: Path | None = None) -> dict[str, dict]:
    """``load_day`` için: o günün ortak araştırmasını maç notlarına bindirir (eşleşmeyen maç atlanır)."""
    try:
        summaries = day_summaries(day, matches, root)
    except OSError:
        return notes
    if not summaries:
        return notes
    by_code = {str(m.get("code")): m for m in matches}
    out = dict(notes)
    for code, summ in summaries.items():
        out[code] = overlay_note(notes.get(code), summ, by_code[code], day)
    return out
