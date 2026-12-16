# Motor ve oran paneli

[Etkileşimli paneli indir](https://raw.githubusercontent.com/ramazanardic/futbol-dehasi/main/reports/ileri_kayit/panel.html). İndirilen HTML dosyasını tarayıcıda açınca veriler dakikada bir yenilenir.

Son kayıt turu (UTC) 2026-12-16T07:26:46+00:00.
Maç öncesi tahmin 751, doğrulanmış sonuç 642.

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
| 2026-12-16 | Gamba Osaka – Kashiwa Reysol | Skor 3-3 | 41.00 | 51.00 | +24.39% |
| 2026-12-16 | Persija Jakarta – Madura United FC | MS 2 | 8.25 | 6.35 | -23.03% |
| 2026-12-16 | Gamba Osaka – Kashiwa Reysol | Skor 4-2 | 86.00 | 105.00 | +22.09% |
| 2026-12-16 | Gamba Osaka – Kashiwa Reysol | MS 1 + 4.5 Üst | 14.80 | 17.95 | +21.28% |
| 2026-12-16 | Gamba Osaka – Kashiwa Reysol | 6+ Gol | 8.88 | 10.75 | +21.06% |
| 2026-12-16 | Persija Jakarta – Madura United FC | 2Y 2 | 6.78 | 5.44 | -19.76% |
| 2026-12-16 | Gamba Osaka – Kashiwa Reysol | Skor 4-1 | 79.00 | 94.00 | +18.99% |
| 2026-12-16 | Gamba Osaka – Kashiwa Reysol | MS 1 + 3.5 Üst | 9.35 | 11.00 | +17.65% |
| 2026-12-16 | Persija Jakarta – Madura United FC | Dep 0.5 Alt | 1.58 | 1.84 | +16.46% |
| 2026-12-16 | Manila Digger FC – Buriram United | 6+ Gol | 6.98 | 8.09 | +15.90% |
