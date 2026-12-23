# Motor ve oran paneli

[Etkileşimli paneli indir](https://raw.githubusercontent.com/ramazanardic/futbol-dehasi/main/reports/ileri_kayit/panel.html). İndirilen HTML dosyasını tarayıcıda açınca veriler dakikada bir yenilenir.

Son kayıt turu (UTC) 2026-12-23T20:02:40+00:00.
Maç öncesi tahmin 1484, doğrulanmış sonuç 1327.

## Aynı karar penceresinde 1X2 kör testi

Her iki tahmin de maçtan en az 60 dakika önce ve en fazla 5 dakika arayla kaydedilmiş olmalı.
Öğrenen karışım eşit ağırlıkla, Log-Pool Kapanış ile başlar. İkisi de ağırlığı yalnız karar anından önce bilinen sonuçlardan öğrenir. Brier ve log-loss düştükçe olasılık tahmini iyileşir.

| Motor | Maç | İsabet | Brier | Log-loss |
|---|---:|---:|---:|---:|
| Pro | 170 | %57.1 | 0.5652 | 0.9541 |
| Kapanış | 170 | %54.1 | 0.5577 | 0.9455 |
| Öğrenen karışım | 170 | %53.5 | 0.5597 | 0.9477 |
| Log-Pool karışım | 170 | %53.5 | 0.5579 | 0.9456 |

Eşli log-loss farkı (Pro − Kapanış, negatif = Pro iyi): +0.0085, gün kümeli bootstrap 95% aralığı -0.0270 / +0.0316, 170 maç. Sonuç: örneklem küçük (en az 500 eşli maç gerekir): üstünlük iddiası yok.

Eşleşme kapsamı (sonuç bekleyenler dahil): Pro kaydı yok 1203; eşit pencere dışında 104; ilk kapanış kaydı 67; eşzamanlı araştırma kaydı 110.
Eşzamanlı araştırma kaydı varsa ilk Kapanış tahmini değişmez; kıyasta o turda hesaplanan ve Pro ile birlikte arşivlenen Kapanış tahmini kullanılır.

## Aynı karar penceresinde ortak gol pazarları

Yalnız yeni maç önü Pro ve Kapanış kayıtları; eski tahminler sonuçtan geri üretilmez. İkili bir pazarda Alt/Yok, Üst/Var olasılığının tümleyenidir; aynı maç iki kez sayılmaz. Yarı Motoru ayrı ölçülür. Bu tablo bahis getirisi ölçmez.

| Pazar | Maç | Pro doğru/yanlış | Kapanış doğru/yanlış | Log-loss Pro / Kapanış |
|---|---:|---:|---:|---:|
| 1.5 Üst | 98 | 79/19 | 79/19 | 0.4981 / 0.4988 |
| 2.5 Üst | 98 | 59/39 | 62/36 | 0.6766 / 0.6611 |
| 3.5 Üst | 98 | 62/36 | 63/35 | 0.6286 / 0.6355 |
| 4.5 Üst | 98 | 74/24 | 74/24 | 0.5378 / 0.5335 |
| KG Var | 98 | 60/38 | 64/34 | 0.6701 / 0.6533 |
| Ev 1.5 Üst | 98 | 54/44 | 57/41 | 0.6747 / 0.6873 |
| Dep 1.5 Üst | 98 | 66/32 | 65/33 | 0.6038 / 0.6058 |

## Nesine oran hareketleri

Başlama gününe göre son veri bulunan günde, maç öncesi ilk ve son kayıt arasında en çok değişen 10 oran. Son üç günün en büyük değişimleri (gün başına 300) ve iki gözlem saati [panel verisinde](panel.json); ham oranlar `nesine.jsonl` defterinde.

| Gün (TSİ) | Maç | Pazar | İlk | Son | Değişim |
|---|---|---|---:|---:|---:|
| 2026-12-24 | Alajuelense – C.S. Cartaginés | Hnd(-1) 1 | 3.42 | 3.55 | +3.80% |
| 2026-12-24 | Alajuelense – C.S. Cartaginés | Ev 1.5 Üst | 1.81 | 1.87 | +3.31% |
| 2026-12-24 | Alajuelense – C.S. Cartaginés | 2.5 Alt | 1.58 | 1.53 | -3.16% |
| 2026-12-24 | Alajuelense – C.S. Cartaginés | Ev 1.5 Alt | 1.44 | 1.40 | -2.78% |
| 2026-12-24 | Alajuelense – C.S. Cartaginés | İY 1.5 Üst | 2.33 | 2.39 | +2.58% |
| 2026-12-24 | Alajuelense – C.S. Cartaginés | MS X | 2.80 | 2.73 | -2.50% |
| 2026-12-24 | Alajuelense – C.S. Cartaginés | 2.5 Üst | 1.63 | 1.67 | +2.45% |
| 2026-12-24 | Alajuelense – C.S. Cartaginés | ÇŞ X2 | 1.38 | 1.35 | -2.17% |
| 2026-12-24 | Alajuelense – C.S. Cartaginés | Hnd(-1) 2 | 1.39 | 1.36 | -2.16% |
| 2026-12-24 | Alajuelense – C.S. Cartaginés | MS 1 | 1.87 | 1.91 | +2.14% |
