# Motor ve oran paneli

[Etkileşimli paneli indir](https://raw.githubusercontent.com/ramazanardic/futbol-dehasi/main/reports/ileri_kayit/panel.html). İndirilen HTML dosyasını tarayıcıda açınca veriler dakikada bir yenilenir.

Son kayıt turu (UTC) 2026-12-15T15:40:21+00:00.
Maç öncesi tahmin 711, doğrulanmış sonuç 615.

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
| 2026-12-16 | América de Cali – Once Caldas | 2.5 Alt | 1.35 | 1.38 | +2.22% |
| 2026-12-16 | América de Cali – Once Caldas | 2Y X | 2.02 | 2.05 | +1.49% |
| 2026-12-16 | América de Cali – Once Caldas | 2Y 2 | 3.43 | 3.40 | -0.87% |
| 2026-12-16 | América de Cali – Once Caldas | 2Y 1 | 2.16 | 2.15 | -0.46% |
