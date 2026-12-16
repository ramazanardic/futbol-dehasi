# Motor ve oran paneli

[Etkileşimli paneli indir](https://raw.githubusercontent.com/ramazanardic/futbol-dehasi/main/reports/ileri_kayit/panel.html). İndirilen HTML dosyasını tarayıcıda açınca veriler dakikada bir yenilenir.

Son kayıt turu (UTC) 2026-12-16T00:11:22+00:00.
Maç öncesi tahmin 714, doğrulanmış sonuç 641.

## Aynı maçlarda 1X2 kör testi

Karışım iki motora eşit ağırlıkla başlar. Bir maç için yalnız tahmin anından önce deftere giren sonuçlara göre ağırlık öğrenir. Brier ve log-loss düştükçe olasılık tahmini iyileşir.

| Motor | Maç | İsabet | Brier | Log-loss |
|---|---:|---:|---:|---:|
| Pro | 168 | %53.6 | 0.5847 | 0.9793 |
| Kapanış | 168 | %54.2 | 0.5638 | 0.9527 |
| Öğrenen karışım | 168 | %52.4 | 0.5733 | 0.9655 |
| Log-Pool karışım | 168 | %54.2 | 0.5638 | 0.9527 |

## Nesine oran hareketleri

Başlama gününe göre son veri bulunan günde, maç öncesi ilk ve son kayıt arasında en çok değişen 10 oran. Tüm değişimler ve iki gözlem saati [panel verisinde](panel.json).

| Gün (TSİ) | Maç | Pazar | İlk | Son | Değişim |
|---|---|---|---:|---:|---:|
| 2026-12-16 | Persija Jakarta – Madura United FC | MS 2 | 8.25 | 7.82 | -5.21% |
| 2026-12-16 | Persija Jakarta – Madura United FC | 2Y 2 | 6.78 | 6.51 | -3.98% |
| 2026-12-16 | Persija Jakarta – Madura United FC | Hnd(-2) 1 | 2.49 | 2.56 | +2.81% |
| 2026-12-16 | Persija Jakarta – Madura United FC | Hnd(-2) 2 | 1.65 | 1.61 | -2.42% |
| 2026-12-16 | Persija Jakarta – Madura United FC | KG Var | 1.78 | 1.74 | -2.25% |
| 2026-12-16 | Persija Jakarta – Madura United FC | 2Y KG Var | 3.32 | 3.25 | -2.11% |
| 2026-12-16 | Persija Jakarta – Madura United FC | MS X | 4.84 | 4.74 | -2.07% |
| 2026-12-16 | Persija Jakarta – Madura United FC | Dep 0.5 Alt | 1.58 | 1.61 | +1.90% |
| 2026-12-16 | Persija Jakarta – Madura United FC | Dep 0.5 Üst | 1.62 | 1.59 | -1.85% |
| 2026-12-16 | Persija Jakarta – Madura United FC | 2Y 1 | 1.36 | 1.38 | +1.47% |
