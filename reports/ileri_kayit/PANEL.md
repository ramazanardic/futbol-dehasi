# Motor ve oran paneli

[Etkileşimli paneli indir](https://raw.githubusercontent.com/ramazanardic/futbol-dehasi/main/reports/ileri_kayit/panel.html). İndirilen HTML dosyasını tarayıcıda açınca veriler dakikada bir yenilenir.

Son kayıt turu (UTC) 2026-12-13T11:07:46+00:00.
Maç öncesi tahmin 632, doğrulanmış sonuç 163.

## Aynı maçlarda 1X2 kör testi

Karışım iki motora eşit ağırlıkla başlar. Bir maç için yalnız tahmin anından önce deftere giren sonuçlara göre ağırlık öğrenir. Brier ve log-loss düştükçe olasılık tahmini iyileşir.

| Motor | Maç | İsabet | Brier | Log-loss |
|---|---:|---:|---:|---:|
| Pro | 88 | %48.9 | 0.6127 | 1.0204 |
| Kapanış | 88 | %55.7 | 0.5772 | 0.9711 |
| Öğrenen karışım | 88 | %51.1 | 0.5922 | 0.9919 |

## Nesine oran hareketleri

Başlama gününe göre son veri bulunan günde, maç öncesi ilk ve son kayıt arasında en çok değişen 10 oran. Tüm değişimler ve iki gözlem saati [panel verisinde](panel.json).

| Gün (TSİ) | Maç | Pazar | İlk | Son | Değişim |
|---|---|---|---:|---:|---:|
| 2026-12-13 | Fagiano Okayama – Kashiwa Reysol | İY/MS 1/1 | 6.26 | 8.27 | +32.11% |
| 2026-12-13 | Fagiano Okayama – Kashiwa Reysol | MS 1 | 3.60 | 4.67 | +29.72% |
| 2026-12-13 | Hearts – Motherwell | İY/MS 2/2 | 8.14 | 10.30 | +26.54% |
| 2026-12-13 | Fagiano Okayama – Kashiwa Reysol | İY/MS 0/1 | 8.09 | 10.20 | +26.08% |
| 2026-12-13 | Hearts – Motherwell | MS 2 | 4.72 | 5.93 | +25.64% |
| 2026-12-13 | Mumbai City – Emami East Bengal FC | MS 2 | 2.08 | 2.58 | +24.04% |
| 2026-12-13 | Hearts – Motherwell | İY/MS 0/2 | 11.00 | 13.60 | +23.64% |
| 2026-12-13 | Lillestrøm SK – Tromsø | İY/MS 1/1 | 3.48 | 4.30 | +23.56% |
| 2026-12-13 | C.S. Cartaginés – Sporting San Jose FC | MS 2 | 3.76 | 2.91 | -22.61% |
| 2026-12-13 | Central Coast Mariners Women – Brisbane Roar FC Women | MS 2 | 3.70 | 4.50 | +21.62% |
