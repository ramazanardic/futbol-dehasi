# Motor ve oran paneli

[Etkileşimli paneli indir](https://raw.githubusercontent.com/ramazanardic/futbol-dehasi/main/reports/ileri_kayit/panel.html). İndirilen HTML dosyasını tarayıcıda açınca veriler dakikada bir yenilenir.

Son kayıt turu (UTC) 2026-12-20T14:10:32+00:00.
Maç öncesi tahmin 1354, doğrulanmış sonuç 1030.

## Aynı karar penceresinde 1X2 kör testi

Her iki tahmin de maçtan en az 60 dakika önce ve en fazla 5 dakika arayla kaydedilmiş olmalı.
Öğrenen karışım eşit ağırlıkla, Log-Pool Kapanış ile başlar. İkisi de ağırlığı yalnız karar anından önce bilinen sonuçlardan öğrenir. Brier ve log-loss düştükçe olasılık tahmini iyileşir.

| Motor | Maç | İsabet | Brier | Log-loss |
|---|---:|---:|---:|---:|
| Pro | 131 | %58.0 | 0.5644 | 0.9519 |
| Kapanış | 131 | %55.0 | 0.5644 | 0.9539 |
| Öğrenen karışım | 131 | %55.0 | 0.5622 | 0.9501 |
| Log-Pool karışım | 131 | %54.2 | 0.5635 | 0.9524 |

Eşli log-loss farkı (Pro − Kapanış, negatif = Pro iyi): -0.0020, gün kümeli bootstrap 95% aralığı -0.0685 / +0.0121, 131 maç. Sonuç: örneklem küçük (en az 500 eşli maç gerekir): üstünlük iddiası yok.

Eşleşme kapsamı (sonuç bekleyenler dahil): Pro kaydı yok 1087; eşit pencere dışında 104; ilk kapanış kaydı 67; eşzamanlı araştırma kaydı 96.
Eşzamanlı araştırma kaydı varsa ilk Kapanış tahmini değişmez; kıyasta o turda hesaplanan ve Pro ile birlikte arşivlenen Kapanış tahmini kullanılır.

## Aynı karar penceresinde ortak gol pazarları

Yalnız yeni maç önü Pro ve Kapanış kayıtları; eski tahminler sonuçtan geri üretilmez. İkili bir pazarda Alt/Yok, Üst/Var olasılığının tümleyenidir; aynı maç iki kez sayılmaz. Yarı Motoru ayrı ölçülür. Bu tablo bahis getirisi ölçmez.

| Pazar | Maç | Pro doğru/yanlış | Kapanış doğru/yanlış | Log-loss Pro / Kapanış |
|---|---:|---:|---:|---:|
| 1.5 Üst | 59 | 48/11 | 48/11 | 0.5049 / 0.5087 |
| 2.5 Üst | 59 | 33/26 | 35/24 | 0.6903 / 0.6872 |
| 3.5 Üst | 59 | 38/21 | 39/20 | 0.6408 / 0.6571 |
| 4.5 Üst | 59 | 46/13 | 46/13 | 0.5247 / 0.5206 |
| KG Var | 59 | 36/23 | 38/21 | 0.6736 / 0.6592 |
| Ev 1.5 Üst | 59 | 27/32 | 31/28 | 0.6938 / 0.6953 |
| Dep 1.5 Üst | 59 | 41/18 | 39/20 | 0.5978 / 0.6176 |

## Nesine oran hareketleri

Başlama gününe göre son veri bulunan günde, maç öncesi ilk ve son kayıt arasında en çok değişen 10 oran. Son üç günün en büyük değişimleri (gün başına 300) ve iki gözlem saati [panel verisinde](panel.json); ham oranlar `nesine.jsonl` defterinde.

| Gün (TSİ) | Maç | Pazar | İlk | Son | Değişim |
|---|---|---|---:|---:|---:|
| 2026-12-20 | CD Teruel – FC Cartagena | 6+ Gol | 15.90 | 24.85 | +56.29% |
| 2026-12-20 | FC Halifax Town – Solihull Moors FC | Skor 1-4 | 86.00 | 125.00 | +45.35% |
| 2026-12-20 | FC Halifax Town – Solihull Moors FC | Skor 0-3 | 52.00 | 73.00 | +40.38% |
| 2026-12-20 | Sunderland AFC – Crystal Palace FC | Skor 4-2 | 86.00 | 120.00 | +39.53% |
| 2026-12-20 | Olympiacos – Panetolikos | MS X + KG Yok | 19.85 | 27.50 | +38.54% |
| 2026-12-20 | Sunderland AFC – Crystal Palace FC | 6+ Gol | 16.40 | 22.70 | +38.41% |
| 2026-12-20 | Olympiacos – Panetolikos | Skor 4-2 | 76.00 | 47.00 | -38.16% |
| 2026-12-20 | Olympiacos – Panetolikos | Skor 0-0 | 16.55 | 22.70 | +37.16% |
| 2026-12-20 | Sunderland AFC – Crystal Palace FC | Skor 4-1 | 52.00 | 71.00 | +36.54% |
| 2026-12-20 | Sunderland AFC – Crystal Palace FC | MS 1 + 4.5 Üst | 13.55 | 18.50 | +36.53% |
