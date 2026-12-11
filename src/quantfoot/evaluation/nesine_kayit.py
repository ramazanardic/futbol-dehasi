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
"""

from __future__ import annotations

import datetime as dt
import gzip
import json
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


def adlandir(p: Mapping[str, Any]) -> dict[str, float]:
    """Ham ``p`` -> ``{"Toplam Gol Aralığı: 0-1 Gol": 3.1, "Maç Skoru: 2-1": 9.5, ...}``.

    Tanım tablosunda olmayan pazar ``"Pazar <MTID> (<çizgi>): <N>"`` adıyla döner (veri kaybolmaz)."""
    defs = pazar_tanimlari()
    out: dict[str, float] = {}
    for key, odds in p.items():
        if not odds:
            continue
        mtid, _, cizgi = str(key).partition("|")
        d = defs.get(mtid)
        for i, o in enumerate(odds, start=1):
            if o is None:
                continue
            if d and str(i) in d.get("outcomes", {}):
                title = d["title"].replace("{{handicap}}", cizgi or "")
                sonuc = d["outcomes"][str(i)].replace("{{SOV}}", cizgi or "")
                if cizgi and "{{handicap}}" not in d["title"] and "{{SOV}}" not in d["outcomes"][str(i)]:
                    title += f" ({cizgi})"
                name = f"{title}: {sonuc}"
            else:
                name = f"Pazar {mtid}" + (f" ({cizgi})" if cizgi else "") + f": {i}"
            out[name] = o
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
            out.append({**m, **r})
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
        # Ufuk en çok 7 gün: 9 gün önceki kayıtlar başlamış maçlara aittir, okumaya gerek yok.
        since = gun(now - dt.timedelta(days=9))
        for r in oku(self.root, since):
            self.last[_anahtar(r)] = _imza(r)
            if r.get("p"):
                _birlestir(self.last_p.setdefault(_anahtar(r), {}), r["p"])
        for p in dosyalar(self.root, gun(now - dt.timedelta(days=1))):  # meta yazılmış kodlar (dün ve bugün)
            for r in _satirlar(p):
                if any(k in r for k in META):
                    self.meta_gun.setdefault(gun(r["t"]), set()).add(_anahtar(r))

    def ekle(self, rows: Iterable[Mapping[str, Any]]) -> int:
        """``nesine_rows`` satırlarından değişenleri yazar; yazılan satır sayısı."""
        by_day: dict[str, list[str]] = {}
        n = 0
        for row in rows:
            if row.get("kaynak", "Nesine") != "Nesine":
                continue
            r = satir(row)
            key, sig = _anahtar(r), _imza(r)
            if key is None:
                continue
            fark: dict[str, Any] = {}
            if row.get("p") is not None:  # tüm pazarlar okunduysa: yalnız değişen pazarlar
                fark = _fark(self.last_p.get(key, {}), row["p"])
            if self.last.get(key) == sig and not fark:
                continue
            if fark:
                r["p"] = fark
                _birlestir(self.last_p.setdefault(key, {}), fark)
            day = gun(r["t"])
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
        return n

    def durum_yaz(self, now: dt.datetime, rows: Iterable[Mapping[str, Any]], mac: int) -> None:
        yakin = sorted({r.get("nesine_kod") for r in rows if r.get("nesine_kod") is not None
                        and 0 < (IK.utc(r["kickoff_utc"]) - now).total_seconds() / 3600 <= YAKIN_H})
        self.root.mkdir(parents=True, exist_ok=True)
        bugun = _gun_yolu(self.root, gun(now))
        kb = round(bugun.stat().st_size / 1024) if bugun.exists() else 0
        text = json.dumps({"son_tur_utc": IK.iso(now), "mac": mac, "yakin": yakin, "bugun_kb": kb},
                          ensure_ascii=False)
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
        if vals and len(vals) == len(keys) and all(vals):
            out.update({k: float(v) for k, v in zip(keys, vals)})
    return out


def adil(r: Mapping[str, Any]) -> dict[str, float]:
    """Nesine marjı power devig ile atılmış olasılıklar (grup grup)."""
    m = piyasa(r)
    out: dict[str, float] = {}
    for prefix in (("MS ",), ("2.5 ",), ("İY 1", "İY X", "İY 2"), ("İY/MS ",)):
        keys = [k for k in m if k.startswith(prefix)]
        if keys and (p := IK.devig_power([m[k] for k in keys])):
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

        r = {"t": n.get("kayit_utc"), "kod": n.get("nesine_kod"), "id": n.get("id"), "ko": n.get("kickoff_utc"),
             "x12": grp(("MS 1", "MS X", "MS 2")), "ou25": grp(("2.5 Üst", "2.5 Alt")),
             "iy": grp(("İY 1", "İY X", "İY 2")), "iyms": grp(tuple(f"İY/MS {k}" for k in HTFT_ORDER)),
             "kaynak": "saatlik"}
        if r["t"] and r["ko"]:
            out.append({k: v for k, v in r.items() if v is not None})
    return out


def kapanis(rows: Iterable[Mapping[str, Any]]) -> tuple[dict[Any, dict], dict[Any, dict]]:
    """Maç başına başlamadan önceki son Nesine satırı: (koda göre, ileri kayıt kimliğine göre).

    Satırlar yalnız oran değişince yazıldığından son satırın oranları başlama anına kadar geçerlidir. Her grup
    (MS, 2,5, İY, İY/MS) kendi son değeriyle birleştirilir: son satırda olmayan grup önceki satırdan gelir. Tüm
    pazarlar (``p``) değişiklikler üst üste konarak birleştirilir (``adlandir`` ile okunur)."""
    by_kod: dict[Any, dict] = {}
    by_id: dict[Any, dict] = {}
    for r in sorted(rows, key=lambda x: str(x.get("t") or "")):
        try:
            if IK.utc(r["t"]) >= IK.utc(r["ko"]):
                continue
        except (KeyError, TypeError, ValueError):
            continue
        for key, idx in ((r.get("kod"), by_kod), (r.get("id"), by_id)):
            if key is None:
                continue
            cur = idx.setdefault(key, {})
            cur.update({k: v for k, v in r.items() if v is not None and k != "p"})
            if r.get("p"):
                cur["p"] = _birlestir(dict(cur.get("p") or {}), r["p"])
    return by_kod, by_id


def bulten(root: Path | str, now: dt.datetime, max_yas_dk: float = UYARI_YAS_DK) -> list[dict[str, Any]] | None:
    """Son turun durumu (``nesine_deger.parse_prebulten`` biçiminde) ya da kayıt eski/yoksa ``None``.

    Yalnız son turda başlamasına ``YAKIN_H`` saatten az kalan ve henüz başlamamış maçlar döner."""
    d = durum_oku(root)
    try:
        age = (now - IK.utc(d["son_tur_utc"])).total_seconds() / 60
    except (KeyError, TypeError, ValueError):
        return None
    if not -5 <= age <= max_yas_dk:
        return None
    yakin = set(d.get("yakin") or [])
    son, _ = kapanis(r for r in oku(root, gun(now - dt.timedelta(days=9))) if r.get("kod") in yakin)
    out = []
    for kod, r in son.items():
        try:
            if IK.utc(r["ko"]) <= now:
                continue
        except (KeyError, TypeError, ValueError):
            continue
        m = piyasa(r)
        odds = {k.replace("2.5", "2,5"): v for k, v in m.items() if k.startswith(("MS ", "2.5 "))}
        if not odds:
            continue
        row = {"code": kod, "home": r.get("home"), "away": r.get("away"), "league": r.get("lig"),
               "kickoff_utc": r["ko"], "odds": odds}
        yari = {k: v for k, v in m.items() if k.startswith("İY")}
        if yari:
            row["yari_odds"] = yari
        out.append(row)
    return out
