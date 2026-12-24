"""Sık Nesine oran kaydının GitHub kopyası (``data/nesine_kayit``): yazma, okuma, kapanış oranı.

``scripts/oran_kaydi.py --git-push`` Ramazan'ın bilgisayarında her turda (10 dakikada bir, maç başlamadan hemen
önce ek turla) Nesine bülteninden **değişen** oranları buraya ekler ve depoya gönderir. GitHub'daki işler (haftalık
karne, Nesine uyarısı) bu kaydı okur; kayıt yoksa eskisi gibi kendi saatlik kayıtlarıyla çalışırlar.

Dosyalar ve boyut
- ``<kök>/<YYYY-AA>/<YYYY-AA-GG>.jsonl``: o gün (TSİ, kayıt saatine göre) yazılan satırlar, yalnız eklenir.
- Gün bitince dosya ``.jsonl.gz`` olarak sıkıştırılır (bir kez; düz dosya silinir). Böylece depoda yalnız bugünün
  dosyası düz durur; eski günler ~10 kat küçük kalır. Bugünün dosyası her turda eklenen satırlarla büyür, git bunu
  fark (delta) olarak saklar.
- ``<kök>/durum.json``: son turun saati ve başlamasına az kalan maçların Nesine kodları (uyarı işi tazeliği buradan
  anlar).

Satır (kısa adlarla; boş alan yazılmaz)
``t`` kayıt saati (UTC), ``kod`` Nesine maç kodu, ``id`` ileri kayıt kimliği (yoksa adlardan), ``ko`` başlama (UTC),
``x12`` [MS 1, MS X, MS 2], ``ou25`` [2,5 Üst, 2,5 Alt], ``iy`` [İY 1, İY X, İY 2], ``iyms`` 9 oran (sıra
``HTFT_ORDER``: 1/1 1/0 1/2 0/1 0/0 0/2 2/1 2/0 2/2; 0 = beraberlik). Maç bir gün dosyasında ilk kez geçince
``home``, ``away``, ``lig`` ve ``eslesme`` de yazılır; okuyucu sonraki satırlara taşır.

Tüm pazarlar (``p``)
Bültende maçın açık olan **bütün** pazarları (skorlar, KG, gol aralıkları, korner, kart, yarı pazarları, handikap...)
ham olarak ``p`` alanına yazılır: anahtar Nesine pazar kimliği (``MTID``; çizgili pazarda ``MTID|çizgi``), değer
sonuç sırasıyla (``N`` = 1, 2, ...) oranlar. Yalnız **değişen** pazarlar yazılır; kapanan/kalkan pazar ``null``.
Bir maçın o anki tüm oranları önceki satırların ``p``'si üst üste birleştirilerek bulunur (``kapanis`` bunu yapar).
Ad ve sonuç etiketleri ``quantfoot/data/nesine_pazarlar.json``'dan (Nesine sitesinin kendi pazar tanım tablosu,
``CCAll.min.js``'ten çıkarılmış) okunur: ``adlandir``.

Tabloda olmayan pazarlar (``ad``)
Oyuncu pazarları (gol atacak oyuncu gibi) ve tabloya sonradan eklenen pazarlar ``CCAll.min.js``'te yoktur; sonuç
adları (oyuncu adları) maça göre değişir. Bunların adını bülten kendisi taşır: pazar adı ``MN``, sonuç adı ``ON``.
Kayıt bunları ``ad`` alanına yazar (``{"701": {"b": pazar adı, "s": [N=1 adı, N=2 adı, ...]}}``): maç bir gün
dosyasında ilk kez geçince tamamı, sonra yalnız değişen ya da yeni eklenen. Tabloda olmayan her pazarın adı ayrıca
``<kök>/pazar_adlari.json``'a (``{MTID: pazar adı}``) yazılır. Adı hiçbir yerden bulunamayan pazarlar
``durum.json``'da ``adsiz_pazarlar`` listesinde görünür.
"""

from __future__ import annotations

from quantfoot.data.fixture_scope import excluded
import datetime as dt
import gzip
from hashlib import sha256
import json
import math
from pathlib import Path
from typing import Any, Iterable, Mapping

from quantfoot.evaluation import ileri_kayit as IK

DEFAULT_ROOT = Path(__file__).resolve().parents[3] / "data" / "nesine_kayit"
HTFT_ORDER = ("1/1", "1/0", "1/2", "0/1", "0/0", "0/2", "2/1", "2/0", "2/2")
GROUPS = ("x12", "ou25", "iy", "iyms")
META = ("home", "away", "lig", "eslesme")
DURUM = "durum.json"
YAKIN_H = 12.0          # durum.json'a kodu yazılan maçlar: başlamasına bu kadar saat kalanlar
UYARI_YAS_DK = 20.0     # uyarı işi son turu bundan eskiyse kaydı kullanmaz
PAZAR_TANIM = Path(__file__).resolve().parents[1] / "data" / "nesine_pazarlar.json"
PAZAR_ADLARI = "pazar_adlari.json"   # <kök>/pazar_adlari.json: bültenden öğrenilen pazar adları


# ------------------------------------------------------------------------------------------------ tüm pazarlar
def _oran(v: Any) -> float | None:
    try:
        f = float(str(v).replace(",", "."))
    except (TypeError, ValueError):
        return None
    return round(f, 2) if f > 1.0 else None


def _cizgi(v: Any) -> str | None:
    """Pazarın çizgisi (SOV): 0/boş ise yok; 2.0 -> "2", -1.5 -> "-1.5"."""
    try:
        f = float(str(v).replace(",", "."))
    except (TypeError, ValueError):
        return None
    if f == 0:
        return None
    return str(int(f)) if f == int(f) else f"{f:g}"


def pazar_anahtari(mtid: Any, sov: Any = None) -> str:
    c = _cizgi(sov)
    return f"{mtid}|{c}" if c is not None else str(mtid)


def tum_pazarlar(payload: Mapping[str, Any] | None) -> dict[Any, dict[str, list[float | None]]]:
    """Bültenden futbol maçlarının açık bütün pazarları: ``{maç kodu: {pazar anahtarı: [N=1, N=2, ...]}}``.

    Kapalı/askıdaki pazar (``MS`` 1 değil) ve hiç geçerli oranı olmayan pazar alınmaz."""
    out: dict[Any, dict[str, list[float | None]]] = {}
    for e in ((payload or {}).get("sg") or {}).get("EA") or []:
        if e.get("TYPE") not in (1, None) or e.get("C") is None:
            continue
        pz: dict[str, list[float | None]] = {}
        for m in e.get("MA") or []:
            if "MS" in m and str(m.get("MS")) != "1":
                continue
            oc: dict[int, float | None] = {}
            for o in m.get("OCA") or []:
                try:
                    oc[int(o.get("N"))] = _oran(o.get("O"))
                except (TypeError, ValueError):
                    continue
            if not any(oc.values()):
                continue
            pz[pazar_anahtari(m.get("MTID"), m.get("SOV"))] = [oc.get(i) for i in range(1, max(oc) + 1)]
        if pz:
            out[e["C"]] = pz
    return out


def _metin(v: Any) -> str | None:
    return v.strip() if isinstance(v, str) and v.strip() else None


def tanimsiz(mtid: Any) -> bool:
    """Tanım tablosunda sonuç adları olmayan pazar (adı bültenden alınır)."""
    return not (pazar_tanimlari().get(str(mtid)) or {}).get("outcomes")


def pazar_etiketleri(payload: Mapping[str, Any] | None) -> dict[Any, dict[str, dict[str, Any]]]:
    """Tabloda olmayan pazarların bültendeki adları: ``{maç kodu: {pazar anahtarı: {"b": MN, "s": [ON...]}}}``.

    ``s`` sonuç sırasıyla (``N`` = 1, 2, ...); adı olmayan sonuç ``None``. Hiç adı olmayan pazar alınmaz."""
    out: dict[Any, dict[str, dict[str, Any]]] = {}
    for e in ((payload or {}).get("sg") or {}).get("EA") or []:
        if e.get("TYPE") not in (1, None) or e.get("C") is None:
            continue
        ad: dict[str, dict[str, Any]] = {}
        for m in e.get("MA") or []:
            if "MS" in m and str(m.get("MS")) != "1":
                continue
            if m.get("MTID") is None or not tanimsiz(m.get("MTID")):
                continue
            sonuc: dict[int, str | None] = {}
            for o in m.get("OCA") or []:
                try:
                    sonuc[int(o.get("N"))] = _metin(o.get("ON"))
                except (TypeError, ValueError):
                    continue
            d: dict[str, Any] = {}
            if (b := _metin(m.get("MN"))):
                d["b"] = b
            if any(sonuc.values()):
                d["s"] = [sonuc.get(i) for i in range(1, max(sonuc) + 1)]
            if d:
                ad[pazar_anahtari(m.get("MTID"), m.get("SOV"))] = d
        if ad:
            out[e["C"]] = ad
    return out


def ogrenilen_adlar(root: Path | str = None) -> dict[str, str]:  # type: ignore[assignment]
    """``<kök>/pazar_adlari.json``: bültenden öğrenilen ``{MTID: pazar adı}``."""
    try:
        d = json.loads((Path(root or DEFAULT_ROOT) / PAZAR_ADLARI).read_text(encoding="utf-8"))
        return {str(k): v for k, v in d.items() if isinstance(v, str)}
    except (OSError, ValueError, AttributeError):
        return {}


def _fark(eski: Mapping[str, Any], yeni: Mapping[str, Any]) -> dict[str, Any]:
    d: dict[str, Any] = {k: v for k, v in yeni.items() if eski.get(k) != v}
    d.update({k: None for k in eski if k not in yeni})
    return d


def _birlestir(cur: dict[str, Any], fark: Mapping[str, Any]) -> dict[str, Any]:
    for k, v in fark.items():
        if v is None:
            cur.pop(k, None)
        else:
            cur[k] = v
    return cur


_TANIM: dict[str, dict] | None = None


def pazar_tanimlari() -> dict[str, dict]:
    global _TANIM
    if _TANIM is None:
        try:
            _TANIM = json.loads(PAZAR_TANIM.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            _TANIM = {}
    return _TANIM


def adlandir(p: Mapping[str, Any], ad: Mapping[str, Any] | None = None,
             ogrenilen: Mapping[str, str] | None = None) -> dict[str, float]:
    """Ham ``p`` -> ``{"Toplam Gol Aralığı: 0-1 Gol": 3.1, "Maç Skoru: 2-1": 9.5, ...}``.

    Ad sırası: tanım tablosu, maçın ``ad`` alanı (bültenin kendi adları), ``pazar_adlari.json``. Hiçbirinde
    olmayan pazar ``"Pazar <MTID> (<çizgi>): <N>"`` adıyla döner (veri kaybolmaz)."""
    defs = pazar_tanimlari()
    ogrenilen = ogrenilen_adlar() if ogrenilen is None else ogrenilen
    ad = ad or {}
    out: dict[str, float] = {}
    sahip: dict[str, str] = {}
    for key, odds in p.items():
        if not odds:
            continue
        mtid, _, cizgi = str(key).partition("|")
        d = defs.get(mtid) or {}
        a = ad.get(str(key)) or ad.get(mtid) or {}
        etiket = a.get("s") or []
        for i, o in enumerate(odds, start=1):
            if o is None:
                continue
            if str(i) in d.get("outcomes", {}):
                title = d["title"].replace("{{handicap}}", cizgi or "")
                sonuc = d["outcomes"][str(i)].replace("{{SOV}}", cizgi or "")
                if cizgi and "{{handicap}}" not in d["title"] and "{{SOV}}" not in d["outcomes"][str(i)]:
                    title += f" ({cizgi})"
            else:
                title = d.get("title") or a.get("b") or ogrenilen.get(mtid)
                sonuc = etiket[i - 1] if i <= len(etiket) and etiket[i - 1] else None
                if title:
                    title = title.replace("{{handicap}}", cizgi or "")
                    if cizgi and cizgi not in title:
                        title += f" ({cizgi})"
                else:
                    title = f"Pazar {mtid}" + (f" ({cizgi})" if cizgi else "")
                sonuc = sonuc or str(i)
            name = f"{title}: {sonuc}"
            if name in out and sahip.get(name) != key:  # iki pazar aynı adı alırsa ikincisi kimliğiyle ayrılır
                name = f"{title} [{mtid}]: {sonuc}"
            sahip[name] = key
            out[name] = o
    return out


def adsiz(p: Mapping[str, Any], ad: Mapping[str, Any] | None = None,
          ogrenilen: Mapping[str, str] | None = None) -> set[str]:
    """Adı hiçbir yerden bulunamayan pazar kimlikleri (MTID)."""
    defs = pazar_tanimlari()
    ogrenilen = ogrenilen_adlar() if ogrenilen is None else ogrenilen
    ad = ad or {}
    out = set()
    for key, odds in p.items():
        mtid = str(key).partition("|")[0]
        if not odds or (defs.get(mtid) or {}).get("outcomes"):
            continue
        a = ad.get(str(key)) or {}
        if not ((defs.get(mtid) or {}).get("title") or a.get("b") or ogrenilen.get(mtid)) or not a.get("s"):
            out.add(mtid)
    return out


# ------------------------------------------------------------------------------------------------ biçim
def satir(row: Mapping[str, Any]) -> dict[str, Any]:
    """``oran_kaydi.nesine_rows`` satırı -> kısa satır (meta hariç)."""
    out: dict[str, Any] = {"t": row["kayit_utc"], "kod": row.get("nesine_kod"), "id": row.get("id"),
                           "ko": row.get("kickoff_utc")}
    for g in GROUPS:
        if row.get(g):
            out[g] = list(row[g])
    return {k: v for k, v in out.items() if v is not None}


def _imza(r: Mapping[str, Any]) -> str:
    return json.dumps([r.get(g) for g in GROUPS] + [r.get("ko")], sort_keys=True)


def _bulten_imza(row: Mapping[str, Any]) -> str:
    """Evidence of the exact fixture and price groups observed in a successful poll."""
    data = [IK.iso(IK.utc(row["ko"])), *(row.get(k) for k in ("home", "away", "lig", *GROUPS))]
    return sha256(json.dumps(data, ensure_ascii=False, separators=(",", ":")).encode("utf-8")).hexdigest()


def _anahtar(r: Mapping[str, Any]) -> Any:
    return r.get("kod") if r.get("kod") is not None else r.get("id")


def gun(t: Any) -> str:
    return f"{IK.utc(t).astimezone(IK.TSI):%Y-%m-%d}"


def _gun_yolu(root: Path, day: str) -> Path:
    return root / day[:7] / f"{day}.jsonl"


def _satirlar(p: Path) -> Iterable[dict[str, Any]]:
    opener = gzip.open if p.suffix == ".gz" else open
    try:
        with opener(p, "rt", encoding="utf-8") as fh:  # type: ignore[operator]
            for line in fh:
                line = line.strip()
                if not line:
                    continue
                try:
                    yield json.loads(line)
                except ValueError:
                    continue  # yarım satır (yazma kesildi)
    except (OSError, EOFError):
        return


def dosyalar(root: Path | str, en_eski_gun: str | None = None) -> list[Path]:
    """Gün dosyaları, eskiden yeniye (aynı gün hem düz hem .gz varsa ikisi de okunur)."""
    root = Path(root)
    if not root.exists():
        return []
    out = []
    for p in root.glob("*/*.jsonl*"):
        day = p.name.split(".")[0]
        if p.suffix not in (".jsonl", ".gz") or (en_eski_gun and day < en_eski_gun):
            continue
        out.append(p)
    return sorted(out, key=lambda p: (p.name.split(".")[0], p.suffix != ".gz"))


def oku(root: Path | str = DEFAULT_ROOT, en_eski_gun: str | None = None) -> list[dict[str, Any]]:
    """Tüm satırlar (kayıt sırasıyla); maç bilgisi (home, away, lig) aynı kodun önceki satırından taşınır."""
    meta: dict[Any, dict[str, Any]] = {}
    out = []
    for p in dosyalar(root, en_eski_gun):
        for r in _satirlar(p):
            key = _anahtar(r)
            m = meta.setdefault(key, {})
            m.update({k: r[k] for k in META if r.get(k) is not None})
            entry = {**m, **r}
            if not excluded(entry):
                out.append(entry)
    out.sort(key=lambda r: str(r.get("t") or ""))
    return out


def durum_oku(root: Path | str = DEFAULT_ROOT) -> dict[str, Any]:
    try:
        return json.loads((Path(root) / DURUM).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}


# ------------------------------------------------------------------------------------------------ yazma
class Ayna:
    """Kısa satırları gün dosyalarına ekler; her maçın son yazılan oranını bilir, yalnız değişeni yazar."""

    def __init__(self, root: Path | str = DEFAULT_ROOT, now: dt.datetime | None = None):
        self.root = Path(root)
        now = now or dt.datetime.now(dt.timezone.utc)
        self.last: dict[Any, str] = {}
        self.last_p: dict[Any, dict[str, Any]] = {}
        self.meta_gun: dict[str, set] = {}
        self.last_ad: dict[Any, dict[str, Any]] = {}
        self.ad_gun: dict[str, set] = {}
        self.adsiz: set[str] = set()
        # Ufuk en çok 7 gün: 9 gün önceki kayıtlar başlamış maçlara aittir, okumaya gerek yok.
        since = gun(now - dt.timedelta(days=9))
        for r in oku(self.root, since):
            self.last[_anahtar(r)] = _imza(r)
            if r.get("p"):
                _birlestir(self.last_p.setdefault(_anahtar(r), {}), r["p"])
            if r.get("ad"):
                self.last_ad.setdefault(_anahtar(r), {}).update(r["ad"])
        for p in dosyalar(self.root, gun(now - dt.timedelta(days=1))):  # meta yazılmış kodlar (dün ve bugün)
            for r in _satirlar(p):
                if any(k in r for k in META):
                    self.meta_gun.setdefault(gun(r["t"]), set()).add(_anahtar(r))
                if r.get("ad"):
                    self.ad_gun.setdefault(gun(r["t"]), set()).add(_anahtar(r))

    def ekle(self, rows: Iterable[Mapping[str, Any]]) -> int:
        """``nesine_rows`` satırlarından değişenleri yazar; yazılan satır sayısı."""
        by_day: dict[str, list[str]] = {}
        n = 0
        ogrenilen = ogrenilen_adlar(self.root)
        yeni_ad: dict[str, str] = {}
        self.adsiz = set()
        for row in rows:
            if excluded(row) or row.get("kaynak", "Nesine") != "Nesine":
                continue
            r = satir(row)
            key, sig = _anahtar(r), _imza(r)
            if key is None:
                continue
            fark: dict[str, Any] = {}
            if row.get("p") is not None:  # tüm pazarlar okunduysa: yalnız değişen pazarlar
                fark = _fark(self.last_p.get(key, {}), row["p"])
            eski_ad = self.last_ad.get(key, {})
            ad_fark = {k: v for k, v in (row.get("ad") or {}).items() if eski_ad.get(k) != v}
            for k, v in (row.get("ad") or {}).items():
                mtid = str(k).partition("|")[0]
                if v.get("b") and not ogrenilen.get(mtid) and not (pazar_tanimlari().get(mtid) or {}).get("title"):
                    yeni_ad.setdefault(mtid, v["b"])
            if row.get("p"):
                self.adsiz |= adsiz(row["p"], {**eski_ad, **(row.get("ad") or {})}, {**ogrenilen, **yeni_ad})
            day = gun(r["t"])
            ad_seen = self.ad_gun.setdefault(day, set())
            if self.last.get(key) == sig and not fark and not ad_fark and (key in ad_seen or not eski_ad):
                continue
            if fark:
                r["p"] = fark
                _birlestir(self.last_p.setdefault(key, {}), fark)
            if ad_fark or (eski_ad and key not in ad_seen):
                tum = {**eski_ad, **ad_fark}
                r["ad"] = ad_fark if key in ad_seen else tum  # günün ilk satırında maçın bütün adları
                self.last_ad[key] = tum
                ad_seen.add(key)
            seen = self.meta_gun.setdefault(day, set())
            if key not in seen:
                r.update({k: row[k] for k in META if row.get(k) is not None})
                seen.add(key)
            by_day.setdefault(day, []).append(json.dumps(r, ensure_ascii=False, sort_keys=True, separators=(",", ":")))
            self.last[key] = sig
            n += 1
        for day, lines in sorted(by_day.items()):
            p = _gun_yolu(self.root, day)
            p.parent.mkdir(parents=True, exist_ok=True)
            with p.open("a", encoding="utf-8", newline="\n") as fh:
                fh.write("".join(line + "\n" for line in lines))
        if yeni_ad:
            self.root.mkdir(parents=True, exist_ok=True)
            hepsi = {**ogrenilen, **yeni_ad}
            text = json.dumps(dict(sorted(hepsi.items(), key=lambda kv: (len(kv[0]), kv[0]))),
                              ensure_ascii=False, indent=1)
            with (self.root / PAZAR_ADLARI).open("w", encoding="utf-8", newline="\n") as fh:
                fh.write(text + "\n")
        return n

    def durum_yaz(self, now: dt.datetime, rows: Iterable[Mapping[str, Any]], mac: int) -> None:
        signatures: dict[str, set[str]] = {}
        codes = {}
        for row in rows:
            code = row.get("nesine_kod")
            if code is None or excluded(row) or row.get("kaynak", "Nesine") != "Nesine":
                continue
            try:
                if IK.iso(IK.utc(row["kayit_utc"])) != IK.iso(now):
                    continue
                if not dt.timedelta(0) < IK.utc(row["kickoff_utc"]) - now <= dt.timedelta(hours=YAKIN_H):
                    continue
                signature = _bulten_imza({**satir(row), **{k: row.get(k) for k in META}})
            except (KeyError, TypeError, ValueError):
                continue
            key = str(code)
            signatures.setdefault(key, set()).add(signature)
            codes[key] = code
        proof = {k: next(iter(v)) for k, v in sorted(signatures.items()) if len(v) == 1}
        yakin = [codes[k] for k in sorted(proof, key=lambda k: (not k.isdigit(), int(k) if k.isdigit() else k))]
        self.root.mkdir(parents=True, exist_ok=True)
        bugun = _gun_yolu(self.root, gun(now))
        kb = round(bugun.stat().st_size / 1024) if bugun.exists() else 0
        d: dict[str, Any] = {"son_tur_utc": IK.iso(now), "mac": mac, "yakin": yakin, "yakin_kanit": proof, "bugun_kb": kb}
        if self.adsiz:
            d["adsiz_pazarlar"] = sorted(self.adsiz, key=lambda x: (len(x), x))
        text = json.dumps(d, ensure_ascii=False)
        with (self.root / DURUM).open("w", encoding="utf-8", newline="\n") as fh:
            fh.write(text + "\n")

    def arsivle(self, now: dt.datetime) -> list[Path]:
        """Bugünden eski düz gün dosyalarını .gz yapar (düz dosya silinir). Değişen yolları döndürür."""
        today = gun(now)
        changed = []
        for p in sorted(self.root.glob("*/*.jsonl")):
            if p.name.split(".")[0] >= today:
                continue
            gz = p.with_name(p.name + ".gz")
            data = p.read_bytes()
            if gz.exists():  # aynı gün için önceden sıkıştırılmış dosya varsa (saat kayması) birleştir
                with gzip.open(gz, "rb") as fh:
                    data = fh.read() + data
            with gz.open("wb") as raw, gzip.GzipFile(fileobj=raw, mode="wb", mtime=0, filename="") as fh:
                fh.write(data)
            p.unlink()
            changed += [p, gz]
        return changed


# ------------------------------------------------------------------------------------------------ okuyan işler için
def piyasa(r: Mapping[str, Any]) -> dict[str, float]:
    """Satırdaki oranlar, defterdeki seçim adlarıyla ("MS 1", "2.5 Üst", "İY X", "İY/MS 1/0")."""
    out: dict[str, float] = {}
    names = {"x12": ("MS 1", "MS X", "MS 2"), "ou25": ("2.5 Üst", "2.5 Alt"), "iy": ("İY 1", "İY X", "İY 2"),
             "iyms": tuple(f"İY/MS {k}" for k in HTFT_ORDER)}
    for g, keys in names.items():
        vals = r.get(g)
        if not isinstance(vals, (list, tuple)) or len(vals) != len(keys):
            continue
        if all(type(v) in (float, int) and math.isfinite(v) and v > 1 for v in vals):
            out.update({k: float(v) for k, v in zip(keys, vals)})
    return out


def adil(r: Mapping[str, Any]) -> dict[str, float]:
    """Nesine marjı orantılı yöntemle atılmış olasılıklar (grup grup)."""
    m = piyasa(r)
    out: dict[str, float] = {}
    for prefix in (("MS ",), ("2.5 ",), ("İY 1", "İY X", "İY 2"), ("İY/MS ",)):
        keys = [k for k in m if k.startswith(prefix)]
        if keys and (p := IK.nesine_adil([m[k] for k in keys])):
            out.update(dict(zip(keys, p)))
    return out


def saatlik_satirlar(nesine: Iterable[Mapping[str, Any]]) -> list[dict[str, Any]]:
    """``data/ileri_kayit/*/nesine.jsonl`` (saatlik, GitHub'ın kendi kaydı) satırlarını bu biçime çevirir."""
    out = []
    for n in nesine:
        o = n.get("oranlar") or {}

        def grp(keys):
            vals = [o.get(k) for k in keys]
            return vals if all(vals) else None

        try:
            observed, recorded = IK.utc(n["bulten_gozlem_utc"]), IK.utc(n["kayit_utc"])
            provider_ko = IK.utc(n["bulten_kickoff_utc"])
            if not observed <= recorded < provider_ko or provider_ko != IK.utc(n["kickoff_utc"]):
                continue
        except (KeyError, TypeError, ValueError):
            continue
        r = {"t": IK.iso(observed), "kod": n.get("nesine_kod"), "id": n.get("id"), "ko": IK.iso(provider_ko),
             "x12": grp(("MS 1", "MS X", "MS 2")), "ou25": grp(("2.5 Üst", "2.5 Alt")),
             "iy": grp(("İY 1", "İY X", "İY 2")), "iyms": grp(tuple(f"İY/MS {k}" for k in HTFT_ORDER)),
             "kaynak": "saatlik"}
        if r["t"] and r["ko"]:
            out.append({k: v for k, v in r.items() if v is not None})
    return out


def kapanis(rows: Iterable[Mapping[str, Any]]) -> tuple[dict[Any, dict], dict[Any, dict]]:
    """Maç başına başlamadan önceki son Nesine satırı: (koda göre, ileri kayıt kimliğine göre).

    Son satır son gözlemdir, başlama anına kadar geçerli olduğu varsayılmaz. Özet gruplar tam anlık
    görüntüdür; son satırda yoksa taşınmaz. Yalnız ham ``p``/``ad`` değişiklik kaydıdır."""
    by_kod: dict[Any, dict] = {}
    by_id: dict[Any, dict] = {}
    valid = []
    for r in rows:
        try:
            seen, kickoff = IK.utc(r["t"]), IK.utc(r["ko"])
            if seen >= kickoff:
                continue
        except (KeyError, TypeError, ValueError):
            continue
        valid.append((seen, kickoff, r))
    for _, kickoff, r in sorted(valid, key=lambda item: item[0]):
        for key, idx in ((r.get("kod"), by_kod), (r.get("id"), by_id)):
            if key is None:
                continue
            cur = idx.setdefault(key, {})
            if cur and IK.utc(cur["ko"]) != kickoff:
                cur.clear()
            for group in GROUPS:
                cur.pop(group, None)
            cur.update({k: v for k, v in r.items() if v is not None and k not in ("p", "ad")})
            if r.get("p"):
                cur["p"] = _birlestir(dict(cur.get("p") or {}), r["p"])
            if r.get("ad"):
                cur["ad"] = {**(cur.get("ad") or {}), **r["ad"]}
    return by_kod, by_id


def bulten(root: Path | str, now: dt.datetime, max_yas_dk: float = UYARI_YAS_DK) -> list[dict[str, Any]] | None:
    """Son turun durumu (``nesine_deger.parse_prebulten`` biçiminde) ya da kayıt eski/yoksa ``None``.

    Yalnız son turda başlamasına ``YAKIN_H`` saatten az kalan ve henüz başlamamış maçlar döner."""
    d = durum_oku(root)
    try:
        last_poll = IK.utc(d["son_tur_utc"])
    except (KeyError, TypeError, ValueError):
        return None
    window = dt.timedelta(minutes=max_yas_dk)
    if not dt.timedelta(0) <= now - last_poll <= window:
        return None
    proof = d.get("yakin_kanit")
    if "yakin_kanit" in d and not isinstance(proof, dict):
        return None
    yakin = {str(code) for code in d.get("yakin") or []}
    latest: dict[str, tuple[dt.datetime, set[str], dict[str, Any]]] = {}
    for row in oku(root, gun(now - dt.timedelta(days=9))):
        key = str(row.get("kod"))
        if key not in yakin:
            continue
        try:
            seen = IK.utc(row["t"])
            signature = _bulten_imza(row)
        except (KeyError, TypeError, ValueError):
            continue
        prev = latest.get(key)
        if prev is None or seen > prev[0]:
            latest[key] = seen, {signature}, row
        elif seen == prev[0]:
            prev[1].add(signature)
    out = []
    for key, (seen, signatures, r) in latest.items():
        if len(signatures) != 1 or seen > last_poll:
            continue  # ambiguous or newer than the completed state write
        try:
            if IK.utc(r["ko"]) <= now:
                continue
        except (KeyError, TypeError, ValueError):
            continue
        if proof is not None:
            if proof.get(key) not in signatures:
                continue
            observed = last_poll
        else:
            # Older collectors cannot prove an unchanged row was seen again.
            if now - seen > window:
                continue
            observed = seen
        m = piyasa(r)
        odds = {k.replace("2.5", "2,5"): v for k, v in m.items() if k.startswith(("MS ", "2.5 "))}
        if not odds:
            continue
        row = {"code": r["kod"], "home": r.get("home"), "away": r.get("away"), "league": r.get("lig"),
               "kickoff_utc": r["ko"], "odds": odds, "gozlem_utc": IK.iso(observed)}
        yari = {k: v for k, v in m.items() if k.startswith("İY")}
        if yari:
            row["yari_odds"] = yari
        out.append(row)
    return out
