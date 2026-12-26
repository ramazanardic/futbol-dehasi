# Motor ve oran paneli

[Etkileşimli paneli indir](https://raw.githubusercontent.com/ramazanardic/futbol-dehasi/main/reports/ileri_kayit/panel.html). İndirilen HTML dosyasını tarayıcıda açınca veriler dakikada bir yenilenir.

Son kayıt turu (UTC) 2026-12-26T14:59:12+00:00.
Maç öncesi tahmin 1689, doğrulanmış sonuç 1477.

## Aynı karar penceresinde 1X2 kör testi

Her iki tahmin de maçtan en az 60 dakika önce ve en fazla 5 dakika arayla kaydedilmiş olmalı.
Öğrenen karışım eşit ağırlıkla, Log-Pool Kapanış ile başlar. İkisi de ağırlığı yalnız karar anından önce bilinen sonuçlardan öğrenir. Brier ve log-loss düştükçe olasılık tahmini iyileşir.

| Motor | Maç | İsabet | Brier | Log-loss |
|---|---:|---:|---:|---:|
| Pro | 182 | %54.9 | 0.5813 | 0.9781 |
| Kapanış | 182 | %52.7 | 0.5767 | 0.9731 |
| Öğrenen karışım | 182 | %52.2 | 0.5780 | 0.9745 |
| Log-Pool karışım | 182 | %52.2 | 0.5764 | 0.9725 |

Eşli log-loss farkı (Pro − Kapanış, negatif = Pro iyi): +0.0050, gün kümeli bootstrap 95% aralığı -0.0392 / +0.0257, 182 maç. Sonuç: örneklem küçük (en az 500 eşli maç gerekir): üstünlük iddiası yok.

Eşleşme kapsamı (sonuç bekleyenler dahil): Pro kaydı yok 1358; eşit pencere dışında 104; ilk kapanış kaydı 67; eşzamanlı araştırma kaydı 160.
Eşzamanlı araştırma kaydı varsa ilk Kapanış tahmini değişmez; kıyasta o turda hesaplanan ve Pro ile birlikte arşivlenen Kapanış tahmini kullanılır.

## Aynı karar penceresinde ortak gol pazarları

Yalnız yeni maç önü Pro ve Kapanış kayıtları; eski tahminler sonuçtan geri üretilmez. İkili bir pazarda Alt/Yok, Üst/Var olasılığının tümleyenidir; aynı maç iki kez sayılmaz. Yarı Motoru ayrı ölçülür. Bu tablo bahis getirisi ölçmez.

| Pazar | Maç | Pro doğru/yanlış | Kapanış doğru/yanlış | Log-loss Pro / Kapanış |
|---|---:|---:|---:|---:|
| 1.5 Üst | 108 | 84/24 | 84/24 | 0.5345 / 0.5397 |
| 2.5 Üst | 108 | 66/42 | 67/41 | 0.6772 / 0.6660 |
| 3.5 Üst | 108 | 69/39 | 69/39 | 0.6262 / 0.6310 |
| 4.5 Üst | 108 | 83/25 | 83/25 | 0.5239 / 0.5191 |
| KG Var | 108 | 63/45 | 69/39 | 0.6726 / 0.6574 |
| Ev 1.5 Üst | 108 | 60/48 | 63/45 | 0.6778 / 0.6890 |
| Dep 1.5 Üst | 108 | 73/35 | 71/37 | 0.6119 / 0.6144 |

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
