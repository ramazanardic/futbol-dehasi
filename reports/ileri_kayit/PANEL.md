# Motor ve oran paneli

[Etkileşimli paneli indir](https://raw.githubusercontent.com/ramazanardic/futbol-dehasi/main/reports/ileri_kayit/panel.html). İndirilen HTML dosyasını tarayıcıda açınca veriler dakikada bir yenilenir.

Son kayıt turu (UTC) 2026-12-13T19:36:29+00:00.
Maç öncesi tahmin 619, doğrulanmış sonuç 226.

## Aynı maçlarda 1X2 kör testi

Karışım iki motora eşit ağırlıkla başlar. Bir maç için yalnız tahmin anından önce deftere giren sonuçlara göre ağırlık öğrenir. Brier ve log-loss düştükçe olasılık tahmini iyileşir.

| Motor | Maç | İsabet | Brier | Log-loss |
|---|---:|---:|---:|---:|
| Pro | 127 | %51.2 | 0.5962 | 0.9966 |
| Kapanış | 127 | %54.3 | 0.5751 | 0.9680 |
| Öğrenen karışım | 127 | %51.2 | 0.5854 | 0.9823 |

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
| 2026-12-14 | Antigua GFC – Xelajú MC | MS 2 | 4.84 | 4.68 | -3.31% |
| 2026-12-14 | CD Guadalajara – Cruz Azul | İY/MS 0/0 | 4.40 | 4.53 | +2.95% |
| 2026-12-14 | CD Guadalajara – Cruz Azul | İY 2 | 3.47 | 3.37 | -2.88% |
| 2026-12-14 | CD Guadalajara – Cruz Azul | MS 2 | 2.84 | 2.76 | -2.82% |
