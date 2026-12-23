# Motor ve oran paneli

[Etkileşimli paneli indir](https://raw.githubusercontent.com/ramazanardic/futbol-dehasi/main/reports/ileri_kayit/panel.html). İndirilen HTML dosyasını tarayıcıda açınca veriler dakikada bir yenilenir.

Son kayıt turu (UTC) 2026-12-23T05:16:01+00:00.
Maç öncesi tahmin 1497, doğrulanmış sonuç 1164.

## Aynı karar penceresinde 1X2 kör testi

Her iki tahmin de maçtan en az 60 dakika önce ve en fazla 5 dakika arayla kaydedilmiş olmalı.
Öğrenen karışım eşit ağırlıkla, Log-Pool Kapanış ile başlar. İkisi de ağırlığı yalnız karar anından önce bilinen sonuçlardan öğrenir. Brier ve log-loss düştükçe olasılık tahmini iyileşir.

| Motor | Maç | İsabet | Brier | Log-loss |
|---|---:|---:|---:|---:|
| Pro | 168 | %57.1 | 0.5649 | 0.9532 |
| Kapanış | 168 | %54.2 | 0.5576 | 0.9452 |
| Öğrenen karışım | 168 | %53.6 | 0.5594 | 0.9470 |
| Log-Pool karışım | 168 | %53.6 | 0.5577 | 0.9452 |

Eşli log-loss farkı (Pro − Kapanış, negatif = Pro iyi): +0.0079, gün kümeli bootstrap 95% aralığı -0.0272 / +0.0312, 168 maç. Sonuç: örneklem küçük (en az 500 eşli maç gerekir): üstünlük iddiası yok.

Eşleşme kapsamı (sonuç bekleyenler dahil): Pro kaydı yok 1222; eşit pencere dışında 104; ilk kapanış kaydı 67; eşzamanlı araştırma kaydı 104.
Eşzamanlı araştırma kaydı varsa ilk Kapanış tahmini değişmez; kıyasta o turda hesaplanan ve Pro ile birlikte arşivlenen Kapanış tahmini kullanılır.

## Aynı karar penceresinde ortak gol pazarları

Yalnız yeni maç önü Pro ve Kapanış kayıtları; eski tahminler sonuçtan geri üretilmez. İkili bir pazarda Alt/Yok, Üst/Var olasılığının tümleyenidir; aynı maç iki kez sayılmaz. Yarı Motoru ayrı ölçülür. Bu tablo bahis getirisi ölçmez.

| Pazar | Maç | Pro doğru/yanlış | Kapanış doğru/yanlış | Log-loss Pro / Kapanış |
|---|---:|---:|---:|---:|
| 1.5 Üst | 96 | 77/19 | 77/19 | 0.5034 / 0.5042 |
| 2.5 Üst | 96 | 58/38 | 60/36 | 0.6782 / 0.6624 |
| 3.5 Üst | 96 | 61/35 | 62/34 | 0.6302 / 0.6328 |
| 4.5 Üst | 96 | 73/23 | 73/23 | 0.5345 / 0.5238 |
| KG Var | 96 | 58/38 | 63/33 | 0.6717 / 0.6527 |
| Ev 1.5 Üst | 96 | 52/44 | 56/40 | 0.6802 / 0.6900 |
| Dep 1.5 Üst | 96 | 65/31 | 64/32 | 0.6017 / 0.6018 |

## Nesine oran hareketleri

Başlama gününe göre son veri bulunan günde, maç öncesi ilk ve son kayıt arasında en çok değişen 10 oran. Son üç günün en büyük değişimleri (gün başına 300) ve iki gözlem saati [panel verisinde](panel.json); ham oranlar `nesine.jsonl` defterinde.

| Gün (TSİ) | Maç | Pazar | İlk | Son | Değişim |
|---|---|---|---:|---:|---:|
| 2026-12-23 | Ajman Club – Al Wasl FC | MS 1 | 3.90 | 4.35 | +11.54% |
| 2026-12-23 | AS Áris Thessaloníkis – GS Níki Vólou | 2Y 2 | 12.40 | 11.20 | -9.68% |
| 2026-12-23 | Ajman Club – Al Wasl FC | 2Y 1 | 3.64 | 3.98 | +9.34% |
| 2026-12-23 | AS Áris Thessaloníkis – GS Níki Vólou | Hnd(-2) 1 | 1.88 | 2.05 | +9.04% |
| 2026-12-23 | AS Áris Thessaloníkis – GS Níki Vólou | Hnd(-2) 2 | 2.18 | 2.00 | -8.26% |
| 2026-12-23 | AS Áris Thessaloníkis – GS Níki Vólou | Ev 2.5 Üst | 1.60 | 1.72 | +7.50% |
| 2026-12-23 | Madura United – Persita Tangerang | Hnd(+1) 2 | 4.18 | 3.88 | -7.18% |
| 2026-12-23 | AS Áris Thessaloníkis – GS Níki Vólou | Ev 2.5 Alt | 1.60 | 1.49 | -6.88% |
| 2026-12-23 | AS Áris Thessaloníkis – GS Níki Vólou | 2.5 Alt | 1.96 | 1.83 | -6.63% |
| 2026-12-23 | Ajman Club – Al Wasl FC | MS X | 3.80 | 4.05 | +6.58% |
