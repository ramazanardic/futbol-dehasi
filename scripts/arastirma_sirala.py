"""Araştırılmış maçlarda fiyat temelli, yeniden üretilebilir üç sıralama."""
import argparse
from datetime import datetime
import json
from math import isfinite
from pathlib import Path
from statistics import median
import sys
from zoneinfo import ZoneInfo

from scipy.special import gammaincinv

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from quantfoot.data.fixture_scope import excluded
from quantfoot.evaluation.nesine_kayit import oku

TSI = ZoneInfo("Europe/Istanbul")
DRAW, GOALS, FIRST = "MS X", "Toplam gol", "İY 1.5 Üst"
# Nesine özel pazarlarında sıra Alt, Üst. Ana ou25 alanında sıra ters.
KEYS = {"1": DRAW, "12|2.5": 3, "13|3.5": 4, "155|3.5": 4, "155|4.5": 5,
        "581|4.5": 5, "14|1.5": FIRST, "70|1.5": FIRST}


def local(value):
    dt = datetime.fromisoformat(value)
    if dt.tzinfo is None:
        raise ValueError("Saat dilimi gerekli")
    return dt.astimezone(TSI)


def fair(prices, size):
    if not isinstance(prices, (tuple, list)) or len(prices) != size:
        return None
    if not all(type(p) in (int, float) and isfinite(p) and p > 1 for p in prices):
        return None
    return (1 / prices[1]) / sum(1 / p for p in prices)


def rank(matches, rows, now):
    """Yalnız teyitli bülten kodu + gün/saat. Metin ve seri bilgileri puana girmez."""
    now = local(now.isoformat())
    known = {str(m["nesine_kod"]): m for m in matches if m["durum"] == "Programda"}
    books = {}
    parsed = []
    for row in rows:
        if str(row.get("kod")) not in known:
            continue
        try:
            parsed.append((local(row["t"]), local(row["ko"]), row))
        except (TypeError, KeyError, ValueError):
            continue
    for stamp, ko, row in sorted(parsed, key=lambda record: record[0]):
        code = str(row.get("kod"))
        if code not in known or stamp > now:
            continue
        match = known[code]
        if (excluded(row) or not all(row.get(k) for k in ("home", "away", "lig"))
                or not now < ko or ko.date() != now.date() or ko.strftime("%H:%M") != match["saat_tsi"]
                or match["mac"] != f"{row['home']} – {row['away']}" or match["lig"] != row["lig"]):
            books.pop(code, None)
            continue
        book = books.setdefault(code, {})
        for key, val in (row.get("p") or {}).items():
            if key in KEYS:
                book[KEYS[key]] = (val, stamp)
        for key, field in ((DRAW, "x12"), (3, "ou25")):
            if not any(KEYS.get(k) == key for k in (row.get("p") or {})):
                v = row.get(field)
                if key == 3 and isinstance(v, list):
                    v = v[::-1]
                if key not in book or book[key][0] != v:
                    book[key] = (v, stamp)
    result = {k: [] for k in (DRAW, GOALS, FIRST)}
    for code, book in books.items():
        match = known[code]
        estimates, evidence = [], []
        for key, (prices, stamp) in book.items():
            p = fair(prices, 3 if key == DRAW else 2)
            if p is None:
                continue
            when = stamp.strftime("%d.%m %H:%M")
            if isinstance(key, int):
                estimates.append(float(gammaincinv(key, p)))
                evidence.append(f"{key - 0.5:g} Üst {prices[1]:.2f} ({when})")
            else:
                result[key].append((p, match["saat_tsi"], match["mac"], code, f"{prices[1]:.2f} ({when})"))
        if estimates:
            result[GOALS].append((median(estimates), match["saat_tsi"], match["mac"], code,
                                  " · ".join(sorted(evidence))))
    return {k: sorted(items, key=lambda item: (-item[0], item[1], item[3])) for k, items in result.items()}


def render(data, now):
    lines = [f"# Piyasa sıralaması • {now:%d.%m.%Y %H:%M} TSİ", "",
             "Yalnızca araştırma dosyasında programda görünen ve saati eşleşen maçlar dahil. "
             "Fiyatlar son arşiv gözlemleridir. Canlı işlem teyidi yoktur. "
             "MS X ve İY 1.5 Üst yüzdeleri ters oranların toplamına göre normalize edildi. "
             "Toplam gol, mevcut 2.5, 3.5 ve 4.5 çizgilerinin ima ettiği Poisson ortalamalarının medyanıdır. "
             "Ölçülmüş xG veya motor onayı anlamına gelmez. Son maçlar sıralama puanını değiştirmez.", ""]
    for market, items in data.items():
        lines.extend([f"## {market} • {len(items)} maç", "",
                      "| Sıra | TSİ | Maç | Kod | Tahmin | Oran ve son gözlem (TSİ) |",
                      "|---:|---|---|---|---:|---|"])
        for i, (score, time, name, code, evidence) in enumerate(items, 1):
            value = f"{score:.2f} gol" if market == GOALS else f"%{score * 100:.2f}"
            lines.append(f"| {i} | {time} | {name} | {code} | {value} | {evidence} |")
        lines.append("")
    return "\n".join(lines)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--an", required=True, help="Saat dilimli ISO 8601 kesim anı")
    args = parser.parse_args()
    now = local(args.an)
    path = ROOT / "reports" / "daily" / now.date().isoformat() / "maclar.json"
    report = json.loads(path.read_text(encoding="utf-8"))
    if local(report["kontrol"]) > now:
        parser.error("Araştırma bu kesim anından sonra hazırlanmış.")
    print(render(rank(report["maclar"], oku(), now), now))
