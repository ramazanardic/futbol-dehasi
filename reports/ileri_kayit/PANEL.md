# Motor ve oran paneli

[Etkileşimli paneli indir](https://raw.githubusercontent.com/ramazanardic/futbol-dehasi/main/reports/ileri_kayit/panel.html). İndirilen HTML dosyasını tarayıcıda açınca veriler dakikada bir yenilenir.

Son kayıt turu (UTC) 2026-12-30T20:54:38+00:00.
Maç öncesi tahmin 1934, doğrulanmış sonuç 1794.

## Aynı karar penceresinde 1X2 kör testi

Her iki tahmin de maçtan en az 60 dakika önce ve en fazla 5 dakika arayla kaydedilmiş olmalı.
Öğrenen karışım eşit ağırlıkla, Log-Pool Kapanış ile başlar. İkisi de ağırlığı yalnız karar anından önce bilinen sonuçlardan öğrenir. Brier ve log-loss düştükçe olasılık tahmini iyileşir.

| Motor | Maç | İsabet | Brier | Log-loss |
|---|---:|---:|---:|---:|
| Pro | 270 | %52.2 | 0.5992 | 1.0012 |
| Kapanış | 270 | %50.4 | 0.5947 | 0.9954 |
| Öğrenen karışım | 270 | %51.1 | 0.5954 | 0.9962 |
| Log-Pool karışım | 270 | %51.1 | 0.5942 | 0.9947 |

Eşli log-loss farkı (Pro − Kapanış, negatif = Pro iyi): +0.0058, gün kümeli bootstrap 95% aralığı -0.0150 / +0.0205, 270 maç. Sonuç: örneklem küçük (en az 500 eşli maç gerekir): üstünlük iddiası yok.

Eşleşme kapsamı (sonuç bekleyenler dahil): Pro kaydı yok 1545; eşit pencere dışında 105; ilk kapanış kaydı 67; eşzamanlı araştırma kaydı 217.
Eşzamanlı araştırma kaydı varsa ilk Kapanış tahmini değişmez; kıyasta o turda hesaplanan ve Pro ile birlikte arşivlenen Kapanış tahmini kullanılır.

## Aynı karar penceresinde ortak gol pazarları

Yalnız yeni maç önü Pro ve Kapanış kayıtları; eski tahminler sonuçtan geri üretilmez. İkili bir pazarda Alt/Yok, Üst/Var olasılığının tümleyenidir; aynı maç iki kez sayılmaz. Yarı Motoru ayrı ölçülür. Bu tablo bahis getirisi ölçmez.

| Pazar | Maç | Pro doğru/yanlış | Kapanış doğru/yanlış | Log-loss Pro / Kapanış |
|---|---:|---:|---:|---:|
| 1.5 Üst | 190 | 150/40 | 150/40 | 0.5232 / 0.5247 |
| 2.5 Üst | 190 | 111/79 | 108/82 | 0.6823 / 0.6775 |
| 3.5 Üst | 190 | 124/66 | 125/65 | 0.6278 / 0.6322 |
| 4.5 Üst | 190 | 153/37 | 153/37 | 0.4796 / 0.4805 |
| KG Var | 190 | 112/78 | 116/74 | 0.6744 / 0.6636 |
| Ev 1.5 Üst | 190 | 110/80 | 112/78 | 0.6597 / 0.6676 |
| Dep 1.5 Üst | 190 | 122/68 | 120/70 | 0.6308 / 0.6370 |

## Nesine oran hareketleri

Başlama gününe göre son veri bulunan günde, maç öncesi ilk ve son kayıt arasında en çok değişen 10 oran. Son üç günün en büyük değişimleri (gün başına 300) ve iki gözlem saati [panel verisinde](panel.json); ham oranlar `nesine.jsonl` defterinde.

| Gün (TSİ) | Maç | Pazar | İlk | Son | Değişim |
|---|---|---|---:|---:|---:|
| 2026-12-31 | Waterhouse – Chapelton Maroons FC | Hnd(-1) 1 | 1.86 | 2.71 | +45.70% |
| 2026-12-31 | Waterhouse – Chapelton Maroons FC | MS 2 | 8.62 | 5.15 | -40.26% |
| 2026-12-31 | Waterhouse – Chapelton Maroons FC | KG Yok | 1.61 | 2.16 | +34.16% |
| 2026-12-31 | Waterhouse – Chapelton Maroons FC | İY 2 | 7.38 | 4.88 | -33.88% |
| 2026-12-31 | Waterhouse – Chapelton Maroons FC | 2Y 2 | 6.73 | 4.48 | -33.43% |
| 2026-12-31 | Waterhouse – Chapelton Maroons FC | Dep 0.5 Alt | 1.73 | 2.23 | +28.90% |
| 2026-12-31 | Waterhouse – Chapelton Maroons FC | Hnd(-1) 2 | 2.13 | 1.53 | -28.17% |
| 2026-12-31 | Waterhouse – Chapelton Maroons FC | Ev 2.5 Üst | 1.61 | 1.99 | +23.60% |
| 2026-12-31 | Waterhouse – Chapelton Maroons FC | 2Y KG Var | 2.86 | 2.26 | -20.98% |
| 2026-12-31 | Waterhouse – Chapelton Maroons FC | KG Var | 1.59 | 1.28 | -19.50% |
