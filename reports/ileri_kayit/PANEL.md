# Motor ve oran paneli

[Etkileşimli paneli indir](https://raw.githubusercontent.com/ramazanardic/futbol-dehasi/main/reports/ileri_kayit/panel.html). İndirilen HTML dosyasını tarayıcıda açınca veriler dakikada bir yenilenir.

Son kayıt turu (UTC) 2026-12-19T02:35:43+00:00.
Maç öncesi tahmin 1013, doğrulanmış sonuç 827.

## Aynı karar penceresinde 1X2 kör testi

Her iki tahmin de maçtan en az 60 dakika önce ve en fazla 5 dakika arayla kaydedilmiş olmalı.
Öğrenen karışım eşit ağırlıkla, Log-Pool Kapanış ile başlar. İkisi de ağırlığı yalnız karar anından önce bilinen sonuçlardan öğrenir. Brier ve log-loss düştükçe olasılık tahmini iyileşir.

| Motor | Maç | İsabet | Brier | Log-loss |
|---|---:|---:|---:|---:|
| Pro | 71 | %62.0 | 0.5334 | 0.9077 |
| Kapanış | 71 | %54.9 | 0.5391 | 0.9182 |
| Öğrenen karışım | 71 | %57.7 | 0.5335 | 0.9093 |
| Log-Pool karışım | 71 | %54.9 | 0.5380 | 0.9165 |

Eşli log-loss farkı (Pro − Kapanış, negatif = Pro iyi): -0.0105, gün kümeli bootstrap 95% aralığı -0.1141 / +0.0237, 71 maç. Sonuç: örneklem küçük (en az 500 eşli maç gerekir): üstünlük iddiası yok.

Eşleşme kapsamı (sonuç bekleyenler dahil): Pro kaydı yok 821; eşit pencere dışında 104; ilk kapanış kaydı 67; eşzamanlı araştırma kaydı 21.
Eşzamanlı araştırma kaydı varsa ilk Kapanış tahmini değişmez; kıyasta o turda hesaplanan ve Pro ile birlikte arşivlenen Kapanış tahmini kullanılır.

## Aynı karar penceresinde ortak gol pazarları

Yalnız yeni maç önü Pro ve Kapanış kayıtları; eski tahminler sonuçtan geri üretilmez. İkili bir pazarda Alt/Yok, Üst/Var olasılığının tümleyenidir; aynı maç iki kez sayılmaz. Yarı Motoru ayrı ölçülür. Bu tablo bahis getirisi ölçmez.

| Pazar | Maç | Pro doğru/yanlış | Kapanış doğru/yanlış | Log-loss Pro / Kapanış |
|---|---:|---:|---:|---:|
| 1.5 Üst | 4 | 3/1 | 3/1 | 0.5547 / 0.6361 |
| 2.5 Üst | 4 | 1/3 | 2/2 | 0.6875 / 0.6853 |
| 3.5 Üst | 4 | 3/1 | 4/0 | 0.4886 / 0.4668 |
| 4.5 Üst | 4 | 3/1 | 3/1 | 0.4533 / 0.4252 |
| KG Var | 4 | 1/3 | 1/3 | 0.7179 / 0.6768 |
| Ev 1.5 Üst | 4 | 1/3 | 3/1 | 0.6587 / 0.6117 |
| Dep 1.5 Üst | 4 | 4/0 | 3/1 | 0.5111 / 0.5654 |

## Nesine oran hareketleri

Başlama gününe göre son veri bulunan günde, maç öncesi ilk ve son kayıt arasında en çok değişen 10 oran. Tüm değişimler ve iki gözlem saati [panel verisinde](panel.json).

| Gün (TSİ) | Maç | Pazar | İlk | Son | Değişim |
|---|---|---|---:|---:|---:|
| 2026-12-19 | JEF United Ichihara Chiba – Cerezo Ōsaka | Skor 0-4 | 77.00 | 99.00 | +28.57% |
| 2026-12-19 | JEF United Ichihara Chiba – Cerezo Ōsaka | Skor 1-4 | 53.00 | 64.00 | +20.75% |
| 2026-12-19 | JEF United Ichihara Chiba – Cerezo Ōsaka | Skor 0-3 | 26.50 | 31.50 | +18.87% |
| 2026-12-19 | JEF United Ichihara Chiba – Cerezo Ōsaka | Skor 4-0 | 63.00 | 52.00 | -17.46% |
| 2026-12-19 | Kyoto Sanga – Fagiano Okayama | 6+ Gol | 19.10 | 22.30 | +16.75% |
| 2026-12-19 | JEF United Ichihara Chiba – Cerezo Ōsaka | MS 2 + 4.5 Üst | 12.25 | 14.30 | +16.73% |
| 2026-12-19 | JEF United Ichihara Chiba – Cerezo Ōsaka | Skor 2-4 | 74.00 | 86.00 | +16.22% |
| 2026-12-19 | JEF United Ichihara Chiba – Cerezo Ōsaka | MS 2 + 3.5 Üst | 7.31 | 8.49 | +16.14% |
| 2026-12-19 | Kyoto Sanga – Fagiano Okayama | MS 1 + 4.5 Üst | 14.40 | 16.60 | +15.28% |
| 2026-12-19 | Kyoto Sanga – Fagiano Okayama | Skor 4-1 | 54.00 | 62.00 | +14.81% |
