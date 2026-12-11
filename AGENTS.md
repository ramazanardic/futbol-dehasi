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

## Maç incelemesi istendiğinde: tüm sakat ve cezalılar

Kullanıcı maç incelemesi/tahmini istediğinde analizden ÖNCE sakat ve cezalı listesi tazelenir (GitHub'daki `sakatlar` işi Firecrawl kredisine bağlıdır ve geç çalışabilir; bu adım ona güvenmez):

1. `python scripts/sakat_cek.py --plan` → bugün gereken Transfermarkt sayfaları (dosya adı + URL). Son 8 saatte çekilmiş ligler listede yoktur.
2. Her URL'yi oturumun Firecrawl bağlayıcısıyla çek (`firecrawl_scrape`, `formats: ["rawHtml"]`, `proxy: "auto"`, `maxAge: 21600000`) ve sonucu bir geçici klasöre `<dosya adı>.json` olarak kaydet.
3. `python scripts/sakat_cek.py --html-dir <klasör>` → `data/sakatlar/<lig>.json`. Ardından `--plan`'ı tekrar çalıştır: kadro sayfaları (oyuncu önemi: GK1/golcü/CORE) lig dosyalarından sonra belirlenir; onları da çekip aynı komutla içe aktar.
4. Bu ligler dışındaki takımlar (ör. Avrupa kupalarında başka liglerden rakipler) için web'de güncel takım haberlerini ara; her sakat/cezalıyı kaynak ve zamanla yaz, bulunamayanı "bilinmiyor" bırak, asla uydurma.
5. Analizde her maç için iki takımın eksiklerini (önemiyle) göster; `data/sakatlar` değişikliklerini commit et.
