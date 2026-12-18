# Motor ve oran paneli

[Etkileşimli paneli indir](https://raw.githubusercontent.com/ramazanardic/futbol-dehasi/main/reports/ileri_kayit/panel.html). İndirilen HTML dosyasını tarayıcıda açınca veriler dakikada bir yenilenir.

Son kayıt turu (UTC) 2026-12-18T05:03:09+00:00.
Maç öncesi tahmin 842, doğrulanmış sonuç 772.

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

Eşleşme kapsamı (sonuç bekleyenler dahil): Pro kaydı yok 672; eşit pencere dışında 103; ilk kapanış kaydı 67; eşzamanlı araştırma kaydı 0.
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
| 2026-12-18 | Bali United – Psim Yogyakarta | MS 2 | 5.63 | 5.16 | -8.35% |
| 2026-12-18 | Xelajú MC – Municipal | Dep 0.5 Alt | 2.02 | 1.88 | -6.93% |
| 2026-12-18 | Bali United – Psim Yogyakarta | 2Y 2 | 4.91 | 4.59 | -6.52% |
| 2026-12-18 | Xelajú MC – Municipal | 2Y 2 | 3.32 | 3.53 | +6.33% |
| 2026-12-18 | Persita Tangerang – Persebaya Surabaya | Hnd(-1) 1 | 3.20 | 3.40 | +6.25% |
| 2026-12-18 | Sydney FC – Perth Glory | MS 2 + 4.5 Üst | 24.00 | 25.50 | +6.25% |
| 2026-12-18 | Persita Tangerang – Persebaya Surabaya | MS 2 | 2.90 | 2.72 | -6.21% |
| 2026-12-18 | Bali United – Psim Yogyakarta | Hnd(-1) 2 | 2.44 | 2.29 | -6.15% |
| 2026-12-18 | Xelajú MC – Municipal | MS 2 | 3.15 | 3.34 | +6.03% |
| 2026-12-18 | Xelajú MC – Municipal | KG Var | 1.74 | 1.84 | +5.75% |
