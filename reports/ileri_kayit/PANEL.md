# Motor ve oran paneli

[Etkileşimli paneli indir](https://raw.githubusercontent.com/ramazanardic/futbol-dehasi/main/reports/ileri_kayit/panel.html). İndirilen HTML dosyasını tarayıcıda açınca veriler dakikada bir yenilenir.

Son kayıt turu (UTC) 2026-12-13T17:21:05+00:00.
Maç öncesi tahmin 618, doğrulanmış sonuç 198.

## Aynı maçlarda 1X2 kör testi

Karışım iki motora eşit ağırlıkla başlar. Bir maç için yalnız tahmin anından önce deftere giren sonuçlara göre ağırlık öğrenir. Brier ve log-loss düştükçe olasılık tahmini iyileşir.

| Motor | Maç | İsabet | Brier | Log-loss |
|---|---:|---:|---:|---:|
| Pro | 113 | %49.6 | 0.6014 | 1.0037 |
| Kapanış | 113 | %53.1 | 0.5776 | 0.9706 |
| Öğrenen karışım | 113 | %49.6 | 0.5892 | 0.9867 |

## Nesine oran hareketleri

Başlama gününe göre son veri bulunan günde, maç öncesi ilk ve son kayıt arasında en çok değişen 10 oran. Tüm değişimler ve iki gözlem saati [panel verisinde](panel.json).

| Gün (TSİ) | Maç | Pazar | İlk | Son | Değişim |
|---|---|---|---:|---:|---:|
| 2026-12-14 | Marathón – Motagua | MS 2 | 3.58 | 3.70 | +3.35% |
| 2026-12-14 | Marathón – Motagua | 2.5 Alt | 1.70 | 1.67 | -1.76% |
| 2026-12-14 | Marathón – Motagua | MS 1 | 1.55 | 1.53 | -1.29% |
| 2026-12-14 | Marathón – Motagua | MS X | 3.08 | 3.05 | -0.97% |
| 2026-12-14 | Marathón – Motagua | 2.5 Üst | 1.52 | 1.53 | +0.66% |
| 2026-12-14 | CD Guadalajara – Cruz Azul | 2.5 Üst | 1.75 | 1.76 | +0.57% |
| 2026-12-14 | CD Guadalajara – Cruz Azul | İY/MS 2/0 | 13.45 | 13.50 | +0.37% |
| 2026-12-14 | CD Guadalajara – Cruz Azul | İY/MS 0/0 | 4.40 | 4.39 | -0.23% |
| 2026-12-14 | CD Guadalajara – Cruz Azul | İY/MS 0/1 | 4.96 | 4.95 | -0.20% |
| 2026-12-14 | CD Guadalajara – Cruz Azul | İY/MS 0/2 | 6.58 | 6.57 | -0.15% |
