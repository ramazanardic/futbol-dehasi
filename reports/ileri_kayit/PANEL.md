# Motor ve oran paneli

[Etkileşimli paneli indir](https://raw.githubusercontent.com/ramazanardic/futbol-dehasi/main/reports/ileri_kayit/panel.html). İndirilen HTML dosyasını tarayıcıda açınca veriler dakikada bir yenilenir.

Son kayıt turu (UTC) 2026-12-13T18:36:36+00:00.
Maç öncesi tahmin 618, doğrulanmış sonuç 217.

## Aynı maçlarda 1X2 kör testi

Karışım iki motora eşit ağırlıkla başlar. Bir maç için yalnız tahmin anından önce deftere giren sonuçlara göre ağırlık öğrenir. Brier ve log-loss düştükçe olasılık tahmini iyileşir.

| Motor | Maç | İsabet | Brier | Log-loss |
|---|---:|---:|---:|---:|
| Pro | 121 | %49.6 | 0.6044 | 1.0080 |
| Kapanış | 121 | %52.9 | 0.5797 | 0.9738 |
| Öğrenen karışım | 121 | %49.6 | 0.5906 | 0.9888 |

## Nesine oran hareketleri

Başlama gününe göre son veri bulunan günde, maç öncesi ilk ve son kayıt arasında en çok değişen 10 oran. Tüm değişimler ve iki gözlem saati [panel verisinde](panel.json).

| Gün (TSİ) | Maç | Pazar | İlk | Son | Değişim |
|---|---|---|---:|---:|---:|
| 2026-12-14 | CD Guadalajara – Cruz Azul | İY/MS 1/2 | 34.00 | 32.50 | -4.41% |
| 2026-12-14 | CD Guadalajara – Cruz Azul | İY/MS 2/2 | 4.81 | 4.64 | -3.53% |
| 2026-12-14 | Marathón – Motagua | MS 2 | 3.58 | 3.70 | +3.35% |
| 2026-12-14 | CD Guadalajara – Cruz Azul | İY/MS 0/0 | 4.40 | 4.53 | +2.95% |
| 2026-12-14 | CD Guadalajara – Cruz Azul | İY 2 | 3.47 | 3.37 | -2.88% |
| 2026-12-14 | CD Guadalajara – Cruz Azul | MS 2 | 2.84 | 2.76 | -2.82% |
| 2026-12-14 | CD Guadalajara – Cruz Azul | 2.5 Alt | 1.59 | 1.63 | +2.52% |
| 2026-12-14 | CD Guadalajara – Cruz Azul | 2.5 Üst | 1.75 | 1.71 | -2.29% |
| 2026-12-14 | CD Guadalajara – Cruz Azul | İY/MS 2/1 | 26.50 | 26.00 | -1.89% |
| 2026-12-14 | Marathón – Motagua | 2.5 Alt | 1.70 | 1.67 | -1.76% |
