# Motor ve oran paneli

[Etkileşimli paneli indir](https://raw.githubusercontent.com/ramazanardic/futbol-dehasi/main/reports/ileri_kayit/panel.html). İndirilen HTML dosyasını tarayıcıda açınca veriler dakikada bir yenilenir.

Son kayıt turu (UTC) 2026-12-15T23:11:12+00:00.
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
| 2026-12-16 | América de Cali – Once Caldas | 2.5 Üst | 1.98 | 2.06 | +4.04% |
| 2026-12-16 | Persija Jakarta – Madura United FC | 2Y 2 | 6.78 | 6.51 | -3.98% |
| 2026-12-16 | América de Cali – Once Caldas | Dep 0.5 Alt | 1.98 | 1.91 | -3.54% |
| 2026-12-16 | América de Cali – Once Caldas | KG Var | 1.73 | 1.79 | +3.47% |
| 2026-12-16 | América de Cali – Once Caldas | 2.5 Alt | 1.35 | 1.31 | -2.96% |
| 2026-12-16 | América de Cali – Once Caldas | İY 0.5 Alt | 2.13 | 2.07 | -2.82% |
| 2026-12-16 | Persija Jakarta – Madura United FC | Hnd(-2) 1 | 2.49 | 2.56 | +2.81% |
| 2026-12-16 | América de Cali – Once Caldas | KG Yok | 1.49 | 1.45 | -2.68% |
| 2026-12-16 | Persija Jakarta – Madura United FC | Hnd(-2) 2 | 1.65 | 1.61 | -2.42% |
