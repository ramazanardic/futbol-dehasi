# Motor ve oran paneli

[Etkileşimli paneli indir](https://raw.githubusercontent.com/ramazanardic/futbol-dehasi/main/reports/ileri_kayit/panel.html). İndirilen HTML dosyasını tarayıcıda açınca veriler dakikada bir yenilenir.

Son kayıt turu (UTC) 2026-12-21T23:12:02+00:00.
Maç öncesi tahmin 1416, doğrulanmış sonuç 1139.

## Aynı karar penceresinde 1X2 kör testi

Her iki tahmin de maçtan en az 60 dakika önce ve en fazla 5 dakika arayla kaydedilmiş olmalı.
Öğrenen karışım eşit ağırlıkla, Log-Pool Kapanış ile başlar. İkisi de ağırlığı yalnız karar anından önce bilinen sonuçlardan öğrenir. Brier ve log-loss düştükçe olasılık tahmini iyileşir.

| Motor | Maç | İsabet | Brier | Log-loss |
|---|---:|---:|---:|---:|
| Pro | 166 | %57.2 | 0.5647 | 0.9528 |
| Kapanış | 166 | %54.2 | 0.5584 | 0.9462 |
| Öğrenen karışım | 166 | %53.6 | 0.5600 | 0.9477 |
| Log-Pool karışım | 166 | %53.6 | 0.5584 | 0.9460 |

Eşli log-loss farkı (Pro − Kapanış, negatif = Pro iyi): +0.0066, gün kümeli bootstrap 95% aralığı -0.0296 / +0.0299, 166 maç. Sonuç: örneklem küçük (en az 500 eşli maç gerekir): üstünlük iddiası yok.

Eşleşme kapsamı (sonuç bekleyenler dahil): Pro kaydı yok 1143; eşit pencere dışında 104; ilk kapanış kaydı 67; eşzamanlı araştırma kaydı 102.
Eşzamanlı araştırma kaydı varsa ilk Kapanış tahmini değişmez; kıyasta o turda hesaplanan ve Pro ile birlikte arşivlenen Kapanış tahmini kullanılır.

## Aynı karar penceresinde ortak gol pazarları

Yalnız yeni maç önü Pro ve Kapanış kayıtları; eski tahminler sonuçtan geri üretilmez. İkili bir pazarda Alt/Yok, Üst/Var olasılığının tümleyenidir; aynı maç iki kez sayılmaz. Yarı Motoru ayrı ölçülür. Bu tablo bahis getirisi ölçmez.

| Pazar | Maç | Pro doğru/yanlış | Kapanış doğru/yanlış | Log-loss Pro / Kapanış |
|---|---:|---:|---:|---:|
| 1.5 Üst | 94 | 75/19 | 75/19 | 0.5082 / 0.5106 |
| 2.5 Üst | 94 | 57/37 | 59/35 | 0.6785 / 0.6620 |
| 3.5 Üst | 94 | 60/34 | 61/33 | 0.6280 / 0.6313 |
| 4.5 Üst | 94 | 72/22 | 72/22 | 0.5247 / 0.5160 |
| KG Var | 94 | 56/38 | 61/33 | 0.6730 / 0.6547 |
| Ev 1.5 Üst | 94 | 51/43 | 55/39 | 0.6818 / 0.6925 |
| Dep 1.5 Üst | 94 | 64/30 | 63/31 | 0.5978 / 0.5940 |

## Nesine oran hareketleri

Başlama gününe göre son veri bulunan günde, maç öncesi ilk ve son kayıt arasında en çok değişen 10 oran. Son üç günün en büyük değişimleri (gün başına 300) ve iki gözlem saati [panel verisinde](panel.json); ham oranlar `nesine.jsonl` defterinde.

| Gün (TSİ) | Maç | Pazar | İlk | Son | Değişim |
|---|---|---|---:|---:|---:|
| 2026-12-22 | Arnett Gardens – Racing United FC | 2.5 Alt | 1.78 | 2.01 | +12.92% |
| 2026-12-22 | Arnett Gardens – Racing United FC | Ev 1.5 Alt | 1.55 | 1.73 | +11.61% |
| 2026-12-22 | Arnett Gardens – Racing United FC | Hnd(-1) 1 | 3.21 | 2.86 | -10.90% |
| 2026-12-22 | Arnett Gardens – Racing United FC | Ev 1.5 Üst | 1.65 | 1.49 | -9.70% |
| 2026-12-22 | Arnett Gardens – Racing United FC | KG Yok | 1.92 | 2.09 | +8.85% |
| 2026-12-22 | Arnett Gardens – Racing United FC | İY KG Var | 3.29 | 3.00 | -8.81% |
| 2026-12-22 | Arnett Gardens – Racing United FC | İY 1.5 Üst | 2.11 | 1.93 | -8.53% |
| 2026-12-22 | Arnett Gardens – Racing United FC | 2.5 Üst | 1.46 | 1.34 | -8.22% |
| 2026-12-22 | Arnett Gardens – Racing United FC | 2Y KG Var | 2.56 | 2.35 | -8.20% |
| 2026-12-22 | Arnett Gardens – Racing United FC | MS X | 2.98 | 3.20 | +7.38% |
