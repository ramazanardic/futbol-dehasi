# Model vs Keskin Piyasa — Walk-Forward Kıyas Raporu

Üretildi: 2026-12-10T19:05:45+00:00 · Değerlendirme: 2023-07-01 – 2025-07-01 · 15,477 maç · 22 lig · Kıyas: Pinnacle closing 1X2 (PSCH/PSCD/PSCA), power devig

Her maç, yalnızca o maçtan önce oynanmış maçlarla eğitilmiş modellerle tahmin edildi (genişleyen pencere, 10 maçta bir yeniden fit, geçmiş 2020-07-01'den başlar). Düşük RPS/log-loss daha iyidir.

## Genel sonuç

| Model | RPS | Log-loss | Brier | İsabet | ΔRPS vs piyasa [%95 GA] |
|---|---:|---:|---:|---:|---:|
| Pinnacle kapanış | 0.2015 | 0.9937 | 0.5935 | 51.2% | — |
| Piyasa-türevli reyting | 0.2049 | 1.0055 | 0.6014 | 50.2% | +0.0034 [+0.0028, +0.0040] |
| Topluluk (öncül ağırlık) | 0.2052 | 1.0061 | 0.6019 | 50.1% | +0.0037 [+0.0030, +0.0043] |
| Topluluk (öğrenilen ağırlık) | 0.2054 | 1.0069 | 0.6024 | 49.9% | +0.0039 [+0.0032, +0.0046] |
| Pi-Ratings | 0.2086 | 1.0167 | 0.6091 | 49.0% | +0.0071 [+0.0060, +0.0080] |
| Dixon-Coles (hibrit) | 0.2087 | 1.0170 | 0.6093 | 49.1% | +0.0072 [+0.0062, +0.0081] |
| Bivariate Poisson | 0.2098 | 1.0231 | 0.6120 | 49.0% | +0.0083 [+0.0072, +0.0094] |
| GAS-Poisson | 0.2139 | 1.0335 | 0.6205 | 47.9% | +0.0124 [+0.0112, +0.0136] |

## Havuzlama testi: model piyasaya bilgi ekliyor mu?

`p ∝ piyasa^(1-w) · model^w`, w log-loss'u en aza indirecek şekilde seçildi (model: Piyasa-türevli reyting).

- **w = 0.00**, bootstrap %95 aralığı [0.00, 0.00]
- Log-loss: piyasa 0.9937 · model 1.0055 · havuz 0.9937
- **Yorum:** En iyi ağırlık 0: modeli piyasaya eklemek log-loss'u düşürmüyor; Pinnacle kapanışı modelin bildiği her şeyi zaten içeriyor.

## Füzyon ağırlığı: açılış fiyatı varken modele ne kadar ağırlık verilmeli?

Pinnacle açılış fiyatı olan 15,445 maçta `açılış^(1-w) · model^w` havuzunun RPS'i (açılış tek başına 0.2025, kapanış 0.2015). Canlı motor, fiyat varken modele `1 - market_weight` ağırlık verir.

| Model \ w | 0.00 | 0.05 | 0.10 | 0.15 | 0.25 | 0.40 | 0.55 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Piyasa-türevli reyting | **0.2025** | 0.2026 | 0.2026 | 0.2027 | 0.2028 | 0.2030 | 0.2034 |
| Topluluk (öncül ağırlık) | **0.2025** | 0.2026 | 0.2026 | 0.2027 | 0.2028 | 0.2031 | 0.2035 |

Havuzlama testi (açılışa karşı, Piyasa-türevli reyting): w = 0.00 [0.00, 0.03].

## Lig bazında (en iyi model vs piyasa)

| Lig | Maç | Piyasa RPS | Model RPS | ΔRPS [%95 GA] | Havuz w [GA] |
|---|---:|---:|---:|---:|---:|
| 2. Bundesliga (D2) | 609 | 0.2191 | 0.2184 | -0.0007 [-0.0039, +0.0028] | 0.58 [0.00, 1.00] |
| National League (EC) | 1104 | 0.2162 | 0.2175 | +0.0013 [-0.0015, +0.0042] | 0.30 [0.00, 0.72] |
| League One (E2) | 1104 | 0.2127 | 0.2143 | +0.0017 [-0.0005, +0.0040] | 0.02 [0.00, 0.57] |
| Scottish Prem. (SC0) | 456 | 0.1902 | 0.1919 | +0.0017 [-0.0011, +0.0045] | 0.10 [0.00, 0.80] |
| Scottish L2 (SC3) | 360 | 0.2236 | 0.2258 | +0.0021 [-0.0024, +0.0064] | 0.27 [0.00, 1.00] |
| Scottish L1 (SC2) | 360 | 0.2066 | 0.2088 | +0.0022 [-0.0031, +0.0073] | 0.30 [0.00, 0.94] |
| Primeira Liga (P1) | 612 | 0.1787 | 0.1811 | +0.0024 [-0.0005, +0.0051] | 0.00 [0.00, 0.42] |
| Pro League (B1) | 624 | 0.1945 | 0.1970 | +0.0026 [-0.0004, +0.0057] | 0.00 [0.00, 0.62] |
| Championship (E1) | 1104 | 0.2101 | 0.2129 | +0.0028 [+0.0005, +0.0050] | 0.00 [0.00, 0.35] |
| League Two (E3) | 1104 | 0.2199 | 0.2228 | +0.0029 [+0.0005, +0.0052] | 0.00 [0.00, 0.35] |
| Segunda (SP2) | 924 | 0.2063 | 0.2095 | +0.0033 [+0.0008, +0.0057] | 0.00 [0.00, 0.25] |
| Serie A (I1) | 760 | 0.1838 | 0.1871 | +0.0033 [+0.0010, +0.0059] | 0.00 [0.00, 0.43] |
| Ligue 2 (F2) | 685 | 0.2165 | 0.2204 | +0.0040 [+0.0009, +0.0070] | 0.00 [0.00, 0.39] |
| Ligue 1 (F1) | 612 | 0.2038 | 0.2078 | +0.0040 [+0.0007, +0.0071] | 0.00 [0.00, 0.51] |
| Super League GR (G1) | 473 | 0.1860 | 0.1905 | +0.0045 [+0.0003, +0.0089] | 0.02 [0.00, 0.55] |
| Serie B (I2) | 760 | 0.2063 | 0.2110 | +0.0047 [+0.0019, +0.0076] | 0.00 [0.00, 0.13] |
| La Liga (SP1) | 760 | 0.1849 | 0.1897 | +0.0048 [+0.0022, +0.0074] | 0.00 [0.00, 0.14] |
| Premier League (E0) | 760 | 0.1881 | 0.1929 | +0.0048 [+0.0019, +0.0078] | 0.00 [0.00, 0.32] |
| Bundesliga (D1) | 612 | 0.1926 | 0.1978 | +0.0052 [+0.0023, +0.0081] | 0.00 [0.00, 0.00] |
| Eredivisie (N1) | 612 | 0.1785 | 0.1837 | +0.0052 [+0.0021, +0.0084] | 0.00 [0.00, 0.16] |
| Scottish Champ. (SC1) | 360 | 0.2076 | 0.2135 | +0.0059 [+0.0016, +0.0105] | 0.00 [0.00, 0.31] |
| Süper Lig (T1) | 722 | 0.1819 | 0.1904 | +0.0085 [+0.0046, +0.0124] | 0.00 [0.00, 0.00] |

## Değerlendirme

- En iyi model **Piyasa-türevli reyting**; piyasadan RPS olarak %1.7 geride (ΔRPS +0.0034 [+0.0028, +0.0040]).
- Pinnacle kapanışı, kamuya açık en verimli futbol fiyatıdır; yalnız skordan eğitilen modellerin onu geçmesi beklenmez. Bu raporun amacı aradaki farkı ölçüp zamanla izlemektir: yeni bir katman (xG, kadro, sakatlık) ancak bu farkı daraltıyor ya da havuz ağırlığı w'yi 0'ın üstüne taşıyorsa gerçek katkıdır.
- Modeller gol skorlarını ve (piyasa-türevli reyting için) yalnızca daha önce oynanmış maçların kapanış fiyatlarını kullanır; tahmin edilen maçın kendi fiyatı asla görülmez. Bu dönemde maç başı xG, kadro ve sakatlık verisi arşivde yok; canlı motorun o katmanlarının katkısı burada ölçülmüyor.

## Yöntem notları

- Kıyas fiyatı Pinnacle kapanışıdır (football-data `PSCH/PSCD/PSCA`), Power yöntemiyle marjdan arındırıldı. Kapanış oranı olmayan maçlar değerlendirmeden çıkarıldı.
- 'Öğrenilen ağırlık' topluluğu, ağırlıklarını her 50 maçta yalnız geçmiş OOS tahminlerinden yeniden öğrenir ve örneklem küçükken öncüle büzer; sızıntı yoktur.
- GA: maç düzeyinde eşleştirilmiş bootstrap %95 güven aralığı. ΔRPS < 0 modelin daha iyi olduğu anlamına gelir.
- Yeniden üretmek için: `PYTHONPATH=src python3 scripts/model_piyasa_karsilastirma.py`.
