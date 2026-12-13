# Motor ve oran paneli

[Etkileşimli paneli indir](https://raw.githubusercontent.com/ramazanardic/futbol-dehasi/main/reports/ileri_kayit/panel.html). İndirilen HTML dosyasını tarayıcıda açınca veriler dakikada bir yenilenir.

Son kayıt turu (UTC) 2026-12-13T16:21:57+00:00.
Maç öncesi tahmin 618, doğrulanmış sonuç 193.

## Aynı maçlarda 1X2 kör testi

Karışım iki motora eşit ağırlıkla başlar. Bir maç için yalnız tahmin anından önce deftere giren sonuçlara göre ağırlık öğrenir. Brier ve log-loss düştükçe olasılık tahmini iyileşir.

| Motor | Maç | İsabet | Brier | Log-loss |
|---|---:|---:|---:|---:|
| Pro | 109 | %48.6 | 0.6100 | 1.0156 |
| Kapanış | 109 | %52.3 | 0.5884 | 0.9858 |
| Öğrenen karışım | 109 | %48.6 | 0.6003 | 1.0024 |

## Nesine oran hareketleri

Başlama gününe göre son veri bulunan günde, maç öncesi ilk ve son kayıt arasında en çok değişen 10 oran. Tüm değişimler ve iki gözlem saati [panel verisinde](panel.json).

| Gün (TSİ) | Maç | Pazar | İlk | Son | Değişim |
|---|---|---|---:|---:|---:|
| 2026-12-14 | CD Guadalajara – Cruz Azul | 2.5 Alt | 1.59 | 1.56 | -1.89% |
| 2026-12-14 | CD Guadalajara – Cruz Azul | İY/MS 2/1 | 26.50 | 27.00 | +1.89% |
| 2026-12-14 | CD Guadalajara – Cruz Azul | İY/MS 2/0 | 13.45 | 13.70 | +1.86% |
| 2026-12-14 | CD Guadalajara – Cruz Azul | 2.5 Üst | 1.75 | 1.78 | +1.71% |
| 2026-12-14 | CD Guadalajara – Cruz Azul | İY/MS 1/2 | 34.00 | 34.50 | +1.47% |
| 2026-12-14 | CD Guadalajara – Cruz Azul | İY/MS 1/0 | 12.95 | 13.10 | +1.16% |
| 2026-12-14 | CD Guadalajara – Cruz Azul | İY/MS 0/1 | 4.96 | 4.91 | -1.01% |
| 2026-12-14 | CD Guadalajara – Cruz Azul | İY/MS 0/0 | 4.40 | 4.36 | -0.91% |
| 2026-12-14 | CD Guadalajara – Cruz Azul | İY/MS 0/2 | 6.58 | 6.52 | -0.91% |
| 2026-12-14 | CD Guadalajara – Cruz Azul | İY 1 | 2.56 | 2.58 | +0.78% |
