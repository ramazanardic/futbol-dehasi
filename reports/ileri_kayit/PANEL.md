# Motor ve oran paneli

[Etkileşimli paneli indir](https://raw.githubusercontent.com/ramazanardic/futbol-dehasi/main/reports/ileri_kayit/panel.html). İndirilen HTML dosyasını tarayıcıda açınca veriler dakikada bir yenilenir.

Son kayıt turu (UTC) 2026-12-24T18:06:23+00:00.
Maç öncesi tahmin 1516, doğrulanmış sonuç 1409.

## Aynı karar penceresinde 1X2 kör testi

Her iki tahmin de maçtan en az 60 dakika önce ve en fazla 5 dakika arayla kaydedilmiş olmalı.
Öğrenen karışım eşit ağırlıkla, Log-Pool Kapanış ile başlar. İkisi de ağırlığı yalnız karar anından önce bilinen sonuçlardan öğrenir. Brier ve log-loss düştükçe olasılık tahmini iyileşir.

| Motor | Maç | İsabet | Brier | Log-loss |
|---|---:|---:|---:|---:|
| Pro | 177 | %55.9 | 0.5791 | 0.9753 |
| Kapanış | 177 | %53.1 | 0.5722 | 0.9674 |
| Öğrenen karışım | 177 | %52.5 | 0.5740 | 0.9696 |
| Log-Pool karışım | 177 | %52.5 | 0.5722 | 0.9674 |

Eşli log-loss farkı (Pro − Kapanış, negatif = Pro iyi): +0.0079, gün kümeli bootstrap 95% aralığı -0.0304 / +0.0297, 177 maç. Sonuç: örneklem küçük (en az 500 eşli maç gerekir): üstünlük iddiası yok.

Eşleşme kapsamı (sonuç bekleyenler dahil): Pro kaydı yok 1235; eşit pencere dışında 104; ilk kapanış kaydı 67; eşzamanlı araştırma kaydı 110.
Eşzamanlı araştırma kaydı varsa ilk Kapanış tahmini değişmez; kıyasta o turda hesaplanan ve Pro ile birlikte arşivlenen Kapanış tahmini kullanılır.

## Aynı karar penceresinde ortak gol pazarları

Yalnız yeni maç önü Pro ve Kapanış kayıtları; eski tahminler sonuçtan geri üretilmez. İkili bir pazarda Alt/Yok, Üst/Var olasılığının tümleyenidir; aynı maç iki kez sayılmaz. Yarı Motoru ayrı ölçülür. Bu tablo bahis getirisi ölçmez.

| Pazar | Maç | Pro doğru/yanlış | Kapanış doğru/yanlış | Log-loss Pro / Kapanış |
|---|---:|---:|---:|---:|
| 1.5 Üst | 103 | 81/22 | 81/22 | 0.5253 / 0.5285 |
| 2.5 Üst | 103 | 62/41 | 65/38 | 0.6787 / 0.6660 |
| 3.5 Üst | 103 | 65/38 | 65/38 | 0.6317 / 0.6381 |
| 4.5 Üst | 103 | 78/25 | 78/25 | 0.5394 / 0.5331 |
| KG Var | 103 | 61/42 | 67/36 | 0.6715 / 0.6533 |
| Ev 1.5 Üst | 103 | 56/47 | 60/43 | 0.6810 / 0.6955 |
| Dep 1.5 Üst | 103 | 69/34 | 68/35 | 0.6097 / 0.6084 |

## Nesine oran hareketleri

Başlama gününe göre son veri bulunan günde, maç öncesi ilk ve son kayıt arasında en çok değişen 10 oran. Son üç günün en büyük değişimleri (gün başına 300) ve iki gözlem saati [panel verisinde](panel.json); ham oranlar `nesine.jsonl` defterinde.

| Gün (TSİ) | Maç | Pazar | İlk | Son | Değişim |
|---|---|---|---:|---:|---:|
| 2026-12-24 | Keciörengücü – Kocaelispor | MS 1 + 3.5 Üst | 10.95 | 15.65 | +42.92% |
| 2026-12-24 | Keciörengücü – Kocaelispor | MS 1 + KG Yok | 7.70 | 10.80 | +40.26% |
| 2026-12-24 | Keciörengücü – Kocaelispor | MS 1 + 2.5 Üst | 5.51 | 7.55 | +37.02% |
| 2026-12-24 | Keciörengücü – Kocaelispor | MS 1 + 2.5 Alt | 9.09 | 12.30 | +35.31% |
| 2026-12-24 | Keciörengücü – Kocaelispor | MS 1 | 3.57 | 4.83 | +35.29% |
| 2026-12-24 | Al-Jazeera Amman – Al-Arabi Irbid | MS 2 | 2.47 | 3.34 | +35.22% |
| 2026-12-24 | Keciörengücü – Kocaelispor | MS 1 + 3.5 Alt | 5.02 | 6.74 | +34.26% |
| 2026-12-24 | Keciörengücü – Kocaelispor | MS 1 + KG Var | 6.21 | 8.33 | +34.14% |
| 2026-12-24 | Al-Kuwait – Al Fahaheel FC | MS 2 + KG Var | 11.55 | 7.71 | -33.25% |
| 2026-12-24 | Al-Kuwait – Al Fahaheel FC | MS 2 + 1.5 Üst | 8.56 | 5.81 | -32.13% |
