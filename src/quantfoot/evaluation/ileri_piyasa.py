"""İleri defterdeki tek satırdan motor–Nesine kıyası; tahmin veya seçim üretmez."""

from __future__ import annotations

import math
from collections.abc import Mapping
from datetime import timedelta

from quantfoot.evaluation import ileri_kayit as IK
from quantfoot.markets.selection_policy import sharp_age_ok

MARKETS = {
    "MS": ("MS 1", "MS X", "MS 2"),
    "1.5": ("1.5 Üst", "1.5 Alt"),
    "2.5": ("2.5 Üst", "2.5 Alt"),
    "3.5": ("3.5 Üst", "3.5 Alt"),
    "4.5": ("4.5 Üst", "4.5 Alt"),
    "KG": ("KG Var", "KG Yok"),
    "İY": ("İY 1", "İY X", "İY 2"),
    "2Y": ("2Y 1", "2Y X", "2Y 2"),
    "İY/MS": tuple(f"İY/MS {k}" for k in IK.HTFT),
    "İY 1.5": ("İY 1.5 Üst", "İY 1.5 Alt"),
    "2Y 1.5": ("2Y 1.5 Üst", "2Y 1.5 Alt"),
    "Ev 1.5": ("Ev 1.5 Üst", "Ev 1.5 Alt"),
    "Dep 1.5": ("Dep 1.5 Üst", "Dep 1.5 Alt"),
    "İY KG": ("İY KG Var", "İY KG Yok"),
    "2Y KG": ("2Y KG Var", "2Y KG Yok"),
    "Gol Aralığı": ("0-1 Gol", "2-3 Gol", "4-5 Gol", "6+ Gol"),
    "En Çok Gol Yarı": ("En Çok Gol 1Y", "En Çok Gol Eşit", "En Çok Gol 2Y"),
    "MS & 2.5": ("MS 1 + 2.5 Alt", "MS X + 2.5 Alt", "MS 2 + 2.5 Alt",
                 "MS 1 + 2.5 Üst", "MS X + 2.5 Üst", "MS 2 + 2.5 Üst"),
    "MS & KG": ("MS 1 + KG Var", "MS X + KG Var", "MS 2 + KG Var",
                "MS 1 + KG Yok", "MS X + KG Yok", "MS 2 + KG Yok"),
    "2.5 & KG": ("2.5 Alt + KG Var", "2.5 Üst + KG Var", "2.5 Alt + KG Yok", "2.5 Üst + KG Yok"),
    "Hnd(-1)": ("Hnd(-1) 1", "Hnd(-1) X", "Hnd(-1) 2"),
    "Hnd(+1)": ("Hnd(+1) 1", "Hnd(+1) X", "Hnd(+1) 2"),
}


def _values(row, field, keys, *, min_value, max_value):
    raw = row.get(field)
    if not isinstance(raw, Mapping):
        return None
    try:
        values = [float(raw[k]) for k in keys]
    except (KeyError, TypeError, ValueError, OverflowError):
        return None
    return values if all(math.isfinite(v) and min_value <= v <= max_value for v in values) else None


_STATUS_LABELS = {"2.5": "2,5 Alt/Üst"}


def offered_odds(row, market, keys):
    """Take the same offered market's complete vector; never use model fair odds."""
    statuses = row.get("pazar_durum")
    if row.get("fiyat_eski"):
        return None
    if isinstance(statuses, Mapping):
        label = _STATUS_LABELS.get(market, market)
        if label in statuses and statuses[label] != "açık":
            return None
    return _values(row, "oranlar", keys, min_value=1.00001, max_value=math.inf)


def verified_at(row):
    """Geçerli maç önü gözlem saati ya da None; kapanış veya açılış varsayılmaz."""
    try:
        ko = IK.utc(row["kickoff_utc"])
        if any(IK.utc(row[key]) != ko for key in ("bulten_kickoff_utc", "model_kickoff_utc") if key in row):
            return None
        stamp = IK.utc(row["kiyas_utc"])
        if "kayit_utc" in row and stamp > IK.utc(row["kayit_utc"]):
            return None
        ref = IK.utc(row["model_fiyat_utc"])
        board = IK.utc(row["bulten_gozlem_utc"])
        same_window = (stamp < ko and timedelta(0) <= stamp - ref and sharp_age_ok(stamp - ref)
                       and timedelta(0) <= stamp - board <= timedelta(minutes=5))
        if same_window and (not row.get("model_ou25_kullanildi")
                            or (timedelta(0) <= stamp - IK.utc(row["model_ou25_utc"])
                                and sharp_age_ok(stamp - IK.utc(row["model_ou25_utc"])))):
            return stamp
    except (KeyError, TypeError, ValueError):
        pass
    return None


def summarize(snapshots, outcomes):
    results = {}
    for r in outcomes:
        if "id" not in r or not r.get("ft"):
            continue
        g = (r.get("kickoff_utc"), r["ft"], r.get("ht"))
        if r["id"] not in results:
            results[r["id"]] = g
        elif results[r["id"]] != g:
            results[r["id"]] = None  # çelişkili sonuç: hiç puanlama
    first = {}
    for row in snapshots:
        mid = row.get("id")
        if not (result := results.get(mid)):
            continue
        started, ft, ht = result
        try:
            ko = IK.utc(row["kickoff_utc"])
            if ko != IK.utc(started):
                continue
            stamp = IK.utc(row["kayit_utc"])
            if stamp >= ko:
                continue
            cohort = "eski"
            if any(k in row for k in ("kiyas_utc", "model_fiyat_utc", "bulten_gozlem_utc")):
                if not (observed := verified_at(row)) or observed > stamp:
                    continue
                stamp = observed
                cohort = "dogrulanmis"
        except (KeyError, TypeError, ValueError):
            continue

        for market, keys in MARKETS.items():
            try:
                k = IK._index(keys, ft, ht)
            except (TypeError, ValueError, IndexError):
                continue
            if k is None:
                continue
            p = _values(row, "motor_p", keys, min_value=0, max_value=1)
            odds = offered_odds(row, market, keys)
            if not p or abs(sum(p) - 1) > 0.005 or not odds or not (q := IK.devig_power(odds)):
                continue
            key = (mid, market, cohort)
            if key not in first or first[key][0] > stamp:
                first[key] = (stamp, [x / sum(p) for x in p], q, k)

    out = {}
    for market in MARKETS:
        out[market] = {}
        for cohort in ("dogrulanmis", "eski"):
            motor, market_score = IK.Score(), IK.Score()
            bands = [{"n": 0, "dogru": 0, "p_toplam": 0.0} for _ in range(10)]
            for (_mid, kind, sample), (_stamp, p, q, k) in first.items():
                if kind != market or sample != cohort:
                    continue
                motor.add(p, k)
                market_score.add(q, k)
                winner = max(range(len(p)), key=p.__getitem__)
                band = bands[min(9, int(p[winner] * 10))]
                band["n"] += 1
                band["dogru"] += int(winner == k)
                band["p_toplam"] += p[winner]
            out[market][cohort] = {"motor": motor.row(), "nesine": market_score.row(), "bantlar": bands}
    return out


def render(snapshots, outcomes):
    data = summarize(snapshots, outcomes)
    lines = [
        "# Motor ve Nesine: aynı maç, aynı kayıt", "",
        "Her pazar ve dönem için bir maç bir kez, ilk tam uygun satırla sayılır. Motor olasılıkları ve "
        "Nesine oranları aynı kayıt satırından alınır. Oranların marjı Power yöntemiyle arındırılır. "
        "İsabet en yüksek olasılıklı seçimin tutma oranıdır; log-loss ve Brier'da düşük değer daha iyi.", "",
        "Zamanı doğrulanmış bölümde motorun kullandığı MS ve varsa 2.5 girdi fiyatı en fazla 2 saat, Nesine bülteni en fazla "
        "5 dakika eski olabilir. Eski kayıtlarda girdi saati kanıtlanmadığı için ayrıca gösterilir. "
        "Kıyas motorun piyasa bilgisi kullandığını değiştirmez; bağımsız tahmin veya getiri kanıtı değildir.", "",
        "2Y, sadece ikinci yarıda atılan gollere göredir. Tam 2Y (1X2) oranı yoksa kıyas yapılmaz; "
        "motorun tek başına ölçümü [GENEL.md](GENEL.md) dosyasındadır.", "",
    ]
    for cohort, title in (("dogrulanmis", "Zamanı doğrulanmış maç önü kayıtları"),
                          ("eski", "Ön inceleme: kaynak zamanı eksik eski kayıtlar")):
        lines += [f"## {title}", "",
                  "| Pazar | Ortak maç | İsabet: motor / piyasa | Log-loss: motor / piyasa | Brier: motor / piyasa |",
                  "|---|---:|---:|---:|---:|"]
        for market, cohorts in data.items():
            d = cohorts[cohort]
            m, q = d["motor"], d["nesine"]
            if not m["n"]:
                lines.append(f"| {market} | 0 | — | — | — |")
                continue
            lines.append(f"| {market} | {m['n']} | {m['isabet']:.1%} / {q['isabet']:.1%} | "
                         f"{m['logloss']:.4f} / {q['logloss']:.4f} | {m['brier']:.4f} / {q['brier']:.4f} |")
        lines.append("")
    lines += ["## Doğrulanmış kayıtlarda motor güveni", "",
              "Küçük gruplarda oran oynaktır; bu tablo gelecekte aynı sonucu garanti etmez.", "",
              "| Pazar | Güven bandı | Maç | Ortalama tahmin | Gerçek isabet |", "|---|---|---:|---:|---:|"]
    for market, cohorts in data.items():
        for i, band in enumerate(cohorts["dogrulanmis"]["bantlar"]):
            n = band["n"]
            if n:
                lines.append(f"| {market} | %{i * 10}–{(i + 1) * 10} | {n} | "
                             f"{band['p_toplam'] / n:.1%} | {band['dogru'] / n:.1%} |")
    return "\n".join(lines) + "\n"
