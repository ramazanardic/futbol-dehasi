# Motor ve oran paneli

[Etkileşimli paneli indir](https://raw.githubusercontent.com/ramazanardic/futbol-dehasi/main/reports/ileri_kayit/panel.html). İndirilen HTML dosyasını tarayıcıda açınca veriler dakikada bir yenilenir.

Son kayıt turu (UTC) 2026-12-15T09:24:36+00:00.
Maç öncesi tahmin 706, doğrulanmış sonuç 614.

## Aynı maçlarda 1X2 kör testi

Karışım iki motora eşit ağırlıkla başlar. Bir maç için yalnız tahmin anından önce deftere giren sonuçlara göre ağırlık öğrenir. Brier ve log-loss düştükçe olasılık tahmini iyileşir.

| Motor | Maç | İsabet | Brier | Log-loss |
|---|---:|---:|---:|---:|
| Pro | 161 | %53.4 | 0.5849 | 0.9797 |
| Kapanış | 161 | %54.7 | 0.5642 | 0.9532 |
| Öğrenen karışım | 161 | %52.8 | 0.5741 | 0.9666 |
| Log-Pool karışım | 161 | %54.7 | 0.5642 | 0.9532 |

## Nesine oran hareketleri

Başlama gününe göre son veri bulunan günde, maç öncesi ilk ve son kayıt arasında en çok değişen 10 oran. Tüm değişimler ve iki gözlem saati [panel verisinde](panel.json).

| Gün (TSİ) | Maç | Pazar | İlk | Son | Değişim |
|---|---|---|---:|---:|---:|
| 2026-12-15 | Adelaide United – Brisbane Roar | Skor 5-1 | 86.00 | 110.00 | +27.91% |
| 2026-12-15 | Colchester United U21 – Coventry City U21 | MS 1 | 3.04 | 3.63 | +19.41% |
| 2026-12-15 | Adelaide United – Brisbane Roar | Skor 4-0 | 44.50 | 53.00 | +19.10% |
| 2026-12-15 | Adelaide United – Brisbane Roar | Skor 4-2 | 40.50 | 48.00 | +18.52% |
| 2026-12-15 | Adelaide United – Brisbane Roar | Skor 4-1 | 30.00 | 35.50 | +18.33% |
| 2026-12-15 | Adelaide United – Brisbane Roar | MS 1 + 4.5 Üst | 6.95 | 8.13 | +16.98% |
| 2026-12-15 | Adelaide United – Brisbane Roar | MS 1 + 3.5 Üst | 4.46 | 5.13 | +15.02% |
| 2026-12-15 | Adelaide United – Brisbane Roar | Skor 0-4 | 84.00 | 73.00 | -13.10% |
| 2026-12-15 | Adelaide United – Brisbane Roar | Ev 2.5 Üst | 3.26 | 3.68 | +12.88% |
| 2026-12-15 | Al-Hazem Saudi Club – Al-Qadisiyah | MS 1 + 3.5 Üst | 16.80 | 14.65 | -12.80% |
