# Motor ve oran paneli

[Etkileşimli paneli indir](https://raw.githubusercontent.com/ramazanardic/futbol-dehasi/main/reports/ileri_kayit/panel.html). İndirilen HTML dosyasını tarayıcıda açınca veriler dakikada bir yenilenir.

Son kayıt turu (UTC) 2026-12-30T21:53:59+00:00.
Maç öncesi tahmin 1934, doğrulanmış sonuç 1807.

## Aynı karar penceresinde 1X2 kör testi

Her iki tahmin de maçtan en az 60 dakika önce ve en fazla 5 dakika arayla kaydedilmiş olmalı.
Öğrenen karışım eşit ağırlıkla, Log-Pool Kapanış ile başlar. İkisi de ağırlığı yalnız karar anından önce bilinen sonuçlardan öğrenir. Brier ve log-loss düştükçe olasılık tahmini iyileşir.

| Motor | Maç | İsabet | Brier | Log-loss |
|---|---:|---:|---:|---:|
| Pro | 280 | %52.9 | 0.5954 | 0.9959 |
| Kapanış | 280 | %51.4 | 0.5877 | 0.9854 |
| Öğrenen karışım | 280 | %52.1 | 0.5888 | 0.9869 |
| Log-Pool karışım | 280 | %52.1 | 0.5878 | 0.9856 |

Eşli log-loss farkı (Pro − Kapanış, negatif = Pro iyi): +0.0106, gün kümeli bootstrap 95% aralığı -0.0072 / +0.0290, 280 maç. Sonuç: örneklem küçük (en az 500 eşli maç gerekir): üstünlük iddiası yok.

Eşleşme kapsamı (sonuç bekleyenler dahil): Pro kaydı yok 1545; eşit pencere dışında 105; ilk kapanış kaydı 67; eşzamanlı araştırma kaydı 217.
Eşzamanlı araştırma kaydı varsa ilk Kapanış tahmini değişmez; kıyasta o turda hesaplanan ve Pro ile birlikte arşivlenen Kapanış tahmini kullanılır.

## Aynı karar penceresinde ortak gol pazarları

Yalnız yeni maç önü Pro ve Kapanış kayıtları; eski tahminler sonuçtan geri üretilmez. İkili bir pazarda Alt/Yok, Üst/Var olasılığının tümleyenidir; aynı maç iki kez sayılmaz. Yarı Motoru ayrı ölçülür. Bu tablo bahis getirisi ölçmez.

| Pazar | Maç | Pro doğru/yanlış | Kapanış doğru/yanlış | Log-loss Pro / Kapanış |
|---|---:|---:|---:|---:|
| 1.5 Üst | 200 | 158/42 | 158/42 | 0.5233 / 0.5239 |
| 2.5 Üst | 200 | 117/83 | 113/87 | 0.6839 / 0.6770 |
| 3.5 Üst | 200 | 133/67 | 133/67 | 0.6208 / 0.6270 |
| 4.5 Üst | 200 | 163/37 | 163/37 | 0.4656 / 0.4681 |
| KG Var | 200 | 117/83 | 121/79 | 0.6767 / 0.6641 |
| Ev 1.5 Üst | 200 | 118/82 | 120/80 | 0.6513 / 0.6572 |
| Dep 1.5 Üst | 200 | 131/69 | 129/71 | 0.6280 / 0.6295 |

## Nesine oran hareketleri

Başlama gününe göre son veri bulunan günde, maç öncesi ilk ve son kayıt arasında en çok değişen 10 oran. Son üç günün en büyük değişimleri (gün başına 300) ve iki gözlem saati [panel verisinde](panel.json); ham oranlar `nesine.jsonl` defterinde.

| Gün (TSİ) | Maç | Pazar | İlk | Son | Değişim |
|---|---|---|---:|---:|---:|
| 2026-12-31 | Waterhouse – Chapelton Maroons FC | MS 2 | 8.62 | 5.28 | -38.75% |
| 2026-12-31 | Waterhouse – Chapelton Maroons FC | Dep 0.5 Alt | 1.73 | 2.33 | +34.68% |
| 2026-12-31 | Waterhouse – Chapelton Maroons FC | İY 2 | 7.38 | 4.98 | -32.52% |
| 2026-12-31 | Waterhouse – Chapelton Maroons FC | 2Y 2 | 6.73 | 4.58 | -31.95% |
| 2026-12-31 | Waterhouse – Chapelton Maroons FC | KG Yok | 1.61 | 2.04 | +26.71% |
| 2026-12-31 | Waterhouse – Chapelton Maroons FC | 2Y KG Var | 2.86 | 2.28 | -20.28% |
| 2026-12-31 | Waterhouse – Chapelton Maroons FC | Dep 0.5 Üst | 1.49 | 1.23 | -17.45% |
| 2026-12-31 | Waterhouse – Chapelton Maroons FC | KG Var | 1.59 | 1.32 | -16.98% |
| 2026-12-31 | Waterhouse – Chapelton Maroons FC | MS X | 5.09 | 4.33 | -14.93% |
| 2026-12-31 | Waterhouse – Chapelton Maroons FC | MS 1 | 1.07 | 1.21 | +13.08% |
