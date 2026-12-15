# Motor ve oran paneli

[Etkileşimli paneli indir](https://raw.githubusercontent.com/ramazanardic/futbol-dehasi/main/reports/ileri_kayit/panel.html). İndirilen HTML dosyasını tarayıcıda açınca veriler dakikada bir yenilenir.

Son kayıt turu (UTC) 2026-12-15T17:40:10+00:00.
Maç öncesi tahmin 711, doğrulanmış sonuç 616.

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
| 2026-12-16 | América de Cali – Once Caldas | 2.5 Üst | 1.98 | 1.91 | -3.54% |
| 2026-12-16 | América de Cali – Once Caldas | Dep 0.5 Alt | 1.98 | 2.04 | +3.03% |
| 2026-12-16 | América de Cali – Once Caldas | KG Var | 1.73 | 1.68 | -2.89% |
| 2026-12-16 | América de Cali – Once Caldas | KG Yok | 1.49 | 1.53 | +2.68% |
| 2026-12-16 | América de Cali – Once Caldas | Ev 1.5 Üst | 2.00 | 1.95 | -2.50% |
| 2026-12-16 | América de Cali – Once Caldas | İY 0.5 Alt | 2.13 | 2.18 | +2.35% |
| 2026-12-16 | América de Cali – Once Caldas | 2.5 Alt | 1.35 | 1.38 | +2.22% |
| 2026-12-16 | América de Cali – Once Caldas | Dep 0.5 Üst | 1.35 | 1.32 | -2.22% |
| 2026-12-16 | América de Cali – Once Caldas | İY 0.5 Üst | 1.29 | 1.27 | -1.55% |
| 2026-12-16 | América de Cali – Once Caldas | 2Y X | 2.02 | 2.05 | +1.49% |
