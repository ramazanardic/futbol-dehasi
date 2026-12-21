# Motor ve oran paneli

[Etkileşimli paneli indir](https://raw.githubusercontent.com/ramazanardic/futbol-dehasi/main/reports/ileri_kayit/panel.html). İndirilen HTML dosyasını tarayıcıda açınca veriler dakikada bir yenilenir.

Son kayıt turu (UTC) 2026-12-21T21:12:09+00:00.
Maç öncesi tahmin 1414, doğrulanmış sonuç 1135.

## Aynı karar penceresinde 1X2 kör testi

Her iki tahmin de maçtan en az 60 dakika önce ve en fazla 5 dakika arayla kaydedilmiş olmalı.
Öğrenen karışım eşit ağırlıkla, Log-Pool Kapanış ile başlar. İkisi de ağırlığı yalnız karar anından önce bilinen sonuçlardan öğrenir. Brier ve log-loss düştükçe olasılık tahmini iyileşir.

| Motor | Maç | İsabet | Brier | Log-loss |
|---|---:|---:|---:|---:|
| Pro | 162 | %57.4 | 0.5664 | 0.9553 |
| Kapanış | 162 | %54.3 | 0.5603 | 0.9490 |
| Öğrenen karışım | 162 | %53.7 | 0.5619 | 0.9505 |
| Log-Pool karışım | 162 | %53.7 | 0.5603 | 0.9488 |

Eşli log-loss farkı (Pro − Kapanış, negatif = Pro iyi): +0.0063, gün kümeli bootstrap 95% aralığı -0.0327 / +0.0299, 162 maç. Sonuç: örneklem küçük (en az 500 eşli maç gerekir): üstünlük iddiası yok.

Eşleşme kapsamı (sonuç bekleyenler dahil): Pro kaydı yok 1141; eşit pencere dışında 104; ilk kapanış kaydı 67; eşzamanlı araştırma kaydı 102.
Eşzamanlı araştırma kaydı varsa ilk Kapanış tahmini değişmez; kıyasta o turda hesaplanan ve Pro ile birlikte arşivlenen Kapanış tahmini kullanılır.

## Aynı karar penceresinde ortak gol pazarları

Yalnız yeni maç önü Pro ve Kapanış kayıtları; eski tahminler sonuçtan geri üretilmez. İkili bir pazarda Alt/Yok, Üst/Var olasılığının tümleyenidir; aynı maç iki kez sayılmaz. Yarı Motoru ayrı ölçülür. Bu tablo bahis getirisi ölçmez.

| Pazar | Maç | Pro doğru/yanlış | Kapanış doğru/yanlış | Log-loss Pro / Kapanış |
|---|---:|---:|---:|---:|
| 1.5 Üst | 90 | 71/19 | 71/19 | 0.5209 / 0.5233 |
| 2.5 Üst | 90 | 54/36 | 56/34 | 0.6778 / 0.6600 |
| 3.5 Üst | 90 | 58/32 | 59/31 | 0.6199 / 0.6217 |
| 4.5 Üst | 90 | 69/21 | 69/21 | 0.5219 / 0.5109 |
| KG Var | 90 | 53/37 | 59/31 | 0.6726 / 0.6518 |
| Ev 1.5 Üst | 90 | 49/41 | 53/37 | 0.6735 / 0.6806 |
| Dep 1.5 Üst | 90 | 62/28 | 61/29 | 0.5945 / 0.5901 |

## Nesine oran hareketleri

Başlama gününe göre son veri bulunan günde, maç öncesi ilk ve son kayıt arasında en çok değişen 10 oran. Son üç günün en büyük değişimleri (gün başına 300) ve iki gözlem saati [panel verisinde](panel.json); ham oranlar `nesine.jsonl` defterinde.

| Gün (TSİ) | Maç | Pazar | İlk | Son | Değişim |
|---|---|---|---:|---:|---:|
| 2026-12-22 | Arnett Gardens – Racing United FC | 2.5 Alt | 1.78 | 2.01 | +12.92% |
| 2026-12-22 | Arnett Gardens – Racing United FC | Ev 1.5 Alt | 1.55 | 1.72 | +10.97% |
| 2026-12-22 | Arnett Gardens – Racing United FC | Hnd(-1) 1 | 3.21 | 2.87 | -10.59% |
| 2026-12-22 | Arnett Gardens – Racing United FC | İY KG Var | 3.29 | 2.99 | -9.12% |
| 2026-12-22 | Arnett Gardens – Racing United FC | Ev 1.5 Üst | 1.65 | 1.50 | -9.09% |
| 2026-12-22 | Arnett Gardens – Racing United FC | 2.5 Üst | 1.46 | 1.33 | -8.90% |
| 2026-12-22 | Arnett Gardens – Racing United FC | KG Yok | 1.92 | 2.09 | +8.85% |
| 2026-12-22 | Arnett Gardens – Racing United FC | 2Y KG Var | 2.56 | 2.34 | -8.59% |
| 2026-12-22 | Arnett Gardens – Racing United FC | İY 1.5 Üst | 2.11 | 1.93 | -8.53% |
| 2026-12-22 | Arnett Gardens – Racing United FC | MS X | 2.98 | 3.23 | +8.39% |
