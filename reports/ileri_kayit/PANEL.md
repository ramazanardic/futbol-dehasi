# Motor ve oran paneli

[Etkileşimli paneli indir](https://raw.githubusercontent.com/ramazanardic/futbol-dehasi/main/reports/ileri_kayit/panel.html). İndirilen HTML dosyasını tarayıcıda açınca veriler dakikada bir yenilenir.

Son kayıt turu (UTC) 2026-12-13T21:36:22+00:00.
Maç öncesi tahmin 598, doğrulanmış sonuç 383.

## Aynı maçlarda 1X2 kör testi

Karışım iki motora eşit ağırlıkla başlar. Bir maç için yalnız tahmin anından önce deftere giren sonuçlara göre ağırlık öğrenir. Brier ve log-loss düştükçe olasılık tahmini iyileşir.

| Motor | Maç | İsabet | Brier | Log-loss |
|---|---:|---:|---:|---:|
| Pro | 141 | %53.9 | 0.5854 | 0.9807 |
| Kapanış | 141 | %55.3 | 0.5648 | 0.9534 |
| Öğrenen karışım | 141 | %53.2 | 0.5737 | 0.9655 |

## Nesine oran hareketleri

Başlama gününe göre son veri bulunan günde, maç öncesi ilk ve son kayıt arasında en çok değişen 10 oran. Tüm değişimler ve iki gözlem saati [panel verisinde](panel.json).

| Gün (TSİ) | Maç | Pazar | İlk | Son | Değişim |
|---|---|---|---:|---:|---:|
| 2026-12-14 | Marathón – Motagua | MS 2 | 3.58 | 4.23 | +18.16% |
| 2026-12-14 | Marathón – Motagua | 2.5 Alt | 1.70 | 1.59 | -6.47% |
| 2026-12-14 | Marathón – Motagua | 2.5 Üst | 1.52 | 1.61 | +5.92% |
| 2026-12-14 | Marathón – Motagua | MS 1 | 1.55 | 1.46 | -5.81% |
| 2026-12-14 | CD Guadalajara – Cruz Azul | İY/MS 1/2 | 34.00 | 32.50 | -4.41% |
| 2026-12-14 | CD Guadalajara – Cruz Azul | İY/MS 2/2 | 4.81 | 4.64 | -3.53% |
| 2026-12-14 | Antigua GFC – Xelajú MC | MS 2 | 4.84 | 5.01 | +3.51% |
| 2026-12-14 | CD Guadalajara – Cruz Azul | İY/MS 0/0 | 4.40 | 4.53 | +2.95% |
| 2026-12-14 | CD Guadalajara – Cruz Azul | İY 2 | 3.47 | 3.37 | -2.88% |
| 2026-12-14 | PSIM Yogyakarta – Arema | MS 2 | 2.81 | 2.89 | +2.85% |
