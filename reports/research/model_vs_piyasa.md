# Model vs Keskin Piyasa — Walk-Forward Kıyas Raporu

Üretildi: 2026-12-10T18:16:37+00:00 · Değerlendirme: 2023-07-01 – 2025-07-01 · 15,477 maç · 22 lig · Kıyas: Pinnacle closing 1X2 (PSCH/PSCD/PSCA), power devig

Her maç, yalnızca o maçtan önce oynanmış maçlarla eğitilmiş modellerle tahmin edildi (genişleyen pencere, 10 maçta bir yeniden fit, geçmiş 2020-07-01'den başlar). Düşük RPS/log-loss daha iyidir.

## Genel sonuç

| Model | RPS | Log-loss | Brier | İsabet | ΔRPS vs piyasa [%95 GA] |
|---|---:|---:|---:|---:|---:|
| Pinnacle kapanış | 0.2015 | 0.9937 | 0.5935 | 51.2% | — |
| Topluluk (öğrenilen ağırlık) | 0.2083 | 1.0156 | 0.6085 | 49.2% | +0.0068 [+0.0059, +0.0078] |
| Topluluk (öncül ağırlık) | 0.2085 | 1.0162 | 0.6088 | 49.0% | +0.0070 [+0.0060, +0.0079] |
| Pi-Ratings | 0.2086 | 1.0167 | 0.6091 | 49.0% | +0.0071 [+0.0060, +0.0080] |
| Dixon-Coles (hibrit) | 0.2086 | 1.0167 | 0.6091 | 49.2% | +0.0071 [+0.0061, +0.0081] |
| Bivariate Poisson | 0.2098 | 1.0231 | 0.6120 | 49.0% | +0.0083 [+0.0072, +0.0094] |
| GAS-Poisson | 0.2139 | 1.0335 | 0.6205 | 47.9% | +0.0124 [+0.0112, +0.0136] |

## Havuzlama testi: model piyasaya bilgi ekliyor mu?

`p ∝ piyasa^(1-w) · model^w`, w log-loss'u en aza indirecek şekilde seçildi (model: Topluluk (öğrenilen ağırlık)).

- **w = 0.00**, bootstrap %95 aralığı [0.00, 0.00]
- Log-loss: piyasa 0.9937 · model 1.0156 · havuz 0.9937
- **Yorum:** En iyi ağırlık 0: modeli piyasaya eklemek log-loss'u düşürmüyor; Pinnacle kapanışı modelin bildiği her şeyi zaten içeriyor.

## Lig bazında (en iyi model vs piyasa)

| Lig | Maç | Piyasa RPS | Model RPS | ΔRPS [%95 GA] | Havuz w [GA] |
|---|---:|---:|---:|---:|---:|
| Scottish L2 (SC3) | 360 | 0.2236 | 0.2243 | +0.0006 [-0.0069, +0.0079] | 0.44 [0.00, 0.97] |
| 2. Bundesliga (D2) | 609 | 0.2191 | 0.2222 | +0.0031 [-0.0017, +0.0081] | 0.17 [0.00, 0.63] |
| National League (EC) | 1104 | 0.2162 | 0.2199 | +0.0037 [-0.0003, +0.0070] | 0.21 [0.00, 0.52] |
| League One (E2) | 1104 | 0.2127 | 0.2165 | +0.0039 [+0.0007, +0.0072] | 0.03 [0.00, 0.38] |
| Championship (E1) | 1104 | 0.2101 | 0.2155 | +0.0055 [+0.0018, +0.0089] | 0.01 [0.00, 0.33] |
| Scottish Prem. (SC0) | 456 | 0.1902 | 0.1957 | +0.0055 [+0.0017, +0.0091] | 0.00 [0.00, 0.31] |
| Pro League (B1) | 624 | 0.1945 | 0.2005 | +0.0060 [+0.0018, +0.0105] | 0.00 [0.00, 0.28] |
| Segunda (SP2) | 924 | 0.2063 | 0.2123 | +0.0060 [+0.0023, +0.0097] | 0.00 [0.00, 0.26] |
| Ligue 1 (F1) | 612 | 0.2038 | 0.2104 | +0.0066 [+0.0025, +0.0107] | 0.00 [0.00, 0.35] |
| Serie A (I1) | 760 | 0.1838 | 0.1906 | +0.0068 [+0.0034, +0.0100] | 0.00 [0.00, 0.11] |
| League Two (E3) | 1104 | 0.2199 | 0.2270 | +0.0071 [+0.0032, +0.0110] | 0.00 [0.00, 0.23] |
| La Liga (SP1) | 760 | 0.1849 | 0.1922 | +0.0073 [+0.0036, +0.0113] | 0.00 [0.00, 0.15] |
| Primeira Liga (P1) | 612 | 0.1787 | 0.1861 | +0.0074 [+0.0038, +0.0111] | 0.00 [0.00, 0.00] |
| Super League GR (G1) | 473 | 0.1860 | 0.1938 | +0.0078 [+0.0024, +0.0135] | 0.00 [0.00, 0.28] |
| Scottish Champ. (SC1) | 360 | 0.2076 | 0.2154 | +0.0078 [+0.0021, +0.0140] | 0.00 [0.00, 0.28] |
| Ligue 2 (F2) | 685 | 0.2165 | 0.2249 | +0.0084 [+0.0041, +0.0128] | 0.00 [0.00, 0.12] |
| Premier League (E0) | 760 | 0.1881 | 0.1966 | +0.0085 [+0.0045, +0.0127] | 0.00 [0.00, 0.16] |
| Eredivisie (N1) | 612 | 0.1785 | 0.1876 | +0.0091 [+0.0049, +0.0134] | 0.00 [0.00, 0.06] |
| Bundesliga (D1) | 612 | 0.1926 | 0.2018 | +0.0092 [+0.0049, +0.0137] | 0.00 [0.00, 0.08] |
| Scottish L1 (SC2) | 360 | 0.2066 | 0.2158 | +0.0093 [+0.0011, +0.0177] | 0.16 [0.00, 0.60] |
| Serie B (I2) | 760 | 0.2063 | 0.2157 | +0.0094 [+0.0052, +0.0138] | 0.00 [0.00, 0.10] |
| Süper Lig (T1) | 722 | 0.1819 | 0.1958 | +0.0139 [+0.0087, +0.0187] | 0.00 [0.00, 0.00] |

## Değerlendirme

- En iyi model **Topluluk (öğrenilen ağırlık)**; piyasadan RPS olarak %3.4 geride (ΔRPS +0.0068 [+0.0059, +0.0078]).
- Pinnacle kapanışı, kamuya açık en verimli futbol fiyatıdır; yalnız skordan eğitilen modellerin onu geçmesi beklenmez. Bu raporun amacı aradaki farkı ölçüp zamanla izlemektir: yeni bir katman (xG, kadro, sakatlık) ancak bu farkı daraltıyor ya da havuz ağırlığı w'yi 0'ın üstüne taşıyorsa gerçek katkıdır.
- Bu deney yalnızca gol skorlarını kullanır (bu dönemde maç başı xG, kadro ve sakatlık verisi arşivde yok); canlı motorun xG/kadro katmanlarının katkısı burada ölçülmüyor.

## Yöntem notları

- Kıyas fiyatı Pinnacle kapanışıdır (football-data `PSCH/PSCD/PSCA`), Power yöntemiyle marjdan arındırıldı. Kapanış oranı olmayan maçlar değerlendirmeden çıkarıldı.
- 'Öğrenilen ağırlık' topluluğu, ağırlıklarını her 50 maçta yalnız geçmiş OOS tahminlerinden yeniden öğrenir ve örneklem küçükken öncüle büzer; sızıntı yoktur.
- GA: maç düzeyinde eşleştirilmiş bootstrap %95 güven aralığı. ΔRPS < 0 modelin daha iyi olduğu anlamına gelir.
- Yeniden üretmek için: `PYTHONPATH=src python3 scripts/model_piyasa_karsilastirma.py`.
