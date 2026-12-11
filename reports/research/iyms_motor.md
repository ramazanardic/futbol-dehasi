# İY/MS ana motorda (11 Aralık 2026)

`predict_match` artık `markets["ht_ft"]` olarak 9 hücreli İY/MS olasılığı veriyor; Markdown çıktısında en olası 3 hücre ve geri dönüşler (2/1, 1/2) görünüyor.

## Yöntem

1. Son skor ızgarasının gol ortalamaları (λ, μ) `markets/yuksek_oran_modeli.predict_markets`'e verilir: lig İY gol payı, devre-arası skoruna bağlı 2. yarı (geride kapatan takım 2Y'de daha çok, önde kapatan daha az atar), favori kovası başına hücre kalibrasyonu.
2. Her MS sütunu motorun nihai 1X2'sine ölçeklenir; böylece İY/MS satır toplamı = İY dağılımı, sütun toplamı = motorun 1X2'si.

Ayrı bir motor yazılmadı: aynı veriden aynı skor ızgarası kullanılıyor, İY/MS onun türevi.

## Arşivden ölçülen 2. yarı etkisi

Piyasa beklentisine göre 2. yarı gol oranı (gerçek / beklenen, 48,5 bin maç):

| Devre arası (ev farkı) | Ev 2Y | Dep 2Y |
|---|---|---|
| −2 ve altı | 1.098 | 1.004 |
| −1 | 1.091 | 0.954 |
| 0 | 0.968 | 0.963 |
| +1 | 0.930 | 1.093 |
| +2 ve üstü | 0.971 | 1.086 |

Geride kapatan takım 2. yarıda ~%8–10 daha çok, önde kapatan ~%5–7 daha az gol atıyor. İki yarıyı bağımsız varsaymak geri dönüşleri sistematik olarak düşük gösterir.

## Doğrulama (2023-07 sonrası, 18.378 maç, Pinnacle kapanışı + motor 1X2)

Girdi: `scripts/motor_denetimi.py` ile tam motordan geçen maçlar (λ, μ: Pinnacle kapanış 1X2 + 2.5 alt/üst; hedef 1X2: motorun nihai 1X2si), devre skoru olanlar.

| Model | İY/MS log-loss |
|---|---|
| Bağımsız yarılar | 1.88766 |
| Durum-bağımlı 2. yarı | 1.88544 |
| Durum + hücre kalibrasyonu (motorda) | **1.88486** |

Motor − bağımsız: −0.00280 [−0.00382, −0.00173] (1000 bootstrap, %95).

| Hücre | Motor | Gerçek | Bağımsız |
|---|---|---|---|
| 1/1 | 26.24 | 25.72 | |
| 1/X | 5.48 | 5.64 | |
| 1/2 | 2.30 | 2.32 | 1.80 |
| X/1 | 14.70 | 14.49 | |
| X/X | 14.95 | 15.27 | |
| X/2 | 10.99 | 10.80 | |
| 2/1 | 2.81 | 2.88 | 2.29 |
| 2/X | 5.20 | 5.38 | |
| 2/2 | 17.34 | 17.50 | |

Favori bandına göre geri dönüşler (%; motor / bağımsız / gerçek):

| Seçim | Favori olasılığı | n | Motor | Bağımsız | Gerçek |
|---|---|---|---|---|---|
| 2/1, ev favori | 0.40–0.50 | 4577 | 2.97 | 2.37 | 2.84 |
| 2/1, ev favori | 0.50–0.60 | 3154 | 3.27 | 2.73 | 3.39 |
| 2/1, ev favori | 0.60–0.75 | 2020 | 3.65 | 3.09 | 3.71 |
| 2/1, ev favori | 0.75+ | 846 | 3.60 | 3.11 | 4.73 |
| 1/2, dep favori | 0.40–0.50 | 2174 | 3.16 | 2.46 | 3.17 |
| 1/2, dep favori | 0.50–0.60 | 1110 | 3.62 | 2.87 | 3.69 |
| 1/2, dep favori | 0.60–0.75 | 703 | 3.93 | 3.17 | 3.56 |

## Sınırlar

- Hücre kalibrasyon çarpanları (`data/calibration/yuksek_oran_kalibrasyon.json`, 28 Kas) test dönemini de görmüş veriden; çarpansız durum modeli (yalnız 2. yarı etkisi) aynı testte 1.88544, yani kazancın büyük kısmı çarpandan bağımsız. Sızıntısız ileri-yürüyen ölçüm için `scripts/iyms_2ykg_arastirma.py`.
- Çok büyük favorilerde (≥%75) 2/1 hâlâ düşük (3.60 vs 4.73, n=846): küçük örneklem, ama yön tutarlı.
- Arşivde İY/MS oranı yok; ROI ölçülemez. 2/1 için adil oran ~30–35; bayilerin 18–27 vermesi ~%30+ marj demek. Bu bir olasılık çıktısıdır, değer bahsi iddiası değildir.
