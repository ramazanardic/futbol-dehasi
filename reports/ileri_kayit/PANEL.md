# Motor ve oran paneli

[Etkileşimli paneli indir](https://raw.githubusercontent.com/ramazanardic/futbol-dehasi/main/reports/ileri_kayit/panel.html). İndirilen HTML dosyasını tarayıcıda açınca veriler dakikada bir yenilenir.

Son kayıt turu (UTC) 2026-12-20T16:09:52+00:00.
Maç öncesi tahmin 1358, doğrulanmış sonuç 1061.

## Aynı karar penceresinde 1X2 kör testi

Her iki tahmin de maçtan en az 60 dakika önce ve en fazla 5 dakika arayla kaydedilmiş olmalı.
Öğrenen karışım eşit ağırlıkla, Log-Pool Kapanış ile başlar. İkisi de ağırlığı yalnız karar anından önce bilinen sonuçlardan öğrenir. Brier ve log-loss düştükçe olasılık tahmini iyileşir.

| Motor | Maç | İsabet | Brier | Log-loss |
|---|---:|---:|---:|---:|
| Pro | 138 | %58.0 | 0.5693 | 0.9588 |
| Kapanış | 138 | %53.6 | 0.5702 | 0.9621 |
| Öğrenen karışım | 138 | %53.6 | 0.5675 | 0.9575 |
| Log-Pool karışım | 138 | %52.9 | 0.5691 | 0.9604 |

Eşli log-loss farkı (Pro − Kapanış, negatif = Pro iyi): -0.0033, gün kümeli bootstrap 95% aralığı -0.0587 / +0.0106, 138 maç. Sonuç: örneklem küçük (en az 500 eşli maç gerekir): üstünlük iddiası yok.

Eşleşme kapsamı (sonuç bekleyenler dahil): Pro kaydı yok 1091; eşit pencere dışında 104; ilk kapanış kaydı 67; eşzamanlı araştırma kaydı 96.
Eşzamanlı araştırma kaydı varsa ilk Kapanış tahmini değişmez; kıyasta o turda hesaplanan ve Pro ile birlikte arşivlenen Kapanış tahmini kullanılır.

## Aynı karar penceresinde ortak gol pazarları

Yalnız yeni maç önü Pro ve Kapanış kayıtları; eski tahminler sonuçtan geri üretilmez. İkili bir pazarda Alt/Yok, Üst/Var olasılığının tümleyenidir; aynı maç iki kez sayılmaz. Yarı Motoru ayrı ölçülür. Bu tablo bahis getirisi ölçmez.

| Pazar | Maç | Pro doğru/yanlış | Kapanış doğru/yanlış | Log-loss Pro / Kapanış |
|---|---:|---:|---:|---:|
| 1.5 Üst | 66 | 54/12 | 54/12 | 0.4932 / 0.4946 |
| 2.5 Üst | 66 | 37/29 | 38/28 | 0.6881 / 0.6865 |
| 3.5 Üst | 66 | 43/23 | 44/22 | 0.6301 / 0.6488 |
| 4.5 Üst | 66 | 52/14 | 52/14 | 0.5081 / 0.4990 |
| KG Var | 66 | 41/25 | 43/23 | 0.6685 / 0.6530 |
| Ev 1.5 Üst | 66 | 33/33 | 35/31 | 0.6780 / 0.6930 |
| Dep 1.5 Üst | 66 | 44/22 | 42/24 | 0.6074 / 0.6257 |

## Nesine oran hareketleri

Başlama gününe göre son veri bulunan günde, maç öncesi ilk ve son kayıt arasında en çok değişen 10 oran. Son üç günün en büyük değişimleri (gün başına 300) ve iki gözlem saati [panel verisinde](panel.json); ham oranlar `nesine.jsonl` defterinde.

| Gün (TSİ) | Maç | Pazar | İlk | Son | Değişim |
|---|---|---|---:|---:|---:|
| 2026-12-20 | CD Teruel – FC Cartagena | 6+ Gol | 15.90 | 24.85 | +56.29% |
| 2026-12-20 | FC Halifax Town – Solihull Moors FC | Skor 1-4 | 86.00 | 125.00 | +45.35% |
| 2026-12-20 | FC Halifax Town – Solihull Moors FC | Skor 0-3 | 52.00 | 73.00 | +40.38% |
| 2026-12-20 | Sunderland AFC – Crystal Palace FC | Skor 4-2 | 86.00 | 120.00 | +39.53% |
| 2026-12-20 | Sunderland AFC – Crystal Palace FC | 6+ Gol | 16.40 | 22.70 | +38.41% |
| 2026-12-20 | Olympiacos – Panetolikos | Skor 4-2 | 76.00 | 48.00 | -36.84% |
| 2026-12-20 | Sunderland AFC – Crystal Palace FC | Skor 4-1 | 52.00 | 71.00 | +36.54% |
| 2026-12-20 | Sunderland AFC – Crystal Palace FC | MS 1 + 4.5 Üst | 13.55 | 18.50 | +36.53% |
| 2026-12-20 | Hassania Agadir – CODM de Meknes | 6+ Gol | 18.30 | 24.85 | +35.79% |
| 2026-12-20 | CD Teruel – FC Cartagena | Hnd(+1) 2 | 3.32 | 4.47 | +34.64% |
