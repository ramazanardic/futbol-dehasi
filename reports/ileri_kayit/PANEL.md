# Motor ve oran paneli

[Etkileşimli paneli indir](https://raw.githubusercontent.com/ramazanardic/futbol-dehasi/main/reports/ileri_kayit/panel.html). İndirilen HTML dosyasını tarayıcıda açınca veriler dakikada bir yenilenir.

Son kayıt turu (UTC) 2026-12-20T16:25:10+00:00.
Maç öncesi tahmin 1358, doğrulanmış sonuç 1063.

## Aynı karar penceresinde 1X2 kör testi

Her iki tahmin de maçtan en az 60 dakika önce ve en fazla 5 dakika arayla kaydedilmiş olmalı.
Öğrenen karışım eşit ağırlıkla, Log-Pool Kapanış ile başlar. İkisi de ağırlığı yalnız karar anından önce bilinen sonuçlardan öğrenir. Brier ve log-loss düştükçe olasılık tahmini iyileşir.

| Motor | Maç | İsabet | Brier | Log-loss |
|---|---:|---:|---:|---:|
| Pro | 139 | %58.3 | 0.5683 | 0.9574 |
| Kapanış | 139 | %54.0 | 0.5678 | 0.9587 |
| Öğrenen karışım | 139 | %54.0 | 0.5658 | 0.9552 |
| Log-Pool karışım | 139 | %53.2 | 0.5669 | 0.9573 |

Eşli log-loss farkı (Pro − Kapanış, negatif = Pro iyi): -0.0013, gün kümeli bootstrap 95% aralığı -0.0471 / +0.0120, 139 maç. Sonuç: örneklem küçük (en az 500 eşli maç gerekir): üstünlük iddiası yok.

Eşleşme kapsamı (sonuç bekleyenler dahil): Pro kaydı yok 1091; eşit pencere dışında 104; ilk kapanış kaydı 67; eşzamanlı araştırma kaydı 96.
Eşzamanlı araştırma kaydı varsa ilk Kapanış tahmini değişmez; kıyasta o turda hesaplanan ve Pro ile birlikte arşivlenen Kapanış tahmini kullanılır.

## Aynı karar penceresinde ortak gol pazarları

Yalnız yeni maç önü Pro ve Kapanış kayıtları; eski tahminler sonuçtan geri üretilmez. İkili bir pazarda Alt/Yok, Üst/Var olasılığının tümleyenidir; aynı maç iki kez sayılmaz. Yarı Motoru ayrı ölçülür. Bu tablo bahis getirisi ölçmez.

| Pazar | Maç | Pro doğru/yanlış | Kapanış doğru/yanlış | Log-loss Pro / Kapanış |
|---|---:|---:|---:|---:|
| 1.5 Üst | 67 | 55/12 | 55/12 | 0.4889 / 0.4898 |
| 2.5 Üst | 67 | 38/29 | 39/28 | 0.6858 / 0.6830 |
| 3.5 Üst | 67 | 43/24 | 44/23 | 0.6346 / 0.6522 |
| 4.5 Üst | 67 | 52/15 | 52/15 | 0.5228 / 0.5134 |
| KG Var | 67 | 42/25 | 44/23 | 0.6665 / 0.6509 |
| Ev 1.5 Üst | 67 | 34/33 | 36/31 | 0.6776 / 0.6893 |
| Dep 1.5 Üst | 67 | 45/22 | 43/24 | 0.6061 / 0.6217 |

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
