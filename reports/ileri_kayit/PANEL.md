# Motor ve oran paneli

[Etkileşimli paneli indir](https://raw.githubusercontent.com/ramazanardic/futbol-dehasi/main/reports/ileri_kayit/panel.html). İndirilen HTML dosyasını tarayıcıda açınca veriler dakikada bir yenilenir.

Son kayıt turu (UTC) 2026-12-15T21:55:36+00:00.
Maç öncesi tahmin 712, doğrulanmış sonuç 638.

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
| 2026-12-16 | América de Cali – Once Caldas | MS X | 2.62 | 2.67 | +1.91% |
| 2026-12-16 | América de Cali – Once Caldas | MS 1 | 1.78 | 1.76 | -1.12% |
| 2026-12-16 | América de Cali – Once Caldas | Hnd(-1) X | 3.15 | 3.12 | -0.95% |
| 2026-12-16 | América de Cali – Once Caldas | 2Y 1 | 2.16 | 2.14 | -0.93% |
| 2026-12-16 | América de Cali – Once Caldas | Hnd(-1) 1 | 3.36 | 3.33 | -0.89% |
| 2026-12-16 | América de Cali – Once Caldas | Hnd(-1) 2 | 1.45 | 1.46 | +0.69% |
| 2026-12-16 | América de Cali – Once Caldas | KG Yok | 1.49 | 1.48 | -0.67% |
| 2026-12-16 | América de Cali – Once Caldas | 2Y 2 | 3.43 | 3.45 | +0.58% |
| 2026-12-16 | América de Cali – Once Caldas | KG Var | 1.73 | 1.74 | +0.58% |
| 2026-12-16 | América de Cali – Once Caldas | Dep 0.5 Alt | 1.98 | 1.97 | -0.51% |
