# İlk Motor İY/MS tohumu: yeniden kalibrasyon (2026-12-17)

- Doğrulama 2022-07-01 – 2024-07-01, test 2024-07-01 sonrası (29854 maç).
- Seçilen: {'half_life': 240.0, 'w_market': 1.0, 'gamma_team': 0.0, 'rho_iy': 0.0, 'rho_2y': -0.05}
- Durum çarpanları (2Y gol; ev önde / eşit / geride): ev [0.9563, 0.9454, 1.0978], dep [1.0869, 0.9391, 0.9847]
- once = takım oranı, sabit İY payı; piyasa = 1X2 + 2,5 fiyatından λ ile aynı taban; sonra = yeni model (aylık sızıntısız kalibrasyonlu).
- Parametre dosyası yazıldı.

| Pazar | n | log-loss önce | piyasa | sonra | ECE piyasa → sonra | sonra − piyasa (t) |
|---|---:|---:|---:|---:|---|---|
| İY/MS | 28170 | 1.9099 | 1.8889 | 1.8861 | 0.0047 → 0.0017 | -0.0028 (-4.44) |
| Kesin skor | 29854 | 2.8374 | 2.8011 | 2.7973 | 0.0006 → 0.0006 | -0.0038 (-8.31) |
| İY skoru | 28170 | 1.9264 | 1.9113 | 1.9114 | 0.0011 → 0.0020 | +0.0001 (0.52) |
| 2Y KG Var | 28170 | 0.5805 | 0.5765 | 0.5766 | 0.0052 → 0.0080 | +0.0001 (0.74) |

ROI ölçülemez: arşivde İY/MS, skor ve 2Y KG fiyatı yok.
