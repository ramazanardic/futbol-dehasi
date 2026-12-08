# Futbol Dehası (QuantFoot Pro)

Büro/bahisçi ve kupon kurallarından tamamen bağımsız, saf olasılık odaklı futbol karşılaşması tahmin motoru.

Temel mimari:
- Hibrit Gol + xG zaman sönümlemeli Dixon-Coles (`src/quantfoot/models/xg_dixon_coles.py`)
- Karlis-Ntzoufras çapraz şişirmeli Bivariate Poisson (`src/quantfoot/models/bivariate_poisson.py`)
- Constantinou-Fenton Ev/Deplasman Pi-Ratings (`src/quantfoot/models/pi_ratings.py`)
- Şut geometrisi xG + ilk 11/eksik-yorgunluk katmanı (`src/quantfoot/data/shot_xg_lineup.py`)
- Power devig + Logaritmik Görüş Havuzu füzyonu, Sıcaklık/Beta kalibrasyonu ve entropi güven profili (`src/quantfoot/models/probability_fusion.py`)
- Kronolojik walk-forward kıyaslama (`src/quantfoot/evaluation/walk_forward.py`), canlı global fikstürler (`src/quantfoot/data/live_fixtures.py`) ve 100+ lig Open-Matchday adaptörü (`src/quantfoot/data/open_matchday.py`)

Ayrıntılı belgeler: [docs/REHBER.md](docs/REHBER.md) · [docs/MIMARI_VE_MODELLER.md](docs/MIMARI_VE_MODELLER.md).
