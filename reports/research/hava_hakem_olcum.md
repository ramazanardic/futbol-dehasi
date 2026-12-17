# Hava ve hakem: modele katkı ölçümü

Sızıntısız: her test sezonu yalnız önceki sezonlarla eğitilir; hakem ve takım ortalamaları yalnız önceki günlerin maçlarından. Fark = yeni − referans satır log-loss'u (negatif iyi); t ≤ −2 anlamlı.

## Hakem → toplam sarı kart (20702 maç, 320 hakem, test 2022+ sezonları)

| Ölçüt | Maç | Takım modeli | + hakem | Fark | t |
|---|---:|---:|---:|---:|---:|
| Kart adedi (Poisson) | 14805 | 2.07323 | 2.06378 | -0.00945 | -8.59 |
| Sarı kart 3.5 Üst (gerçekleşme %53) | 14805 | 0.68669 | 0.67966 | -0.00703 | -8.04 |
| Sarı kart 4.5 Üst (gerçekleşme %34) | 14805 | 0.63627 | 0.63035 | -0.00592 | -6.61 |
| Sarı kart 5.5 Üst (gerçekleşme %19) | 14805 | 0.47825 | 0.47336 | -0.00489 | -5.87 |
| Kart adedi, ≥30 önceki maçlı hakem | 12639 | 2.07361 | 2.06487 | -0.00874 | -7.55 |

Hakem katsayısı (log ölçek, tam veri): +0.604 (1 = hakemin lig ortalamasına göre farkı birebir yansır).

### Üretimdeki kart modeline ek (9816 maç; 2024/25+ test, referans = üretim olasılığının sezonluk yeniden kalibrasyonu)

| Ölçüt | Maç | Üretim (kalibre) | + hakem | Fark | t |
|---|---:|---:|---:|---:|---:|
| Kart 3.5 Üst (ham üretim 0.67517) | 7031 | 0.67354 | 0.66642 | -0.00712 | -6.83 |
| Kart 4.5 Üst (ham üretim 0.65641) | 7031 | 0.65436 | 0.64861 | -0.00575 | -5.78 |

## Hava → gol ve korner (7929 maç, 58 şehir; yağışlı ≥3 mm/3 saat %3.6, rüzgârlı ≥35 km/s %2.5)

| Ölçüt | Maç | Referans | + hava | Fark | t |
|---|---:|---:|---:|---:|---:|
| 2,5 Üst: kapanış fiyatına ek | 4004 | 0.67658 | 0.67590 | -0.00068 | -1.86 |
| 2,5 Üst: DC modeline ek | 5034 | 0.68594 | 0.68540 | -0.00054 | -0.83 |
| Toplam korner (lig sabiti + hava) | 5120 | 2.65080 | 2.65153 | +0.00073 | 1.53 |

Gol katsayıları (Poisson, kapanış fiyatı sabitken): {'log1p_yagis': 0.010673712618322236, 'yagis>=3mm': 0.08642247781865382, 'ruzgar_10kmh': -0.02009707041821496, 'ruzgar>=35': -0.04747004803086908}

