# Motor ve oran paneli

[Etkileşimli paneli indir](https://raw.githubusercontent.com/ramazanardic/futbol-dehasi/main/reports/ileri_kayit/panel.html). İndirilen HTML dosyasını tarayıcıda açınca veriler dakikada bir yenilenir.

Son kayıt turu (UTC) 2026-12-18T20:19:56+00:00.
Maç öncesi tahmin 944, doğrulanmış sonuç 794.

## Aynı karar penceresinde 1X2 kör testi

Her iki tahmin de maçtan en az 60 dakika önce ve en fazla 5 dakika arayla kaydedilmiş olmalı.
Öğrenen karışım eşit ağırlıkla, Log-Pool Kapanış ile başlar. İkisi de ağırlığı yalnız karar anından önce bilinen sonuçlardan öğrenir. Brier ve log-loss düştükçe olasılık tahmini iyileşir.

| Motor | Maç | İsabet | Brier | Log-loss |
|---|---:|---:|---:|---:|
| Pro | 69 | %60.9 | 0.5376 | 0.9135 |
| Kapanış | 69 | %53.6 | 0.5438 | 0.9247 |
| Öğrenen karışım | 69 | %56.5 | 0.5379 | 0.9154 |
| Log-Pool karışım | 69 | %53.6 | 0.5427 | 0.9229 |

Eşli log-loss farkı (Pro − Kapanış, negatif = Pro iyi): -0.0113, gün kümeli bootstrap 95% aralığı -0.1467 / +0.0243, 69 maç. Sonuç: örneklem küçük (en az 500 eşli maç gerekir): üstünlük iddiası yok.

Eşleşme kapsamı (sonuç bekleyenler dahil): Pro kaydı yok 769; eşit pencere dışında 104; ilk kapanış kaydı 67; eşzamanlı araştırma kaydı 4.
Eşzamanlı araştırma kaydı varsa ilk Kapanış tahmini değişmez; kıyasta o turda hesaplanan ve Pro ile birlikte arşivlenen Kapanış tahmini kullanılır.

## Aynı karar penceresinde ortak gol pazarları

Yalnız yeni maç önü Pro ve Kapanış kayıtları; eski tahminler sonuçtan geri üretilmez. İkili bir pazarda Alt/Yok, Üst/Var olasılığının tümleyenidir; aynı maç iki kez sayılmaz. Yarı Motoru ayrı ölçülür. Bu tablo bahis getirisi ölçmez.

| Pazar | Maç | Pro doğru/yanlış | Kapanış doğru/yanlış | Log-loss Pro / Kapanış |
|---|---:|---:|---:|---:|
| 1.5 Üst | 2 | 1/1 | 1/1 | 0.8370 / 0.9852 |
| 2.5 Üst | 2 | 1/1 | 1/1 | 0.6377 / 0.6697 |
| 3.5 Üst | 2 | 1/1 | 2/0 | 0.6183 / 0.5964 |
| 4.5 Üst | 2 | 1/1 | 1/1 | 0.7532 / 0.7025 |
| KG Var | 2 | 1/1 | 1/1 | 0.6590 / 0.5826 |
| Ev 1.5 Üst | 2 | 1/1 | 2/0 | 0.6026 / 0.4855 |
| Dep 1.5 Üst | 2 | 2/0 | 1/1 | 0.6550 / 0.8073 |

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
