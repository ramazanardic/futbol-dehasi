# QuantFoot Pro — Kullanım Rehberi

Bu rehber, **Futbol Dehası (QuantFoot Pro)** deposundaki güncel komutları, web terminalini, veri kaynaklarını ve test/CI iş akışlarını özetler. Model matematiği için [MIMARI_VE_MODELLER.md](MIMARI_VE_MODELLER.md), pazar tanımları için [markets.md](markets.md) belgelerine bakabilirsiniz.

---

## 1. Hızlı Başlangıç

```bash
# Node bağımlılıkları (web paneli + JS testleri)
npm install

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

### Canlı Global Fikstür & Oran Anlığı (`scripts/fetch_global_odds.py`)
```bash
# Dry-run özeti
PYTHONPATH=src python3 scripts/fetch_global_odds.py --dry-run

# data/global_odds/latest/ güncellemesi
PYTHONPATH=src python3 scripts/fetch_global_odds.py
```

---

## 3. Web Terminali ve REST API (`server.js`, `terminal/`)

```bash
npm start
# http://localhost:3000/           -> Arşiv panosu
# http://localhost:3000/terminal/  -> QuantFoot Pro Web Terminali
```

- **Maç bülteni sekmesi:** *"Bugünün canlı maçlarını yükle"* butonu `GET /api/live-fixtures` üzerinden 11 majör ligin gerçek maçlarını ve Pro ensemble tahminlerini yükler.
- **Pro Tahmin sekmesi:** `POST /api/predict` üzerinden Dixon-Coles, Bivariate Poisson, ClubElo ve keskin piyasa (Power Devig) karşılaştırmasını, beklenen puanı (`xPTS`), Asya handikaplarını ve 0–4×0–4 skor ısı haritasını canlı olarak hesaplar.
- **AI Arena sekmesi:** `degerlendirme/` altındaki geçmiş günlük değerlendirme karnelerini karşılaştırır.

---

## 4. Testler ve GitHub Actions

```bash
# Tüm bağımlılıksız Python + JavaScript testleri
make test

# Yalnız JavaScript testleri
npm test

# Yalnız Python yeni motor + güvenlik denetim testleri
make test-py
```

### Otomatik GitHub İş Akışları (`.github/workflows/`)
- **`ci-tests.yml`:** Her push ve PR’da `pytest` ve `npm test` çalıştırır.
- **`global-odds.yml`:** Planlı olarak `scripts/fetch_global_odds.py` ve `scripts/elo_gorus.py` ile `data/global_odds/latest/` anlıklarını günceller.
- **`sakatlar.yml`:** `scripts/sakat_cek.py` ile sakatlık/kadro JSON kayıtlarını günceller.
