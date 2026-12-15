# Motor ve oran paneli

[Etkileşimli paneli indir](https://raw.githubusercontent.com/ramazanardic/futbol-dehasi/main/reports/ileri_kayit/panel.html). İndirilen HTML dosyasını tarayıcıda açınca veriler dakikada bir yenilenir.

Son kayıt turu (UTC) 2026-12-15T12:24:42+00:00.
Maç öncesi tahmin 707, doğrulanmış sonuç 615.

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
| 2026-12-15 | Colchester United U21 – Coventry City U21 | MS 1 | 3.04 | 4.47 | +47.04% |
| 2026-12-15 | Colchester United U21 – Coventry City U21 | Hnd(+1) 1 | 1.72 | 2.26 | +31.40% |
| 2026-12-15 | Colchester United U21 – Coventry City U21 | 2Y 1 | 2.98 | 3.91 | +31.21% |
| 2026-12-15 | Adelaide United – Brisbane Roar | Skor 5-1 | 86.00 | 110.00 | +27.91% |
| 2026-12-15 | Colchester United U21 – Coventry City U21 | Hnd(+1) 2 | 2.16 | 1.65 | -23.61% |
| 2026-12-15 | Al-Hazem Saudi Club – Al-Qadisiyah | MS 1 + 3.5 Üst | 16.80 | 13.30 | -20.83% |
| 2026-12-15 | Colchester United U21 – Coventry City U21 | Dep 2.5 Alt | 1.53 | 1.84 | +20.26% |
| 2026-12-15 | Adelaide United – Brisbane Roar | Skor 4-0 | 44.50 | 53.00 | +19.10% |
| 2026-12-15 | Adelaide United – Brisbane Roar | Skor 4-2 | 40.50 | 48.00 | +18.52% |
| 2026-12-15 | Adelaide United – Brisbane Roar | Skor 4-1 | 30.00 | 35.50 | +18.33% |
