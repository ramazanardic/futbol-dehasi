# Motor ve oran paneli

[Etkileşimli paneli indir](https://raw.githubusercontent.com/ramazanardic/futbol-dehasi/main/reports/ileri_kayit/panel.html). İndirilen HTML dosyasını tarayıcıda açınca veriler dakikada bir yenilenir.

Son kayıt turu (UTC) 2026-12-19T22:22:41+00:00.
Maç öncesi tahmin 1193, doğrulanmış sonuç 1007.

## Aynı karar penceresinde 1X2 kör testi

Her iki tahmin de maçtan en az 60 dakika önce ve en fazla 5 dakika arayla kaydedilmiş olmalı.
Öğrenen karışım eşit ağırlıkla, Log-Pool Kapanış ile başlar. İkisi de ağırlığı yalnız karar anından önce bilinen sonuçlardan öğrenir. Brier ve log-loss düştükçe olasılık tahmini iyileşir.

| Motor | Maç | İsabet | Brier | Log-loss |
|---|---:|---:|---:|---:|
| Pro | 126 | %57.9 | 0.5695 | 0.9591 |
| Kapanış | 126 | %54.8 | 0.5692 | 0.9605 |
| Öğrenen karışım | 126 | %54.8 | 0.5672 | 0.9571 |
| Log-Pool karışım | 126 | %54.0 | 0.5684 | 0.9592 |

Eşli log-loss farkı (Pro − Kapanış, negatif = Pro iyi): -0.0014, gün kümeli bootstrap 95% aralığı -0.0749 / +0.0126, 126 maç. Sonuç: örneklem küçük (en az 500 eşli maç gerekir): üstünlük iddiası yok.

Eşleşme kapsamı (sonuç bekleyenler dahil): Pro kaydı yok 959; eşit pencere dışında 104; ilk kapanış kaydı 67; eşzamanlı araştırma kaydı 63.
Eşzamanlı araştırma kaydı varsa ilk Kapanış tahmini değişmez; kıyasta o turda hesaplanan ve Pro ile birlikte arşivlenen Kapanış tahmini kullanılır.

## Aynı karar penceresinde ortak gol pazarları

Yalnız yeni maç önü Pro ve Kapanış kayıtları; eski tahminler sonuçtan geri üretilmez. İkili bir pazarda Alt/Yok, Üst/Var olasılığının tümleyenidir; aynı maç iki kez sayılmaz. Yarı Motoru ayrı ölçülür. Bu tablo bahis getirisi ölçmez.

| Pazar | Maç | Pro doğru/yanlış | Kapanış doğru/yanlış | Log-loss Pro / Kapanış |
|---|---:|---:|---:|---:|
| 1.5 Üst | 54 | 43/11 | 43/11 | 0.5281 / 0.5355 |
| 2.5 Üst | 54 | 28/26 | 30/24 | 0.6999 / 0.7040 |
| 3.5 Üst | 54 | 34/20 | 35/19 | 0.6488 / 0.6581 |
| 4.5 Üst | 54 | 41/13 | 41/13 | 0.5554 / 0.5481 |
| KG Var | 54 | 34/20 | 35/19 | 0.6714 / 0.6535 |
| Ev 1.5 Üst | 54 | 22/32 | 26/28 | 0.7109 / 0.7166 |
| Dep 1.5 Üst | 54 | 37/17 | 35/19 | 0.6095 / 0.6270 |

## Nesine oran hareketleri

Başlama gününe göre son veri bulunan günde, maç öncesi ilk ve son kayıt arasında en çok değişen 10 oran. Son üç günün en büyük değişimleri (gün başına 300) ve iki gözlem saati [panel verisinde](panel.json); ham oranlar `nesine.jsonl` defterinde.

| Gün (TSİ) | Maç | Pazar | İlk | Son | Değişim |
|---|---|---|---:|---:|---:|
| 2026-12-20 | River Plate – Belgrano | İY/MS 2/2 | 8.05 | 8.92 | +10.81% |
| 2026-12-20 | River Plate – Belgrano | İY/MS 0/2 | 9.13 | 10.10 | +10.62% |
| 2026-12-20 | River Plate – Belgrano | MS 2 | 4.24 | 4.67 | +10.14% |
| 2026-12-20 | River Plate – Belgrano | İY/MS 0/0 | 3.98 | 4.36 | +9.55% |
| 2026-12-20 | Once Caldas – América de Cali | MS 2 | 3.95 | 3.59 | -9.11% |
| 2026-12-20 | River Plate – Belgrano | İY/MS 1/1 | 2.34 | 2.14 | -8.55% |
| 2026-12-20 | Once Caldas – América de Cali | 2Y 2 | 4.01 | 3.68 | -8.23% |
| 2026-12-20 | River Plate – Belgrano | MS X | 2.81 | 3.04 | +8.19% |
| 2026-12-20 | Once Caldas – América de Cali | Dep 0.5 Alt | 1.78 | 1.92 | +7.87% |
| 2026-12-20 | River Plate – Belgrano | MS 1 | 1.52 | 1.41 | -7.24% |
