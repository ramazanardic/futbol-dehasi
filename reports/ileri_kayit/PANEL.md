# Motor ve oran paneli

[Etkileşimli paneli indir](https://raw.githubusercontent.com/ramazanardic/futbol-dehasi/main/reports/ileri_kayit/panel.html). İndirilen HTML dosyasını tarayıcıda açınca veriler dakikada bir yenilenir.

Son kayıt turu (UTC) 2026-12-19T15:08:19+00:00.
Maç öncesi tahmin 1187, doğrulanmış sonuç 876.

## Aynı karar penceresinde 1X2 kör testi

Her iki tahmin de maçtan en az 60 dakika önce ve en fazla 5 dakika arayla kaydedilmiş olmalı.
Öğrenen karışım eşit ağırlıkla, Log-Pool Kapanış ile başlar. İkisi de ağırlığı yalnız karar anından önce bilinen sonuçlardan öğrenir. Brier ve log-loss düştükçe olasılık tahmini iyileşir.

| Motor | Maç | İsabet | Brier | Log-loss |
|---|---:|---:|---:|---:|
| Pro | 84 | %60.7 | 0.5421 | 0.9196 |
| Kapanış | 84 | %57.1 | 0.5465 | 0.9274 |
| Öğrenen karışım | 84 | %57.1 | 0.5417 | 0.9200 |
| Log-Pool karışım | 84 | %57.1 | 0.5455 | 0.9258 |

Eşli log-loss farkı (Pro − Kapanış, negatif = Pro iyi): -0.0079, gün kümeli bootstrap 95% aralığı -0.0864 / +0.0144, 84 maç. Sonuç: örneklem küçük (en az 500 eşli maç gerekir): üstünlük iddiası yok.

Eşleşme kapsamı (sonuç bekleyenler dahil): Pro kaydı yok 953; eşit pencere dışında 104; ilk kapanış kaydı 67; eşzamanlı araştırma kaydı 63.
Eşzamanlı araştırma kaydı varsa ilk Kapanış tahmini değişmez; kıyasta o turda hesaplanan ve Pro ile birlikte arşivlenen Kapanış tahmini kullanılır.

## Aynı karar penceresinde ortak gol pazarları

Yalnız yeni maç önü Pro ve Kapanış kayıtları; eski tahminler sonuçtan geri üretilmez. İkili bir pazarda Alt/Yok, Üst/Var olasılığının tümleyenidir; aynı maç iki kez sayılmaz. Yarı Motoru ayrı ölçülür. Bu tablo bahis getirisi ölçmez.

| Pazar | Maç | Pro doğru/yanlış | Kapanış doğru/yanlış | Log-loss Pro / Kapanış |
|---|---:|---:|---:|---:|
| 1.5 Üst | 16 | 14/2 | 14/2 | 0.3985 / 0.4072 |
| 2.5 Üst | 16 | 8/8 | 8/8 | 0.6828 / 0.6633 |
| 3.5 Üst | 16 | 9/7 | 10/6 | 0.6488 / 0.6167 |
| 4.5 Üst | 16 | 10/6 | 10/6 | 0.7106 / 0.6736 |
| KG Var | 16 | 11/5 | 12/4 | 0.6565 / 0.5915 |
| Ev 1.5 Üst | 16 | 7/9 | 8/8 | 0.7237 / 0.7356 |
| Dep 1.5 Üst | 16 | 11/5 | 10/6 | 0.6161 / 0.6320 |

## Nesine oran hareketleri

Başlama gününe göre son veri bulunan günde, maç öncesi ilk ve son kayıt arasında en çok değişen 10 oran. Son üç günün en büyük değişimleri (gün başına 300) ve iki gözlem saati [panel verisinde](panel.json); ham oranlar `nesine.jsonl` defterinde.

| Gün (TSİ) | Maç | Pazar | İlk | Son | Değişim |
|---|---|---|---:|---:|---:|
| 2026-12-19 | Esenler Erokspor – Bandirmaspor | 6+ Gol | 10.05 | 16.35 | +62.69% |
| 2026-12-19 | L.R. Vicenza – FC Südtirol | Skor 4-0 | 73.00 | 115.00 | +57.53% |
| 2026-12-19 | Gamba Ōsaka – FC Machida Zelvia | 6+ Gol | 13.70 | 21.40 | +56.20% |
| 2026-12-19 | JEF United Ichihara Chiba – Cerezo Ōsaka | Skor 0-4 | 77.00 | 120.00 | +55.84% |
| 2026-12-19 | Ascoli – Modena FC 2018 | 6+ Gol | 8.96 | 13.45 | +50.11% |
| 2026-12-19 | Gamba Ōsaka – FC Machida Zelvia | Skor 2-4 | 63.00 | 94.00 | +49.21% |
| 2026-12-19 | Gamba Ōsaka – FC Machida Zelvia | Skor 3-3 | 57.00 | 85.00 | +49.12% |
| 2026-12-19 | Leeds United FC – Fulham FC | Skor 3-3 | 84.00 | 125.00 | +48.81% |
| 2026-12-19 | Leeds United FC – Fulham FC | 6+ Gol | 18.20 | 27.00 | +48.35% |
| 2026-12-19 | Africain – MC Alger | Skor 0-3 | 42.50 | 63.00 | +48.24% |
