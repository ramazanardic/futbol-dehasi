# Model vs Keskin Piyasa — Walk-Forward Kıyas Raporu

Üretildi: 2026-12-17T17:21:46+00:00 · Değerlendirme: 2023-07-01 – 2025-07-01 · 15,474 maç · 22 lig · Kıyas: Pinnacle closing 1X2 (PSCH/PSCD/PSCA), power devig

Her maç, yalnızca o maçtan önce oynanmış maçlarla eğitilmiş modellerle tahmin edildi (genişleyen pencere, 10 maçta bir yeniden fit, geçmiş 2020-07-01'den başlar). Düşük RPS/log-loss daha iyidir.

## Genel sonuç

| Model | RPS | Log-loss | Brier | İsabet | ΔRPS vs piyasa [%95 GA] |
|---|---:|---:|---:|---:|---:|
| Pinnacle kapanış | 0.2015 | 0.9936 | 0.5935 | 51.2% | — |
| Piyasa-türevli reyting | 0.2050 | 1.0058 | 0.6016 | 50.2% | +0.0035 [+0.0029, +0.0042] |
| Topluluk (öncül ağırlık) | 0.2052 | 1.0063 | 0.6020 | 50.0% | +0.0037 [+0.0031, +0.0044] |
| Topluluk (öğrenilen ağırlık) | 0.2055 | 1.0070 | 0.6025 | 49.9% | +0.0040 [+0.0033, +0.0047] |
| Pi-Ratings | 0.2085 | 1.0167 | 0.6091 | 49.0% | +0.0071 [+0.0061, +0.0080] |
| Dixon-Coles (hibrit) | 0.2088 | 1.0172 | 0.6095 | 49.1% | +0.0073 [+0.0063, +0.0082] |
| Bivariate Poisson | 0.2098 | 1.0230 | 0.6120 | 49.0% | +0.0083 [+0.0072, +0.0094] |
| GAS-Poisson | 0.2136 | 1.0327 | 0.6200 | 47.8% | +0.0121 [+0.0109, +0.0134] |

## Havuzlama testi: model piyasaya bilgi ekliyor mu?

`p ∝ piyasa^(1-w) · model^w`, w log-loss'u en aza indirecek şekilde seçildi (model: Piyasa-türevli reyting).

- **w = 0.00**, bootstrap %95 aralığı [0.00, 0.00]
- Log-loss: piyasa 0.9936 · model 1.0058 · havuz 0.9936
- Havuz örnek dışı (w başka bloklarda seçildi): 0.9936 · w > 0 için tek yönlü p = 0.990
- **Yorum:** En iyi ağırlık 0: modeli piyasaya eklemek log-loss'u düşürmüyor; Pinnacle kapanışı modelin bildiği her şeyi zaten içeriyor.

## Füzyon ağırlığı: açılış fiyatı varken modele ne kadar ağırlık verilmeli?

Pinnacle açılış fiyatı olan 15,442 maçta `açılış^(1-w) · model^w` havuzunun RPS'i (açılış tek başına 0.2025, kapanış 0.2015). Canlı motor, fiyat varken modele `1 - market_weight` ağırlık verir.

| Model \ w | 0.00 | 0.05 | 0.10 | 0.15 | 0.25 | 0.40 | 0.55 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Piyasa-türevli reyting | **0.2025** | 0.2026 | 0.2026 | 0.2026 | 0.2028 | 0.2030 | 0.2034 |
| Topluluk (öncül ağırlık) | **0.2025** | 0.2026 | 0.2026 | 0.2027 | 0.2028 | 0.2031 | 0.2035 |

Havuzlama testi (açılışa karşı, Piyasa-türevli reyting): w = 0.00 [0.00, 0.02].

## Lig bazında (en iyi model vs piyasa)

22 ayrı test: tek bir ligin aralığının 0'ı dışlaması şansla beklenir. Son sütun w > 0 için Benjamini-Hochberg düzeltilmiş p; yalnız 0,05'in altı bilgi işaretidir.

| Lig | Maç | Piyasa RPS | Model RPS | ΔRPS [%95 GA] | Havuz w [GA] | BH p |
|---|---:|---:|---:|---:|---:|---:|
| 2. Bundesliga (D2) | 609 | 0.2191 | 0.2186 | -0.0005 [-0.0038, +0.0029] | 0.55 [0.00, 1.00] | 0.99 |
| Scottish Prem. (SC0) | 456 | 0.1902 | 0.1916 | +0.0014 [-0.0014, +0.0042] | 0.17 [0.00, 0.88] | 0.99 |
| National League (EC) | 1104 | 0.2162 | 0.2178 | +0.0016 [-0.0013, +0.0046] | 0.25 [0.00, 0.68] | 0.99 |
| League One (E2) | 1104 | 0.2127 | 0.2147 | +0.0020 [-0.0002, +0.0044] | 0.00 [0.00, 0.55] | 0.99 |
| Scottish L2 (SC3) | 360 | 0.2236 | 0.2258 | +0.0022 [-0.0023, +0.0066] | 0.27 [0.00, 1.00] | 0.99 |
| Scottish L1 (SC2) | 360 | 0.2066 | 0.2089 | +0.0023 [-0.0030, +0.0074] | 0.31 [0.00, 0.94] | 0.99 |
| Primeira Liga (P1) | 612 | 0.1787 | 0.1812 | +0.0025 [-0.0003, +0.0052] | 0.00 [0.00, 0.38] | 0.99 |
| Pro League (B1) | 624 | 0.1945 | 0.1972 | +0.0027 [-0.0003, +0.0059] | 0.00 [0.00, 0.55] | 0.99 |
| Championship (E1) | 1103 | 0.2101 | 0.2130 | +0.0029 [+0.0006, +0.0050] | 0.00 [0.00, 0.39] | 0.99 |
| League Two (E3) | 1104 | 0.2199 | 0.2230 | +0.0031 [+0.0007, +0.0054] | 0.00 [0.00, 0.30] | 0.99 |
| Serie A (I1) | 760 | 0.1838 | 0.1872 | +0.0034 [+0.0010, +0.0059] | 0.00 [0.00, 0.42] | 0.99 |
| Segunda (SP2) | 923 | 0.2061 | 0.2094 | +0.0034 [+0.0008, +0.0057] | 0.00 [0.00, 0.22] | 0.99 |
| Ligue 1 (F1) | 612 | 0.2038 | 0.2076 | +0.0039 [+0.0005, +0.0069] | 0.00 [0.00, 0.54] | 0.99 |
| Ligue 2 (F2) | 685 | 0.2165 | 0.2206 | +0.0042 [+0.0010, +0.0073] | 0.00 [0.00, 0.35] | 0.99 |
| Super League GR (G1) | 473 | 0.1860 | 0.1905 | +0.0046 [+0.0004, +0.0089] | 0.01 [0.00, 0.53] | 0.99 |
| Serie B (I2) | 760 | 0.2063 | 0.2110 | +0.0047 [+0.0019, +0.0076] | 0.00 [0.00, 0.13] | 0.99 |
| La Liga (SP1) | 760 | 0.1849 | 0.1896 | +0.0047 [+0.0021, +0.0074] | 0.00 [0.00, 0.15] | 0.99 |
| Premier League (E0) | 760 | 0.1881 | 0.1930 | +0.0048 [+0.0019, +0.0079] | 0.00 [0.00, 0.30] | 0.99 |
| Eredivisie (N1) | 612 | 0.1785 | 0.1838 | +0.0053 [+0.0021, +0.0085] | 0.00 [0.00, 0.20] | 0.99 |
| Bundesliga (D1) | 612 | 0.1926 | 0.1980 | +0.0054 [+0.0024, +0.0084] | 0.00 [0.00, 0.00] | 0.99 |
| Scottish Champ. (SC1) | 359 | 0.2074 | 0.2133 | +0.0059 [+0.0015, +0.0106] | 0.00 [0.00, 0.34] | 0.99 |
| Süper Lig (T1) | 722 | 0.1819 | 0.1905 | +0.0086 [+0.0047, +0.0124] | 0.00 [0.00, 0.00] | 0.99 |

## Değerlendirme

- En iyi model **Piyasa-türevli reyting**; piyasadan RPS olarak %1.7 geride (ΔRPS +0.0035 [+0.0029, +0.0042]).
- Pinnacle kapanışı, kamuya açık en verimli futbol fiyatıdır; yalnız skordan eğitilen modellerin onu geçmesi beklenmez. Bu raporun amacı aradaki farkı ölçüp zamanla izlemektir: yeni bir katman (xG, kadro, sakatlık) ancak bu farkı daraltıyor ya da havuz ağırlığı w'yi 0'ın üstüne taşıyorsa gerçek katkıdır.
- Modeller gol skorlarını ve (piyasa-türevli reyting için) yalnızca daha önce oynanmış maçların kapanış fiyatlarını kullanır; tahmin edilen maçın kendi fiyatı asla görülmez. Bu dönemde maç başı xG, kadro ve sakatlık verisi arşivde yok; canlı motorun o katmanlarının katkısı burada ölçülmüyor.

## Yöntem notları

- Kıyas fiyatı Pinnacle kapanışıdır (football-data `PSCH/PSCD/PSCA`), Power yöntemiyle marjdan arındırıldı. Kapanış oranı olmayan maçlar değerlendirmeden çıkarıldı.
- 'Öğrenilen ağırlık' topluluğu, ağırlıklarını her 50 maçta yalnız geçmiş OOS tahminlerinden yeniden öğrenir ve örneklem küçükken öncüle büzer; sızıntı yoktur.
- GA: maç düzeyinde eşleştirilmiş bootstrap %95 güven aralığı. ΔRPS < 0 modelin daha iyi olduğu anlamına gelir.
- Yeniden üretmek için: `PYTHONPATH=src python3 scripts/model_piyasa_karsilastirma.py`.
