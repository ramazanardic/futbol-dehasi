# Motor ve oran paneli

[Etkileşimli paneli indir](https://raw.githubusercontent.com/ramazanardic/futbol-dehasi/main/reports/ileri_kayit/panel.html). İndirilen HTML dosyasını tarayıcıda açınca veriler dakikada bir yenilenir.

Son kayıt turu (UTC) 2027-01-01T16:59:37+00:00.
Maç öncesi tahmin 2005, doğrulanmış sonuç 1876.

## Aynı karar penceresinde 1X2 kör testi

Her iki tahmin de maçtan en az 60 dakika önce ve en fazla 5 dakika arayla kaydedilmiş olmalı.
Öğrenen karışım eşit ağırlıkla, Log-Pool Kapanış ile başlar. İkisi de ağırlığı yalnız karar anından önce bilinen sonuçlardan öğrenir. Brier ve log-loss düştükçe olasılık tahmini iyileşir.

| Motor | Maç | İsabet | Brier | Log-loss |
|---|---:|---:|---:|---:|
| Pro | 300 | %53.3 | 0.5920 | 0.9915 |
| Kapanış | 300 | %51.7 | 0.5835 | 0.9799 |
| Öğrenen karışım | 300 | %52.3 | 0.5848 | 0.9815 |
| Log-Pool karışım | 300 | %52.3 | 0.5839 | 0.9804 |

Eşli log-loss farkı (Pro − Kapanış, negatif = Pro iyi): +0.0116, gün kümeli bootstrap 95% aralığı -0.0062 / +0.0307, 300 maç. Sonuç: örneklem küçük (en az 500 eşli maç gerekir): üstünlük iddiası yok.

Eşleşme kapsamı (sonuç bekleyenler dahil): Pro kaydı yok 1594; eşit pencere dışında 105; ilk kapanış kaydı 67; eşzamanlı araştırma kaydı 239.
Eşzamanlı araştırma kaydı varsa ilk Kapanış tahmini değişmez; kıyasta o turda hesaplanan ve Pro ile birlikte arşivlenen Kapanış tahmini kullanılır.

## Aynı karar penceresinde ortak gol pazarları

Yalnız yeni maç önü Pro ve Kapanış kayıtları; eski tahminler sonuçtan geri üretilmez. İkili bir pazarda Alt/Yok, Üst/Var olasılığının tümleyenidir; aynı maç iki kez sayılmaz. Yarı Motoru ayrı ölçülür. Bu tablo bahis getirisi ölçmez.

| Pazar | Maç | Pro doğru/yanlış | Kapanış doğru/yanlış | Log-loss Pro / Kapanış |
|---|---:|---:|---:|---:|
| 1.5 Üst | 220 | 174/46 | 174/46 | 0.5208 / 0.5188 |
| 2.5 Üst | 220 | 130/90 | 127/93 | 0.6814 / 0.6711 |
| 3.5 Üst | 220 | 148/72 | 147/73 | 0.6133 / 0.6180 |
| 4.5 Üst | 220 | 180/40 | 180/40 | 0.4594 / 0.4584 |
| KG Var | 220 | 127/93 | 131/89 | 0.6781 / 0.6642 |
| Ev 1.5 Üst | 220 | 134/86 | 136/84 | 0.6434 / 0.6471 |
| Dep 1.5 Üst | 220 | 146/74 | 146/74 | 0.6258 / 0.6219 |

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
