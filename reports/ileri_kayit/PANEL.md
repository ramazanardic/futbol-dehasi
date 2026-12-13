# Motor ve oran paneli

[Etkileşimli paneli indir](https://raw.githubusercontent.com/ramazanardic/futbol-dehasi/main/reports/ileri_kayit/panel.html). İndirilen HTML dosyasını tarayıcıda açınca veriler dakikada bir yenilenir.

Son kayıt turu (UTC) 2026-12-13T13:23:16+00:00.
Maç öncesi tahmin 636, doğrulanmış sonuç 166.

## Aynı maçlarda 1X2 kör testi

Karışım iki motora eşit ağırlıkla başlar. Bir maç için yalnız tahmin anından önce deftere giren sonuçlara göre ağırlık öğrenir. Brier ve log-loss düştükçe olasılık tahmini iyileşir.

| Motor | Maç | İsabet | Brier | Log-loss |
|---|---:|---:|---:|---:|
| Pro | 90 | %50.0 | 0.6029 | 1.0068 |
| Kapanış | 90 | %56.7 | 0.5680 | 0.9576 |
| Öğrenen karışım | 90 | %52.2 | 0.5827 | 0.9780 |

## Nesine oran hareketleri

Başlama gününe göre son veri bulunan günde, maç öncesi ilk ve son kayıt arasında en çok değişen 10 oran. Tüm değişimler ve iki gözlem saati [panel verisinde](panel.json).

| Gün (TSİ) | Maç | Pazar | İlk | Son | Değişim |
|---|---|---|---:|---:|---:|
| 2026-12-13 | Fagiano Okayama – Kashiwa Reysol | İY/MS 1/1 | 6.26 | 8.27 | +32.11% |
| 2026-12-13 | Hearts – Motherwell | İY/MS 2/2 | 8.14 | 10.70 | +31.45% |
| 2026-12-13 | Hearts – Motherwell | MS 2 | 4.72 | 6.15 | +30.30% |
| 2026-12-13 | Fagiano Okayama – Kashiwa Reysol | MS 1 | 3.60 | 4.67 | +29.72% |
| 2026-12-13 | Hearts – Motherwell | İY/MS 0/2 | 11.00 | 14.05 | +27.73% |
| 2026-12-13 | Fagiano Okayama – Kashiwa Reysol | İY/MS 0/1 | 8.09 | 10.20 | +26.08% |
| 2026-12-13 | Mumbai City – Emami East Bengal FC | MS 2 | 2.08 | 2.58 | +24.04% |
| 2026-12-13 | Lillestrøm SK – Tromsø | İY/MS 1/1 | 3.48 | 4.31 | +23.85% |
| 2026-12-13 | C.S. Cartaginés – Sporting San Jose FC | MS 1 | 1.52 | 1.86 | +22.37% |
| 2026-12-13 | Central Coast Mariners Women – Brisbane Roar FC Women | MS 2 | 3.70 | 4.50 | +21.62% |
