# Motor ve oran paneli

[Etkileşimli paneli indir](https://raw.githubusercontent.com/ramazanardic/futbol-dehasi/main/reports/ileri_kayit/panel.html). İndirilen HTML dosyasını tarayıcıda açınca veriler dakikada bir yenilenir.

Son kayıt turu (UTC) 2026-12-21T18:42:24+00:00.
Maç öncesi tahmin 1411, doğrulanmış sonuç 1121.

## Aynı karar penceresinde 1X2 kör testi

Her iki tahmin de maçtan en az 60 dakika önce ve en fazla 5 dakika arayla kaydedilmiş olmalı.
Öğrenen karışım eşit ağırlıkla, Log-Pool Kapanış ile başlar. İkisi de ağırlığı yalnız karar anından önce bilinen sonuçlardan öğrenir. Brier ve log-loss düştükçe olasılık tahmini iyileşir.

| Motor | Maç | İsabet | Brier | Log-loss |
|---|---:|---:|---:|---:|
| Pro | 160 | %57.5 | 0.5675 | 0.9569 |
| Kapanış | 160 | %54.4 | 0.5596 | 0.9478 |
| Öğrenen karışım | 160 | %53.8 | 0.5616 | 0.9499 |
| Log-Pool karışım | 160 | %53.8 | 0.5598 | 0.9480 |

Eşli log-loss farkı (Pro − Kapanış, negatif = Pro iyi): +0.0092, gün kümeli bootstrap 95% aralığı -0.0292 / +0.0338, 160 maç. Sonuç: örneklem küçük (en az 500 eşli maç gerekir): üstünlük iddiası yok.

Eşleşme kapsamı (sonuç bekleyenler dahil): Pro kaydı yok 1138; eşit pencere dışında 104; ilk kapanış kaydı 67; eşzamanlı araştırma kaydı 102.
Eşzamanlı araştırma kaydı varsa ilk Kapanış tahmini değişmez; kıyasta o turda hesaplanan ve Pro ile birlikte arşivlenen Kapanış tahmini kullanılır.

## Aynı karar penceresinde ortak gol pazarları

Yalnız yeni maç önü Pro ve Kapanış kayıtları; eski tahminler sonuçtan geri üretilmez. İkili bir pazarda Alt/Yok, Üst/Var olasılığının tümleyenidir; aynı maç iki kez sayılmaz. Yarı Motoru ayrı ölçülür. Bu tablo bahis getirisi ölçmez.

| Pazar | Maç | Pro doğru/yanlış | Kapanış doğru/yanlış | Log-loss Pro / Kapanış |
|---|---:|---:|---:|---:|
| 1.5 Üst | 88 | 70/18 | 70/18 | 0.5156 / 0.5160 |
| 2.5 Üst | 88 | 52/36 | 55/33 | 0.6793 / 0.6625 |
| 3.5 Üst | 88 | 57/31 | 57/31 | 0.6206 / 0.6246 |
| 4.5 Üst | 88 | 68/20 | 68/20 | 0.5176 / 0.5090 |
| KG Var | 88 | 52/36 | 59/29 | 0.6721 / 0.6501 |
| Ev 1.5 Üst | 88 | 48/40 | 53/35 | 0.6604 / 0.6637 |
| Dep 1.5 Üst | 88 | 60/28 | 59/29 | 0.6006 / 0.5989 |

## Nesine oran hareketleri

Başlama gününe göre son veri bulunan günde, maç öncesi ilk ve son kayıt arasında en çok değişen 10 oran. Son üç günün en büyük değişimleri (gün başına 300) ve iki gözlem saati [panel verisinde](panel.json); ham oranlar `nesine.jsonl` defterinde.

| Gün (TSİ) | Maç | Pazar | İlk | Son | Değişim |
|---|---|---|---:|---:|---:|
| 2026-12-22 | Arnett Gardens – Racing United FC | Hnd(-1) 1 | 3.21 | 2.39 | -25.55% |
| 2026-12-22 | Arnett Gardens – Racing United FC | MS 2 | 2.74 | 3.43 | +25.18% |
| 2026-12-22 | Arnett Gardens – Racing United FC | Ev 1.5 Alt | 1.55 | 1.91 | +23.23% |
| 2026-12-22 | Arnett Gardens – Racing United FC | Hnd(-1) 2 | 1.41 | 1.69 | +19.86% |
| 2026-12-22 | Arnett Gardens – Racing United FC | MS 1 | 1.83 | 1.51 | -17.49% |
| 2026-12-22 | Arnett Gardens – Racing United FC | ÇŞ X2 | 1.40 | 1.64 | +17.14% |
| 2026-12-22 | Arnett Gardens – Racing United FC | 2Y 2 | 2.88 | 3.36 | +16.67% |
| 2026-12-22 | Arnett Gardens – Racing United FC | Ev 1.5 Üst | 1.65 | 1.38 | -16.36% |
| 2026-12-22 | Arnett Gardens – Racing United FC | 2Y 1 | 2.13 | 1.82 | -14.55% |
| 2026-12-22 | Arnett Gardens – Racing United FC | MS X | 2.98 | 3.39 | +13.76% |
