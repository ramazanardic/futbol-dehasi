# Motor ve oran paneli

[Etkileşimli paneli indir](https://raw.githubusercontent.com/ramazanardic/futbol-dehasi/main/reports/ileri_kayit/panel.html). İndirilen HTML dosyasını tarayıcıda açınca veriler dakikada bir yenilenir.

Son kayıt turu (UTC) 2026-12-19T20:23:10+00:00.
Maç öncesi tahmin 1192, doğrulanmış sonuç 991.

## Aynı karar penceresinde 1X2 kör testi

Her iki tahmin de maçtan en az 60 dakika önce ve en fazla 5 dakika arayla kaydedilmiş olmalı.
Öğrenen karışım eşit ağırlıkla, Log-Pool Kapanış ile başlar. İkisi de ağırlığı yalnız karar anından önce bilinen sonuçlardan öğrenir. Brier ve log-loss düştükçe olasılık tahmini iyileşir.

| Motor | Maç | İsabet | Brier | Log-loss |
|---|---:|---:|---:|---:|
| Pro | 121 | %60.3 | 0.5558 | 0.9399 |
| Kapanış | 121 | %57.0 | 0.5583 | 0.9446 |
| Öğrenen karışım | 121 | %57.0 | 0.5544 | 0.9390 |
| Log-Pool karışım | 121 | %56.2 | 0.5572 | 0.9430 |

Eşli log-loss farkı (Pro − Kapanış, negatif = Pro iyi): -0.0047, gün kümeli bootstrap 95% aralığı -0.0749 / +0.0094, 121 maç. Sonuç: örneklem küçük (en az 500 eşli maç gerekir): üstünlük iddiası yok.

Eşleşme kapsamı (sonuç bekleyenler dahil): Pro kaydı yok 958; eşit pencere dışında 104; ilk kapanış kaydı 67; eşzamanlı araştırma kaydı 63.
Eşzamanlı araştırma kaydı varsa ilk Kapanış tahmini değişmez; kıyasta o turda hesaplanan ve Pro ile birlikte arşivlenen Kapanış tahmini kullanılır.

## Aynı karar penceresinde ortak gol pazarları

Yalnız yeni maç önü Pro ve Kapanış kayıtları; eski tahminler sonuçtan geri üretilmez. İkili bir pazarda Alt/Yok, Üst/Var olasılığının tümleyenidir; aynı maç iki kez sayılmaz. Yarı Motoru ayrı ölçülür. Bu tablo bahis getirisi ölçmez.

| Pazar | Maç | Pro doğru/yanlış | Kapanış doğru/yanlış | Log-loss Pro / Kapanış |
|---|---:|---:|---:|---:|
| 1.5 Üst | 49 | 39/10 | 39/10 | 0.5257 / 0.5343 |
| 2.5 Üst | 49 | 24/25 | 26/23 | 0.7024 / 0.7078 |
| 3.5 Üst | 49 | 32/17 | 33/16 | 0.6262 / 0.6374 |
| 4.5 Üst | 49 | 38/11 | 38/11 | 0.5216 / 0.5178 |
| KG Var | 49 | 31/18 | 32/17 | 0.6693 / 0.6476 |
| Ev 1.5 Üst | 49 | 21/28 | 25/24 | 0.7133 / 0.7132 |
| Dep 1.5 Üst | 49 | 37/12 | 35/14 | 0.5597 / 0.5919 |

## Nesine oran hareketleri

Başlama gününe göre son veri bulunan günde, maç öncesi ilk ve son kayıt arasında en çok değişen 10 oran. Son üç günün en büyük değişimleri (gün başına 300) ve iki gözlem saati [panel verisinde](panel.json); ham oranlar `nesine.jsonl` defterinde.

| Gün (TSİ) | Maç | Pazar | İlk | Son | Değişim |
|---|---|---|---:|---:|---:|
| 2026-12-20 | Once Caldas – América de Cali | MS 2 | 3.95 | 3.84 | -2.78% |
| 2026-12-20 | Once Caldas – América de Cali | MS 1 | 1.53 | 1.57 | +2.61% |
| 2026-12-20 | Once Caldas – América de Cali | Hnd(-1) 1 | 2.77 | 2.84 | +2.53% |
| 2026-12-20 | Once Caldas – América de Cali | 2Y 2 | 4.01 | 3.91 | -2.49% |
| 2026-12-20 | Once Caldas – América de Cali | Hnd(-1) 2 | 1.65 | 1.62 | -1.82% |
| 2026-12-20 | Once Caldas – América de Cali | 2Y 1 | 1.93 | 1.96 | +1.55% |
| 2026-12-20 | Once Caldas – América de Cali | MS X | 2.90 | 2.86 | -1.38% |
| 2026-12-20 | Once Caldas – América de Cali | Dep 0.5 Üst | 1.46 | 1.44 | -1.37% |
| 2026-12-20 | Once Caldas – América de Cali | Dep 0.5 Alt | 1.78 | 1.80 | +1.12% |
| 2026-12-20 | Once Caldas – América de Cali | Ev 1.5 Üst | 1.82 | 1.84 | +1.10% |
