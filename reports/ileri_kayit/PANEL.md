# Motor ve oran paneli

[Etkileşimli paneli indir](https://raw.githubusercontent.com/ramazanardic/futbol-dehasi/main/reports/ileri_kayit/panel.html). İndirilen HTML dosyasını tarayıcıda açınca veriler dakikada bir yenilenir.

Son kayıt turu (UTC) 2027-01-01T14:59:57+00:00.
Maç öncesi tahmin 2005, doğrulanmış sonuç 1847.

## Aynı karar penceresinde 1X2 kör testi

Her iki tahmin de maçtan en az 60 dakika önce ve en fazla 5 dakika arayla kaydedilmiş olmalı.
Öğrenen karışım eşit ağırlıkla, Log-Pool Kapanış ile başlar. İkisi de ağırlığı yalnız karar anından önce bilinen sonuçlardan öğrenir. Brier ve log-loss düştükçe olasılık tahmini iyileşir.

| Motor | Maç | İsabet | Brier | Log-loss |
|---|---:|---:|---:|---:|
| Pro | 284 | %52.5 | 0.5964 | 0.9973 |
| Kapanış | 284 | %51.1 | 0.5881 | 0.9860 |
| Öğrenen karışım | 284 | %51.8 | 0.5894 | 0.9878 |
| Log-Pool karışım | 284 | %51.8 | 0.5884 | 0.9865 |

Eşli log-loss farkı (Pro − Kapanış, negatif = Pro iyi): +0.0113, gün kümeli bootstrap 95% aralığı -0.0081 / +0.0315, 284 maç. Sonuç: örneklem küçük (en az 500 eşli maç gerekir): üstünlük iddiası yok.

Eşleşme kapsamı (sonuç bekleyenler dahil): Pro kaydı yok 1594; eşit pencere dışında 105; ilk kapanış kaydı 67; eşzamanlı araştırma kaydı 239.
Eşzamanlı araştırma kaydı varsa ilk Kapanış tahmini değişmez; kıyasta o turda hesaplanan ve Pro ile birlikte arşivlenen Kapanış tahmini kullanılır.

## Aynı karar penceresinde ortak gol pazarları

Yalnız yeni maç önü Pro ve Kapanış kayıtları; eski tahminler sonuçtan geri üretilmez. İkili bir pazarda Alt/Yok, Üst/Var olasılığının tümleyenidir; aynı maç iki kez sayılmaz. Yarı Motoru ayrı ölçülür. Bu tablo bahis getirisi ölçmez.

| Pazar | Maç | Pro doğru/yanlış | Kapanış doğru/yanlış | Log-loss Pro / Kapanış |
|---|---:|---:|---:|---:|
| 1.5 Üst | 204 | 162/42 | 162/42 | 0.5181 / 0.5181 |
| 2.5 Üst | 204 | 119/85 | 115/89 | 0.6831 / 0.6756 |
| 3.5 Üst | 204 | 135/69 | 135/69 | 0.6224 / 0.6272 |
| 4.5 Üst | 204 | 166/38 | 166/38 | 0.4680 / 0.4672 |
| KG Var | 204 | 119/85 | 123/81 | 0.6775 / 0.6634 |
| Ev 1.5 Üst | 204 | 120/84 | 123/81 | 0.6518 / 0.6567 |
| Dep 1.5 Üst | 204 | 134/70 | 133/71 | 0.6292 / 0.6286 |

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
