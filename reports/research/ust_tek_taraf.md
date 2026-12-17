# Tek taraflı 2.5 Üst: 1/en iyi oran mı, düzeltme mi?

Test: 46497 maç, 1600 gün; her yıl yalnız önceki yıllardan öğrenilen düzeltme.

| Yıl | Maç | 1/oran | kayma | ölçek | iki taraf (başvuru) |
|---|---|---|---|---|---|
| 2021 | 8357 | 0.67969 | 0.67970 | 0.67957 | 0.67966 |
| 2022 | 7620 | 0.67889 | 0.67834 | 0.67847 | 0.67803 |
| 2023 | 8012 | 0.67369 | 0.67374 | 0.67374 | 0.67350 |
| 2024 | 7661 | 0.67566 | 0.67551 | 0.67552 | 0.67544 |
| 2025 | 7645 | 0.67951 | 0.67913 | 0.67914 | 0.67895 |
| 2026 | 7202 | 0.67364 | 0.67357 | 0.67361 | 0.67421 |

1/orana göre log-loss farkı (eksi = daha iyi), gün kümeli bootstrap %95 aralığı:

- kayma: -0.00018 [-0.00041, +0.00007]
- olcek: -0.00017 [-0.00036, +0.00002]
- iki: -0.00022 [-0.00055, +0.00010]

1/oran ortalamada gerçek orandan +0.0108 yüksek.
Karar: **1/oran** (düzeltme yalnız aralık tamamen sıfırın altındaysa).
