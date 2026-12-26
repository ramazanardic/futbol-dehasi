# Motor ve oran paneli

[Etkileşimli paneli indir](https://raw.githubusercontent.com/ramazanardic/futbol-dehasi/main/reports/ileri_kayit/panel.html). İndirilen HTML dosyasını tarayıcıda açınca veriler dakikada bir yenilenir.

Son kayıt turu (UTC) 2026-12-26T19:42:23+00:00.
Maç öncesi tahmin 1693, doğrulanmış sonuç 1576.

## Aynı karar penceresinde 1X2 kör testi

Her iki tahmin de maçtan en az 60 dakika önce ve en fazla 5 dakika arayla kaydedilmiş olmalı.
Öğrenen karışım eşit ağırlıkla, Log-Pool Kapanış ile başlar. İkisi de ağırlığı yalnız karar anından önce bilinen sonuçlardan öğrenir. Brier ve log-loss düştükçe olasılık tahmini iyileşir.

| Motor | Maç | İsabet | Brier | Log-loss |
|---|---:|---:|---:|---:|
| Pro | 225 | %52.4 | 0.6002 | 1.0022 |
| Kapanış | 225 | %50.2 | 0.5957 | 0.9967 |
| Öğrenen karışım | 225 | %50.7 | 0.5965 | 0.9976 |
| Log-Pool karışım | 225 | %50.7 | 0.5953 | 0.9959 |

Eşli log-loss farkı (Pro − Kapanış, negatif = Pro iyi): +0.0055, gün kümeli bootstrap 95% aralığı -0.0220 / +0.0234, 225 maç. Sonuç: örneklem küçük (en az 500 eşli maç gerekir): üstünlük iddiası yok.

Eşleşme kapsamı (sonuç bekleyenler dahil): Pro kaydı yok 1362; eşit pencere dışında 104; ilk kapanış kaydı 67; eşzamanlı araştırma kaydı 160.
Eşzamanlı araştırma kaydı varsa ilk Kapanış tahmini değişmez; kıyasta o turda hesaplanan ve Pro ile birlikte arşivlenen Kapanış tahmini kullanılır.

## Aynı karar penceresinde ortak gol pazarları

Yalnız yeni maç önü Pro ve Kapanış kayıtları; eski tahminler sonuçtan geri üretilmez. İkili bir pazarda Alt/Yok, Üst/Var olasılığının tümleyenidir; aynı maç iki kez sayılmaz. Yarı Motoru ayrı ölçülür. Bu tablo bahis getirisi ölçmez.

| Pazar | Maç | Pro doğru/yanlış | Kapanış doğru/yanlış | Log-loss Pro / Kapanış |
|---|---:|---:|---:|---:|
| 1.5 Üst | 145 | 115/30 | 115/30 | 0.5199 / 0.5217 |
| 2.5 Üst | 145 | 87/58 | 86/59 | 0.6830 / 0.6769 |
| 3.5 Üst | 145 | 93/52 | 93/52 | 0.6284 / 0.6288 |
| 4.5 Üst | 145 | 114/31 | 114/31 | 0.5033 / 0.4987 |
| KG Var | 145 | 85/60 | 92/53 | 0.6744 / 0.6622 |
| Ev 1.5 Üst | 145 | 83/62 | 86/59 | 0.6668 / 0.6750 |
| Dep 1.5 Üst | 145 | 95/50 | 91/54 | 0.6256 / 0.6348 |

## Nesine oran hareketleri

Başlama gününe göre son veri bulunan günde, maç öncesi ilk ve son kayıt arasında en çok değişen 10 oran. Son üç günün en büyük değişimleri (gün başına 300) ve iki gözlem saati [panel verisinde](panel.json); ham oranlar `nesine.jsonl` defterinde.

| Gün (TSİ) | Maç | Pazar | İlk | Son | Değişim |
|---|---|---|---:|---:|---:|
| 2026-12-26 | Al Waab Sports Club – Al-Duhail SC | MS 1 + 2.5 Üst | 5.08 | 20.30 | +299.61% |
| 2026-12-26 | Al Waab Sports Club – Al-Duhail SC | MS 1 + 1.5 Üst | 4.10 | 16.00 | +290.24% |
| 2026-12-26 | Al Waab Sports Club – Al-Duhail SC | MS 1 + KG Var | 5.79 | 21.85 | +277.37% |
| 2026-12-26 | Al Waab Sports Club – Al-Duhail SC | MS 1 + KG Yok | 6.64 | 22.70 | +241.87% |
| 2026-12-26 | Al Waab Sports Club – Al-Duhail SC | MS 1 + 3.5 Üst | 10.20 | 34.50 | +238.24% |
| 2026-12-26 | Al Waab Sports Club – Al-Duhail SC | MS 1 + 3.5 Alt | 4.44 | 14.10 | +217.57% |
| 2026-12-26 | Al Waab Sports Club – Al-Duhail SC | MS 1 + 2.5 Alt | 7.89 | 23.60 | +199.11% |
| 2026-12-26 | Al Waab Sports Club – Al-Duhail SC | 2Y 1 | 3.30 | 8.21 | +148.79% |
| 2026-12-26 | Al Waab Sports Club – Al-Duhail SC | MS X + 3.5 Üst | 10.45 | 23.15 | +121.53% |
| 2026-12-26 | Al Waab Sports Club – Al-Duhail SC | MS X + 2.5 Üst | 10.45 | 22.70 | +117.22% |
