# Motor ve oran paneli

[Etkileşimli paneli indir](https://raw.githubusercontent.com/ramazanardic/futbol-dehasi/main/reports/ileri_kayit/panel.html). İndirilen HTML dosyasını tarayıcıda açınca veriler dakikada bir yenilenir.

Son kayıt turu (UTC) 2026-12-18T17:34:48+00:00.
Maç öncesi tahmin 936, doğrulanmış sonuç 782.

## Aynı karar penceresinde 1X2 kör testi

Her iki tahmin de maçtan en az 60 dakika önce ve en fazla 5 dakika arayla kaydedilmiş olmalı.
Öğrenen karışım eşit ağırlıkla, Log-Pool Kapanış ile başlar. İkisi de ağırlığı yalnız karar anından önce bilinen sonuçlardan öğrenir. Brier ve log-loss düştükçe olasılık tahmini iyileşir.

| Motor | Maç | İsabet | Brier | Log-loss |
|---|---:|---:|---:|---:|
| Pro | 67 | %61.2 | 0.5331 | 0.9068 |
| Kapanış | 67 | %53.7 | 0.5364 | 0.9157 |
| Öğrenen karışım | 67 | %56.7 | 0.5326 | 0.9079 |
| Log-Pool karışım | 67 | %53.7 | 0.5358 | 0.9143 |

Eşli log-loss farkı (Pro − Kapanış, negatif = Pro iyi): -0.0089, gün kümeli bootstrap 95% aralığı -0.1325 / +0.0444, 67 maç. Sonuç: örneklem küçük (en az 500 eşli maç gerekir): üstünlük iddiası yok.

Eşleşme kapsamı (sonuç bekleyenler dahil): Pro kaydı yok 762; eşit pencere dışında 103; ilk kapanış kaydı 67; eşzamanlı araştırma kaydı 4.
Eşzamanlı araştırma kaydı varsa ilk Kapanış tahmini değişmez; kıyasta o turda hesaplanan ve Pro ile birlikte arşivlenen Kapanış tahmini kullanılır.

## Aynı karar penceresinde ortak gol pazarları

Yalnız yeni maç önü Pro ve Kapanış kayıtları; eski tahminler sonuçtan geri üretilmez. İkili bir pazarda Alt/Yok, Üst/Var olasılığının tümleyenidir; aynı maç iki kez sayılmaz. Yarı Motoru ayrı ölçülür. Bu tablo bahis getirisi ölçmez.

| Pazar | Maç | Pro doğru/yanlış | Kapanış doğru/yanlış | Log-loss Pro / Kapanış |
|---|---:|---:|---:|---:|
| 1.5 Üst | 0 | — | — | — |
| 2.5 Üst | 0 | — | — | — |
| 3.5 Üst | 0 | — | — | — |
| 4.5 Üst | 0 | — | — | — |
| KG Var | 0 | — | — | — |
| Ev 1.5 Üst | 0 | — | — | — |
| Dep 1.5 Üst | 0 | — | — | — |

## Nesine oran hareketleri

Başlama gününe göre son veri bulunan günde, maç öncesi ilk ve son kayıt arasında en çok değişen 10 oran. Tüm değişimler ve iki gözlem saati [panel verisinde](panel.json).

| Gün (TSİ) | Maç | Pazar | İlk | Son | Değişim |
|---|---|---|---:|---:|---:|
| 2026-12-19 | Wellington Phoenix – Auckland FC | Skor 3-3 | 53.00 | 56.00 | +5.66% |
| 2026-12-19 | Kyoto Sanga – Fagiano Okayama | Skor 3-3 | 75.00 | 79.00 | +5.33% |
| 2026-12-19 | Kyoto Sanga – Fagiano Okayama | Skor 4-2 | 94.00 | 99.00 | +5.32% |
| 2026-12-19 | Kyoto Sanga – Fagiano Okayama | 6+ Gol | 19.10 | 20.05 | +4.97% |
| 2026-12-19 | Kyoto Sanga – Fagiano Okayama | Skor 0-4 | 105.00 | 110.00 | +4.76% |
| 2026-12-19 | Mito Hollyhock – FC Tokyo | Skor 2-4 | 63.00 | 60.00 | -4.76% |
| 2026-12-19 | Wellington Phoenix – Auckland FC | 6+ Gol | 12.65 | 13.25 | +4.74% |
| 2026-12-19 | Mito Hollyhock – FC Tokyo | 6+ Gol | 14.50 | 13.85 | -4.48% |
| 2026-12-19 | Wellington Phoenix – Auckland FC | Skor 5-1 | 115.00 | 120.00 | +4.35% |
| 2026-12-19 | Kyoto Sanga – Fagiano Okayama | Skor 2-4 | 125.00 | 130.00 | +4.00% |
