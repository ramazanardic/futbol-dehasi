# Motor ve oran paneli

[Etkileşimli paneli indir](https://raw.githubusercontent.com/ramazanardic/futbol-dehasi/main/reports/ileri_kayit/panel.html). İndirilen HTML dosyasını tarayıcıda açınca veriler dakikada bir yenilenir.

Son kayıt turu (UTC) 2027-01-01T17:44:48+00:00.
Maç öncesi tahmin 2005, doğrulanmış sonuç 1880.

## Aynı karar penceresinde 1X2 kör testi

Her iki tahmin de maçtan en az 60 dakika önce ve en fazla 5 dakika arayla kaydedilmiş olmalı.
Öğrenen karışım eşit ağırlıkla, Log-Pool Kapanış ile başlar. İkisi de ağırlığı yalnız karar anından önce bilinen sonuçlardan öğrenir. Brier ve log-loss düştükçe olasılık tahmini iyileşir.

| Motor | Maç | İsabet | Brier | Log-loss |
|---|---:|---:|---:|---:|
| Pro | 302 | %53.6 | 0.5911 | 0.9903 |
| Kapanış | 302 | %52.0 | 0.5824 | 0.9783 |
| Öğrenen karışım | 302 | %52.6 | 0.5836 | 0.9800 |
| Log-Pool karışım | 302 | %52.6 | 0.5828 | 0.9789 |

Eşli log-loss farkı (Pro − Kapanış, negatif = Pro iyi): +0.0119, gün kümeli bootstrap 95% aralığı -0.0057 / +0.0309, 302 maç. Sonuç: örneklem küçük (en az 500 eşli maç gerekir): üstünlük iddiası yok.

Eşleşme kapsamı (sonuç bekleyenler dahil): Pro kaydı yok 1594; eşit pencere dışında 105; ilk kapanış kaydı 67; eşzamanlı araştırma kaydı 239.
Eşzamanlı araştırma kaydı varsa ilk Kapanış tahmini değişmez; kıyasta o turda hesaplanan ve Pro ile birlikte arşivlenen Kapanış tahmini kullanılır.

## Aynı karar penceresinde ortak gol pazarları

Yalnız yeni maç önü Pro ve Kapanış kayıtları; eski tahminler sonuçtan geri üretilmez. İkili bir pazarda Alt/Yok, Üst/Var olasılığının tümleyenidir; aynı maç iki kez sayılmaz. Yarı Motoru ayrı ölçülür. Bu tablo bahis getirisi ölçmez.

| Pazar | Maç | Pro doğru/yanlış | Kapanış doğru/yanlış | Log-loss Pro / Kapanış |
|---|---:|---:|---:|---:|
| 1.5 Üst | 222 | 176/46 | 176/46 | 0.5190 / 0.5170 |
| 2.5 Üst | 222 | 131/91 | 127/95 | 0.6819 / 0.6719 |
| 3.5 Üst | 222 | 150/72 | 149/73 | 0.6104 / 0.6150 |
| 4.5 Üst | 222 | 182/40 | 182/40 | 0.4564 / 0.4554 |
| KG Var | 222 | 129/93 | 133/89 | 0.6779 / 0.6642 |
| Ev 1.5 Üst | 222 | 135/87 | 138/84 | 0.6423 / 0.6461 |
| Dep 1.5 Üst | 222 | 147/75 | 147/75 | 0.6263 / 0.6217 |

## Nesine oran hareketleri

Başlama gününe göre son veri bulunan günde, maç öncesi ilk ve son kayıt arasında en çok değişen 10 oran. Son üç günün en büyük değişimleri (gün başına 300) ve iki gözlem saati [panel verisinde](panel.json); ham oranlar `nesine.jsonl` defterinde.

| Gün (TSİ) | Maç | Pazar | İlk | Son | Değişim |
|---|---|---|---:|---:|---:|
| 2027-01-01 | Barnsley – Notts County | Skor 4-0 | 58.00 | 99.00 | +70.69% |
| 2027-01-01 | Barnsley – Notts County | Skor 4-1 | 39.50 | 62.00 | +56.96% |
| 2027-01-01 | Reading – MK Dons | Skor 5-0 | 67.00 | 105.00 | +56.72% |
| 2027-01-01 | Reading – MK Dons | Skor 5-1 | 57.00 | 86.00 | +50.88% |
| 2027-01-01 | Barnsley – Notts County | Skor 4-2 | 53.00 | 77.00 | +45.28% |
| 2027-01-01 | Barnsley – Notts County | Skor 3-0 | 21.45 | 31.00 | +44.52% |
| 2027-01-01 | York City – Salford City | Skor 5-1 | 69.00 | 99.00 | +43.48% |
| 2027-01-01 | Reading – MK Dons | Skor 4-0 | 24.85 | 35.50 | +42.86% |
| 2027-01-01 | Barnsley – Notts County | MS 1 + 4.5 Üst | 9.82 | 14.00 | +42.57% |
| 2027-01-01 | Barnsley – Notts County | MS 1 + 3.5 Üst | 6.06 | 8.51 | +40.43% |
