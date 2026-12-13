# Motor ve oran paneli

[Etkileşimli paneli indir](https://raw.githubusercontent.com/ramazanardic/futbol-dehasi/main/reports/ileri_kayit/panel.html). İndirilen HTML dosyasını tarayıcıda açınca veriler dakikada bir yenilenir.

Son kayıt turu (UTC) 2026-12-13T20:36:25+00:00.
Maç öncesi tahmin 598, doğrulanmış sonuç 380.

## Aynı maçlarda 1X2 kör testi

Karışım iki motora eşit ağırlıkla başlar. Bir maç için yalnız tahmin anından önce deftere giren sonuçlara göre ağırlık öğrenir. Brier ve log-loss düştükçe olasılık tahmini iyileşir.

| Motor | Maç | İsabet | Brier | Log-loss |
|---|---:|---:|---:|---:|
| Pro | 139 | %53.2 | 0.5886 | 0.9851 |
| Kapanış | 139 | %55.4 | 0.5666 | 0.9560 |
| Öğrenen karışım | 139 | %53.2 | 0.5757 | 0.9684 |

## Nesine oran hareketleri

Başlama gününe göre son veri bulunan günde, maç öncesi ilk ve son kayıt arasında en çok değişen 10 oran. Tüm değişimler ve iki gözlem saati [panel verisinde](panel.json).

| Gün (TSİ) | Maç | Pazar | İlk | Son | Değişim |
|---|---|---|---:|---:|---:|
| 2026-12-14 | Marathón – Motagua | MS 2 | 3.58 | 4.23 | +18.16% |
| 2026-12-14 | Marathón – Motagua | 2.5 Alt | 1.70 | 1.59 | -6.47% |
| 2026-12-14 | Antigua GFC – Xelajú MC | 2.5 Alt | 1.82 | 1.71 | -6.04% |
| 2026-12-14 | Marathón – Motagua | 2.5 Üst | 1.52 | 1.61 | +5.92% |
| 2026-12-14 | Marathón – Motagua | MS 1 | 1.55 | 1.46 | -5.81% |
| 2026-12-14 | Antigua GFC – Xelajú MC | 2.5 Üst | 1.43 | 1.51 | +5.59% |
| 2026-12-14 | CD Guadalajara – Cruz Azul | İY/MS 1/2 | 34.00 | 32.50 | -4.41% |
| 2026-12-14 | CD Guadalajara – Cruz Azul | İY/MS 2/2 | 4.81 | 4.64 | -3.53% |
| 2026-12-14 | Antigua GFC – Xelajú MC | MS X | 3.82 | 3.70 | -3.14% |
| 2026-12-14 | CD Guadalajara – Cruz Azul | İY/MS 0/0 | 4.40 | 4.53 | +2.95% |
