# Motor ve oran paneli

[Etkileşimli paneli indir](https://raw.githubusercontent.com/ramazanardic/futbol-dehasi/main/reports/ileri_kayit/panel.html). İndirilen HTML dosyasını tarayıcıda açınca veriler dakikada bir yenilenir.

Son kayıt turu (UTC) 2026-12-19T12:24:44+00:00.
Maç öncesi tahmin 1184, doğrulanmış sonuç 842.

## Aynı karar penceresinde 1X2 kör testi

Her iki tahmin de maçtan en az 60 dakika önce ve en fazla 5 dakika arayla kaydedilmiş olmalı.
Öğrenen karışım eşit ağırlıkla, Log-Pool Kapanış ile başlar. İkisi de ağırlığı yalnız karar anından önce bilinen sonuçlardan öğrenir. Brier ve log-loss düştükçe olasılık tahmini iyileşir.

| Motor | Maç | İsabet | Brier | Log-loss |
|---|---:|---:|---:|---:|
| Pro | 72 | %62.5 | 0.5288 | 0.9013 |
| Kapanış | 72 | %55.6 | 0.5327 | 0.9091 |
| Öğrenen karışım | 72 | %58.3 | 0.5283 | 0.9020 |
| Log-Pool karışım | 72 | %55.6 | 0.5318 | 0.9076 |

Eşli log-loss farkı (Pro − Kapanış, negatif = Pro iyi): -0.0078, gün kümeli bootstrap 95% aralığı -0.0998 / +0.0487, 72 maç. Sonuç: örneklem küçük (en az 500 eşli maç gerekir): üstünlük iddiası yok.

Eşleşme kapsamı (sonuç bekleyenler dahil): Pro kaydı yok 950; eşit pencere dışında 104; ilk kapanış kaydı 67; eşzamanlı araştırma kaydı 63.
Eşzamanlı araştırma kaydı varsa ilk Kapanış tahmini değişmez; kıyasta o turda hesaplanan ve Pro ile birlikte arşivlenen Kapanış tahmini kullanılır.

## Aynı karar penceresinde ortak gol pazarları

Yalnız yeni maç önü Pro ve Kapanış kayıtları; eski tahminler sonuçtan geri üretilmez. İkili bir pazarda Alt/Yok, Üst/Var olasılığının tümleyenidir; aynı maç iki kez sayılmaz. Yarı Motoru ayrı ölçülür. Bu tablo bahis getirisi ölçmez.

| Pazar | Maç | Pro doğru/yanlış | Kapanış doğru/yanlış | Log-loss Pro / Kapanış |
|---|---:|---:|---:|---:|
| 1.5 Üst | 5 | 3/2 | 3/2 | 0.7011 / 0.8134 |
| 2.5 Üst | 5 | 2/3 | 2/3 | 0.6771 / 0.7049 |
| 3.5 Üst | 5 | 4/1 | 5/0 | 0.4450 / 0.4502 |
| 4.5 Üst | 5 | 4/1 | 4/1 | 0.3832 / 0.3753 |
| KG Var | 5 | 2/3 | 2/3 | 0.7029 / 0.6472 |
| Ev 1.5 Üst | 5 | 1/4 | 3/2 | 0.6798 / 0.7085 |
| Dep 1.5 Üst | 5 | 5/0 | 4/1 | 0.4402 / 0.4760 |

## Nesine oran hareketleri

Başlama gününe göre son veri bulunan günde, maç öncesi ilk ve son kayıt arasında en çok değişen 10 oran. Son üç günün en büyük değişimleri (gün başına 300) ve iki gözlem saati [panel verisinde](panel.json); ham oranlar `nesine.jsonl` defterinde.

| Gün (TSİ) | Maç | Pazar | İlk | Son | Değişim |
|---|---|---|---:|---:|---:|
| 2026-12-19 | Esenler Erokspor – Bandirmaspor | 6+ Gol | 10.05 | 16.35 | +62.69% |
| 2026-12-19 | Gamba Ōsaka – FC Machida Zelvia | 6+ Gol | 13.70 | 21.40 | +56.20% |
| 2026-12-19 | JEF United Ichihara Chiba – Cerezo Ōsaka | Skor 0-4 | 77.00 | 120.00 | +55.84% |
| 2026-12-19 | Gamba Ōsaka – FC Machida Zelvia | Skor 2-4 | 63.00 | 94.00 | +49.21% |
| 2026-12-19 | Gamba Ōsaka – FC Machida Zelvia | Skor 3-3 | 57.00 | 85.00 | +49.12% |
| 2026-12-19 | JEF United Ichihara Chiba – Cerezo Ōsaka | Skor 1-4 | 53.00 | 77.00 | +45.28% |
| 2026-12-19 | Sutton United FC – Kidderminster Harriers FC | Skor 4-0 | 30.00 | 43.50 | +45.00% |
| 2026-12-19 | Millwall – Charlton | Skor 5-1 | 73.00 | 105.00 | +43.84% |
| 2026-12-19 | Gamba Ōsaka – FC Machida Zelvia | MS 1 + 4.5 Üst | 18.15 | 25.50 | +40.50% |
| 2026-12-19 | Gamba Ōsaka – FC Machida Zelvia | MS 2 + 4.5 Üst | 9.90 | 13.85 | +39.90% |
