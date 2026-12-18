# Motor ve oran paneli

[Etkileşimli paneli indir](https://raw.githubusercontent.com/ramazanardic/futbol-dehasi/main/reports/ileri_kayit/panel.html). İndirilen HTML dosyasını tarayıcıda açınca veriler dakikada bir yenilenir.

Son kayıt turu (UTC) 2026-12-18T19:20:02+00:00.
Maç öncesi tahmin 944, doğrulanmış sonuç 789.

## Aynı karar penceresinde 1X2 kör testi

Her iki tahmin de maçtan en az 60 dakika önce ve en fazla 5 dakika arayla kaydedilmiş olmalı.
Öğrenen karışım eşit ağırlıkla, Log-Pool Kapanış ile başlar. İkisi de ağırlığı yalnız karar anından önce bilinen sonuçlardan öğrenir. Brier ve log-loss düştükçe olasılık tahmini iyileşir.

| Motor | Maç | İsabet | Brier | Log-loss |
|---|---:|---:|---:|---:|
| Pro | 68 | %60.3 | 0.5381 | 0.9143 |
| Kapanış | 68 | %52.9 | 0.5454 | 0.9269 |
| Öğrenen karışım | 68 | %55.9 | 0.5387 | 0.9167 |
| Log-Pool karışım | 68 | %52.9 | 0.5442 | 0.9250 |

Eşli log-loss farkı (Pro − Kapanış, negatif = Pro iyi): -0.0126, gün kümeli bootstrap 95% aralığı -0.1685 / +0.0219, 68 maç. Sonuç: örneklem küçük (en az 500 eşli maç gerekir): üstünlük iddiası yok.

Eşleşme kapsamı (sonuç bekleyenler dahil): Pro kaydı yok 769; eşit pencere dışında 104; ilk kapanış kaydı 67; eşzamanlı araştırma kaydı 4.
Eşzamanlı araştırma kaydı varsa ilk Kapanış tahmini değişmez; kıyasta o turda hesaplanan ve Pro ile birlikte arşivlenen Kapanış tahmini kullanılır.

## Aynı karar penceresinde ortak gol pazarları

Yalnız yeni maç önü Pro ve Kapanış kayıtları; eski tahminler sonuçtan geri üretilmez. İkili bir pazarda Alt/Yok, Üst/Var olasılığının tümleyenidir; aynı maç iki kez sayılmaz. Yarı Motoru ayrı ölçülür. Bu tablo bahis getirisi ölçmez.

| Pazar | Maç | Pro doğru/yanlış | Kapanış doğru/yanlış | Log-loss Pro / Kapanış |
|---|---:|---:|---:|---:|
| 1.5 Üst | 1 | 0/1 | 0/1 | 1.4845 / 1.8592 |
| 2.5 Üst | 1 | 0/1 | 0/1 | 0.7793 / 1.0145 |
| 3.5 Üst | 1 | 1/0 | 1/0 | 0.4025 / 0.5375 |
| 4.5 Üst | 1 | 1/0 | 1/0 | 0.1848 / 0.2675 |
| KG Var | 1 | 0/1 | 0/1 | 0.8124 / 0.8223 |
| Ev 1.5 Üst | 1 | 1/0 | 1/0 | 0.4489 / 0.2785 |
| Dep 1.5 Üst | 1 | 1/0 | 0/1 | 0.6574 / 1.1335 |

## Nesine oran hareketleri

Başlama gününe göre son veri bulunan günde, maç öncesi ilk ve son kayıt arasında en çok değişen 10 oran. Tüm değişimler ve iki gözlem saati [panel verisinde](panel.json).

| Gün (TSİ) | Maç | Pazar | İlk | Son | Değişim |
|---|---|---|---:|---:|---:|
| 2026-12-19 | Kyoto Sanga – Fagiano Okayama | Skor 3-3 | 75.00 | 90.00 | +20.00% |
| 2026-12-19 | Kyoto Sanga – Fagiano Okayama | 6+ Gol | 19.10 | 22.30 | +16.75% |
| 2026-12-19 | Kyoto Sanga – Fagiano Okayama | MS 1 + 4.5 Üst | 14.40 | 16.20 | +12.50% |
| 2026-12-19 | Kyoto Sanga – Fagiano Okayama | MS 2 + 4.5 Üst | 19.20 | 21.45 | +11.72% |
| 2026-12-19 | Kyoto Sanga – Fagiano Okayama | Skor 4-2 | 94.00 | 105.00 | +11.70% |
| 2026-12-19 | Kyoto Sanga – Fagiano Okayama | Skor 3-2 | 31.00 | 34.50 | +11.29% |
| 2026-12-19 | Kyoto Sanga – Fagiano Okayama | Skor 1-4 | 81.00 | 90.00 | +11.11% |
| 2026-12-19 | Kyoto Sanga – Fagiano Okayama | MS X + 3.5 Üst | 12.90 | 14.30 | +10.85% |
| 2026-12-19 | Kyoto Sanga – Fagiano Okayama | MS X + 2.5 Üst | 12.95 | 14.35 | +10.81% |
| 2026-12-19 | Kyoto Sanga – Fagiano Okayama | Skor 2-3 | 35.50 | 39.00 | +9.86% |
