# Motor ve oran paneli

[Etkileşimli paneli indir](https://raw.githubusercontent.com/ramazanardic/futbol-dehasi/main/reports/ileri_kayit/panel.html). İndirilen HTML dosyasını tarayıcıda açınca veriler dakikada bir yenilenir.

Son kayıt turu (UTC) 2026-12-13T15:04:50+00:00.
Maç öncesi tahmin 638, doğrulanmış sonuç 177.

## Aynı maçlarda 1X2 kör testi

Karışım iki motora eşit ağırlıkla başlar. Bir maç için yalnız tahmin anından önce deftere giren sonuçlara göre ağırlık öğrenir. Brier ve log-loss düştükçe olasılık tahmini iyileşir.

| Motor | Maç | İsabet | Brier | Log-loss |
|---|---:|---:|---:|---:|
| Pro | 98 | %50.0 | 0.6048 | 1.0079 |
| Kapanış | 98 | %56.1 | 0.5754 | 0.9664 |
| Öğrenen karışım | 98 | %52.0 | 0.5888 | 0.9851 |

## Nesine oran hareketleri

Başlama gününe göre son veri bulunan günde, maç öncesi ilk ve son kayıt arasında en çok değişen 10 oran. Tüm değişimler ve iki gözlem saati [panel verisinde](panel.json).

| Gün (TSİ) | Maç | Pazar | İlk | Son | Değişim |
|---|---|---|---:|---:|---:|
| 2026-12-13 | Hibernian – Rangers | İY/MS 1/1 | 7.71 | 10.40 | +34.89% |
| 2026-12-13 | Fagiano Okayama – Kashiwa Reysol | İY/MS 1/1 | 6.26 | 8.27 | +32.11% |
| 2026-12-13 | Hearts – Motherwell | İY/MS 2/2 | 8.14 | 10.70 | +31.45% |
| 2026-12-13 | Hibernian – Rangers | MS 1 | 4.43 | 5.82 | +31.38% |
| 2026-12-13 | Hearts – Motherwell | MS 2 | 4.72 | 6.15 | +30.30% |
| 2026-12-13 | Fagiano Okayama – Kashiwa Reysol | MS 1 | 3.60 | 4.67 | +29.72% |
| 2026-12-13 | Hearts – Motherwell | İY/MS 0/2 | 11.00 | 14.05 | +27.73% |
| 2026-12-13 | Fagiano Okayama – Kashiwa Reysol | İY/MS 0/1 | 8.09 | 10.20 | +26.08% |
| 2026-12-13 | Hibernian – Rangers | İY 1 | 4.68 | 5.86 | +25.21% |
| 2026-12-13 | Mumbai City – Emami East Bengal FC | MS 2 | 2.08 | 2.58 | +24.04% |
