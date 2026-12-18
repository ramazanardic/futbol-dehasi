# Motor ve oran paneli

[Etkileşimli paneli indir](https://raw.githubusercontent.com/ramazanardic/futbol-dehasi/main/reports/ileri_kayit/panel.html). İndirilen HTML dosyasını tarayıcıda açınca veriler dakikada bir yenilenir.

Son kayıt turu (UTC) 2026-12-18T03:02:43+00:00.
Maç öncesi tahmin 836, doğrulanmış sonuç 772.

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

Eşleşme kapsamı (sonuç bekleyenler dahil): Pro kaydı yok 666; eşit pencere dışında 103; ilk kapanış kaydı 67; eşzamanlı araştırma kaydı 0.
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
| 2026-12-18 | Sydney FC – Perth Glory | Skor 0-2 | 23.15 | 25.50 | +10.15% |
| 2026-12-18 | Sydney FC – Perth Glory | Skor 0-3 | 69.00 | 76.00 | +10.14% |
| 2026-12-18 | Sydney FC – Perth Glory | Skor 1-3 | 36.50 | 40.00 | +9.59% |
| 2026-12-18 | Sydney FC – Perth Glory | Skor 5-0 | 63.00 | 57.00 | -9.52% |
| 2026-12-18 | Sydney FC – Perth Glory | MS 2 + 3.5 Üst | 14.90 | 16.30 | +9.40% |
| 2026-12-18 | Sydney FC – Perth Glory | MS 2 + 4.5 Üst | 24.00 | 26.00 | +8.33% |
| 2026-12-18 | Sydney FC – Perth Glory | MS 2 + 2.5 Üst | 6.86 | 7.39 | +7.73% |
| 2026-12-18 | Sydney FC – Perth Glory | MS 2 + 1.5 Üst | 5.50 | 5.92 | +7.64% |
| 2026-12-18 | Sydney FC – Perth Glory | MS 2 + KG Var | 7.71 | 8.27 | +7.26% |
| 2026-12-18 | Sydney FC – Perth Glory | İY/MS 2/2 | 7.17 | 7.69 | +7.25% |
