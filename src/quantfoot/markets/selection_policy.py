"""Sistemin tek kural dosyası.

17 Ara 2026: kullanıcının isteğiyle bütün seçim, eleme, onay ve miktar kuralları kaldırıldı; kurallar sıfırdan
yeniden yazılacak. Aşağıdaki her ayar şu an **nötr**dür, yani hiçbir seçimi elemez ve hiçbir olasılığı değiştirmez:

* asgari oran yok (yalnız teknik şart: oran sonlu ve 1'den büyük),
* "değerli" yalnız matematiksel tanımdır: olasılık × oran > 1 (beklenen değer pozitif); ek avantaj eşiği yok,
* avantaj üst sınırı, keskin fiyat yaşı sınırı ve marj (kitap toplamı) aralığı yok,
* yasaklı pazar yok,
* bahis miktarı ham (tam) Kelly payıdır; kesir, tavan ve yuvarlama yok.

Tek kalıcı kural kadın futbolunun dışlanmasıdır ve ``quantfoot.data.fixture_scope`` içindedir; buraya bağlı değildir.
Yeni kurallar yazılırken yalnız bu dosyadaki değerler değiştirilir; kodun geri kalanı buradan okur.
"""
import math
from collections.abc import Iterable

# Seçim
MIN_ODDS = 1.0            # asgari oran yok; oran > 1 teknik şarttır
MIN_EDGE = 0.0            # tam maç: yalnız pozitif beklenen değer
HALF_MIN_EDGE = 0.0       # devre pazarları: tam maçla aynı, ayrı eşik yok
MAX_EDGE = math.inf       # üst sınır yok
MAX_SHARP_AGE_H = math.inf  # keskin fiyat yaşı sınırı yok (yaş raporda gösterilir)

# Veri bütünlüğü (seçim kuralı değil): keskin kitapta ters oran toplamı bu aralığın dışındaysa fiyat bozuktur
# (yanlış eşleşmiş sonuç, kapalı seçeneğe yazılan 1,01 gibi). Motorlara bozuk girdi gitmesin diye korunur.
MIN_BOOK_TOTAL = 0.97
MAX_BOOK_TOTAL = 1.12

# Bahis miktarı (ham Kelly)
KELLY_KATSAYI = 1.0
SECIM_TAVAN = math.inf
MAC_TAVAN = math.inf
GUN_TAVAN = math.inf
MIKTAR_ADIM = 0.0         # yuvarlama yok

# Listeler
ORTAK_MIN_OLASILIK = 0.0  # iki motorun ortak listesinde olasılık alt sınırı yok
LISTE_LIMIT = None        # liste uzunluğu sınırı yok (None = hepsi)

# Lig karnesi: True olursa karnenin "dislanan" listesindeki ligler değer listesinden çıkarılır
LIG_DISLAMA = False


def valid_market_odds(odds: Iterable[float], size: int | None = None) -> bool:
    """Teknik geçerlilik: istenen sayıda, sonlu ve 1'den büyük oran (+ ayarlıysa kitap toplamı aralığı)."""
    try:
        values = [float(o) for o in odds]
    except (TypeError, ValueError, OverflowError):
        return False
    return (len(values) >= 2 and (size is None or len(values) == size)
            and all(math.isfinite(v) and v > 1.0 for v in values)
            and MIN_BOOK_TOTAL <= sum(1.0 / v for v in values) <= MAX_BOOK_TOTAL)


def disallowed_market(market: str) -> bool:
    """Yasaklı pazar yok."""
    return False


def market_min_edge(market: str) -> float:
    """Pazarın avantaj eşiği; şu an tüm pazarlarda aynı (nötr)."""
    return MIN_EDGE


def value_threshold(market: str, *, minimum: float = MIN_EDGE) -> float:
    """Çağıranın verdiği alt sınır ile pazar eşiğinin büyüğü."""
    return max(market_min_edge(market), minimum)


def limit(items: list, n: int | None = LISTE_LIMIT) -> list:
    """Liste sınırı (None = sınırsız)."""
    return list(items) if n is None else list(items)[:n]


def sharp_age_ok(age, max_hours: float = MAX_SHARP_AGE_H) -> bool:
    """Keskin fiyat yaşı (``timedelta`` ya da saat) sınır içinde mi; sınır yoksa her yaş geçer."""
    hours = age.total_seconds() / 3600 if hasattr(age, "total_seconds") else float(age)
    return not math.isfinite(max_hours) or hours <= max_hours
