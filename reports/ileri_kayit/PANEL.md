# Motor ve oran paneli

[Etkileşimli paneli indir](https://raw.githubusercontent.com/ramazanardic/futbol-dehasi/main/reports/ileri_kayit/panel.html). İndirilen HTML dosyasını tarayıcıda açınca veriler dakikada bir yenilenir.

Son kayıt turu (UTC) 2026-12-19T13:54:40+00:00.
Maç öncesi tahmin 1186, doğrulanmış sonuç 850.

## Aynı karar penceresinde 1X2 kör testi

Her iki tahmin de maçtan en az 60 dakika önce ve en fazla 5 dakika arayla kaydedilmiş olmalı.
Öğrenen karışım eşit ağırlıkla, Log-Pool Kapanış ile başlar. İkisi de ağırlığı yalnız karar anından önce bilinen sonuçlardan öğrenir. Brier ve log-loss düştükçe olasılık tahmini iyileşir.

| Motor | Maç | İsabet | Brier | Log-loss |
|---|---:|---:|---:|---:|
| Pro | 73 | %63.0 | 0.5279 | 0.9001 |
| Kapanış | 73 | %56.2 | 0.5325 | 0.9086 |
| Öğrenen karışım | 73 | %58.9 | 0.5276 | 0.9011 |
| Log-Pool karışım | 73 | %56.2 | 0.5315 | 0.9071 |

Eşli log-loss farkı (Pro − Kapanış, negatif = Pro iyi): -0.0085, gün kümeli bootstrap 95% aralığı -0.0984 / +0.0324, 73 maç. Sonuç: örneklem küçük (en az 500 eşli maç gerekir): üstünlük iddiası yok.

Eşleşme kapsamı (sonuç bekleyenler dahil): Pro kaydı yok 952; eşit pencere dışında 104; ilk kapanış kaydı 67; eşzamanlı araştırma kaydı 63.
Eşzamanlı araştırma kaydı varsa ilk Kapanış tahmini değişmez; kıyasta o turda hesaplanan ve Pro ile birlikte arşivlenen Kapanış tahmini kullanılır.

## Aynı karar penceresinde ortak gol pazarları

Yalnız yeni maç önü Pro ve Kapanış kayıtları; eski tahminler sonuçtan geri üretilmez. İkili bir pazarda Alt/Yok, Üst/Var olasılığının tümleyenidir; aynı maç iki kez sayılmaz. Yarı Motoru ayrı ölçülür. Bu tablo bahis getirisi ölçmez.

| Pazar | Maç | Pro doğru/yanlış | Kapanış doğru/yanlış | Log-loss Pro / Kapanış |
|---|---:|---:|---:|---:|
| 1.5 Üst | 6 | 4/2 | 4/2 | 0.6272 / 0.7090 |
| 2.5 Üst | 6 | 3/3 | 3/3 | 0.6698 / 0.6700 |
| 3.5 Üst | 6 | 4/2 | 5/1 | 0.5626 / 0.5330 |
| 4.5 Üst | 6 | 4/2 | 4/2 | 0.6287 / 0.5730 |
| KG Var | 6 | 3/3 | 3/3 | 0.6842 / 0.6156 |
| Ev 1.5 Üst | 6 | 2/4 | 4/2 | 0.6381 / 0.6848 |
| Dep 1.5 Üst | 6 | 5/1 | 5/1 | 0.4908 / 0.5116 |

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
| 2026-12-19 | Africain – MC Alger | Skor 0-3 | 42.50 | 63.00 | +48.24% |
| 2026-12-19 | JEF United Ichihara Chiba – Cerezo Ōsaka | Skor 1-4 | 53.00 | 77.00 | +45.28% |
| 2026-12-19 | Sutton United FC – Kidderminster Harriers FC | Skor 4-0 | 30.00 | 43.50 | +45.00% |
| 2026-12-19 | Millwall – Charlton | Skor 5-1 | 73.00 | 105.00 | +43.84% |
