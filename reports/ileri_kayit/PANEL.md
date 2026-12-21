# Motor ve oran paneli

[Etkileşimli paneli indir](https://raw.githubusercontent.com/ramazanardic/futbol-dehasi/main/reports/ileri_kayit/panel.html). İndirilen HTML dosyasını tarayıcıda açınca veriler dakikada bir yenilenir.

Son kayıt turu (UTC) 2026-12-21T22:12:07+00:00.
Maç öncesi tahmin 1414, doğrulanmış sonuç 1138.

## Aynı karar penceresinde 1X2 kör testi

Her iki tahmin de maçtan en az 60 dakika önce ve en fazla 5 dakika arayla kaydedilmiş olmalı.
Öğrenen karışım eşit ağırlıkla, Log-Pool Kapanış ile başlar. İkisi de ağırlığı yalnız karar anından önce bilinen sonuçlardan öğrenir. Brier ve log-loss düştükçe olasılık tahmini iyileşir.

| Motor | Maç | İsabet | Brier | Log-loss |
|---|---:|---:|---:|---:|
| Pro | 165 | %57.0 | 0.5670 | 0.9559 |
| Kapanış | 165 | %53.9 | 0.5609 | 0.9498 |
| Öğrenen karışım | 165 | %53.3 | 0.5625 | 0.9512 |
| Log-Pool karışım | 165 | %53.3 | 0.5609 | 0.9496 |

Eşli log-loss farkı (Pro − Kapanış, negatif = Pro iyi): +0.0060, gün kümeli bootstrap 95% aralığı -0.0318 / +0.0295, 165 maç. Sonuç: örneklem küçük (en az 500 eşli maç gerekir): üstünlük iddiası yok.

Eşleşme kapsamı (sonuç bekleyenler dahil): Pro kaydı yok 1141; eşit pencere dışında 104; ilk kapanış kaydı 67; eşzamanlı araştırma kaydı 102.
Eşzamanlı araştırma kaydı varsa ilk Kapanış tahmini değişmez; kıyasta o turda hesaplanan ve Pro ile birlikte arşivlenen Kapanış tahmini kullanılır.

## Aynı karar penceresinde ortak gol pazarları

Yalnız yeni maç önü Pro ve Kapanış kayıtları; eski tahminler sonuçtan geri üretilmez. İkili bir pazarda Alt/Yok, Üst/Var olasılığının tümleyenidir; aynı maç iki kez sayılmaz. Yarı Motoru ayrı ölçülür. Bu tablo bahis getirisi ölçmez.

| Pazar | Maç | Pro doğru/yanlış | Kapanış doğru/yanlış | Log-loss Pro / Kapanış |
|---|---:|---:|---:|---:|
| 1.5 Üst | 93 | 74/19 | 74/19 | 0.5112 / 0.5133 |
| 2.5 Üst | 93 | 56/37 | 58/35 | 0.6793 / 0.6622 |
| 3.5 Üst | 93 | 60/33 | 61/32 | 0.6234 / 0.6253 |
| 4.5 Üst | 93 | 72/21 | 72/21 | 0.5125 / 0.5011 |
| KG Var | 93 | 55/38 | 61/32 | 0.6736 / 0.6532 |
| Ev 1.5 Üst | 93 | 51/42 | 55/38 | 0.6732 / 0.6792 |
| Dep 1.5 Üst | 93 | 63/30 | 62/31 | 0.5987 / 0.5952 |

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
