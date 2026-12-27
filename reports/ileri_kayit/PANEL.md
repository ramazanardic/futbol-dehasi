# Motor ve oran paneli

[Etkileşimli paneli indir](https://raw.githubusercontent.com/ramazanardic/futbol-dehasi/main/reports/ileri_kayit/panel.html). İndirilen HTML dosyasını tarayıcıda açınca veriler dakikada bir yenilenir.

Son kayıt turu (UTC) 2026-12-27T20:45:31+00:00.
Maç öncesi tahmin 1754, doğrulanmış sonuç 1635.

## Aynı karar penceresinde 1X2 kör testi

Her iki tahmin de maçtan en az 60 dakika önce ve en fazla 5 dakika arayla kaydedilmiş olmalı.
Öğrenen karışım eşit ağırlıkla, Log-Pool Kapanış ile başlar. İkisi de ağırlığı yalnız karar anından önce bilinen sonuçlardan öğrenir. Brier ve log-loss düştükçe olasılık tahmini iyileşir.

| Motor | Maç | İsabet | Brier | Log-loss |
|---|---:|---:|---:|---:|
| Pro | 239 | %51.9 | 0.6005 | 1.0026 |
| Kapanış | 239 | %50.6 | 0.5957 | 0.9975 |
| Öğrenen karışım | 239 | %51.0 | 0.5965 | 0.9982 |
| Log-Pool karışım | 239 | %51.0 | 0.5953 | 0.9967 |

Eşli log-loss farkı (Pro − Kapanış, negatif = Pro iyi): +0.0051, gün kümeli bootstrap 95% aralığı -0.0213 / +0.0222, 239 maç. Sonuç: örneklem küçük (en az 500 eşli maç gerekir): üstünlük iddiası yok.

Eşleşme kapsamı (sonuç bekleyenler dahil): Pro kaydı yok 1409; eşit pencere dışında 104; ilk kapanış kaydı 67; eşzamanlı araştırma kaydı 174.
Eşzamanlı araştırma kaydı varsa ilk Kapanış tahmini değişmez; kıyasta o turda hesaplanan ve Pro ile birlikte arşivlenen Kapanış tahmini kullanılır.

## Aynı karar penceresinde ortak gol pazarları

Yalnız yeni maç önü Pro ve Kapanış kayıtları; eski tahminler sonuçtan geri üretilmez. İkili bir pazarda Alt/Yok, Üst/Var olasılığının tümleyenidir; aynı maç iki kez sayılmaz. Yarı Motoru ayrı ölçülür. Bu tablo bahis getirisi ölçmez.

| Pazar | Maç | Pro doğru/yanlış | Kapanış doğru/yanlış | Log-loss Pro / Kapanış |
|---|---:|---:|---:|---:|
| 1.5 Üst | 159 | 125/34 | 125/34 | 0.5290 / 0.5336 |
| 2.5 Üst | 159 | 94/65 | 92/67 | 0.6846 / 0.6816 |
| 3.5 Üst | 159 | 103/56 | 103/56 | 0.6264 / 0.6286 |
| 4.5 Üst | 159 | 127/32 | 127/32 | 0.4858 / 0.4845 |
| KG Var | 159 | 92/67 | 98/61 | 0.6754 / 0.6631 |
| Ev 1.5 Üst | 159 | 90/69 | 92/67 | 0.6702 / 0.6817 |
| Dep 1.5 Üst | 159 | 105/54 | 102/57 | 0.6240 / 0.6279 |

## Nesine oran hareketleri

Başlama gününe göre son veri bulunan günde, maç öncesi ilk ve son kayıt arasında en çok değişen 10 oran. Son üç günün en büyük değişimleri (gün başına 300) ve iki gözlem saati [panel verisinde](panel.json); ham oranlar `nesine.jsonl` defterinde.

| Gün (TSİ) | Maç | Pazar | İlk | Son | Değişim |
|---|---|---|---:|---:|---:|
| 2026-12-28 | Montego Bay United – Racing United FC | MS 2 | 7.94 | 7.14 | -10.08% |
| 2026-12-28 | Montego Bay United – Racing United FC | İY 2 | 6.89 | 6.36 | -7.69% |
| 2026-12-28 | Montego Bay United – Racing United FC | 2Y 2 | 6.39 | 5.90 | -7.67% |
| 2026-12-28 | Montego Bay United – Racing United FC | Hnd(-2) 1 | 2.22 | 2.34 | +5.41% |
| 2026-12-28 | Montego Bay United – Racing United FC | Hnd(-2) 2 | 1.76 | 1.67 | -5.11% |
| 2026-12-28 | Montego Bay United – Racing United FC | MS X | 5.27 | 5.03 | -4.55% |
| 2026-12-28 | Montego Bay United – Racing United FC | Dep 0.5 Alt | 1.82 | 1.90 | +4.40% |
| 2026-12-28 | Montego Bay United – Racing United FC | 2Y KG Var | 2.73 | 2.63 | -3.66% |
| 2026-12-28 | Montego Bay United – Racing United FC | KG Yok | 1.68 | 1.74 | +3.57% |
| 2026-12-28 | Montego Bay United – Racing United FC | Dep 0.5 Üst | 1.43 | 1.38 | -3.50% |
