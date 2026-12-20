# Motor ve oran paneli

[Etkileşimli paneli indir](https://raw.githubusercontent.com/ramazanardic/futbol-dehasi/main/reports/ileri_kayit/panel.html). İndirilen HTML dosyasını tarayıcıda açınca veriler dakikada bir yenilenir.

Son kayıt turu (UTC) 2026-12-20T21:24:36+00:00.
Maç öncesi tahmin 1359, doğrulanmış sonuç 1107.

## Aynı karar penceresinde 1X2 kör testi

Her iki tahmin de maçtan en az 60 dakika önce ve en fazla 5 dakika arayla kaydedilmiş olmalı.
Öğrenen karışım eşit ağırlıkla, Log-Pool Kapanış ile başlar. İkisi de ağırlığı yalnız karar anından önce bilinen sonuçlardan öğrenir. Brier ve log-loss düştükçe olasılık tahmini iyileşir.

| Motor | Maç | İsabet | Brier | Log-loss |
|---|---:|---:|---:|---:|
| Pro | 157 | %58.0 | 0.5668 | 0.9556 |
| Kapanış | 157 | %54.8 | 0.5593 | 0.9470 |
| Öğrenen karışım | 157 | %54.1 | 0.5611 | 0.9488 |
| Log-Pool karışım | 157 | %54.1 | 0.5594 | 0.9471 |

Eşli log-loss farkı (Pro − Kapanış, negatif = Pro iyi): +0.0086, gün kümeli bootstrap 95% aralığı -0.0296 / +0.0333, 157 maç. Sonuç: örneklem küçük (en az 500 eşli maç gerekir): üstünlük iddiası yok.

Eşleşme kapsamı (sonuç bekleyenler dahil): Pro kaydı yok 1092; eşit pencere dışında 104; ilk kapanış kaydı 67; eşzamanlı araştırma kaydı 96.
Eşzamanlı araştırma kaydı varsa ilk Kapanış tahmini değişmez; kıyasta o turda hesaplanan ve Pro ile birlikte arşivlenen Kapanış tahmini kullanılır.

## Aynı karar penceresinde ortak gol pazarları

Yalnız yeni maç önü Pro ve Kapanış kayıtları; eski tahminler sonuçtan geri üretilmez. İkili bir pazarda Alt/Yok, Üst/Var olasılığının tümleyenidir; aynı maç iki kez sayılmaz. Yarı Motoru ayrı ölçülür. Bu tablo bahis getirisi ölçmez.

| Pazar | Maç | Pro doğru/yanlış | Kapanış doğru/yanlış | Log-loss Pro / Kapanış |
|---|---:|---:|---:|---:|
| 1.5 Üst | 85 | 68/17 | 68/17 | 0.5104 / 0.5097 |
| 2.5 Üst | 85 | 49/36 | 53/32 | 0.6820 / 0.6642 |
| 3.5 Üst | 85 | 55/30 | 55/30 | 0.6243 / 0.6292 |
| 4.5 Üst | 85 | 65/20 | 65/20 | 0.5314 / 0.5197 |
| KG Var | 85 | 50/35 | 56/29 | 0.6727 / 0.6528 |
| Ev 1.5 Üst | 85 | 47/38 | 51/34 | 0.6599 / 0.6622 |
| Dep 1.5 Üst | 85 | 58/27 | 56/29 | 0.6061 / 0.6049 |

## Nesine oran hareketleri

Başlama gününe göre son veri bulunan günde, maç öncesi ilk ve son kayıt arasında en çok değişen 10 oran. Son üç günün en büyük değişimleri (gün başına 300) ve iki gözlem saati [panel verisinde](panel.json); ham oranlar `nesine.jsonl` defterinde.

| Gün (TSİ) | Maç | Pazar | İlk | Son | Değişim |
|---|---|---|---:|---:|---:|
| 2026-12-21 | CSD Municipal – CSD Xelajú MC | MS X | 3.60 | 3.79 | +5.28% |
| 2026-12-21 | CSD Municipal – CSD Xelajú MC | Hnd(-1) 2 | 2.22 | 2.30 | +3.60% |
| 2026-12-21 | Waterhouse – Portmore United FC | MS X | 2.55 | 2.62 | +2.75% |
| 2026-12-21 | CSD Municipal – CSD Xelajú MC | 2Y X | 2.32 | 2.38 | +2.59% |
| 2026-12-21 | CSD Municipal – CSD Xelajú MC | Hnd(-1) 1 | 1.94 | 1.89 | -2.58% |
| 2026-12-21 | CSD Municipal – CSD Xelajú MC | 2.5 Üst | 1.65 | 1.61 | -2.42% |
| 2026-12-21 | Waterhouse – Portmore United FC | MS 1 | 2.56 | 2.50 | -2.34% |
| 2026-12-21 | CSD Municipal – CSD Xelajú MC | Ev 1.5 Alt | 1.84 | 1.88 | +2.17% |
| 2026-12-21 | CSD Municipal – CSD Xelajú MC | 2.5 Alt | 1.56 | 1.59 | +1.92% |
| 2026-12-21 | CSD Municipal – CSD Xelajú MC | 2Y 1 | 1.59 | 1.56 | -1.89% |
