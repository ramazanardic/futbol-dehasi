# Motor ve oran paneli

[Etkileşimli paneli indir](https://raw.githubusercontent.com/ramazanardic/futbol-dehasi/main/reports/ileri_kayit/panel.html). İndirilen HTML dosyasını tarayıcıda açınca veriler dakikada bir yenilenir.

Son kayıt turu (UTC) 2026-12-29T22:21:41+00:00.
Maç öncesi tahmin 1879, doğrulanmış sonuç 1767.

## Aynı karar penceresinde 1X2 kör testi

Her iki tahmin de maçtan en az 60 dakika önce ve en fazla 5 dakika arayla kaydedilmiş olmalı.
Öğrenen karışım eşit ağırlıkla, Log-Pool Kapanış ile başlar. İkisi de ağırlığı yalnız karar anından önce bilinen sonuçlardan öğrenir. Brier ve log-loss düştükçe olasılık tahmini iyileşir.

| Motor | Maç | İsabet | Brier | Log-loss |
|---|---:|---:|---:|---:|
| Pro | 269 | %52.0 | 0.6003 | 1.0027 |
| Kapanış | 269 | %50.2 | 0.5959 | 0.9970 |
| Öğrenen karışım | 269 | %50.9 | 0.5965 | 0.9977 |
| Log-Pool karışım | 269 | %50.9 | 0.5954 | 0.9962 |

Eşli log-loss farkı (Pro − Kapanış, negatif = Pro iyi): +0.0057, gün kümeli bootstrap 95% aralığı -0.0152 / +0.0205, 269 maç. Sonuç: örneklem küçük (en az 500 eşli maç gerekir): üstünlük iddiası yok.

Eşleşme kapsamı (sonuç bekleyenler dahil): Pro kaydı yok 1503; eşit pencere dışında 105; ilk kapanış kaydı 67; eşzamanlı araştırma kaydı 204.
Eşzamanlı araştırma kaydı varsa ilk Kapanış tahmini değişmez; kıyasta o turda hesaplanan ve Pro ile birlikte arşivlenen Kapanış tahmini kullanılır.

## Aynı karar penceresinde ortak gol pazarları

Yalnız yeni maç önü Pro ve Kapanış kayıtları; eski tahminler sonuçtan geri üretilmez. İkili bir pazarda Alt/Yok, Üst/Var olasılığının tümleyenidir; aynı maç iki kez sayılmaz. Yarı Motoru ayrı ölçülür. Bu tablo bahis getirisi ölçmez.

| Pazar | Maç | Pro doğru/yanlış | Kapanış doğru/yanlış | Log-loss Pro / Kapanış |
|---|---:|---:|---:|---:|
| 1.5 Üst | 189 | 149/40 | 149/40 | 0.5249 / 0.5264 |
| 2.5 Üst | 189 | 110/79 | 107/82 | 0.6831 / 0.6784 |
| 3.5 Üst | 189 | 124/65 | 125/64 | 0.6261 / 0.6304 |
| 4.5 Üst | 189 | 152/37 | 152/37 | 0.4808 / 0.4819 |
| KG Var | 189 | 111/78 | 115/74 | 0.6751 / 0.6644 |
| Ev 1.5 Üst | 189 | 109/80 | 111/78 | 0.6603 / 0.6683 |
| Dep 1.5 Üst | 189 | 121/68 | 119/70 | 0.6319 / 0.6385 |

## Nesine oran hareketleri

Başlama gününe göre son veri bulunan günde, maç öncesi ilk ve son kayıt arasında en çok değişen 10 oran. Son üç günün en büyük değişimleri (gün başına 300) ve iki gözlem saati [panel verisinde](panel.json); ham oranlar `nesine.jsonl` defterinde.

| Gün (TSİ) | Maç | Pazar | İlk | Son | Değişim |
|---|---|---|---:|---:|---:|
| 2026-12-30 | Brisbane Roar – Perth Glory | Skor 0-3 | 46.50 | 52.00 | +11.83% |
| 2026-12-30 | Brisbane Roar – Perth Glory | Skor 1-4 | 94.00 | 105.00 | +11.70% |
| 2026-12-30 | Brisbane Roar – Perth Glory | MS 2 + 4.5 Üst | 17.95 | 19.70 | +9.75% |
| 2026-12-30 | Brisbane Roar – Perth Glory | Skor 5-0 | 94.00 | 85.00 | -9.57% |
| 2026-12-30 | Brisbane Roar – Perth Glory | MS 2 + 3.5 Üst | 11.00 | 12.05 | +9.55% |
| 2026-12-30 | Brisbane Roar – Perth Glory | Skor 1-3 | 27.00 | 29.50 | +9.26% |
| 2026-12-30 | Brisbane Roar – Perth Glory | Skor 2-4 | 110.00 | 120.00 | +9.09% |
| 2026-12-30 | Brisbane Roar – Perth Glory | Skor 4-0 | 33.00 | 30.00 | -9.09% |
| 2026-12-30 | Brisbane Roar – Perth Glory | Hnd(+1) 2 | 7.31 | 7.97 | +9.03% |
| 2026-12-30 | Brisbane Roar – Perth Glory | Skor 5-1 | 83.00 | 76.00 | -8.43% |
