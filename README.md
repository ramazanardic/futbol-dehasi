# Futbol Dehası (QuantFoot Pro)

Büro ve kupon kurallarından tamamen bağımsız, saf olasılık odaklı futbol karşılaşması tahmin motoru.

## Temel Mimari
- **Hibrit Gol + xG Dixon-Coles (`src/quantfoot/models/xg_dixon_coles.py`):** Zaman sönümlemeli (`exp(-xi * gün)`), gol ve penaltısız xG karışımlı, yüksek skor uç değerlerini törpüleyen, küçük örneklemde Bayes büzmeli ve yeni yükselen takım öncüllü skor matrisi motoru.
- **Karlis-Ntzoufras Bivariate Poisson (`src/quantfoot/models/bivariate_poisson.py`):** Paylaşılan maç temposu kovaryansı (`lambda3`) ve çapraz şişirme ile yüksek tempolu/açık maçlarda doğru skor ve beklenen puan (`xPTS`) dağılımı.
- **Constantinou-Fenton Pi-Ratings (`src/quantfoot/models/pi_ratings.py`):** Her takım için ayrı Ev ve Deplasman reytingi, logaritmik fark törpüsü ve çapraz saha yayılımı.
- **Şut Geometrisi xG, İlk 11 / Eksik Etkisi ve Açık Veri (`src/quantfoot/data/shot_xg_lineup.py`):** StatsBomb (120×80), Understat (0–1), ESPN maç özeti ve ClubElo günlük CSV için açık veri adaptörleri; şut uzaklığı/açısına dayalı xG hesaplayıcı ve eksik/rotasyon/dinlenme günü xG çarpanı.
- **Çoklu Model Log-Havuzu Füzyonu, Kalibrasyon ve Belirsizlik (`src/quantfoot/models/probability_fusion.py`):** Power marj arındırma, temel ensemble + Pi-Ratings + ClubElo + keskin global piyasa Logarithmic Opinion Pool füzyonu, örneklem dışı Sıcaklık / Beta kalibrasyonu, RPS / Log-Loss / Brier / ECE metrikleri ve Shannon entropi tabanlı güven profili.
- **Kronolojik Walk-Forward Kıyaslama (`src/quantfoot/evaluation/walk_forward.py`, `scripts/backtest_karsilastir.py`):** Gelecek verisi sızdırmadan tüm modelleri RPS, Log-Loss, Brier ve ECE üzerinde karşılaştırır.
- **Canlı Fikstürler, Open-Matchday (100+ Lig) & Web Terminali (`src/quantfoot/data/live_fixtures.py`, `src/quantfoot/data/open_matchday.py`, `src/quantfoot/predictor.py`, `server.js`, `terminal/`):** 11 majör lig canlı ESPN bülteni + `oladeeayo/open-matchday` 100+ lig günlük CSV (sonuçlar, şut tabanlı proxy xG, 20 büro konsensüs oranları, açılış–güncel steam hareketi, korner ve kart beklentileri) ile tam sezon DC + Bivariate Poisson + Pi-Ratings eğitimi ve tahmini.

## Belgeler
- [Kullanım Rehberi](docs/REHBER.md)
- [Mimari ve Matematiksel Modeller](docs/MIMARI_VE_MODELLER.md)
- [Pazar Tanımları](docs/markets.md)

## Hızlı Kullanım
```bash
# Tek maç Pro tahmini (CLI)
PYTHONPATH=src python3 scripts/mac_tahmin.py \
  --home "Arsenal" --away "Chelsea" --league "Premier League" \
  --home-xg 1.85 --away-xg 1.05 \
  --home-elo 1980 --away-elo 1860 \
  --sharp-1x2 1.72 3.85 4.90 --sharp-ou25 1.82 2.02

# Open-Matchday 100+ ligden birini eğit & gelecek fikstürleri tahmin et (ör. Süper Lig)
make open-matchday LEAGUE=TUR_1_super-lig

# Gerçek sezon verisi üzerinde kronolojik walk-forward backtest (ör. Premier League)
make open-matchday-backtest LEAGUE=ENG_1_premier-league

# Web Terminali & REST API (http://localhost:3000/terminal/)
npm start

# Tüm testler
make test
```

## Veri ve Açık Kaynak Ekosistemi
- `data/arsiv/maclar.csv.gz` (655 bin+ kulüp maçı arşivi), `data/international_results.csv`, `data/global_odds/latest/` (keskin piyasa anlıkları), `data/sakatlar/` (lig sakatlık ve kadro verileri).
- İsteğe bağlı açık veri kütüphaneleri: `pip install -e ".[opendata]"` (`penaltyblog`, `soccerdata`, `statsbombpy`, `understatapi`).
