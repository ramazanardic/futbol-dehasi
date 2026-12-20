# Motor ve oran paneli

[Etkileşimli paneli indir](https://raw.githubusercontent.com/ramazanardic/futbol-dehasi/main/reports/ileri_kayit/panel.html). İndirilen HTML dosyasını tarayıcıda açınca veriler dakikada bir yenilenir.

Son kayıt turu (UTC) 2026-12-20T14:40:31+00:00.
Maç öncesi tahmin 1355, doğrulanmış sonuç 1035.

## Aynı karar penceresinde 1X2 kör testi

Her iki tahmin de maçtan en az 60 dakika önce ve en fazla 5 dakika arayla kaydedilmiş olmalı.
Öğrenen karışım eşit ağırlıkla, Log-Pool Kapanış ile başlar. İkisi de ağırlığı yalnız karar anından önce bilinen sonuçlardan öğrenir. Brier ve log-loss düştükçe olasılık tahmini iyileşir.

| Motor | Maç | İsabet | Brier | Log-loss |
|---|---:|---:|---:|---:|
| Pro | 132 | %58.3 | 0.5639 | 0.9511 |
| Kapanış | 132 | %55.3 | 0.5635 | 0.9526 |
| Öğrenen karışım | 132 | %55.3 | 0.5616 | 0.9491 |
| Log-Pool karışım | 132 | %54.5 | 0.5626 | 0.9512 |

Eşli log-loss farkı (Pro − Kapanış, negatif = Pro iyi): -0.0014, gün kümeli bootstrap 95% aralığı -0.0616 / +0.0126, 132 maç. Sonuç: örneklem küçük (en az 500 eşli maç gerekir): üstünlük iddiası yok.

Eşleşme kapsamı (sonuç bekleyenler dahil): Pro kaydı yok 1088; eşit pencere dışında 104; ilk kapanış kaydı 67; eşzamanlı araştırma kaydı 96.
Eşzamanlı araştırma kaydı varsa ilk Kapanış tahmini değişmez; kıyasta o turda hesaplanan ve Pro ile birlikte arşivlenen Kapanış tahmini kullanılır.

## Aynı karar penceresinde ortak gol pazarları

Yalnız yeni maç önü Pro ve Kapanış kayıtları; eski tahminler sonuçtan geri üretilmez. İkili bir pazarda Alt/Yok, Üst/Var olasılığının tümleyenidir; aynı maç iki kez sayılmaz. Yarı Motoru ayrı ölçülür. Bu tablo bahis getirisi ölçmez.

| Pazar | Maç | Pro doğru/yanlış | Kapanış doğru/yanlış | Log-loss Pro / Kapanış |
|---|---:|---:|---:|---:|
| 1.5 Üst | 60 | 49/11 | 49/11 | 0.5012 / 0.5040 |
| 2.5 Üst | 60 | 33/27 | 35/25 | 0.6911 / 0.6895 |
| 3.5 Üst | 60 | 39/21 | 40/20 | 0.6361 / 0.6531 |
| 4.5 Üst | 60 | 47/13 | 47/13 | 0.5185 / 0.5151 |
| KG Var | 60 | 36/24 | 38/22 | 0.6754 / 0.6633 |
| Ev 1.5 Üst | 60 | 28/32 | 32/28 | 0.6896 / 0.6912 |
| Dep 1.5 Üst | 60 | 41/19 | 39/21 | 0.6013 / 0.6190 |

## Nesine oran hareketleri

Başlama gününe göre son veri bulunan günde, maç öncesi ilk ve son kayıt arasında en çok değişen 10 oran. Son üç günün en büyük değişimleri (gün başına 300) ve iki gözlem saati [panel verisinde](panel.json); ham oranlar `nesine.jsonl` defterinde.

| Gün (TSİ) | Maç | Pazar | İlk | Son | Değişim |
|---|---|---|---:|---:|---:|
| 2026-12-20 | CD Teruel – FC Cartagena | 6+ Gol | 15.90 | 24.85 | +56.29% |
| 2026-12-20 | FC Halifax Town – Solihull Moors FC | Skor 1-4 | 86.00 | 125.00 | +45.35% |
| 2026-12-20 | FC Halifax Town – Solihull Moors FC | Skor 0-3 | 52.00 | 73.00 | +40.38% |
| 2026-12-20 | Sunderland AFC – Crystal Palace FC | Skor 4-2 | 86.00 | 120.00 | +39.53% |
| 2026-12-20 | Sunderland AFC – Crystal Palace FC | 6+ Gol | 16.40 | 22.70 | +38.41% |
| 2026-12-20 | Olympiacos – Panetolikos | Skor 4-2 | 76.00 | 48.00 | -36.84% |
| 2026-12-20 | Sunderland AFC – Crystal Palace FC | Skor 4-1 | 52.00 | 71.00 | +36.54% |
| 2026-12-20 | Sunderland AFC – Crystal Palace FC | MS 1 + 4.5 Üst | 13.55 | 18.50 | +36.53% |
| 2026-12-20 | Hassania Agadir – CODM de Meknes | 6+ Gol | 18.30 | 24.85 | +35.79% |
| 2026-12-20 | CD Teruel – FC Cartagena | Hnd(+1) 2 | 3.32 | 4.47 | +34.64% |
