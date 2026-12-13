# Motor ve oran paneli

[Etkileşimli paneli indir](https://raw.githubusercontent.com/ramazanardic/futbol-dehasi/main/reports/ileri_kayit/panel.html). İndirilen HTML dosyasını tarayıcıda açınca veriler dakikada bir yenilenir.

Son kayıt turu (UTC) 2026-12-13T22:36:29+00:00.
Maç öncesi tahmin 598, doğrulanmış sonuç 394.

## Aynı maçlarda 1X2 kör testi

Karışım iki motora eşit ağırlıkla başlar. Bir maç için yalnız tahmin anından önce deftere giren sonuçlara göre ağırlık öğrenir. Brier ve log-loss düştükçe olasılık tahmini iyileşir.

| Motor | Maç | İsabet | Brier | Log-loss |
|---|---:|---:|---:|---:|
| Pro | 146 | %54.1 | 0.5805 | 0.9740 |
| Kapanış | 146 | %55.5 | 0.5589 | 0.9443 |
| Öğrenen karışım | 146 | %53.4 | 0.5675 | 0.9561 |

## Nesine oran hareketleri

Başlama gününe göre son veri bulunan günde, maç öncesi ilk ve son kayıt arasında en çok değişen 10 oran. Tüm değişimler ve iki gözlem saati [panel verisinde](panel.json).

| Gün (TSİ) | Maç | Pazar | İlk | Son | Değişim |
|---|---|---|---:|---:|---:|
| 2026-12-14 | Marathón – Motagua | MS 2 | 3.58 | 4.23 | +18.16% |
| 2026-12-14 | Marathón – Motagua | 2.5 Alt | 1.70 | 1.59 | -6.47% |
| 2026-12-14 | Marathón – Motagua | 2.5 Üst | 1.52 | 1.61 | +5.92% |
| 2026-12-14 | CD Guadalajara – Cruz Azul | İY/MS 1/1 | 3.10 | 2.92 | -5.81% |
| 2026-12-14 | Marathón – Motagua | MS 1 | 1.55 | 1.46 | -5.81% |
| 2026-12-14 | CD Guadalajara – Cruz Azul | İY/MS 2/2 | 4.81 | 5.08 | +5.61% |
| 2026-12-14 | CD Guadalajara – Cruz Azul | MS 2 | 2.84 | 2.98 | +4.93% |
| 2026-12-14 | CD Guadalajara – Cruz Azul | İY/MS 0/2 | 6.58 | 6.90 | +4.86% |
| 2026-12-14 | CD Guadalajara – Cruz Azul | MS 1 | 1.96 | 1.87 | -4.59% |
| 2026-12-14 | CD Guadalajara – Cruz Azul | İY 1 | 2.56 | 2.45 | -4.30% |
