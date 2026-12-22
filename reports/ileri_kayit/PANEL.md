# Motor ve oran paneli

[Etkileşimli paneli indir](https://raw.githubusercontent.com/ramazanardic/futbol-dehasi/main/reports/ileri_kayit/panel.html). İndirilen HTML dosyasını tarayıcıda açınca veriler dakikada bir yenilenir.

Son kayıt turu (UTC) 2026-12-22T23:00:06+00:00.
Maç öncesi tahmin 1466, doğrulanmış sonuç 1164.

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

Eşleşme kapsamı (sonuç bekleyenler dahil): Pro kaydı yok 1191; eşit pencere dışında 104; ilk kapanış kaydı 67; eşzamanlı araştırma kaydı 104.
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
| 2026-12-23 | Machida Zelvia – Kashiwa Reysol | MS 2 | 2.54 | 2.46 | -3.15% |
| 2026-12-23 | Machida Zelvia – Kashiwa Reysol | 2Y 2 | 2.77 | 2.71 | -2.17% |
| 2026-12-23 | Machida Zelvia – Kashiwa Reysol | MS 1 | 2.00 | 2.04 | +2.00% |
| 2026-12-23 | Machida Zelvia – Kashiwa Reysol | 2Y 1 | 2.32 | 2.36 | +1.72% |
| 2026-12-23 | Machida Zelvia – Kashiwa Reysol | İY ÇŞ 1X | 1.09 | 1.10 | +0.92% |
| 2026-12-23 | Machida Zelvia – Kashiwa Reysol | İY ÇŞ X2 | 1.17 | 1.16 | -0.85% |
| 2026-12-23 | Machida Zelvia – Kashiwa Reysol | MS X | 2.83 | 2.84 | +0.35% |
