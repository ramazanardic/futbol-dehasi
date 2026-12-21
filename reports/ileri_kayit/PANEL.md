# Motor ve oran paneli

[Etkileşimli paneli indir](https://raw.githubusercontent.com/ramazanardic/futbol-dehasi/main/reports/ileri_kayit/panel.html). İndirilen HTML dosyasını tarayıcıda açınca veriler dakikada bir yenilenir.

Son kayıt turu (UTC) 2026-12-21T20:12:19+00:00.
Maç öncesi tahmin 1411, doğrulanmış sonuç 1128.

## Aynı karar penceresinde 1X2 kör testi

Her iki tahmin de maçtan en az 60 dakika önce ve en fazla 5 dakika arayla kaydedilmiş olmalı.
Öğrenen karışım eşit ağırlıkla, Log-Pool Kapanış ile başlar. İkisi de ağırlığı yalnız karar anından önce bilinen sonuçlardan öğrenir. Brier ve log-loss düştükçe olasılık tahmini iyileşir.

| Motor | Maç | İsabet | Brier | Log-loss |
|---|---:|---:|---:|---:|
| Pro | 161 | %57.1 | 0.5695 | 0.9598 |
| Kapanış | 161 | %54.0 | 0.5636 | 0.9541 |
| Öğrenen karışım | 161 | %53.4 | 0.5652 | 0.9554 |
| Log-Pool karışım | 161 | %53.4 | 0.5636 | 0.9538 |

Eşli log-loss farkı (Pro − Kapanış, negatif = Pro iyi): +0.0057, gün kümeli bootstrap 95% aralığı -0.0359 / +0.0298, 161 maç. Sonuç: örneklem küçük (en az 500 eşli maç gerekir): üstünlük iddiası yok.

Eşleşme kapsamı (sonuç bekleyenler dahil): Pro kaydı yok 1138; eşit pencere dışında 104; ilk kapanış kaydı 67; eşzamanlı araştırma kaydı 102.
Eşzamanlı araştırma kaydı varsa ilk Kapanış tahmini değişmez; kıyasta o turda hesaplanan ve Pro ile birlikte arşivlenen Kapanış tahmini kullanılır.

## Aynı karar penceresinde ortak gol pazarları

Yalnız yeni maç önü Pro ve Kapanış kayıtları; eski tahminler sonuçtan geri üretilmez. İkili bir pazarda Alt/Yok, Üst/Var olasılığının tümleyenidir; aynı maç iki kez sayılmaz. Yarı Motoru ayrı ölçülür. Bu tablo bahis getirisi ölçmez.

| Pazar | Maç | Pro doğru/yanlış | Kapanış doğru/yanlış | Log-loss Pro / Kapanış |
|---|---:|---:|---:|---:|
| 1.5 Üst | 89 | 70/19 | 70/19 | 0.5248 / 0.5281 |
| 2.5 Üst | 89 | 53/36 | 55/34 | 0.6795 / 0.6643 |
| 3.5 Üst | 89 | 58/31 | 58/31 | 0.6172 / 0.6222 |
| 4.5 Üst | 89 | 69/20 | 69/20 | 0.5132 / 0.5054 |
| KG Var | 89 | 52/37 | 59/30 | 0.6729 / 0.6510 |
| Ev 1.5 Üst | 89 | 49/40 | 53/36 | 0.6602 / 0.6669 |
| Dep 1.5 Üst | 89 | 61/28 | 60/29 | 0.5975 / 0.5949 |

## Nesine oran hareketleri

Başlama gününe göre son veri bulunan günde, maç öncesi ilk ve son kayıt arasında en çok değişen 10 oran. Son üç günün en büyük değişimleri (gün başına 300) ve iki gözlem saati [panel verisinde](panel.json); ham oranlar `nesine.jsonl` defterinde.

| Gün (TSİ) | Maç | Pazar | İlk | Son | Değişim |
|---|---|---|---:|---:|---:|
| 2026-12-22 | Arnett Gardens – Racing United FC | 2.5 Alt | 1.78 | 2.01 | +12.92% |
| 2026-12-22 | Arnett Gardens – Racing United FC | Ev 1.5 Alt | 1.55 | 1.75 | +12.90% |
| 2026-12-22 | Arnett Gardens – Racing United FC | Hnd(-1) 1 | 3.21 | 2.80 | -12.77% |
| 2026-12-22 | Arnett Gardens – Racing United FC | Ev 1.5 Üst | 1.65 | 1.48 | -10.30% |
| 2026-12-22 | Arnett Gardens – Racing United FC | İY 1.5 Üst | 2.11 | 1.92 | -9.00% |
| 2026-12-22 | Arnett Gardens – Racing United FC | İY KG Var | 3.29 | 3.01 | -8.51% |
| 2026-12-22 | Arnett Gardens – Racing United FC | KG Yok | 1.92 | 2.08 | +8.33% |
| 2026-12-22 | Arnett Gardens – Racing United FC | 2.5 Üst | 1.46 | 1.34 | -8.22% |
| 2026-12-22 | Arnett Gardens – Racing United FC | 2Y KG Var | 2.56 | 2.35 | -8.20% |
| 2026-12-22 | Arnett Gardens – Racing United FC | MS 1 | 1.83 | 1.68 | -8.20% |
