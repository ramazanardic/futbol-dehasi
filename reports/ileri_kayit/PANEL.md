# Motor ve oran paneli

[Etkileşimli paneli indir](https://raw.githubusercontent.com/ramazanardic/futbol-dehasi/main/reports/ileri_kayit/panel.html). İndirilen HTML dosyasını tarayıcıda açınca veriler dakikada bir yenilenir.

Son kayıt turu (UTC) 2026-12-16T01:11:15+00:00.
Maç öncesi tahmin 721, doğrulanmış sonuç 641.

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
| 2026-12-16 | Persija Jakarta – Madura United FC | MS 2 | 8.25 | 7.74 | -6.18% |
| 2026-12-16 | Persija Jakarta – Madura United FC | 2Y 2 | 6.78 | 6.46 | -4.72% |
| 2026-12-16 | Persija Jakarta – Madura United FC | Hnd(-2) 2 | 1.65 | 1.60 | -3.03% |
| 2026-12-16 | Persija Jakarta – Madura United FC | Hnd(-2) 1 | 2.49 | 2.56 | +2.81% |
| 2026-12-16 | Persija Jakarta – Madura United FC | Dep 0.5 Alt | 1.58 | 1.62 | +2.53% |
| 2026-12-16 | Persija Jakarta – Madura United FC | MS X | 4.84 | 4.72 | -2.48% |
| 2026-12-16 | Persija Jakarta – Madura United FC | 2Y KG Var | 3.32 | 3.24 | -2.41% |
| 2026-12-16 | Persija Jakarta – Madura United FC | KG Var | 1.78 | 1.74 | -2.25% |
| 2026-12-16 | Persija Jakarta – Madura United FC | KG Yok | 1.46 | 1.49 | +2.05% |
| 2026-12-16 | Persija Jakarta – Madura United FC | Dep 0.5 Üst | 1.62 | 1.59 | -1.85% |
