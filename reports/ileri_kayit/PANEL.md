# Motor ve oran paneli

[Etkileşimli paneli indir](https://raw.githubusercontent.com/ramazanardic/futbol-dehasi/main/reports/ileri_kayit/panel.html). İndirilen HTML dosyasını tarayıcıda açınca veriler dakikada bir yenilenir.

Son kayıt turu (UTC) 2026-12-14T15:38:26+00:00.
Maç öncesi tahmin 659, doğrulanmış sonuç 588.

## Aynı maçlarda 1X2 kör testi

Karışım iki motora eşit ağırlıkla başlar. Bir maç için yalnız tahmin anından önce deftere giren sonuçlara göre ağırlık öğrenir. Brier ve log-loss düştükçe olasılık tahmini iyileşir.

| Motor | Maç | İsabet | Brier | Log-loss |
|---|---:|---:|---:|---:|
| Pro | 155 | %52.9 | 0.5878 | 0.9835 |
| Kapanış | 155 | %54.8 | 0.5623 | 0.9490 |
| Öğrenen karışım | 155 | %52.9 | 0.5726 | 0.9630 |

## Nesine oran hareketleri

Başlama gününe göre son veri bulunan günde, maç öncesi ilk ve son kayıt arasında en çok değişen 10 oran. Tüm değişimler ve iki gözlem saati [panel verisinde](panel.json).

| Gün (TSİ) | Maç | Pazar | İlk | Son | Değişim |
|---|---|---|---:|---:|---:|
| 2026-12-14 | Al Sadd – Al-Rayyan | MS 1 + 3.5 Üst | 4.35 | 5.51 | +26.67% |
| 2026-12-14 | Al Sadd – Al-Rayyan | 6+ Gol | 4.37 | 5.33 | +21.97% |
| 2026-12-14 | Al Sadd – Al-Rayyan | MS 2 + 2.5 Alt | 8.34 | 6.80 | -18.47% |
| 2026-12-14 | Al Sadd – Al-Rayyan | MS 1 + KG Yok | 26.00 | 21.20 | -18.46% |
| 2026-12-14 | Al Sadd – Al-Rayyan | MS 1 + 2.5 Üst | 2.86 | 3.38 | +18.18% |
| 2026-12-14 | Antigua GFC – Xelajú MC | 2.5 Üst | 1.43 | 1.69 | +18.18% |
| 2026-12-14 | Marathón – Motagua | MS 2 | 3.58 | 4.23 | +18.16% |
| 2026-12-14 | Al Sadd – Al-Rayyan | MS 1 + KG Var | 3.29 | 3.88 | +17.93% |
| 2026-12-14 | Al Sadd – Al-Rayyan | MS 2 + KG Yok | 5.36 | 4.42 | -17.54% |
| 2026-12-14 | Al Sadd – Al-Rayyan | 2.5 Alt | 2.87 | 2.37 | -17.42% |
