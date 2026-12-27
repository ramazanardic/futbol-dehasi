# Motor ve oran paneli

[Etkileşimli paneli indir](https://raw.githubusercontent.com/ramazanardic/futbol-dehasi/main/reports/ileri_kayit/panel.html). İndirilen HTML dosyasını tarayıcıda açınca veriler dakikada bir yenilenir.

Son kayıt turu (UTC) 2026-12-27T00:10:09+00:00.
Maç öncesi tahmin 1694, doğrulanmış sonuç 1582.

## Aynı karar penceresinde 1X2 kör testi

Her iki tahmin de maçtan en az 60 dakika önce ve en fazla 5 dakika arayla kaydedilmiş olmalı.
Öğrenen karışım eşit ağırlıkla, Log-Pool Kapanış ile başlar. İkisi de ağırlığı yalnız karar anından önce bilinen sonuçlardan öğrenir. Brier ve log-loss düştükçe olasılık tahmini iyileşir.

| Motor | Maç | İsabet | Brier | Log-loss |
|---|---:|---:|---:|---:|
| Pro | 226 | %52.7 | 0.6000 | 1.0017 |
| Kapanış | 226 | %50.4 | 0.5949 | 0.9955 |
| Öğrenen karışım | 226 | %50.9 | 0.5958 | 0.9966 |
| Log-Pool karışım | 226 | %50.9 | 0.5945 | 0.9949 |

Eşli log-loss farkı (Pro − Kapanış, negatif = Pro iyi): +0.0062, gün kümeli bootstrap 95% aralığı -0.0211 / +0.0236, 226 maç. Sonuç: örneklem küçük (en az 500 eşli maç gerekir): üstünlük iddiası yok.

Eşleşme kapsamı (sonuç bekleyenler dahil): Pro kaydı yok 1363; eşit pencere dışında 104; ilk kapanış kaydı 67; eşzamanlı araştırma kaydı 160.
Eşzamanlı araştırma kaydı varsa ilk Kapanış tahmini değişmez; kıyasta o turda hesaplanan ve Pro ile birlikte arşivlenen Kapanış tahmini kullanılır.

## Aynı karar penceresinde ortak gol pazarları

Yalnız yeni maç önü Pro ve Kapanış kayıtları; eski tahminler sonuçtan geri üretilmez. İkili bir pazarda Alt/Yok, Üst/Var olasılığının tümleyenidir; aynı maç iki kez sayılmaz. Yarı Motoru ayrı ölçülür. Bu tablo bahis getirisi ölçmez.

| Pazar | Maç | Pro doğru/yanlış | Kapanış doğru/yanlış | Log-loss Pro / Kapanış |
|---|---:|---:|---:|---:|
| 1.5 Üst | 146 | 116/30 | 116/30 | 0.5179 / 0.5194 |
| 2.5 Üst | 146 | 88/58 | 87/59 | 0.6824 / 0.6755 |
| 3.5 Üst | 146 | 94/52 | 94/52 | 0.6270 / 0.6280 |
| 4.5 Üst | 146 | 115/31 | 115/31 | 0.5012 / 0.4970 |
| KG Var | 146 | 86/60 | 93/53 | 0.6736 / 0.6608 |
| Ev 1.5 Üst | 146 | 84/62 | 87/59 | 0.6657 / 0.6739 |
| Dep 1.5 Üst | 146 | 95/51 | 92/54 | 0.6266 / 0.6345 |

## Nesine oran hareketleri

Başlama gününe göre son veri bulunan günde, maç öncesi ilk ve son kayıt arasında en çok değişen 10 oran. Son üç günün en büyük değişimleri (gün başına 300) ve iki gözlem saati [panel verisinde](panel.json); ham oranlar `nesine.jsonl` defterinde.

| Gün (TSİ) | Maç | Pazar | İlk | Son | Değişim |
|---|---|---|---:|---:|---:|
| 2026-12-27 | Kashiwa Reysol – Gamba Osaka | MS 2 + KG Yok | 5.78 | 6.55 | +13.32% |
| 2026-12-27 | Kashiwa Reysol – Gamba Osaka | MS 1 + 3.5 Üst | 4.60 | 4.00 | -13.04% |
| 2026-12-27 | Kashiwa Reysol – Gamba Osaka | MS 2 + 2.5 Alt | 7.04 | 7.95 | +12.93% |
| 2026-12-27 | Kashiwa Reysol – Gamba Osaka | 6+ Gol | 10.10 | 8.83 | -12.57% |
| 2026-12-27 | Kashiwa Reysol – Gamba Osaka | MS X + KG Yok | 12.25 | 13.60 | +11.02% |
| 2026-12-27 | Kashiwa Reysol – Gamba Osaka | Ev 2.5 Üst | 3.23 | 2.88 | -10.84% |
| 2026-12-27 | Kashiwa Reysol – Gamba Osaka | MS 2 + 3.5 Alt | 3.97 | 4.38 | +10.33% |
| 2026-12-27 | Kashiwa Reysol – Gamba Osaka | Hnd(-1) 1 | 3.06 | 2.76 | -9.80% |
| 2026-12-27 | Kashiwa Reysol – Gamba Osaka | MS 1 + 2.5 Üst | 2.61 | 2.36 | -9.58% |
| 2026-12-27 | Kashiwa Reysol – Gamba Osaka | MS 1 + KG Var | 3.32 | 3.03 | -8.73% |
