# QuantFoot Pro — Mimari ve Matematiksel Model Kılavuzu

Bu belge, **Futbol Dehası (QuantFoot Pro)** tahmin motorunun tüm istatistiksel modellerini, açık veri kaynaklarını, piyasa füzyonu / kalibrasyon katmanlarını ve değerlendirme metriklerini tek bir yerde belgeler. Sistem **tamamen büro ve kupon kuralı bağımsızdır**; tek amacı herhangi bir futbol karşılaşması için mümkün olan en kalibre olasılık dağılımını üretmektir.

---

## 1. Çoklu Model Mimarisi (5 Bağımsız Temel Motor)

### 1.1 Hibrit Gol + xG Zaman Sönümlemeli Dixon-Coles (`src/quantfoot/models/xg_dixon_coles.py`)
- **Hedef değişken:** Saf gol gürültüsünü bastırmak için gerçek goller ile penaltısız beklenen gol (xG) harmanlanır (`xg_weight = 0.60`, aşırı fark tavanı `goal_cap = 4.5`).
- **Zaman sönümlemesi:** Eski maçlar üstel olarak sönümlenir: $w_i = \exp(-\xi \cdot \Delta \text{gün}_i)$ ($\xi = 0.0018$).
- **Düşük skor korelasyonu ($\rho$):** $0\text{–}0, 1\text{–}0, 0\text{–}1, 1\text{–}1$ skorları Dixon-Coles $\tau(h,a;\lambda_h,\lambda_a,\rho)$ faktörü ile düzeltilir.
- **Bayes büzmesi & yeni yükselen öncülü:** Küçük örneklemli veya lige yeni çıkmış takımlar lig ortalamasına/öncüle doğru büzülür.

### 1.2 Karlis-Ntzoufras Çapraz Şişirmeli Bivariate Poisson (`src/quantfoot/models/bivariate_poisson.py`)
- Dixon-Coles yalnızca $0\text{–}0$ ve $1\text{–}1$ civarını düzeltirken, Bivariate Poisson paylaşılan bir maç temposu bileşeni $\lambda_3$ ile **tüm skorlar** arasında pozitif kovaryans kurar:
  $$H = U_1 + U_3,\quad A = U_2 + U_3,\quad \text{Cov}(H, A) = \lambda_3$$
- İsteğe bağlı çapraz şişirme (`diag_inflation`) ile $2\text{–}2, 3\text{–}3$ gibi açık maç beraberlikleri de doğru fiyatlanır.
- Her skor matrisinden **Beklenen Puan (xPTS)** hesaplanır: $\text{xPTS}_{\text{ev}} = 3 P(1) + P(X)$.

### 1.3 Dinamik Durum-Uzayı GAS-Poisson (Koopman & Lit 2019 — `src/quantfoot/models/dynamic_gas_poisson.py`)
- Statik/zaman-sönümlemeli pencere modellerinden farklı olarak her takımın hücum ($\alpha_{i,t}$) ve savunma ($\beta_{i,t}$) durumunu her maç sonrası **Poisson skor artığıyla** ($y - \lambda$) çevrimiçi olarak günceller:
  $$\alpha_{i,t+1} = \phi\,\alpha_{i,t} + \kappa\, s_t,\quad s_t = (y_t - \lambda_t) / \sqrt{\lambda_t}$$
- AR(1) ortalama-dönüşü ($\phi$) ve sezon arası boşluk sönümlemesiyle teknik direktör değişikliği, form patlaması veya çöküş gibi rejim kırılmalarını anında yakalar.

### 1.4 Constantinou-Fenton Ev/Deplasman Pi-Ratings (`src/quantfoot/models/pi_ratings.py`)
- Standart Elo’dan farklı olarak her takım için **ayrı Ev ($R_{i,H}$) ve Deplasman ($R_{i,A}$)** gücü tutar.
- Beklenen gol farkı $\psi(r) = \text{sign}(r)\cdot(10^{|r|/c}-1)$ ($c = 3$) ile hesaplanır; fark sürprizi logaritmik olarak törpülenir ($\log_{10}(1 + |e|)$) ve çapraz saha yayılımı ($\gamma = 0.70$) ile her iki reyting güncellenir.

### 1.5 Canlı ClubElo Köprüsü, Şut xG ve Yerel Sakatlık/Kadro Katmanı (`src/quantfoot/data/shot_xg_lineup.py`, `src/quantfoot/data/elo_context.py`)
- **Canlı ClubElo (`fetch_clubelo_ratings` & `resolve_clubelo_rating`):** Yalnızca `https://api.clubelo.com/<YYYY-MM-DD>` ucundan günlük ligler-arası reytingleri çeker; Türkçe/Avrupa takma ad çözümleyiciyle Şampiyonlar/Avrupa Ligi gibi çapraz lig eşleşmelerinde güçlü öncül sağlar.
- **Doğrulanmış Yerel Sakatlık & Cezalı Katmanı (`load_local_absences`):** `data/sakatlar/*.json` anlık kadro kayıtlarını mevki (`GK, CB, FB, DM, CM, AM, W, ST`) ve piyasa değeri ağırlığıyla `PlayerImpact` profiline dönüştürüp $[0.72, 1.28]$ aralığında sınırlı xG çarpanlarına çevirir.
- **Şut xG modeli (`compute_shot_xg`):** StatsBomb (`120×80`), Understat (`0–1`) ve normalize (`0–100`) koordinatlarından kale uzaklığı ve görünür kale açısıyla şut bazlı xG üretir.

---

## 2. Füzyon, Otomatik Örneklem-Dışı Kalibrasyon ve Belirsizlik (`src/quantfoot/models/probability_fusion.py`)

1. **Power Devig (`devig_power`):** Global keskin piyasa oranlarından ($o_1, o_X, o_2$) favori-sürpriz sapmasını (FLB) koruyarak $\sum (1/o_i)^k = 1$ denklemiyle marjı arındırır.
2. **Otomatik OOS Logaritmik Görüş Havuzu (`log_opinion_pool` + `learn_league_calibration`):** Her ligde kronolojik genişleyen pencere (walk-forward) artıklarından **sıfır sızıntıyla** optimal model ağırlıkları (`DC, BP, GAS, Pi`) ve **Sıcaklık Ölçekleme ($T$)** öğrenilir; ardından ClubElo ve 20 büro keskin piyasa dağılımlarıyla birleştirilir:
   $$P_{\text{fused}}(y) \propto \prod_m P_m(y)^{w_m},\quad \sum w_m = 1$$
3. **Örneklem Dışı Kalibrasyon:** Çok sınıflı 1X2 için **Sıcaklık Ölçekleme (`TemperatureCalibrator`)**, ikili pazarlar (Alt/Üst, KG) için **Beta Kalibrasyon (`BetaCalibrator`)**.
4. **Tahmin Güveni (`predictability_profile`):** Normalize Shannon Entropisi ($H / \ln 3$) ile model–piyasa Jensen-Shannon uyumunu birleştirerek her maçı `Yüksek Güven`, `Orta Güven` veya `Yüksek Belirsizlik` olarak sınıflandırır.

---

## 3. Kronolojik Walk-Forward Kıyaslama (`src/quantfoot/evaluation/walk_forward.py`)

Hiçbir gelecek verisi sızdırmadan genişleyen pencerede **Dixon-Coles**, **Bivariate Poisson**, **Dinamik GAS-Poisson**, **Pi-Ratings**, **Sabit Log-Pool Ensemble** ve **Otomatik Kalibreli Ensemble** modellerini 4 doğru skorlama kuralıyla ölçer:
- **RPS (Ranked Probability Score):** 1X2 sıralı sonuç yapısı için birincil metrik (düşük = daha iyi).
- **Log-Loss (Çapraz Entropi):** Aşırı özgüvenli yanlış tahminleri sert cezalandırır.
- **Brier Score & ECE:** Genel kalibrasyon ve olasılık kova sapması.

---

## 4. Birleşik Tahmin Hattı, Merkezi Konfigürasyon, Canlı Veri ve Web API

- **Merkezi Konfigürasyon (`src/quantfoot/config.py`):** Tüm 4 temel modelin (`DixonColesConfig`, `BivariatePoissonConfig`, `GASPoissonConfig`, `PiRatingsConfig`) ve kalibrasyon katmanının (`CalibrationConfig`) hiperparametreleri tek bir değiştirilemez `DEFAULT_CONFIG` kaynağında toplanır.
- **Birleşik Motor (`src/quantfoot/predictor.py`):** 5 istatistiksel modeli, ClubElo öncülünü, sakatlık/yorgunluk çarpanlarını ve keskin piyasa oranlarını tek çağrıda birleştirir; 1X2, Çifte Şans, Beraberlikte İade, KG, Alt/Üst (0.5–5.5), Takım Golleri, Asya Handikapları (-1.5..+1.5), İlk Yarı, xPTS, 5×5 skor matrisi, **Modeller Arası Uzlaşı (`ensemble_agreement`)** ve keskin piyasa oranları mevcutsa **Piyasa Edge / EV / Çeyrek-Kelly (`market_edge_1x2`)** çıktısı üretir.
- **Canlı Fikstür Çekici (`src/quantfoot/data/live_fixtures.py`):** Yalnızca izinli alan adına (`site.api.espn.com`) bağlanarak 11 majör ligin günlük fikstürlerini ClubElo (`elo_context.py`) + yerel sakatlık verileriyle zenginleştirir.
- **Open-Matchday 100+ Lig Adaptörü (`src/quantfoot/data/open_matchday.py`):** Yalnızca `oladeeayo/open-matchday` ham CSV kaynaklarına bağlanarak 100+ ligin sezon sonuçlarından şut tabanlı proxy xG ve bitiricilik farkı (`finishing_delta`), dinlenme günü / 14 günlük fikstür yoğunluğu (`schedule_context`), 4 temel model (`DC + BP + GAS + Pi`), OOS ağırlık/sıcaklık kalibrasyonu, ClubElo, yerel sakatlıklar, 20 büro konsensüs oranları, açılış–güncel steam hareketi, korner ve kart Poisson beklentileriyle tahmin veya kronolojik walk-forward backtest üretir.
- **Express REST API (`server.js` + `scripts/api_bridge.py`):**
  - `POST /api/predict` — Tek maç tam Pro ensemble JSON tahmini.
  - `GET /api/live-fixtures?date=YYYY-MM-DD` — Günün canlı global maçları ve anlık Pro tahminleri (3 dk sınırlı bellek önbellekli).
  - `GET /api/open-matchday/leagues` — Open-Matchday 100+ lig kataloğu.
  - `GET /api/open-matchday/forecast?league=<CODE>&limit=12` — Seçilen ligde tam sezon eğitilmiş 5-model + OOS kalibrasyonlu tahminler (10 dk sınırlı bellek önbellekli).
  - `GET /api/open-matchday/backtest?league=<CODE>` — Seçilen ligde sıfır sızıntılı kronolojik OOS walk-forward kıyaslama raporu (RPS, Log-Loss, Brier, ECE).
  - `GET /api/calibration-loop` — Günlük kapalı döngü kalibrasyon & kapanış oranı (CLV) defter özeti.
  - `GET /health` — Servis sağlık ucu.

---

## 5. Kapalı Döngü Günlük Kalibrasyon & CLV Takibi, Modüler Arayüz ve Katman Ayrımı

- **Kapalı Döngü Kalibrasyon & CLV Motoru (`src/quantfoot/evaluation/daily_clv_loop.py` + `scripts/gunluk_kalibrasyon_dongusu.py`):**
  - Maç öncesi tahminleri açılış keskin oranlarıyla değiştirilemez JSONL defterine (`data/calibration/pro_clv_ledger.jsonl`) kaydeder.
  - Maç başlangıcı öncesi kapanış keskin oranlarıyla Power-devig tabanlı **Closing Line Value (CLV)** hesaplar.
  - Maç bittiğinde skorları kapatıp hem birleşik tahmin hem de her alt model için RPS, Log-Loss ve Brier skorlarını üretir.
  - Yeterli kapanan maç biriktiğinde (`DEFAULT_CONFIG.calibration.min_train_matches`), öncül ağırlıklara büzmeli (shrinkage) Log-Pool + Sıcaklık yeniden kalibrasyonu çalıştırır; yeni parametreleri **yalnızca Log-Loss ve Brier iyileşmesi doğrulandığında** (`data/calibration/pro_live_calibration.json`) devreye alır.
- **Modüler Terminal Ön Yüzü (`terminal/`):**
  - `terminal/dixon_coles.js` — İstemci tarafı Dixon-Coles & Pro füzyon yedeği.
  - `terminal/modules/parsers.js` — Biçimlendiriciler, CSV ve zaman damgası ayrıştırıcıları.
  - `terminal/modules/ensemble_views.js` — 5-Model karşılaştırma, 5×5 skor matrisi, backtest ve CLV görünüm bileşenleri.
  - `terminal/modules/pro_simulator.js` — Pro Tahmin simülasyon akışı ve CLV kartı besleyicisi.
  - `terminal/modules/live_intel.js` — Google Arama destekli canlı maç/kadro istihbaratı ve kaynak gösterimi.
  - `terminal/app.js` — Bülten, canlı fikstür, Open-Matchday, kupon ve AI Arena orkestrasyonu.
- **Google Arama Destekli Canlı İstihbarat (`lib/gemini_search.js` + `POST /api/search-intel`):**
  - Sunucu tarafında `@google/genai` SDK ve `gemini-4-hydrogen` modeli (`googleSearch` aracı) ile güncel sakatlık, cezalı, muhtemel 11 ve form haberlerini çeker.
  - Yalnızca `http://` ve `https://` şemalı doğrulanmış kaynak URL’lerini döndürür; 5 dakikalık sınırlı bellek önbelleği kullanır ve anahtar yoksa sahte çıktı yerine açık hata döner.
- **Pro Çekirdek vs. Araştırma/Miras Katmanı Ayrımı:**
  - `quantfoot` üst paketinin birincil API’si sıfır harici bağımlılıklı **QuantFoot Pro** (`WorldClassPredictor`, `predict_match`, `MatchForecastInput`, `DEFAULT_CONFIG`, `DailyCalibrationLoop`) motorudur.
  - Eski NumPy/SciPy araştırma modülleri (`dixon_coles.py`, `gas_poisson.py`, `ensemble.py`, `cli.py`) geriye dönük uyumluluk ve tarihsel arşiv backtest’leri için korunur.

