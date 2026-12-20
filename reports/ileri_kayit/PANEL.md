# Motor ve oran paneli

[Etkileşimli paneli indir](https://raw.githubusercontent.com/ramazanardic/futbol-dehasi/main/reports/ileri_kayit/panel.html). İndirilen HTML dosyasını tarayıcıda açınca veriler dakikada bir yenilenir.

Son kayıt turu (UTC) 2026-12-20T07:24:51+00:00.
Maç öncesi tahmin 1335, doğrulanmış sonuç 1013.

## Aynı karar penceresinde 1X2 kör testi

Her iki tahmin de maçtan en az 60 dakika önce ve en fazla 5 dakika arayla kaydedilmiş olmalı.
Öğrenen karışım eşit ağırlıkla, Log-Pool Kapanış ile başlar. İkisi de ağırlığı yalnız karar anından önce bilinen sonuçlardan öğrenir. Brier ve log-loss düştükçe olasılık tahmini iyileşir.

| Motor | Maç | İsabet | Brier | Log-loss |
|---|---:|---:|---:|---:|
| Pro | 127 | %57.5 | 0.5714 | 0.9615 |
| Kapanış | 127 | %54.3 | 0.5708 | 0.9626 |
| Öğrenen karışım | 127 | %54.3 | 0.5690 | 0.9595 |
| Log-Pool karışım | 127 | %53.5 | 0.5700 | 0.9614 |

Eşli log-loss farkı (Pro − Kapanış, negatif = Pro iyi): -0.0011, gün kümeli bootstrap 95% aralığı -0.0749 / +0.0131, 127 maç. Sonuç: örneklem küçük (en az 500 eşli maç gerekir): üstünlük iddiası yok.

Eşleşme kapsamı (sonuç bekleyenler dahil): Pro kaydı yok 1071; eşit pencere dışında 104; ilk kapanış kaydı 67; eşzamanlı araştırma kaydı 93.
Eşzamanlı araştırma kaydı varsa ilk Kapanış tahmini değişmez; kıyasta o turda hesaplanan ve Pro ile birlikte arşivlenen Kapanış tahmini kullanılır.

## Aynı karar penceresinde ortak gol pazarları

Yalnız yeni maç önü Pro ve Kapanış kayıtları; eski tahminler sonuçtan geri üretilmez. İkili bir pazarda Alt/Yok, Üst/Var olasılığının tümleyenidir; aynı maç iki kez sayılmaz. Yarı Motoru ayrı ölçülür. Bu tablo bahis getirisi ölçmez.

| Pazar | Maç | Pro doğru/yanlış | Kapanış doğru/yanlış | Log-loss Pro / Kapanış |
|---|---:|---:|---:|---:|
| 1.5 Üst | 55 | 44/11 | 44/11 | 0.5251 / 0.5321 |
| 2.5 Üst | 55 | 29/26 | 31/24 | 0.6983 / 0.7016 |
| 3.5 Üst | 55 | 35/20 | 36/19 | 0.6416 / 0.6509 |
| 4.5 Üst | 55 | 42/13 | 42/13 | 0.5468 / 0.5400 |
| KG Var | 55 | 34/21 | 36/19 | 0.6721 / 0.6542 |
| Ev 1.5 Üst | 55 | 23/32 | 27/28 | 0.7086 / 0.7134 |
| Dep 1.5 Üst | 55 | 38/17 | 36/19 | 0.6032 / 0.6209 |

## Nesine oran hareketleri

Başlama gününe göre son veri bulunan günde, maç öncesi ilk ve son kayıt arasında en çok değişen 10 oran. Son üç günün en büyük değişimleri (gün başına 300) ve iki gözlem saati [panel verisinde](panel.json); ham oranlar `nesine.jsonl` defterinde.

| Gün (TSİ) | Maç | Pazar | İlk | Son | Değişim |
|---|---|---|---:|---:|---:|
| 2026-12-20 | Azul Claro Numazu – Iwate Grulla Morioka | 2Y KG Var | 2.52 | 2.86 | +13.49% |
| 2026-12-20 | Azul Claro Numazu – Iwate Grulla Morioka | 2.5 Alt | 1.83 | 1.59 | -13.11% |
| 2026-12-20 | Azul Claro Numazu – Iwate Grulla Morioka | Ev 1.5 Üst | 1.61 | 1.82 | +13.04% |
| 2026-12-20 | Azul Claro Numazu – Iwate Grulla Morioka | İY 1.5 Üst | 2.07 | 2.34 | +13.04% |
| 2026-12-20 | Azul Claro Numazu – Iwate Grulla Morioka | 2.5 Üst | 1.43 | 1.61 | +12.59% |
| 2026-12-20 | Adelaide United FC – Newcastle United Jets FC | Skor 5-0 | 120.00 | 105.00 | -12.50% |
| 2026-12-20 | FC Vaduz – Lugano | Skor 4-0 | 99.00 | 110.00 | +11.11% |
| 2026-12-20 | Hong Kong Rangers FC – Tai Po FC | 3.5 Alt | 1.72 | 1.53 | -11.05% |
| 2026-12-20 | Azul Claro Numazu – Iwate Grulla Morioka | Hnd(-1) 1 | 3.10 | 3.44 | +10.97% |
| 2026-12-20 | Azul Claro Numazu – Iwate Grulla Morioka | Dep 1.5 Üst | 2.11 | 2.34 | +10.90% |
