# Motor ve oran paneli

[Etkileşimli paneli indir](https://raw.githubusercontent.com/ramazanardic/futbol-dehasi/main/reports/ileri_kayit/panel.html). İndirilen HTML dosyasını tarayıcıda açınca veriler dakikada bir yenilenir.

Son kayıt turu (UTC) 2026-12-18T07:02:48+00:00.
Maç öncesi tahmin 849, doğrulanmış sonuç 772.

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

Eşleşme kapsamı (sonuç bekleyenler dahil): Pro kaydı yok 679; eşit pencere dışında 103; ilk kapanış kaydı 67; eşzamanlı araştırma kaydı 0.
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
| 2026-12-18 | Sydney FC – Perth Glory | MS 2 + 4.5 Üst | 24.00 | 29.00 | +20.83% |
| 2026-12-18 | Sydney FC – Perth Glory | MS 2 + 3.5 Üst | 14.90 | 17.85 | +19.80% |
| 2026-12-18 | Sydney FC – Perth Glory | Skor 1-3 | 36.50 | 43.00 | +17.81% |
| 2026-12-18 | Sydney FC – Perth Glory | Skor 0-3 | 69.00 | 81.00 | +17.39% |
| 2026-12-18 | Sydney FC – Perth Glory | Skor 3-3 | 58.00 | 68.00 | +17.24% |
| 2026-12-18 | Sydney FC – Perth Glory | MS 2 + 2.5 Üst | 6.86 | 7.84 | +14.29% |
| 2026-12-18 | Sydney FC – Perth Glory | Skor 2-3 | 39.00 | 44.50 | +14.10% |
| 2026-12-18 | Sydney FC – Perth Glory | İY Skor 0-2 | 28.50 | 32.50 | +14.04% |
| 2026-12-18 | Sydney FC – Perth Glory | MS 2 + KG Var | 7.71 | 8.75 | +13.49% |
| 2026-12-18 | Sydney FC – Perth Glory | MS 2 + 1.5 Üst | 5.50 | 6.23 | +13.27% |
