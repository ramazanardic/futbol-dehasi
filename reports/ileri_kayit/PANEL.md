# Motor ve oran paneli

[Etkileşimli paneli indir](https://raw.githubusercontent.com/ramazanardic/futbol-dehasi/main/reports/ileri_kayit/panel.html). İndirilen HTML dosyasını tarayıcıda açınca veriler dakikada bir yenilenir.

Son kayıt turu (UTC) 2026-12-19T17:07:14+00:00.
Maç öncesi tahmin 1189, doğrulanmış sonuç 954.

## Aynı karar penceresinde 1X2 kör testi

Her iki tahmin de maçtan en az 60 dakika önce ve en fazla 5 dakika arayla kaydedilmiş olmalı.
Öğrenen karışım eşit ağırlıkla, Log-Pool Kapanış ile başlar. İkisi de ağırlığı yalnız karar anından önce bilinen sonuçlardan öğrenir. Brier ve log-loss düştükçe olasılık tahmini iyileşir.

| Motor | Maç | İsabet | Brier | Log-loss |
|---|---:|---:|---:|---:|
| Pro | 109 | %60.6 | 0.5487 | 0.9298 |
| Kapanış | 109 | %57.8 | 0.5513 | 0.9352 |
| Öğrenen karışım | 109 | %56.9 | 0.5476 | 0.9292 |
| Log-Pool karışım | 109 | %56.9 | 0.5503 | 0.9337 |

Eşli log-loss farkı (Pro − Kapanış, negatif = Pro iyi): -0.0053, gün kümeli bootstrap 95% aralığı -0.0749 / +0.0095, 109 maç. Sonuç: örneklem küçük (en az 500 eşli maç gerekir): üstünlük iddiası yok.

Eşleşme kapsamı (sonuç bekleyenler dahil): Pro kaydı yok 955; eşit pencere dışında 104; ilk kapanış kaydı 67; eşzamanlı araştırma kaydı 63.
Eşzamanlı araştırma kaydı varsa ilk Kapanış tahmini değişmez; kıyasta o turda hesaplanan ve Pro ile birlikte arşivlenen Kapanış tahmini kullanılır.

## Aynı karar penceresinde ortak gol pazarları

Yalnız yeni maç önü Pro ve Kapanış kayıtları; eski tahminler sonuçtan geri üretilmez. İkili bir pazarda Alt/Yok, Üst/Var olasılığının tümleyenidir; aynı maç iki kez sayılmaz. Yarı Motoru ayrı ölçülür. Bu tablo bahis getirisi ölçmez.

| Pazar | Maç | Pro doğru/yanlış | Kapanış doğru/yanlış | Log-loss Pro / Kapanış |
|---|---:|---:|---:|---:|
| 1.5 Üst | 37 | 29/8 | 29/8 | 0.5305 / 0.5378 |
| 2.5 Üst | 37 | 18/19 | 19/18 | 0.6953 / 0.6987 |
| 3.5 Üst | 37 | 24/13 | 25/12 | 0.6157 / 0.6087 |
| 4.5 Üst | 37 | 27/10 | 27/10 | 0.5838 / 0.5678 |
| KG Var | 37 | 22/15 | 24/13 | 0.6711 / 0.6402 |
| Ev 1.5 Üst | 37 | 15/22 | 17/20 | 0.7181 / 0.7234 |
| Dep 1.5 Üst | 37 | 28/9 | 27/10 | 0.5589 / 0.5827 |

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
