# Motor ve oran paneli

[Etkileşimli paneli indir](https://raw.githubusercontent.com/ramazanardic/futbol-dehasi/main/reports/ileri_kayit/panel.html). İndirilen HTML dosyasını tarayıcıda açınca veriler dakikada bir yenilenir.

Son kayıt turu (UTC) 2026-12-29T07:35:03+00:00.
Maç öncesi tahmin 1830, doğrulanmış sonuç 1694.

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

Eşleşme kapsamı (sonuç bekleyenler dahil): Pro kaydı yok 1476; eşit pencere dışında 104; ilk kapanış kaydı 67; eşzamanlı araştırma kaydı 183.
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
| 2026-12-29 | Sharjah FC – Al-Nasr Dubai CSC | 6+ Gol | 10.15 | 13.55 | +33.50% |
| 2026-12-29 | Sharjah FC – Al-Nasr Dubai CSC | MS 2 + 4.5 Üst | 13.80 | 16.95 | +22.83% |
| 2026-12-29 | Sharjah FC – Al-Nasr Dubai CSC | MS 1 + 4.5 Üst | 7.92 | 9.60 | +21.21% |
| 2026-12-29 | Sharjah FC – Al-Nasr Dubai CSC | MS X + 2.5 Üst | 9.22 | 11.15 | +20.93% |
| 2026-12-29 | Sharjah FC – Al-Nasr Dubai CSC | MS X + 3.5 Üst | 9.22 | 11.10 | +20.39% |
| 2026-12-29 | Sharjah FC – Al-Nasr Dubai CSC | MS 2 + 3.5 Üst | 8.58 | 9.95 | +15.97% |
| 2026-12-29 | Sharjah FC – Al-Nasr Dubai CSC | MS 1 + 3.5 Üst | 4.76 | 5.48 | +15.13% |
| 2026-12-29 | Sharjah FC – Al-Nasr Dubai CSC | 3.5 Üst | 2.35 | 2.70 | +14.89% |
| 2026-12-29 | Sharjah FC – Al-Nasr Dubai CSC | 0-1 Gol | 3.54 | 3.04 | -14.12% |
| 2026-12-29 | Sharjah FC – Al-Nasr Dubai CSC | MS X + KG Yok | 11.90 | 10.25 | -13.87% |
