# Faz 5 özellik ablasyonu (2026-12-16)

Walk-forward LightGBM, 2023-01-01 sonrası 6 aylık bloklar, yalnız önceki maçlarla eğitim. Bütün setler T-60 uyumlu. Düşük değer iyi.

## 1x2 (36175 ortak maç)

| Set | Özellik | Log-loss | Brier | ECE |
|---|---:|---:|---:|---:|
| piyasa_pinnacle_kapanis | - | 0.99862 | 0.59712 | 0.00487 |
| piyasa_acilis | - | 1.00088 | 0.59868 | 0.00656 |
| guc | 12 | 1.01892 | 0.61058 | 0.00385 |
| guc+form | 85 | 1.01594 | 0.60864 | 0.00541 |
| guc+form+yari | 101 | 1.01603 | 0.60870 | 0.00553 |
| tum_istatistik | 122 | 1.01604 | 0.60864 | 0.00529 |
| tum_istatistik+acilis_piyasa | 128 | 1.00181 | 0.59918 | 0.00625 |

## ust25 (22486 ortak maç)

| Set | Özellik | Log-loss | Brier | ECE |
|---|---:|---:|---:|---:|
| piyasa_pinnacle_kapanis | - | 0.67359 | 0.48083 | 0.00467 |
| piyasa_acilis | - | 0.67609 | 0.48323 | 0.00373 |
| guc | 12 | 0.68788 | 0.49480 | 0.01114 |
| guc+form | 85 | 0.68278 | 0.48975 | 0.00412 |
| guc+form+yari | 101 | 0.68289 | 0.48984 | 0.00204 |
| tum_istatistik | 122 | 0.68189 | 0.48888 | 0.00585 |
| tum_istatistik+acilis_piyasa | 128 | 0.67773 | 0.48479 | 0.00521 |

## Favori yanılgısı (açılış favorisi)

| Favori olasılığı | n | Piyasa | Model (istatistik) | Gerçekleşen |
|---|---:|---:|---:|---:|
| 0.00-0.45 | 19430 | 40.2% | 39.6% | 39.7% |
| 0.45-0.55 | 14342 | 49.6% | 47.3% | 49.0% |
| 0.55-0.65 | 8675 | 59.4% | 55.7% | 59.5% |
| 0.65-0.75 | 4106 | 69.5% | 65.4% | 70.0% |
| 0.75-1.00 | 2213 | 81.2% | 75.8% | 82.5% |
