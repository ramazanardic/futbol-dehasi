# Tablo modeli kıyası: LightGBM, XGBoost, CatBoost

Aynı özellikler, aynı 6 aylık walk-forward blokları (2022-01-01+), aynı erken durdurma kuralı. Ölçüm 2023-01-01+ ortak maçlarda. Log-loss, Brier ve ECE'de küçük değer daha iyidir. Fark: satır log-loss farkının ortalaması; t ≤ −2 anlamlı iyileşme sayılır.

## MS 1X2: tek model

| Model | Maç | Log-loss | Brier | ECE |
|---|---:|---:|---:|---:|
| lightgbm | 47971 | 1.01515 | 0.60798 | 0.0038 |
| xgboost | 47971 | 1.01487 | 0.60786 | 0.0022 |
| catboost | 47971 | 1.01523 | 0.60811 | 0.0077 |
| dc | 47971 | 1.02235 | 0.61288 | 0.0070 |

## MS 1X2: DC ile stacking (fiyatsız maç motoru)

| Birleşim | Maç | Log-loss | Brier | ECE | dc+lightgbm'e göre fark (t) |
|---|---:|---:|---:|---:|---|
| dc+lightgbm | 47971 | 1.01442 | 0.60756 | 0.0048 | referans |
| dc+xgboost | 47971 | 1.01433 | 0.60753 | 0.0036 | -0.00010 (-0.86) |
| dc+catboost | 47971 | 1.01457 | 0.60766 | 0.0056 | +0.00015 (0.85) |
| dc+hepsi | 47971 | 1.01449 | 0.60762 | 0.0051 | +0.00006 (0.43) |

## 2,5 Alt/Üst: tek model

| Model | Maç | Log-loss | Brier | ECE |
|---|---:|---:|---:|---:|
| lightgbm | 47971 | 0.68023 | 0.48727 | 0.0023 |
| xgboost | 47971 | 0.68039 | 0.48742 | 0.0050 |
| catboost | 47971 | 0.68069 | 0.48772 | 0.0014 |
| dc | 47971 | 0.68716 | 0.49361 | 0.0315 |

## 2,5 Alt/Üst: DC ile stacking (fiyatsız maç motoru)

| Birleşim | Maç | Log-loss | Brier | ECE | dc+lightgbm'e göre fark (t) |
|---|---:|---:|---:|---:|---|
| dc+lightgbm | 47971 | 0.67826 | 0.48536 | 0.0017 | referans |
| dc+xgboost | 47971 | 0.67841 | 0.48549 | 0.0018 | +0.00015 (1.23) |
| dc+catboost | 47971 | 0.67862 | 0.48571 | 0.0016 | +0.00036 (2.29) |
| dc+hepsi | 47971 | 0.67828 | 0.48537 | 0.0023 | +0.00002 (0.18) |

Süre (walk-forward, iki pazar): {'xgboost': 1334, 'catboost': 152}.
