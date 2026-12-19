# Motor ve oran paneli

[Etkileşimli paneli indir](https://raw.githubusercontent.com/ramazanardic/futbol-dehasi/main/reports/ileri_kayit/panel.html). İndirilen HTML dosyasını tarayıcıda açınca veriler dakikada bir yenilenir.

Son kayıt turu (UTC) 2026-12-19T18:37:16+00:00.
Maç öncesi tahmin 1192, doğrulanmış sonuç 971.

## Aynı karar penceresinde 1X2 kör testi

Her iki tahmin de maçtan en az 60 dakika önce ve en fazla 5 dakika arayla kaydedilmiş olmalı.
Öğrenen karışım eşit ağırlıkla, Log-Pool Kapanış ile başlar. İkisi de ağırlığı yalnız karar anından önce bilinen sonuçlardan öğrenir. Brier ve log-loss düştükçe olasılık tahmini iyileşir.

| Motor | Maç | İsabet | Brier | Log-loss |
|---|---:|---:|---:|---:|
| Pro | 113 | %60.2 | 0.5553 | 0.9389 |
| Kapanış | 113 | %57.5 | 0.5579 | 0.9436 |
| Öğrenen karışım | 113 | %56.6 | 0.5540 | 0.9379 |
| Log-Pool karışım | 113 | %56.6 | 0.5568 | 0.9420 |

Eşli log-loss farkı (Pro − Kapanış, negatif = Pro iyi): -0.0047, gün kümeli bootstrap 95% aralığı -0.0749 / +0.0095, 113 maç. Sonuç: örneklem küçük (en az 500 eşli maç gerekir): üstünlük iddiası yok.

Eşleşme kapsamı (sonuç bekleyenler dahil): Pro kaydı yok 958; eşit pencere dışında 104; ilk kapanış kaydı 67; eşzamanlı araştırma kaydı 63.
Eşzamanlı araştırma kaydı varsa ilk Kapanış tahmini değişmez; kıyasta o turda hesaplanan ve Pro ile birlikte arşivlenen Kapanış tahmini kullanılır.

## Aynı karar penceresinde ortak gol pazarları

Yalnız yeni maç önü Pro ve Kapanış kayıtları; eski tahminler sonuçtan geri üretilmez. İkili bir pazarda Alt/Yok, Üst/Var olasılığının tümleyenidir; aynı maç iki kez sayılmaz. Yarı Motoru ayrı ölçülür. Bu tablo bahis getirisi ölçmez.

| Pazar | Maç | Pro doğru/yanlış | Kapanış doğru/yanlış | Log-loss Pro / Kapanış |
|---|---:|---:|---:|---:|
| 1.5 Üst | 41 | 33/8 | 33/8 | 0.5006 / 0.5046 |
| 2.5 Üst | 41 | 20/21 | 22/19 | 0.6979 / 0.6977 |
| 3.5 Üst | 41 | 27/14 | 28/13 | 0.6135 / 0.6132 |
| 4.5 Üst | 41 | 31/10 | 31/10 | 0.5484 / 0.5367 |
| KG Var | 41 | 25/16 | 26/15 | 0.6689 / 0.6453 |
| Ev 1.5 Üst | 41 | 17/24 | 20/21 | 0.7204 / 0.7199 |
| Dep 1.5 Üst | 41 | 31/10 | 29/12 | 0.5572 / 0.5842 |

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
