# Motor ve oran paneli

[Etkileşimli paneli indir](https://raw.githubusercontent.com/ramazanardic/futbol-dehasi/main/reports/ileri_kayit/panel.html). İndirilen HTML dosyasını tarayıcıda açınca veriler dakikada bir yenilenir.

Son kayıt turu (UTC) 2026-12-23T21:02:33+00:00.
Maç öncesi tahmin 1485, doğrulanmış sonuç 1328.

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

Eşleşme kapsamı (sonuç bekleyenler dahil): Pro kaydı yok 1204; eşit pencere dışında 104; ilk kapanış kaydı 67; eşzamanlı araştırma kaydı 110.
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
| 2026-12-24 | Alajuelense – C.S. Cartaginés | 2.5 Üst | 1.63 | 1.94 | +19.02% |
| 2026-12-24 | Alajuelense – C.S. Cartaginés | Ev 1.5 Üst | 1.81 | 2.11 | +16.57% |
| 2026-12-24 | Alajuelense – C.S. Cartaginés | KG Var | 1.47 | 1.68 | +14.29% |
| 2026-12-24 | Alajuelense – C.S. Cartaginés | 2.5 Alt | 1.58 | 1.36 | -13.92% |
| 2026-12-24 | Alajuelense – C.S. Cartaginés | KG Yok | 1.75 | 1.53 | -12.57% |
| 2026-12-24 | Alajuelense – C.S. Cartaginés | Hnd(-1) 1 | 3.42 | 3.82 | +11.70% |
| 2026-12-24 | Alajuelense – C.S. Cartaginés | Ev 1.5 Alt | 1.44 | 1.29 | -10.42% |
| 2026-12-24 | Alajuelense – C.S. Cartaginés | 2Y X | 2.20 | 2.05 | -6.82% |
| 2026-12-24 | Alajuelense – C.S. Cartaginés | İY ÇŞ 12 | 1.37 | 1.45 | +5.84% |
| 2026-12-24 | Alajuelense – C.S. Cartaginés | MS X | 2.80 | 2.65 | -5.36% |
