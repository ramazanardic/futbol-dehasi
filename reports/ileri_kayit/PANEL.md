# Motor ve oran paneli

[Etkileşimli paneli indir](https://raw.githubusercontent.com/ramazanardic/futbol-dehasi/main/reports/ileri_kayit/panel.html). İndirilen HTML dosyasını tarayıcıda açınca veriler dakikada bir yenilenir.

Son kayıt turu (UTC) 2026-12-20T17:25:07+00:00.
Maç öncesi tahmin 1358, doğrulanmış sonuç 1073.

## Aynı karar penceresinde 1X2 kör testi

Her iki tahmin de maçtan en az 60 dakika önce ve en fazla 5 dakika arayla kaydedilmiş olmalı.
Öğrenen karışım eşit ağırlıkla, Log-Pool Kapanış ile başlar. İkisi de ağırlığı yalnız karar anından önce bilinen sonuçlardan öğrenir. Brier ve log-loss düştükçe olasılık tahmini iyileşir.

| Motor | Maç | İsabet | Brier | Log-loss |
|---|---:|---:|---:|---:|
| Pro | 141 | %58.2 | 0.5669 | 0.9554 |
| Kapanış | 141 | %53.9 | 0.5658 | 0.9559 |
| Öğrenen karışım | 141 | %53.9 | 0.5641 | 0.9528 |
| Log-Pool karışım | 141 | %53.2 | 0.5650 | 0.9546 |

Eşli log-loss farkı (Pro − Kapanış, negatif = Pro iyi): -0.0006, gün kümeli bootstrap 95% aralığı -0.0433 / +0.0126, 141 maç. Sonuç: örneklem küçük (en az 500 eşli maç gerekir): üstünlük iddiası yok.

Eşleşme kapsamı (sonuç bekleyenler dahil): Pro kaydı yok 1091; eşit pencere dışında 104; ilk kapanış kaydı 67; eşzamanlı araştırma kaydı 96.
Eşzamanlı araştırma kaydı varsa ilk Kapanış tahmini değişmez; kıyasta o turda hesaplanan ve Pro ile birlikte arşivlenen Kapanış tahmini kullanılır.

## Aynı karar penceresinde ortak gol pazarları

Yalnız yeni maç önü Pro ve Kapanış kayıtları; eski tahminler sonuçtan geri üretilmez. İkili bir pazarda Alt/Yok, Üst/Var olasılığının tümleyenidir; aynı maç iki kez sayılmaz. Yarı Motoru ayrı ölçülür. Bu tablo bahis getirisi ölçmez.

| Pazar | Maç | Pro doğru/yanlış | Kapanış doğru/yanlış | Log-loss Pro / Kapanış |
|---|---:|---:|---:|---:|
| 1.5 Üst | 69 | 56/13 | 56/13 | 0.4962 / 0.4940 |
| 2.5 Üst | 69 | 40/29 | 41/28 | 0.6832 / 0.6763 |
| 3.5 Üst | 69 | 44/25 | 45/24 | 0.6334 / 0.6478 |
| 4.5 Üst | 69 | 53/16 | 53/16 | 0.5295 / 0.5185 |
| KG Var | 69 | 43/26 | 46/23 | 0.6663 / 0.6495 |
| Ev 1.5 Üst | 69 | 36/33 | 38/31 | 0.6724 / 0.6805 |
| Dep 1.5 Üst | 69 | 47/22 | 45/24 | 0.5976 / 0.6130 |

## Nesine oran hareketleri

Başlama gününe göre son veri bulunan günde, maç öncesi ilk ve son kayıt arasında en çok değişen 10 oran. Son üç günün en büyük değişimleri (gün başına 300) ve iki gözlem saati [panel verisinde](panel.json); ham oranlar `nesine.jsonl` defterinde.

| Gün (TSİ) | Maç | Pazar | İlk | Son | Değişim |
|---|---|---|---:|---:|---:|
| 2026-12-21 | CSD Municipal – CSD Xelajú MC | MS 2 | 5.90 | 6.18 | +4.75% |
| 2026-12-21 | CSD Municipal – CSD Xelajú MC | 2Y 2 | 5.31 | 5.54 | +4.33% |
| 2026-12-21 | CSD Municipal – CSD Xelajú MC | Hnd(-1) 2 | 2.22 | 2.30 | +3.60% |
| 2026-12-21 | CSD Municipal – CSD Xelajú MC | MS X | 3.60 | 3.70 | +2.78% |
| 2026-12-21 | CSD Municipal – CSD Xelajú MC | Hnd(-1) 1 | 1.94 | 1.89 | -2.58% |
| 2026-12-21 | CSD Municipal – CSD Xelajú MC | Dep 0.5 Üst | 1.58 | 1.62 | +2.53% |
| 2026-12-21 | CSD Municipal – CSD Xelajú MC | Dep 0.5 Alt | 1.63 | 1.59 | -2.45% |
| 2026-12-21 | CSD Municipal – CSD Xelajú MC | KG Var | 1.83 | 1.87 | +2.19% |
| 2026-12-21 | CSD Municipal – CSD Xelajú MC | 2Y 1 | 1.59 | 1.56 | -1.89% |
| 2026-12-21 | CSD Municipal – CSD Xelajú MC | MS 1 | 1.25 | 1.23 | -1.60% |
