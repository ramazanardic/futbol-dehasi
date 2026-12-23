# Motor ve oran paneli

[Etkileşimli paneli indir](https://raw.githubusercontent.com/ramazanardic/futbol-dehasi/main/reports/ileri_kayit/panel.html). İndirilen HTML dosyasını tarayıcıda açınca veriler dakikada bir yenilenir.

Son kayıt turu (UTC) 2026-12-23T22:02:45+00:00.
Maç öncesi tahmin 1485, doğrulanmış sonuç 1337.

## Aynı karar penceresinde 1X2 kör testi

Her iki tahmin de maçtan en az 60 dakika önce ve en fazla 5 dakika arayla kaydedilmiş olmalı.
Öğrenen karışım eşit ağırlıkla, Log-Pool Kapanış ile başlar. İkisi de ağırlığı yalnız karar anından önce bilinen sonuçlardan öğrenir. Brier ve log-loss düştükçe olasılık tahmini iyileşir.

| Motor | Maç | İsabet | Brier | Log-loss |
|---|---:|---:|---:|---:|
| Pro | 176 | %56.2 | 0.5775 | 0.9727 |
| Kapanış | 176 | %53.4 | 0.5706 | 0.9652 |
| Öğrenen karışım | 176 | %52.8 | 0.5724 | 0.9670 |
| Log-Pool karışım | 176 | %52.8 | 0.5706 | 0.9651 |

Eşli log-loss farkı (Pro − Kapanış, negatif = Pro iyi): +0.0075, gün kümeli bootstrap 95% aralığı -0.0312 / +0.0296, 176 maç. Sonuç: örneklem küçük (en az 500 eşli maç gerekir): üstünlük iddiası yok.

Eşleşme kapsamı (sonuç bekleyenler dahil): Pro kaydı yok 1204; eşit pencere dışında 104; ilk kapanış kaydı 67; eşzamanlı araştırma kaydı 110.
Eşzamanlı araştırma kaydı varsa ilk Kapanış tahmini değişmez; kıyasta o turda hesaplanan ve Pro ile birlikte arşivlenen Kapanış tahmini kullanılır.

## Aynı karar penceresinde ortak gol pazarları

Yalnız yeni maç önü Pro ve Kapanış kayıtları; eski tahminler sonuçtan geri üretilmez. İkili bir pazarda Alt/Yok, Üst/Var olasılığının tümleyenidir; aynı maç iki kez sayılmaz. Yarı Motoru ayrı ölçülür. Bu tablo bahis getirisi ölçmez.

| Pazar | Maç | Pro doğru/yanlış | Kapanış doğru/yanlış | Log-loss Pro / Kapanış |
|---|---:|---:|---:|---:|
| 1.5 Üst | 102 | 80/22 | 80/22 | 0.5285 / 0.5318 |
| 2.5 Üst | 102 | 61/41 | 64/38 | 0.6801 / 0.6677 |
| 3.5 Üst | 102 | 65/37 | 65/37 | 0.6287 / 0.6350 |
| 4.5 Üst | 102 | 77/25 | 77/25 | 0.5422 / 0.5361 |
| KG Var | 102 | 60/42 | 66/36 | 0.6729 / 0.6551 |
| Ev 1.5 Üst | 102 | 56/46 | 59/43 | 0.6804 / 0.6963 |
| Dep 1.5 Üst | 102 | 69/33 | 68/34 | 0.6081 / 0.6052 |

## Nesine oran hareketleri

Başlama gününe göre son veri bulunan günde, maç öncesi ilk ve son kayıt arasında en çok değişen 10 oran. Son üç günün en büyük değişimleri (gün başına 300) ve iki gözlem saati [panel verisinde](panel.json); ham oranlar `nesine.jsonl` defterinde.

| Gün (TSİ) | Maç | Pazar | İlk | Son | Değişim |
|---|---|---|---:|---:|---:|
| 2026-12-24 | Alajuelense – C.S. Cartaginés | 2.5 Üst | 1.63 | 2.10 | +28.83% |
| 2026-12-24 | Alajuelense – C.S. Cartaginés | Ev 1.5 Üst | 1.81 | 2.20 | +21.55% |
| 2026-12-24 | Alajuelense – C.S. Cartaginés | KG Var | 1.47 | 1.76 | +19.73% |
| 2026-12-24 | Alajuelense – C.S. Cartaginés | 2.5 Alt | 1.58 | 1.29 | -18.35% |
| 2026-12-24 | Alajuelense – C.S. Cartaginés | KG Yok | 1.75 | 1.47 | -16.00% |
| 2026-12-24 | Alajuelense – C.S. Cartaginés | Hnd(-1) 1 | 3.42 | 3.88 | +13.45% |
| 2026-12-24 | Alajuelense – C.S. Cartaginés | Ev 1.5 Alt | 1.44 | 1.26 | -12.50% |
| 2026-12-24 | Alajuelense – C.S. Cartaginés | MS X | 2.80 | 2.46 | -12.14% |
| 2026-12-24 | Alajuelense – C.S. Cartaginés | 2Y X | 2.20 | 1.96 | -10.91% |
| 2026-12-24 | Alajuelense – C.S. Cartaginés | 2Y 2 | 2.96 | 3.24 | +9.46% |
