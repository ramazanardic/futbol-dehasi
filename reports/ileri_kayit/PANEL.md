# Motor ve oran paneli

[Etkileşimli paneli indir](https://raw.githubusercontent.com/ramazanardic/futbol-dehasi/main/reports/ileri_kayit/panel.html). İndirilen HTML dosyasını tarayıcıda açınca veriler dakikada bir yenilenir.

Son kayıt turu (UTC) 2026-12-18T21:20:10+00:00.
Maç öncesi tahmin 944, doğrulanmış sonuç 810.

## Aynı karar penceresinde 1X2 kör testi

Her iki tahmin de maçtan en az 60 dakika önce ve en fazla 5 dakika arayla kaydedilmiş olmalı.
Öğrenen karışım eşit ağırlıkla, Log-Pool Kapanış ile başlar. İkisi de ağırlığı yalnız karar anından önce bilinen sonuçlardan öğrenir. Brier ve log-loss düştükçe olasılık tahmini iyileşir.

| Motor | Maç | İsabet | Brier | Log-loss |
|---|---:|---:|---:|---:|
| Pro | 70 | %61.4 | 0.5356 | 0.9107 |
| Kapanış | 70 | %54.3 | 0.5404 | 0.9200 |
| Öğrenen karışım | 70 | %57.1 | 0.5353 | 0.9119 |
| Log-Pool karışım | 70 | %54.3 | 0.5394 | 0.9184 |

Eşli log-loss farkı (Pro − Kapanış, negatif = Pro iyi): -0.0093, gün kümeli bootstrap 95% aralığı -0.1141 / +0.0285, 70 maç. Sonuç: örneklem küçük (en az 500 eşli maç gerekir): üstünlük iddiası yok.

Eşleşme kapsamı (sonuç bekleyenler dahil): Pro kaydı yok 769; eşit pencere dışında 104; ilk kapanış kaydı 67; eşzamanlı araştırma kaydı 4.
Eşzamanlı araştırma kaydı varsa ilk Kapanış tahmini değişmez; kıyasta o turda hesaplanan ve Pro ile birlikte arşivlenen Kapanış tahmini kullanılır.

## Aynı karar penceresinde ortak gol pazarları

Yalnız yeni maç önü Pro ve Kapanış kayıtları; eski tahminler sonuçtan geri üretilmez. İkili bir pazarda Alt/Yok, Üst/Var olasılığının tümleyenidir; aynı maç iki kez sayılmaz. Yarı Motoru ayrı ölçülür. Bu tablo bahis getirisi ölçmez.

| Pazar | Maç | Pro doğru/yanlış | Kapanış doğru/yanlış | Log-loss Pro / Kapanış |
|---|---:|---:|---:|---:|
| 1.5 Üst | 3 | 2/1 | 2/1 | 0.6438 / 0.7314 |
| 2.5 Üst | 3 | 1/2 | 1/2 | 0.6813 / 0.7235 |
| 3.5 Üst | 3 | 2/1 | 3/0 | 0.5418 / 0.5368 |
| 4.5 Üst | 3 | 2/1 | 2/1 | 0.5599 / 0.5326 |
| KG Var | 3 | 1/2 | 1/2 | 0.7058 / 0.6688 |
| Ev 1.5 Üst | 3 | 1/2 | 3/0 | 0.6345 / 0.5183 |
| Dep 1.5 Üst | 3 | 3/0 | 2/1 | 0.5701 / 0.6523 |

## Nesine oran hareketleri

Başlama gününe göre son veri bulunan günde, maç öncesi ilk ve son kayıt arasında en çok değişen 10 oran. Tüm değişimler ve iki gözlem saati [panel verisinde](panel.json).

| Gün (TSİ) | Maç | Pazar | İlk | Son | Değişim |
|---|---|---|---:|---:|---:|
| 2026-12-19 | Kyoto Sanga – Fagiano Okayama | 6+ Gol | 19.10 | 22.30 | +16.75% |
| 2026-12-19 | Kyoto Sanga – Fagiano Okayama | MS 1 + 4.5 Üst | 14.40 | 16.60 | +15.28% |
| 2026-12-19 | Kyoto Sanga – Fagiano Okayama | Skor 4-1 | 54.00 | 62.00 | +14.81% |
| 2026-12-19 | Kyoto Sanga – Fagiano Okayama | Skor 3-3 | 75.00 | 86.00 | +14.67% |
| 2026-12-19 | Kyoto Sanga – Fagiano Okayama | MS 1 + 3.5 Üst | 7.80 | 8.75 | +12.18% |
| 2026-12-19 | Kyoto Sanga – Fagiano Okayama | Skor 4-2 | 94.00 | 105.00 | +11.70% |
| 2026-12-19 | Kyoto Sanga – Fagiano Okayama | Skor 3-2 | 31.00 | 34.50 | +11.29% |
| 2026-12-19 | Kyoto Sanga – Fagiano Okayama | Skor 4-0 | 63.00 | 69.00 | +9.52% |
| 2026-12-19 | Kyoto Sanga – Fagiano Okayama | İY Skor 2-1 | 27.00 | 29.50 | +9.26% |
| 2026-12-19 | Kyoto Sanga – Fagiano Okayama | MS 2 + 4.5 Üst | 19.20 | 20.90 | +8.85% |
