# Motor ve oran paneli

[Etkileşimli paneli indir](https://raw.githubusercontent.com/ramazanardic/futbol-dehasi/main/reports/ileri_kayit/panel.html). İndirilen HTML dosyasını tarayıcıda açınca veriler dakikada bir yenilenir.

Son kayıt turu (UTC) 2026-12-26T10:14:04+00:00.
Maç öncesi tahmin 1686, doğrulanmış sonuç 1447.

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

Eşleşme kapsamı (sonuç bekleyenler dahil): Pro kaydı yok 1355; eşit pencere dışında 104; ilk kapanış kaydı 67; eşzamanlı araştırma kaydı 160.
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
| 2026-12-26 | Glentoran FC – Linfield FC | Skor 3-3 | 57.00 | 90.00 | +57.89% |
| 2026-12-26 | Glentoran FC – Linfield FC | MS 1 + 4.5 Üst | 22.70 | 34.50 | +51.98% |
| 2026-12-26 | Glentoran FC – Linfield FC | MS 1 + 3.5 Üst | 13.45 | 19.55 | +45.35% |
| 2026-12-26 | Glentoran FC – Linfield FC | 6+ Gol | 13.25 | 19.05 | +43.77% |
| 2026-12-26 | Glentoran FC – Linfield FC | Skor 3-2 | 34.50 | 48.00 | +39.13% |
| 2026-12-26 | Glentoran FC – Linfield FC | Skor 3-1 | 28.50 | 38.00 | +33.33% |
| 2026-12-26 | Glentoran FC – Linfield FC | Skor 2-4 | 51.00 | 67.00 | +31.37% |
| 2026-12-26 | Glentoran FC – Linfield FC | İY Skor 2-1 | 33.00 | 43.00 | +30.30% |
| 2026-12-26 | Glentoran FC – Linfield FC | MS X + 2.5 Üst | 11.90 | 15.35 | +28.99% |
| 2026-12-26 | Dorking Wanderers – Horsham FC | MS 1 + KG Yok | 3.34 | 4.30 | +28.74% |
