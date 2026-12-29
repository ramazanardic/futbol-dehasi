# Motor ve oran paneli

[Etkileşimli paneli indir](https://raw.githubusercontent.com/ramazanardic/futbol-dehasi/main/reports/ileri_kayit/panel.html). İndirilen HTML dosyasını tarayıcıda açınca veriler dakikada bir yenilenir.

Son kayıt turu (UTC) 2026-12-29T14:01:28+00:00.
Maç öncesi tahmin 1877, doğrulanmış sonuç 1696.

## Aynı karar penceresinde 1X2 kör testi

Her iki tahmin de maçtan en az 60 dakika önce ve en fazla 5 dakika arayla kaydedilmiş olmalı.
Öğrenen karışım eşit ağırlıkla, Log-Pool Kapanış ile başlar. İkisi de ağırlığı yalnız karar anından önce bilinen sonuçlardan öğrenir. Brier ve log-loss düştükçe olasılık tahmini iyileşir.

| Motor | Maç | İsabet | Brier | Log-loss |
|---|---:|---:|---:|---:|
| Pro | 247 | %52.2 | 0.5967 | 0.9972 |
| Kapanış | 247 | %51.0 | 0.5918 | 0.9914 |
| Öğrenen karışım | 247 | %51.4 | 0.5927 | 0.9923 |
| Log-Pool karışım | 247 | %51.4 | 0.5914 | 0.9907 |

Eşli log-loss farkı (Pro − Kapanış, negatif = Pro iyi): +0.0057, gün kümeli bootstrap 95% aralığı -0.0169 / +0.0226, 247 maç. Sonuç: örneklem küçük (en az 500 eşli maç gerekir): üstünlük iddiası yok.

Eşleşme kapsamı (sonuç bekleyenler dahil): Pro kaydı yok 1502; eşit pencere dışında 104; ilk kapanış kaydı 67; eşzamanlı araştırma kaydı 204.
Eşzamanlı araştırma kaydı varsa ilk Kapanış tahmini değişmez; kıyasta o turda hesaplanan ve Pro ile birlikte arşivlenen Kapanış tahmini kullanılır.

## Aynı karar penceresinde ortak gol pazarları

Yalnız yeni maç önü Pro ve Kapanış kayıtları; eski tahminler sonuçtan geri üretilmez. İkili bir pazarda Alt/Yok, Üst/Var olasılığının tümleyenidir; aynı maç iki kez sayılmaz. Yarı Motoru ayrı ölçülür. Bu tablo bahis getirisi ölçmez.

| Pazar | Maç | Pro doğru/yanlış | Kapanış doğru/yanlış | Log-loss Pro / Kapanış |
|---|---:|---:|---:|---:|
| 1.5 Üst | 167 | 133/34 | 133/34 | 0.5152 / 0.5173 |
| 2.5 Üst | 167 | 100/67 | 97/70 | 0.6823 / 0.6775 |
| 3.5 Üst | 167 | 109/58 | 110/57 | 0.6257 / 0.6267 |
| 4.5 Üst | 167 | 134/33 | 134/33 | 0.4834 / 0.4831 |
| KG Var | 167 | 98/69 | 103/64 | 0.6742 / 0.6624 |
| Ev 1.5 Üst | 167 | 96/71 | 98/69 | 0.6620 / 0.6695 |
| Dep 1.5 Üst | 167 | 109/58 | 108/59 | 0.6222 / 0.6260 |

## Nesine oran hareketleri

Başlama gününe göre son veri bulunan günde, maç öncesi ilk ve son kayıt arasında en çok değişen 10 oran. Son üç günün en büyük değişimleri (gün başına 300) ve iki gözlem saati [panel verisinde](panel.json); ham oranlar `nesine.jsonl` defterinde.

| Gün (TSİ) | Maç | Pazar | İlk | Son | Değişim |
|---|---|---|---:|---:|---:|
| 2026-12-29 | Sharjah FC – Al-Nasr Dubai CSC | MS 2 + 3.5 Üst | 8.58 | 12.95 | +50.93% |
| 2026-12-29 | York City – Fleetwood Town | MS X + KG Yok | 11.25 | 15.50 | +37.78% |
| 2026-12-29 | York City – Fleetwood Town | Skor 0-0 | 8.79 | 12.05 | +37.09% |
| 2026-12-29 | Sharjah FC – Al-Nasr Dubai CSC | MS 2 + 2.5 Üst | 4.38 | 5.93 | +35.39% |
| 2026-12-29 | York City – Fleetwood Town | 6+ Gol | 11.25 | 7.49 | -33.42% |
| 2026-12-29 | Al-Wehdat – Al-Jazeera Amman | MS 2 | 3.77 | 5.02 | +33.16% |
| 2026-12-29 | Sharjah FC – Al-Nasr Dubai CSC | MS 2 + 1.5 Üst | 3.53 | 4.69 | +32.86% |
| 2026-12-29 | Sharjah FC – Al-Nasr Dubai CSC | MS 2 + KG Var | 5.10 | 6.76 | +32.55% |
| 2026-12-29 | York City – Fleetwood Town | Skor 2-4 | 81.00 | 57.00 | -29.63% |
| 2026-12-29 | Grimsby Town FC – Oldham Athletic AFC | 6+ Gol | 10.40 | 7.35 | -29.33% |
