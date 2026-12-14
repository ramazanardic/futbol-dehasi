# Motor ve oran paneli

[Etkileşimli paneli indir](https://raw.githubusercontent.com/ramazanardic/futbol-dehasi/main/reports/ileri_kayit/panel.html). İndirilen HTML dosyasını tarayıcıda açınca veriler dakikada bir yenilenir.

Son kayıt turu (UTC) 2026-12-14T14:23:02+00:00.
Maç öncesi tahmin 668, doğrulanmış sonuç 409.

## Aynı maçlarda 1X2 kör testi

Karışım iki motora eşit ağırlıkla başlar. Bir maç için yalnız tahmin anından önce deftere giren sonuçlara göre ağırlık öğrenir. Brier ve log-loss düştükçe olasılık tahmini iyileşir.

| Motor | Maç | İsabet | Brier | Log-loss |
|---|---:|---:|---:|---:|
| Pro | 146 | %54.1 | 0.5805 | 0.9740 |
| Kapanış | 146 | %55.5 | 0.5589 | 0.9443 |
| Öğrenen karışım | 146 | %53.4 | 0.5675 | 0.9561 |

## Nesine oran hareketleri

Başlama gününe göre son veri bulunan günde, maç öncesi ilk ve son kayıt arasında en çok değişen 10 oran. Tüm değişimler ve iki gözlem saati [panel verisinde](panel.json).

| Gün (TSİ) | Maç | Pazar | İlk | Son | Değişim |
|---|---|---|---:|---:|---:|
| 2026-12-14 | Antigua GFC – Xelajú MC | 2.5 Üst | 1.43 | 1.69 | +18.18% |
| 2026-12-14 | Marathón – Motagua | MS 2 | 3.58 | 4.23 | +18.16% |
| 2026-12-14 | Smouha SC – Zamalek | MS 2 + 3.5 Üst | 9.90 | 11.60 | +17.17% |
| 2026-12-14 | Otelul Galati – Petrolul Ploiesti | 6+ Gol | 13.40 | 15.70 | +17.16% |
| 2026-12-14 | Police Tero F.C. – Chiangmai United | 2.5 Alt | 1.67 | 1.94 | +16.17% |
| 2026-12-14 | Antigua GFC – Xelajú MC | 2.5 Alt | 1.82 | 1.53 | -15.93% |
| 2026-12-14 | Smouha SC – Zamalek | MS 1 + 3.5 Üst | 18.05 | 20.55 | +13.85% |
| 2026-12-14 | Smouha SC – Zamalek | MS X + 2.5 Üst | 17.55 | 19.95 | +13.68% |
| 2026-12-14 | Smouha SC – Zamalek | MS X + 3.5 Üst | 17.35 | 19.70 | +13.54% |
| 2026-12-14 | Smouha SC – Zamalek | 4-5 Gol | 5.40 | 6.13 | +13.52% |
