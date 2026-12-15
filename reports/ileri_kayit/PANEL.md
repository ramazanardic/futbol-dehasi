# Motor ve oran paneli

[Etkileşimli paneli indir](https://raw.githubusercontent.com/ramazanardic/futbol-dehasi/main/reports/ileri_kayit/panel.html). İndirilen HTML dosyasını tarayıcıda açınca veriler dakikada bir yenilenir.

Son kayıt turu (UTC) 2026-12-15T06:09:09+00:00.
Maç öncesi tahmin 677, doğrulanmış sonuç 614.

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
| 2026-12-15 | Adelaide United – Brisbane Roar | Skor 5-1 | 86.00 | 105.00 | +22.09% |
| 2026-12-15 | Adelaide United – Brisbane Roar | Skor 4-0 | 44.50 | 52.00 | +16.85% |
| 2026-12-15 | Adelaide United – Brisbane Roar | Skor 4-1 | 30.00 | 34.50 | +15.00% |
| 2026-12-15 | Adelaide United – Brisbane Roar | Skor 0-4 | 84.00 | 72.00 | -14.29% |
| 2026-12-15 | Adelaide United – Brisbane Roar | MS 1 + 4.5 Üst | 6.95 | 7.85 | +12.95% |
| 2026-12-15 | Adelaide United – Brisbane Roar | Skor 0-3 | 31.50 | 27.50 | -12.70% |
| 2026-12-15 | Adelaide United – Brisbane Roar | Skor 4-2 | 40.50 | 45.50 | +12.35% |
| 2026-12-15 | Adelaide United – Brisbane Roar | MS 1 + 3.5 Üst | 4.46 | 5.00 | +12.11% |
| 2026-12-15 | Adelaide United – Brisbane Roar | Skor 1-4 | 49.00 | 43.50 | -11.22% |
| 2026-12-15 | Adelaide United – Brisbane Roar | Skor 3-0 | 19.40 | 21.45 | +10.57% |
