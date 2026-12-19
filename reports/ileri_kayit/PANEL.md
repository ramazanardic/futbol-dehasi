# Motor ve oran paneli

[Etkileşimli paneli indir](https://raw.githubusercontent.com/ramazanardic/futbol-dehasi/main/reports/ileri_kayit/panel.html). İndirilen HTML dosyasını tarayıcıda açınca veriler dakikada bir yenilenir.

Son kayıt turu (UTC) 2026-12-19T19:23:00+00:00.
Maç öncesi tahmin 1192, doğrulanmış sonuç 979.

## Aynı karar penceresinde 1X2 kör testi

Her iki tahmin de maçtan en az 60 dakika önce ve en fazla 5 dakika arayla kaydedilmiş olmalı.
Öğrenen karışım eşit ağırlıkla, Log-Pool Kapanış ile başlar. İkisi de ağırlığı yalnız karar anından önce bilinen sonuçlardan öğrenir. Brier ve log-loss düştükçe olasılık tahmini iyileşir.

| Motor | Maç | İsabet | Brier | Log-loss |
|---|---:|---:|---:|---:|
| Pro | 116 | %59.5 | 0.5566 | 0.9413 |
| Kapanış | 116 | %56.9 | 0.5585 | 0.9449 |
| Öğrenen karışım | 116 | %56.0 | 0.5550 | 0.9400 |
| Log-Pool karışım | 116 | %56.0 | 0.5575 | 0.9434 |

Eşli log-loss farkı (Pro − Kapanış, negatif = Pro iyi): -0.0036, gün kümeli bootstrap 95% aralığı -0.0749 / +0.0103, 116 maç. Sonuç: örneklem küçük (en az 500 eşli maç gerekir): üstünlük iddiası yok.

Eşleşme kapsamı (sonuç bekleyenler dahil): Pro kaydı yok 958; eşit pencere dışında 104; ilk kapanış kaydı 67; eşzamanlı araştırma kaydı 63.
Eşzamanlı araştırma kaydı varsa ilk Kapanış tahmini değişmez; kıyasta o turda hesaplanan ve Pro ile birlikte arşivlenen Kapanış tahmini kullanılır.

## Aynı karar penceresinde ortak gol pazarları

Yalnız yeni maç önü Pro ve Kapanış kayıtları; eski tahminler sonuçtan geri üretilmez. İkili bir pazarda Alt/Yok, Üst/Var olasılığının tümleyenidir; aynı maç iki kez sayılmaz. Yarı Motoru ayrı ölçülür. Bu tablo bahis getirisi ölçmez.

| Pazar | Maç | Pro doğru/yanlış | Kapanış doğru/yanlış | Log-loss Pro / Kapanış |
|---|---:|---:|---:|---:|
| 1.5 Üst | 44 | 35/9 | 35/9 | 0.5208 / 0.5251 |
| 2.5 Üst | 44 | 21/23 | 23/21 | 0.7010 / 0.7053 |
| 3.5 Üst | 44 | 29/15 | 30/14 | 0.6162 / 0.6184 |
| 4.5 Üst | 44 | 33/11 | 33/11 | 0.5604 / 0.5518 |
| KG Var | 44 | 27/17 | 28/16 | 0.6693 / 0.6453 |
| Ev 1.5 Üst | 44 | 18/26 | 21/23 | 0.7289 / 0.7276 |
| Dep 1.5 Üst | 44 | 33/11 | 31/13 | 0.5543 / 0.5843 |

## Nesine oran hareketleri

Başlama gününe göre son veri bulunan günde, maç öncesi ilk ve son kayıt arasında en çok değişen 10 oran. Son üç günün en büyük değişimleri (gün başına 300) ve iki gözlem saati [panel verisinde](panel.json); ham oranlar `nesine.jsonl` defterinde.

| Gün (TSİ) | Maç | Pazar | İlk | Son | Değişim |
|---|---|---|---:|---:|---:|
| 2026-12-19 | Esenler Erokspor – Bandirmaspor | 6+ Gol | 10.05 | 16.35 | +62.69% |
| 2026-12-19 | L.R. Vicenza – FC Südtirol | Skor 4-0 | 73.00 | 115.00 | +57.53% |
| 2026-12-19 | Gamba Ōsaka – FC Machida Zelvia | 6+ Gol | 13.70 | 21.40 | +56.20% |
| 2026-12-19 | JEF United Ichihara Chiba – Cerezo Ōsaka | Skor 0-4 | 77.00 | 120.00 | +55.84% |
| 2026-12-19 | Gamba Ōsaka – FC Machida Zelvia | Skor 2-4 | 63.00 | 94.00 | +49.21% |
| 2026-12-19 | Gamba Ōsaka – FC Machida Zelvia | Skor 3-3 | 57.00 | 85.00 | +49.12% |
| 2026-12-19 | Leeds United FC – Fulham FC | Skor 3-3 | 84.00 | 125.00 | +48.81% |
| 2026-12-19 | Ascoli – Modena FC 2018 | 6+ Gol | 8.96 | 13.30 | +48.44% |
| 2026-12-19 | Leeds United FC – Fulham FC | 6+ Gol | 18.20 | 27.00 | +48.35% |
| 2026-12-19 | Africain – MC Alger | Skor 0-3 | 42.50 | 63.00 | +48.24% |
