# Motor ve oran paneli

[Etkileşimli paneli indir](https://raw.githubusercontent.com/ramazanardic/futbol-dehasi/main/reports/ileri_kayit/panel.html). İndirilen HTML dosyasını tarayıcıda açınca veriler dakikada bir yenilenir.

Son kayıt turu (UTC) 2026-12-31T07:25:52+00:00.
Maç öncesi tahmin 1944, doğrulanmış sonuç 1816.

## Aynı karar penceresinde 1X2 kör testi

Her iki tahmin de maçtan en az 60 dakika önce ve en fazla 5 dakika arayla kaydedilmiş olmalı.
Öğrenen karışım eşit ağırlıkla, Log-Pool Kapanış ile başlar. İkisi de ağırlığı yalnız karar anından önce bilinen sonuçlardan öğrenir. Brier ve log-loss düştükçe olasılık tahmini iyileşir.

| Motor | Maç | İsabet | Brier | Log-loss |
|---|---:|---:|---:|---:|
| Pro | 283 | %52.7 | 0.5959 | 0.9967 |
| Kapanış | 283 | %51.2 | 0.5872 | 0.9848 |
| Öğrenen karışım | 283 | %51.9 | 0.5885 | 0.9866 |
| Log-Pool karışım | 283 | %51.9 | 0.5876 | 0.9854 |

Eşli log-loss farkı (Pro − Kapanış, negatif = Pro iyi): +0.0118, gün kümeli bootstrap 95% aralığı -0.0067 / +0.0323, 283 maç. Sonuç: örneklem küçük (en az 500 eşli maç gerekir): üstünlük iddiası yok.

Eşleşme kapsamı (sonuç bekleyenler dahil): Pro kaydı yok 1555; eşit pencere dışında 105; ilk kapanış kaydı 67; eşzamanlı araştırma kaydı 217.
Eşzamanlı araştırma kaydı varsa ilk Kapanış tahmini değişmez; kıyasta o turda hesaplanan ve Pro ile birlikte arşivlenen Kapanış tahmini kullanılır.

## Aynı karar penceresinde ortak gol pazarları

Yalnız yeni maç önü Pro ve Kapanış kayıtları; eski tahminler sonuçtan geri üretilmez. İkili bir pazarda Alt/Yok, Üst/Var olasılığının tümleyenidir; aynı maç iki kez sayılmaz. Yarı Motoru ayrı ölçülür. Bu tablo bahis getirisi ölçmez.

| Pazar | Maç | Pro doğru/yanlış | Kapanış doğru/yanlış | Log-loss Pro / Kapanış |
|---|---:|---:|---:|---:|
| 1.5 Üst | 203 | 161/42 | 161/42 | 0.5193 / 0.5193 |
| 2.5 Üst | 203 | 119/84 | 115/88 | 0.6829 / 0.6753 |
| 3.5 Üst | 203 | 134/69 | 134/69 | 0.6238 / 0.6286 |
| 4.5 Üst | 203 | 165/38 | 165/38 | 0.4696 / 0.4688 |
| KG Var | 203 | 119/84 | 123/80 | 0.6769 / 0.6626 |
| Ev 1.5 Üst | 203 | 120/83 | 123/80 | 0.6499 / 0.6543 |
| Dep 1.5 Üst | 203 | 133/70 | 132/71 | 0.6295 / 0.6286 |

## Nesine oran hareketleri

Başlama gününe göre son veri bulunan günde, maç öncesi ilk ve son kayıt arasında en çok değişen 10 oran. Son üç günün en büyük değişimleri (gün başına 300) ve iki gözlem saati [panel verisinde](panel.json); ham oranlar `nesine.jsonl` defterinde.

| Gün (TSİ) | Maç | Pazar | İlk | Son | Değişim |
|---|---|---|---:|---:|---:|
| 2026-12-31 | Central Coast Mariners – Melbourne City FC | 6+ Gol | 7.52 | 9.56 | +27.13% |
| 2026-12-31 | Central Coast Mariners – Melbourne City FC | Skor 3-3 | 43.00 | 54.00 | +25.58% |
| 2026-12-31 | Central Coast Mariners – Melbourne City FC | Skor 1-5 | 45.50 | 55.00 | +20.88% |
| 2026-12-31 | Central Coast Mariners – Melbourne City FC | MS 1 + 4.5 Üst | 19.55 | 23.60 | +20.72% |
| 2026-12-31 | Central Coast Mariners – Melbourne City FC | Skor 2-4 | 34.00 | 41.00 | +20.59% |
| 2026-12-31 | Waterhouse – Chapelton Maroons FC | MS 2 | 8.62 | 6.89 | -20.07% |
| 2026-12-31 | Waterhouse – Chapelton Maroons FC | Dep 0.5 Alt | 1.73 | 2.06 | +19.08% |
| 2026-12-31 | Central Coast Mariners – Melbourne City FC | MS 2 + 4.5 Üst | 5.03 | 5.97 | +18.69% |
| 2026-12-31 | Waterhouse – Chapelton Maroons FC | İY 2 | 7.38 | 6.07 | -17.75% |
| 2026-12-31 | Central Coast Mariners – Melbourne City FC | Skor 0-0 | 14.20 | 11.80 | -16.90% |
