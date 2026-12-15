# Motor ve oran paneli

[Etkileşimli paneli indir](https://raw.githubusercontent.com/ramazanardic/futbol-dehasi/main/reports/ileri_kayit/panel.html). İndirilen HTML dosyasını tarayıcıda açınca veriler dakikada bir yenilenir.

Son kayıt turu (UTC) 2026-12-15T02:09:01+00:00.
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
| 2026-12-15 | Adelaide United – Brisbane Roar | Skor 4-2 | 40.50 | 43.00 | +6.17% |
| 2026-12-15 | Adelaide United – Brisbane Roar | MS 1 + KG Yok | 17.35 | 16.40 | -5.48% |
| 2026-12-15 | Adelaide United – Brisbane Roar | Skor 0-0 | 14.60 | 13.85 | -5.14% |
| 2026-12-15 | Adelaide United – Brisbane Roar | Skor 4-1 | 30.00 | 31.50 | +5.00% |
| 2026-12-15 | Adelaide United – Brisbane Roar | 6+ Gol | 7.41 | 7.78 | +4.99% |
| 2026-12-15 | Adelaide United – Brisbane Roar | MS 1 + 4.5 Üst | 6.95 | 7.28 | +4.75% |
| 2026-12-15 | Adelaide United – Brisbane Roar | Skor 5-1 | 86.00 | 90.00 | +4.65% |
| 2026-12-15 | Adelaide United – Brisbane Roar | 4.5 Üst | 3.67 | 3.82 | +4.09% |
| 2026-12-15 | Adelaide United – Brisbane Roar | MS X + 3.5 Alt | 5.16 | 4.96 | -3.88% |
| 2026-12-15 | Adelaide United – Brisbane Roar | İY Skor 2-2 | 52.00 | 54.00 | +3.85% |
