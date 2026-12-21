# Motor ve oran paneli

[Etkileşimli paneli indir](https://raw.githubusercontent.com/ramazanardic/futbol-dehasi/main/reports/ileri_kayit/panel.html). İndirilen HTML dosyasını tarayıcıda açınca veriler dakikada bir yenilenir.

Son kayıt turu (UTC) 2026-12-21T10:11:20+00:00.
Maç öncesi tahmin 1399, doğrulanmış sonuç 1116.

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

Eşleşme kapsamı (sonuç bekleyenler dahil): Pro kaydı yok 1126; eşit pencere dışında 104; ilk kapanış kaydı 67; eşzamanlı araştırma kaydı 102.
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
| 2026-12-21 | Ha Noi FC – Nam Dinh | MS 2 | 2.19 | 3.22 | +47.03% |
| 2026-12-21 | Ha Noi FC – Nam Dinh | 2Y 2 | 2.44 | 3.35 | +37.30% |
| 2026-12-21 | Waterhouse – Portmore United FC | MS 2 | 2.15 | 2.84 | +32.09% |
| 2026-12-21 | Bac Ninh FC – Dong A Thanh Hoa | MS 2 | 2.69 | 3.48 | +29.37% |
| 2026-12-21 | Ha Noi FC – Nam Dinh | Hnd(-1) 1 | 4.15 | 2.95 | -28.92% |
| 2026-12-21 | Waterhouse – Portmore United FC | MS 1 | 2.56 | 1.89 | -26.17% |
| 2026-12-21 | Ha Noi FC – Nam Dinh | MS 1 | 2.23 | 1.65 | -26.01% |
| 2026-12-21 | Waterhouse – Portmore United FC | 2Y 2 | 2.49 | 3.08 | +23.69% |
| 2026-12-21 | CS Universitatea Craiova – Otelul Galati | MS 2 + 2.5 Üst | 19.45 | 24.00 | +23.39% |
| 2026-12-21 | CS Universitatea Craiova – Otelul Galati | MS 2 + KG Var | 20.70 | 25.50 | +23.19% |
