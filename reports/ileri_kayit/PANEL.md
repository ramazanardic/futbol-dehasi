# Motor ve oran paneli

[Etkileşimli paneli indir](https://raw.githubusercontent.com/ramazanardic/futbol-dehasi/main/reports/ileri_kayit/panel.html). İndirilen HTML dosyasını tarayıcıda açınca veriler dakikada bir yenilenir.

Son kayıt turu (UTC) 2026-12-16T05:26:42+00:00.
Maç öncesi tahmin 740, doğrulanmış sonuç 642.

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
| 2026-12-16 | Gamba Osaka – Kashiwa Reysol | Skor 4-2 | 86.00 | 105.00 | +22.09% |
| 2026-12-16 | Gamba Osaka – Kashiwa Reysol | 6+ Gol | 8.88 | 10.80 | +21.62% |
| 2026-12-16 | Gamba Osaka – Kashiwa Reysol | Skor 3-3 | 41.00 | 49.50 | +20.73% |
| 2026-12-16 | Persija Jakarta – Madura United FC | MS 2 | 8.25 | 6.78 | -17.82% |
| 2026-12-16 | Gamba Osaka – Kashiwa Reysol | Skor 2-4 | 42.00 | 49.00 | +16.67% |
| 2026-12-16 | Gamba Osaka – Kashiwa Reysol | MS 1 + 4.5 Üst | 14.80 | 17.25 | +16.55% |
| 2026-12-16 | Persija Jakarta – Madura United FC | 2Y 2 | 6.78 | 5.76 | -15.04% |
| 2026-12-16 | Gamba Osaka – Kashiwa Reysol | MS 2 + 4.5 Üst | 6.73 | 7.67 | +13.97% |
| 2026-12-16 | Gamba Osaka – Kashiwa Reysol | Skor 4-1 | 79.00 | 90.00 | +13.92% |
| 2026-12-16 | Gamba Osaka – Kashiwa Reysol | Skor 1-5 | 73.00 | 83.00 | +13.70% |
