# Motor ve oran paneli

[Etkileşimli paneli indir](https://raw.githubusercontent.com/ramazanardic/futbol-dehasi/main/reports/ileri_kayit/panel.html). İndirilen HTML dosyasını tarayıcıda açınca veriler dakikada bir yenilenir.

Son kayıt turu (UTC) 2026-12-19T14:43:36+00:00.
Maç öncesi tahmin 1186, doğrulanmış sonuç 865.

## Aynı karar penceresinde 1X2 kör testi

Her iki tahmin de maçtan en az 60 dakika önce ve en fazla 5 dakika arayla kaydedilmiş olmalı.
Öğrenen karışım eşit ağırlıkla, Log-Pool Kapanış ile başlar. İkisi de ağırlığı yalnız karar anından önce bilinen sonuçlardan öğrenir. Brier ve log-loss düştükçe olasılık tahmini iyileşir.

| Motor | Maç | İsabet | Brier | Log-loss |
|---|---:|---:|---:|---:|
| Pro | 82 | %61.0 | 0.5368 | 0.9128 |
| Kapanış | 82 | %57.3 | 0.5424 | 0.9224 |
| Öğrenen karışım | 82 | %57.3 | 0.5368 | 0.9138 |
| Log-Pool karışım | 82 | %57.3 | 0.5413 | 0.9206 |

Eşli log-loss farkı (Pro − Kapanış, negatif = Pro iyi): -0.0096, gün kümeli bootstrap 95% aralığı -0.0960 / +0.0100, 82 maç. Sonuç: örneklem küçük (en az 500 eşli maç gerekir): üstünlük iddiası yok.

Eşleşme kapsamı (sonuç bekleyenler dahil): Pro kaydı yok 952; eşit pencere dışında 104; ilk kapanış kaydı 67; eşzamanlı araştırma kaydı 63.
Eşzamanlı araştırma kaydı varsa ilk Kapanış tahmini değişmez; kıyasta o turda hesaplanan ve Pro ile birlikte arşivlenen Kapanış tahmini kullanılır.

## Aynı karar penceresinde ortak gol pazarları

Yalnız yeni maç önü Pro ve Kapanış kayıtları; eski tahminler sonuçtan geri üretilmez. İkili bir pazarda Alt/Yok, Üst/Var olasılığının tümleyenidir; aynı maç iki kez sayılmaz. Yarı Motoru ayrı ölçülür. Bu tablo bahis getirisi ölçmez.

| Pazar | Maç | Pro doğru/yanlış | Kapanış doğru/yanlış | Log-loss Pro / Kapanış |
|---|---:|---:|---:|---:|
| 1.5 Üst | 14 | 12/2 | 12/2 | 0.4135 / 0.4305 |
| 2.5 Üst | 14 | 8/6 | 8/6 | 0.6681 / 0.6311 |
| 3.5 Üst | 14 | 7/7 | 8/6 | 0.6927 / 0.6459 |
| 4.5 Üst | 14 | 8/6 | 8/6 | 0.7909 / 0.7423 |
| KG Var | 14 | 9/5 | 10/4 | 0.6576 / 0.5892 |
| Ev 1.5 Üst | 14 | 7/7 | 8/6 | 0.7005 / 0.7106 |
| Dep 1.5 Üst | 14 | 9/5 | 8/6 | 0.6620 / 0.6790 |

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
| 2026-12-19 | Leeds United FC – Fulham FC | 6+ Gol | 18.20 | 27.00 | +48.35% |
| 2026-12-19 | Africain – MC Alger | Skor 0-3 | 42.50 | 63.00 | +48.24% |
| 2026-12-19 | Kelty Hearts – Clyde | MS 1 + 3.5 Üst | 5.64 | 8.28 | +46.81% |
