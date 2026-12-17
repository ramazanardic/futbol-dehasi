# QuantFoot Pro — Kullanım Rehberi

> **Not (17 Aralık 2026):** Kadın futbolu dışlaması dışındaki seçim kuralları (1,25 oran alt sınırı, %4/%5 eşik, 2 saat fiyat yaşı, Çifte Şans/Tek-Çift yasağı, Pas, çeyrek Kelly ve tavanlar) kaldırıldı. Bu belgede geçen kurallar geçmiş kayıttır; güncel değerler [`selection_policy.py`](../src/quantfoot/markets/selection_policy.py) dosyasındadır (şu an nötr).

Bu rehber, **Futbol Dehası (QuantFoot Pro)** deposundaki güncel komutları, veri kaynaklarını ve test/CI iş akışlarını özetler. Model matematiği için [MIMARI_VE_MODELLER.md](MIMARI_VE_MODELLER.md), pazar tanımları için [markets.md](markets.md) belgelerine bakabilirsiniz.

---

## 1. Hızlı Başlangıç

```bash
# Python çekirdek kurulumu (opsiyonel açık veri paketleriyle)
pip install -e ".[opendata]"
```

---

## 2. Komut Satırı (CLI) Kullanımı

### Tek Maç Pro Tahmini (`scripts/mac_tahmin.py`)
```bash
PYTHONPATH=src python3 scripts/mac_tahmin.py \
  --home "Arsenal" --away "Chelsea" --league "Premier League" \
  --home-xg 1.85 --away-xg 1.05 \
  --home-elo 1980 --away-elo 1860 \
  --sharp-1x2 1.72 3.85 4.90 --sharp-ou25 1.82 2.02
```
JSON çıktısı için `--json` bayrağı eklenebilir.

### Walk-Forward Model Kıyaslama (`scripts/backtest_karsilastir.py`)
```bash
# Örnek sentetik sezon kıyaslaması (bağımlılıksız)
PYTHONPATH=src python3 scripts/backtest_karsilastir.py

# Kendi CSV maç geçmişinle (sütunlar: date,home,away,home_goals,away_goals[,home_xg,away_xg])
PYTHONPATH=src python3 scripts/backtest_karsilastir.py --csv yol/maclar.csv --min-train 40
```

### Open-Matchday 100+ Lig Eğitim, Tahmin ve Gerçek Backtest (`scripts/open_matchday_tahmin.py`)
```bash
# Mevcut 100+ ligi listele
PYTHONPATH=src python3 scripts/open_matchday_tahmin.py --list-leagues

# Seçilen ligde tüm sezonla DC + Bivariate Poisson + Pi-Ratings eğit ve gelecek maçları tahmin et
PYTHONPATH=src python3 scripts/open_matchday_tahmin.py --league TUR_1_super-lig --limit 10

# Gerçek sezon sonuçlarında sızıntısız kronolojik walk-forward kıyaslama çalıştır
PYTHONPATH=src python3 scripts/open_matchday_tahmin.py --league ENG_1_premier-league --backtest
```

### Canlı Global Fikstür & Oran Anlığı (`scripts/fetch_global_odds.py`)
```bash
# data/global_odds/latest/ tam güncellemesi
PYTHONPATH=src python3 scripts/fetch_global_odds.py

# Yalnız önümüzdeki 8 saatin maçları için hafif fiyat tazeleme
PYTHONPATH=src python3 scripts/fetch_global_odds.py --light 8
```

---

## 3. Testler ve GitHub Actions

```bash
# Tüm Python testleri
make test

# Yalnız Python yeni motor + güvenlik denetim testleri
make test-py
```

### Otomatik GitHub İş Akışları (`.github/workflows/`)
- **`ci-tests.yml`:** Her push ve PR’da `pytest` çalıştırır.
- **`global-odds.yml`:** Planlı olarak `scripts/fetch_global_odds.py` ile `data/global_odds/latest/` anlıklarını, `scripts/elo_yerel_guncelle.py` ile yerel Elo'yu günceller.
