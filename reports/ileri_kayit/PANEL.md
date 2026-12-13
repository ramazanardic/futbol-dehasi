# Motor ve oran paneli

[Etkileşimli paneli indir](https://raw.githubusercontent.com/ramazanardic/futbol-dehasi/main/reports/ileri_kayit/panel.html). İndirilen HTML dosyasını tarayıcıda açınca veriler dakikada bir yenilenir.

Son kayıt turu (UTC) 2026-12-13T18:21:06+00:00.
Maç öncesi tahmin 618, doğrulanmış sonuç 215.

## Aynı maçlarda 1X2 kör testi

Karışım iki motora eşit ağırlıkla başlar. Bir maç için yalnız tahmin anından önce deftere giren sonuçlara göre ağırlık öğrenir. Brier ve log-loss düştükçe olasılık tahmini iyileşir.

| Motor | Maç | İsabet | Brier | Log-loss |
|---|---:|---:|---:|---:|
| Pro | 119 | %49.6 | 0.6015 | 1.0040 |
| Kapanış | 119 | %52.9 | 0.5788 | 0.9726 |
| Öğrenen karışım | 119 | %49.6 | 0.5898 | 0.9878 |

## Nesine oran hareketleri

Başlama gününe göre son veri bulunan günde, maç öncesi ilk ve son kayıt arasında en çok değişen 10 oran. Tüm değişimler ve iki gözlem saati [panel verisinde](panel.json).

| Gün (TSİ) | Maç | Pazar | İlk | Son | Değişim |
|---|---|---|---:|---:|---:|
| 2026-12-14 | Marathón – Motagua | MS 2 | 3.58 | 3.70 | +3.35% |
| 2026-12-14 | CD Guadalajara – Cruz Azul | İY/MS 1/2 | 34.00 | 33.00 | -2.94% |
| 2026-12-14 | CD Guadalajara – Cruz Azul | 2.5 Alt | 1.59 | 1.63 | +2.52% |
| 2026-12-14 | CD Guadalajara – Cruz Azul | İY/MS 1/0 | 12.95 | 12.65 | -2.32% |
| 2026-12-14 | CD Guadalajara – Cruz Azul | 2.5 Üst | 1.75 | 1.71 | -2.29% |
| 2026-12-14 | CD Guadalajara – Cruz Azul | İY/MS 2/0 | 13.45 | 13.15 | -2.23% |
| 2026-12-14 | CD Guadalajara – Cruz Azul | İY/MS 2/1 | 26.50 | 26.00 | -1.89% |
| 2026-12-14 | Marathón – Motagua | 2.5 Alt | 1.70 | 1.67 | -1.76% |
| 2026-12-14 | CD Guadalajara – Cruz Azul | İY X | 1.91 | 1.94 | +1.57% |
| 2026-12-14 | CD Guadalajara – Cruz Azul | İY/MS 0/0 | 4.40 | 4.46 | +1.36% |
