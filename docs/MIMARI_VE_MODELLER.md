# QuantFoot Pro — Mimari ve Matematiksel Model Kılavuzu

Bu belge, **Futbol Dehası (QuantFoot Pro)** tahmin motorunun tüm istatistiksel modellerini, açık veri kaynaklarını, piyasa füzyonu / kalibrasyon katmanlarını ve değerlendirme metriklerini tek bir yerde belgeler. Sistem **tamamen büro ve kupon kuralı bağımsızdır**; tek amacı herhangi bir futbol karşılaşması için mümkün olan en kalibre olasılık dağılımını üretmektir.

---

## 1. Çoklu Model Mimarisi (4 Temel Motor)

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

### 1.3 Constantinou-Fenton Ev/Deplasman Pi-Ratings (`src/quantfoot/models/pi_ratings.py`)
- Standart Elo’dan farklı olarak her takım için **ayrı Ev ($R_{i,H}$) ve Deplasman ($R_{i,A}$)** gücü tutar.
- Beklenen gol farkı $\psi(r) = \text{sign}(r)\cdot(10^{|r|/c}-1)$ ($c = 3$) ile hesaplanır; fark sürprizi logaritmik olarak törpülenir ($\log_{10}(1 + |e|)$) ve çapraz saha yayılımı ($\gamma = 0.70$) ile her iki reyting güncellenir.

### 1.4 Şut Geometrisi xG + Kadro/Eksik ve Yorgunluk Katmanı (`src/quantfoot/data/shot_xg_lineup.py`)
- **Şut xG modeli (`compute_shot_xg`):** StatsBomb (`120×80`), Understat (`0–1`) ve normalize (`0–100`) koordinatlarından kale merkezine uzaklık, **görünür kale açısı**, kafa/penaltı/serbest vuruş/büyük şans bağlamıyla şut bazlı xG üretir.
- **Kadro ve yorgunluk etkisi (`compute_lineup_adjustments`):** Mevki ağırlıklı (`GK, CB, DM, AM, W, ST`) sakat/cezalı oyuncu kayıpları, hafta içi Avrupa maçı ve dinlenme günü farkını $[0.72, 1.28]$ aralığında sınırlı xG çarpanlarına dönüştürür.

---

## 2. Füzyon, Kalibrasyon ve Belirsizlik Ölçümü (`src/quantfoot/models/probability_fusion.py`)

1. **Power Devig (`devig_power`):** Global keskin piyasa oranlarından ($o_1, o_X, o_2$) favori-sürpriz sapmasını (FLB) koruyarak $\sum (1/o_i)^k = 1$ denklemiyle marjı arındırır.
2. **Logaritmik Görüş Havuzu (`log_opinion_pool`):** Temel skor ensemble’ı (Dixon-Coles + Bivariate Poisson), Pi-Ratings, ClubElo ve keskin piyasa dağılımlarını geometrik ortalamayla birleştirir:
   $$P_{\text{fused}}(y) \propto \prod_m P_m(y)^{w_m},\quad \sum w_m = 1$$
   Ağırlıklar geçmiş örneklem dışı maçlarda RPS veya Log-Loss minimize edilerek öğrenilebilir (`fit_log_pool_weights`).
3. **Örneklem Dışı Kalibrasyon:** Çok sınıflı 1X2 için **Sıcaklık Ölçekleme (`TemperatureCalibrator`)**, ikili pazarlar (Alt/Üst, KG) için **Beta Kalibrasyon (`BetaCalibrator`)**.
4. **Tahmin Güveni (`predictability_profile`):** Normalize Shannon Entropisi ($H / \ln 3$) ile model–piyasa Jensen-Shannon uyumunu birleştirerek her maçı `Yüksek Güven`, `Orta Güven` veya `Yüksek Belirsizlik` olarak sınıflandırır.

---

## 3. Kronolojik Walk-Forward Kıyaslama (`src/quantfoot/evaluation/walk_forward.py`)

Hiçbir gelecek verisi sızdırmadan genişleyen pencerede **Dixon-Coles**, **Bivariate Poisson**, **Pi-Ratings** ve **Log-Pool Ensemble** modellerini 4 doğru skorlama kuralıyla ölçer:
- **RPS (Ranked Probability Score):** 1X2 sıralı sonuç yapısı için birincil metrik (düşük = daha iyi).
- **Log-Loss (Çapraz Entropi):** Aşırı özgüvenli yanlış tahminleri sert cezalandırır.
- **Brier Score & ECE:** Genel kalibrasyon ve olasılık kova sapması.

---

## 4. Birleşik Tahmin Hattı, Canlı Veri ve Web API

- **Birleşik Motor (`src/quantfoot/predictor.py`):** Tüm katmanları tek çağrıda birleştirir; 1X2, Çifte Şans, Beraberlikte İade, KG, Alt/Üst (0.5–5.5), Takım Golleri, Asya Handikapları (-1.5..+1.5), İlk Yarı, xPTS ve 5×5 skor matrisi döndürür.
- **Canlı Fikstür Çekici (`src/quantfoot/data/live_fixtures.py`):** Yalnızca izinli alan adlarına (`site.api.espn.com`, `api.clubelo.com`) bağlanarak 11 majör ligin günlük fikstürlerini ve Pro ensemble tahminlerini üretir.
- **Express REST API (`server.js` + `scripts/api_bridge.py`):**
  - `POST /api/predict` — Tek maç tam Pro ensemble JSON tahmini.
  - `GET /api/live-fixtures?date=YYYY-MM-DD` — Günün canlı global maçları ve anlık Pro tahminleri (3 dk bellek önbellekli).
  - `GET /health` — Servis sağlık ucu.
