# Motor ve oran paneli

[Etkileşimli paneli indir](https://raw.githubusercontent.com/ramazanardic/futbol-dehasi/main/reports/ileri_kayit/panel.html). İndirilen HTML dosyasını tarayıcıda açınca veriler dakikada bir yenilenir.

Son kayıt turu (UTC) 2026-12-20T13:49:38+00:00.
Maç öncesi tahmin 1354, doğrulanmış sonuç 1026.

## Aynı karar penceresinde 1X2 kör testi

Her iki tahmin de maçtan en az 60 dakika önce ve en fazla 5 dakika arayla kaydedilmiş olmalı.
Öğrenen karışım eşit ağırlıkla, Log-Pool Kapanış ile başlar. İkisi de ağırlığı yalnız karar anından önce bilinen sonuçlardan öğrenir. Brier ve log-loss düştükçe olasılık tahmini iyileşir.

| Motor | Maç | İsabet | Brier | Log-loss |
|---|---:|---:|---:|---:|
| Pro | 129 | %57.4 | 0.5701 | 0.9597 |
| Kapanış | 129 | %54.3 | 0.5697 | 0.9612 |
| Öğrenen karışım | 129 | %54.3 | 0.5677 | 0.9577 |
| Log-Pool karışım | 129 | %53.5 | 0.5688 | 0.9598 |

Eşli log-loss farkı (Pro − Kapanış, negatif = Pro iyi): -0.0015, gün kümeli bootstrap 95% aralığı -0.0702 / +0.0127, 129 maç. Sonuç: örneklem küçük (en az 500 eşli maç gerekir): üstünlük iddiası yok.

Eşleşme kapsamı (sonuç bekleyenler dahil): Pro kaydı yok 1087; eşit pencere dışında 104; ilk kapanış kaydı 67; eşzamanlı araştırma kaydı 96.
Eşzamanlı araştırma kaydı varsa ilk Kapanış tahmini değişmez; kıyasta o turda hesaplanan ve Pro ile birlikte arşivlenen Kapanış tahmini kullanılır.

## Aynı karar penceresinde ortak gol pazarları

Yalnız yeni maç önü Pro ve Kapanış kayıtları; eski tahminler sonuçtan geri üretilmez. İkili bir pazarda Alt/Yok, Üst/Var olasılığının tümleyenidir; aynı maç iki kez sayılmaz. Yarı Motoru ayrı ölçülür. Bu tablo bahis getirisi ölçmez.

| Pazar | Maç | Pro doğru/yanlış | Kapanış doğru/yanlış | Log-loss Pro / Kapanış |
|---|---:|---:|---:|---:|
| 1.5 Üst | 57 | 46/11 | 46/11 | 0.5155 / 0.5207 |
| 2.5 Üst | 57 | 31/26 | 33/24 | 0.6953 / 0.6957 |
| 3.5 Üst | 57 | 36/21 | 37/20 | 0.6460 / 0.6610 |
| 4.5 Üst | 57 | 44/13 | 44/13 | 0.5340 / 0.5293 |
| KG Var | 57 | 35/22 | 37/20 | 0.6731 / 0.6582 |
| Ev 1.5 Üst | 57 | 25/32 | 29/28 | 0.7049 / 0.7054 |
| Dep 1.5 Üst | 57 | 39/18 | 37/20 | 0.6045 / 0.6256 |

## Nesine oran hareketleri

Başlama gününe göre son veri bulunan günde, maç öncesi ilk ve son kayıt arasında en çok değişen 10 oran. Son üç günün en büyük değişimleri (gün başına 300) ve iki gözlem saati [panel verisinde](panel.json); ham oranlar `nesine.jsonl` defterinde.

| Gün (TSİ) | Maç | Pazar | İlk | Son | Değişim |
|---|---|---|---:|---:|---:|
| 2026-12-20 | CD Teruel – FC Cartagena | 6+ Gol | 15.90 | 24.85 | +56.29% |
| 2026-12-20 | FC Halifax Town – Solihull Moors FC | Skor 1-4 | 86.00 | 125.00 | +45.35% |
| 2026-12-20 | FC Halifax Town – Solihull Moors FC | Skor 0-3 | 52.00 | 73.00 | +40.38% |
| 2026-12-20 | Sunderland AFC – Crystal Palace FC | Skor 4-2 | 86.00 | 120.00 | +39.53% |
| 2026-12-20 | Sunderland AFC – Crystal Palace FC | 6+ Gol | 16.40 | 22.70 | +38.41% |
| 2026-12-20 | Olympiacos – Panetolikos | Skor 4-2 | 76.00 | 47.00 | -38.16% |
| 2026-12-20 | Sunderland AFC – Crystal Palace FC | Skor 4-1 | 52.00 | 71.00 | +36.54% |
| 2026-12-20 | Sunderland AFC – Crystal Palace FC | MS 1 + 4.5 Üst | 13.55 | 18.50 | +36.53% |
| 2026-12-20 | CD Teruel – FC Cartagena | Hnd(+1) 2 | 3.32 | 4.47 | +34.64% |
| 2026-12-20 | FK Velež Mostar – FK Borac Banja Luka | MS 1 | 4.42 | 5.95 | +34.62% |
