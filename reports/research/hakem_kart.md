# Hakem kart çarpanı

Tablo: 21300 maç, 312 hakem (İngiltere ve İskoçya, 2020+), kesim 2026-12-16.

Ölçüm: üretim kart modeli her sezon başında yalnız geçmişle eğitildi; hakem oranı yalnız önceki günlerden. 2023/24'te öğrenildi, 2024/25+ test edildi. Referans: hakemsiz yeniden kalibrasyon.

| Test maçı | Hakemsiz log-loss | Hakemli | Fark | t | Eğitim beta | Yayımlanan beta |
|---:|---:|---:|---:|---:|---:|---:|
| 7031 | 2.09986 | 2.09381 | -0.00604 | -3.79 | 0.628 | 0.554 |

Beta yalnız t ≤ −2 ise yayımlanır; çarpan [0.75, 1.33] aralığında sınırlanır. Hakemi bilinmeyen maçta çarpan 1.
