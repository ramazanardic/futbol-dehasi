# Motor ve oran paneli

[Etkileşimli paneli indir](https://raw.githubusercontent.com/ramazanardic/futbol-dehasi/main/reports/ileri_kayit/panel.html). İndirilen HTML dosyasını tarayıcıda açınca veriler dakikada bir yenilenir.

Son kayıt turu (UTC) 2026-12-15T03:09:12+00:00.
Maç öncesi tahmin 660, doğrulanmış sonuç 614.

## Aynı maçlarda 1X2 kör testi

Karışım iki motora eşit ağırlıkla başlar. Bir maç için yalnız tahmin anından önce deftere giren sonuçlara göre ağırlık öğrenir. Brier ve log-loss düştükçe olasılık tahmini iyileşir.

| Motor | Maç | İsabet | Brier | Log-loss |
|---|---:|---:|---:|---:|
| Pro | 161 | %53.4 | 0.5849 | 0.9797 |
| Kapanış | 161 | %54.7 | 0.5642 | 0.9532 |
| Öğrenen karışım | 161 | %52.8 | 0.5741 | 0.9666 |

## Nesine oran hareketleri

Başlama gününe göre son veri bulunan günde, maç öncesi ilk ve son kayıt arasında en çok değişen 10 oran. Tüm değişimler ve iki gözlem saati [panel verisinde](panel.json).

| Gün (TSİ) | Maç | Pazar | İlk | Son | Değişim |
|---|---|---|---:|---:|---:|
| 2026-12-15 | Adelaide United – Brisbane Roar | Skor 5-1 | 86.00 | 90.00 | +4.65% |
| 2026-12-15 | Adelaide United – Brisbane Roar | Skor 4-1 | 30.00 | 31.00 | +3.33% |
| 2026-12-15 | Adelaide United – Brisbane Roar | Skor 3-3 | 33.50 | 32.50 | -2.99% |
| 2026-12-15 | Adelaide United – Brisbane Roar | MS X + 3.5 Alt | 5.16 | 5.03 | -2.52% |
| 2026-12-15 | Adelaide United – Brisbane Roar | Skor 4-2 | 40.50 | 41.50 | +2.47% |
| 2026-12-15 | Adelaide United – Brisbane Roar | MS X | 3.37 | 3.29 | -2.37% |
| 2026-12-15 | Adelaide United – Brisbane Roar | 2.5 Alt + KG Var | 7.21 | 7.04 | -2.36% |
| 2026-12-15 | Adelaide United – Brisbane Roar | MS X + 2.5 Alt | 5.15 | 5.03 | -2.33% |
| 2026-12-15 | Adelaide United – Brisbane Roar | İY/MS 2/0 | 12.90 | 12.60 | -2.33% |
| 2026-12-15 | Adelaide United – Brisbane Roar | MS 1 + KG Yok | 17.35 | 16.95 | -2.31% |
