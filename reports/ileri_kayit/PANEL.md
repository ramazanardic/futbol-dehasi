# Motor ve oran paneli

[Etkileşimli paneli indir](https://raw.githubusercontent.com/ramazanardic/futbol-dehasi/main/reports/ileri_kayit/panel.html). İndirilen HTML dosyasını tarayıcıda açınca veriler dakikada bir yenilenir.

Son kayıt turu (UTC) 2026-12-20T09:25:51+00:00.
Maç öncesi tahmin 1344, doğrulanmış sonuç 1013.

## Aynı karar penceresinde 1X2 kör testi

Her iki tahmin de maçtan en az 60 dakika önce ve en fazla 5 dakika arayla kaydedilmiş olmalı.
Öğrenen karışım eşit ağırlıkla, Log-Pool Kapanış ile başlar. İkisi de ağırlığı yalnız karar anından önce bilinen sonuçlardan öğrenir. Brier ve log-loss düştükçe olasılık tahmini iyileşir.

| Motor | Maç | İsabet | Brier | Log-loss |
|---|---:|---:|---:|---:|
| Pro | 127 | %57.5 | 0.5714 | 0.9615 |
| Kapanış | 127 | %54.3 | 0.5708 | 0.9626 |
| Öğrenen karışım | 127 | %54.3 | 0.5690 | 0.9595 |
| Log-Pool karışım | 127 | %53.5 | 0.5700 | 0.9614 |

Eşli log-loss farkı (Pro − Kapanış, negatif = Pro iyi): -0.0011, gün kümeli bootstrap 95% aralığı -0.0749 / +0.0131, 127 maç. Sonuç: örneklem küçük (en az 500 eşli maç gerekir): üstünlük iddiası yok.

Eşleşme kapsamı (sonuç bekleyenler dahil): Pro kaydı yok 1077; eşit pencere dışında 104; ilk kapanış kaydı 67; eşzamanlı araştırma kaydı 96.
Eşzamanlı araştırma kaydı varsa ilk Kapanış tahmini değişmez; kıyasta o turda hesaplanan ve Pro ile birlikte arşivlenen Kapanış tahmini kullanılır.

## Aynı karar penceresinde ortak gol pazarları

Yalnız yeni maç önü Pro ve Kapanış kayıtları; eski tahminler sonuçtan geri üretilmez. İkili bir pazarda Alt/Yok, Üst/Var olasılığının tümleyenidir; aynı maç iki kez sayılmaz. Yarı Motoru ayrı ölçülür. Bu tablo bahis getirisi ölçmez.

| Pazar | Maç | Pro doğru/yanlış | Kapanış doğru/yanlış | Log-loss Pro / Kapanış |
|---|---:|---:|---:|---:|
| 1.5 Üst | 55 | 44/11 | 44/11 | 0.5251 / 0.5321 |
| 2.5 Üst | 55 | 29/26 | 31/24 | 0.6983 / 0.7016 |
| 3.5 Üst | 55 | 35/20 | 36/19 | 0.6416 / 0.6509 |
| 4.5 Üst | 55 | 42/13 | 42/13 | 0.5468 / 0.5400 |
| KG Var | 55 | 34/21 | 36/19 | 0.6721 / 0.6542 |
| Ev 1.5 Üst | 55 | 23/32 | 27/28 | 0.7086 / 0.7134 |
| Dep 1.5 Üst | 55 | 38/17 | 36/19 | 0.6032 / 0.6209 |

## Nesine oran hareketleri

Başlama gününe göre son veri bulunan günde, maç öncesi ilk ve son kayıt arasında en çok değişen 10 oran. Son üç günün en büyük değişimleri (gün başına 300) ve iki gözlem saati [panel verisinde](panel.json); ham oranlar `nesine.jsonl` defterinde.

| Gün (TSİ) | Maç | Pazar | İlk | Son | Değişim |
|---|---|---|---:|---:|---:|
| 2026-12-20 | Colchester United FC – Fleetwood Town FC | Skor 4-0 | 77.00 | 105.00 | +36.36% |
| 2026-12-20 | Olympiacos – Panetolikos | Skor 4-2 | 76.00 | 53.00 | -30.26% |
| 2026-12-20 | Colchester United FC – Fleetwood Town FC | Skor 4-1 | 55.00 | 71.00 | +29.09% |
| 2026-12-20 | Olympiacos – Panetolikos | Skor 3-2 | 57.00 | 40.50 | -28.95% |
| 2026-12-20 | Colchester United FC – Fleetwood Town FC | Skor 3-0 | 24.85 | 31.50 | +26.76% |
| 2026-12-20 | Olympiacos – Panetolikos | MS X + KG Yok | 19.85 | 24.85 | +25.19% |
| 2026-12-20 | Olympiacos – Panetolikos | Skor 0-0 | 16.55 | 20.60 | +24.47% |
| 2026-12-20 | Olympiacos – Panetolikos | Skor 1-2 | 83.00 | 63.00 | -24.10% |
| 2026-12-20 | Colchester United FC – Fleetwood Town FC | Skor 0-4 | 53.00 | 40.50 | -23.58% |
| 2026-12-20 | Colchester United FC – Fleetwood Town FC | Skor 4-2 | 78.00 | 94.00 | +20.51% |
