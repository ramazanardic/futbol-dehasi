# Motor ve oran paneli

[Etkileşimli paneli indir](https://raw.githubusercontent.com/ramazanardic/futbol-dehasi/main/reports/ileri_kayit/panel.html). İndirilen HTML dosyasını tarayıcıda açınca veriler dakikada bir yenilenir.

Son kayıt turu (UTC) 2026-12-20T13:10:52+00:00.
Maç öncesi tahmin 1354, doğrulanmış sonuç 1023.

## Aynı karar penceresinde 1X2 kör testi

Her iki tahmin de maçtan en az 60 dakika önce ve en fazla 5 dakika arayla kaydedilmiş olmalı.
Öğrenen karışım eşit ağırlıkla, Log-Pool Kapanış ile başlar. İkisi de ağırlığı yalnız karar anından önce bilinen sonuçlardan öğrenir. Brier ve log-loss düştükçe olasılık tahmini iyileşir.

| Motor | Maç | İsabet | Brier | Log-loss |
|---|---:|---:|---:|---:|
| Pro | 128 | %57.8 | 0.5698 | 0.9593 |
| Kapanış | 128 | %54.7 | 0.5678 | 0.9584 |
| Öğrenen karışım | 128 | %54.7 | 0.5667 | 0.9562 |
| Log-Pool karışım | 128 | %53.9 | 0.5671 | 0.9574 |

Eşli log-loss farkı (Pro − Kapanış, negatif = Pro iyi): +0.0009, gün kümeli bootstrap 95% aralığı -0.0595 / +0.0211, 128 maç. Sonuç: örneklem küçük (en az 500 eşli maç gerekir): üstünlük iddiası yok.

Eşleşme kapsamı (sonuç bekleyenler dahil): Pro kaydı yok 1087; eşit pencere dışında 104; ilk kapanış kaydı 67; eşzamanlı araştırma kaydı 96.
Eşzamanlı araştırma kaydı varsa ilk Kapanış tahmini değişmez; kıyasta o turda hesaplanan ve Pro ile birlikte arşivlenen Kapanış tahmini kullanılır.

## Aynı karar penceresinde ortak gol pazarları

Yalnız yeni maç önü Pro ve Kapanış kayıtları; eski tahminler sonuçtan geri üretilmez. İkili bir pazarda Alt/Yok, Üst/Var olasılığının tümleyenidir; aynı maç iki kez sayılmaz. Yarı Motoru ayrı ölçülür. Bu tablo bahis getirisi ölçmez.

| Pazar | Maç | Pro doğru/yanlış | Kapanış doğru/yanlış | Log-loss Pro / Kapanış |
|---|---:|---:|---:|---:|
| 1.5 Üst | 56 | 45/11 | 45/11 | 0.5201 / 0.5251 |
| 2.5 Üst | 56 | 30/26 | 32/24 | 0.6966 / 0.6959 |
| 3.5 Üst | 56 | 36/20 | 37/19 | 0.6374 / 0.6505 |
| 4.5 Üst | 56 | 43/13 | 43/13 | 0.5404 / 0.5362 |
| KG Var | 56 | 34/22 | 36/20 | 0.6746 / 0.6594 |
| Ev 1.5 Üst | 56 | 24/32 | 28/28 | 0.7076 / 0.7072 |
| Dep 1.5 Üst | 56 | 39/17 | 37/19 | 0.5994 / 0.6163 |

## Nesine oran hareketleri

Başlama gününe göre son veri bulunan günde, maç öncesi ilk ve son kayıt arasında en çok değişen 10 oran. Son üç günün en büyük değişimleri (gün başına 300) ve iki gözlem saati [panel verisinde](panel.json); ham oranlar `nesine.jsonl` defterinde.

| Gün (TSİ) | Maç | Pazar | İlk | Son | Değişim |
|---|---|---|---:|---:|---:|
| 2026-12-20 | CD Teruel – FC Cartagena | 6+ Gol | 15.90 | 24.85 | +56.29% |
| 2026-12-20 | FC Halifax Town – Solihull Moors FC | Skor 1-4 | 86.00 | 125.00 | +45.35% |
| 2026-12-20 | FC Halifax Town – Solihull Moors FC | Skor 0-3 | 52.00 | 73.00 | +40.38% |
| 2026-12-20 | Olympiacos – Panetolikos | Skor 4-2 | 76.00 | 47.00 | -38.16% |
| 2026-12-20 | CD Teruel – FC Cartagena | Hnd(+1) 2 | 3.32 | 4.47 | +34.64% |
| 2026-12-20 | FK Velež Mostar – FK Borac Banja Luka | MS 1 | 4.42 | 5.95 | +34.62% |
| 2026-12-20 | Olympiacos – Panetolikos | Skor 3-2 | 57.00 | 37.50 | -34.21% |
| 2026-12-20 | Sunderland AFC – Crystal Palace FC | Skor 4-2 | 86.00 | 115.00 | +33.72% |
| 2026-12-20 | Olympiacos – Panetolikos | MS X + KG Yok | 19.85 | 26.50 | +33.50% |
| 2026-12-20 | CD Teruel – FC Cartagena | MS 2 + KG Var | 3.89 | 5.19 | +33.42% |
