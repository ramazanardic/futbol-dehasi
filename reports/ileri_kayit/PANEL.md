# Motor ve oran paneli

[Etkileşimli paneli indir](https://raw.githubusercontent.com/ramazanardic/futbol-dehasi/main/reports/ileri_kayit/panel.html). İndirilen HTML dosyasını tarayıcıda açınca veriler dakikada bir yenilenir.

Son kayıt turu (UTC) 2026-12-19T08:54:37+00:00.
Maç öncesi tahmin 1172, doğrulanmış sonuç 838.

## Aynı karar penceresinde 1X2 kör testi

Her iki tahmin de maçtan en az 60 dakika önce ve en fazla 5 dakika arayla kaydedilmiş olmalı.
Öğrenen karışım eşit ağırlıkla, Log-Pool Kapanış ile başlar. İkisi de ağırlığı yalnız karar anından önce bilinen sonuçlardan öğrenir. Brier ve log-loss düştükçe olasılık tahmini iyileşir.

| Motor | Maç | İsabet | Brier | Log-loss |
|---|---:|---:|---:|---:|
| Pro | 71 | %62.0 | 0.5334 | 0.9077 |
| Kapanış | 71 | %54.9 | 0.5391 | 0.9182 |
| Öğrenen karışım | 71 | %57.7 | 0.5335 | 0.9093 |
| Log-Pool karışım | 71 | %54.9 | 0.5380 | 0.9165 |

Eşli log-loss farkı (Pro − Kapanış, negatif = Pro iyi): -0.0105, gün kümeli bootstrap 95% aralığı -0.1141 / +0.0237, 71 maç. Sonuç: örneklem küçük (en az 500 eşli maç gerekir): üstünlük iddiası yok.

Eşleşme kapsamı (sonuç bekleyenler dahil): Pro kaydı yok 938; eşit pencere dışında 104; ilk kapanış kaydı 67; eşzamanlı araştırma kaydı 63.
Eşzamanlı araştırma kaydı varsa ilk Kapanış tahmini değişmez; kıyasta o turda hesaplanan ve Pro ile birlikte arşivlenen Kapanış tahmini kullanılır.

## Aynı karar penceresinde ortak gol pazarları

Yalnız yeni maç önü Pro ve Kapanış kayıtları; eski tahminler sonuçtan geri üretilmez. İkili bir pazarda Alt/Yok, Üst/Var olasılığının tümleyenidir; aynı maç iki kez sayılmaz. Yarı Motoru ayrı ölçülür. Bu tablo bahis getirisi ölçmez.

| Pazar | Maç | Pro doğru/yanlış | Kapanış doğru/yanlış | Log-loss Pro / Kapanış |
|---|---:|---:|---:|---:|
| 1.5 Üst | 4 | 3/1 | 3/1 | 0.5547 / 0.6361 |
| 2.5 Üst | 4 | 1/3 | 2/2 | 0.6875 / 0.6853 |
| 3.5 Üst | 4 | 3/1 | 4/0 | 0.4886 / 0.4668 |
| 4.5 Üst | 4 | 3/1 | 3/1 | 0.4533 / 0.4252 |
| KG Var | 4 | 1/3 | 1/3 | 0.7179 / 0.6768 |
| Ev 1.5 Üst | 4 | 1/3 | 3/1 | 0.6587 / 0.6117 |
| Dep 1.5 Üst | 4 | 4/0 | 3/1 | 0.5111 / 0.5654 |

## Nesine oran hareketleri

Başlama gününe göre son veri bulunan günde, maç öncesi ilk ve son kayıt arasında en çok değişen 10 oran. Son üç günün en büyük değişimleri (gün başına 300) ve iki gözlem saati [panel verisinde](panel.json); ham oranlar `nesine.jsonl` defterinde.

| Gün (TSİ) | Maç | Pazar | İlk | Son | Değişim |
|---|---|---|---:|---:|---:|
| 2026-12-19 | Gamba Ōsaka – FC Machida Zelvia | 6+ Gol | 13.70 | 21.40 | +56.20% |
| 2026-12-19 | JEF United Ichihara Chiba – Cerezo Ōsaka | Skor 0-4 | 77.00 | 120.00 | +55.84% |
| 2026-12-19 | Esenler Erokspor – Bandirmaspor | 6+ Gol | 10.05 | 15.55 | +54.73% |
| 2026-12-19 | Gamba Ōsaka – FC Machida Zelvia | Skor 2-4 | 63.00 | 94.00 | +49.21% |
| 2026-12-19 | Gamba Ōsaka – FC Machida Zelvia | Skor 3-3 | 57.00 | 85.00 | +49.12% |
| 2026-12-19 | Forest Green Rovers FC – Scunthorpe United FC | Skor 0-3 | 55.00 | 82.00 | +49.09% |
| 2026-12-19 | Forest Green Rovers FC – Scunthorpe United FC | Skor 1-4 | 78.00 | 115.00 | +47.44% |
| 2026-12-19 | JEF United Ichihara Chiba – Cerezo Ōsaka | Skor 1-4 | 53.00 | 77.00 | +45.28% |
| 2026-12-19 | Forest Green Rovers FC – Scunthorpe United FC | Skor 2-4 | 70.00 | 99.00 | +41.43% |
| 2026-12-19 | Gamba Ōsaka – FC Machida Zelvia | MS 1 + 4.5 Üst | 18.15 | 25.50 | +40.50% |
