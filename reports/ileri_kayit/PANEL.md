# Motor ve oran paneli

[Etkileşimli paneli indir](https://raw.githubusercontent.com/ramazanardic/futbol-dehasi/main/reports/ileri_kayit/panel.html). İndirilen HTML dosyasını tarayıcıda açınca veriler dakikada bir yenilenir.

Son kayıt turu (UTC) 2026-12-15T04:09:12+00:00.
Maç öncesi tahmin 662, doğrulanmış sonuç 614.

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
| 2026-12-15 | Adelaide United – Brisbane Roar | Skor 4-0 | 44.50 | 49.50 | +11.24% |
| 2026-12-15 | Adelaide United – Brisbane Roar | Skor 0-3 | 31.50 | 28.50 | -9.52% |
| 2026-12-15 | Adelaide United – Brisbane Roar | Skor 0-4 | 84.00 | 76.00 | -9.52% |
| 2026-12-15 | Adelaide United – Brisbane Roar | Skor 5-1 | 86.00 | 94.00 | +9.30% |
| 2026-12-15 | Adelaide United – Brisbane Roar | Skor 4-1 | 30.00 | 32.50 | +8.33% |
| 2026-12-15 | Adelaide United – Brisbane Roar | Skor 3-0 | 19.40 | 20.90 | +7.73% |
| 2026-12-15 | Adelaide United – Brisbane Roar | Skor 1-4 | 49.00 | 45.50 | -7.14% |
| 2026-12-15 | Adelaide United – Brisbane Roar | Skor 2-4 | 57.00 | 53.00 | -7.02% |
| 2026-12-15 | Adelaide United – Brisbane Roar | Hnd(-1) 1 | 3.41 | 3.64 | +6.74% |
| 2026-12-15 | Adelaide United – Brisbane Roar | MS 1 + 3.5 Üst | 4.46 | 4.74 | +6.28% |
