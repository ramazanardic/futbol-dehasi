# Motor ve oran paneli

[Etkileşimli paneli indir](https://raw.githubusercontent.com/ramazanardic/futbol-dehasi/main/reports/ileri_kayit/panel.html). İndirilen HTML dosyasını tarayıcıda açınca veriler dakikada bir yenilenir.

Son kayıt turu (UTC) 2026-12-29T06:35:21+00:00.
Maç öncesi tahmin 1811, doğrulanmış sonuç 1694.

## Aynı karar penceresinde 1X2 kör testi

Her iki tahmin de maçtan en az 60 dakika önce ve en fazla 5 dakika arayla kaydedilmiş olmalı.
Öğrenen karışım eşit ağırlıkla, Log-Pool Kapanış ile başlar. İkisi de ağırlığı yalnız karar anından önce bilinen sonuçlardan öğrenir. Brier ve log-loss düştükçe olasılık tahmini iyileşir.

| Motor | Maç | İsabet | Brier | Log-loss |
|---|---:|---:|---:|---:|
| Pro | 247 | %52.2 | 0.5967 | 0.9972 |
| Kapanış | 247 | %51.0 | 0.5918 | 0.9914 |
| Öğrenen karışım | 247 | %51.4 | 0.5927 | 0.9923 |
| Log-Pool karışım | 247 | %51.4 | 0.5914 | 0.9907 |

Eşli log-loss farkı (Pro − Kapanış, negatif = Pro iyi): +0.0057, gün kümeli bootstrap 95% aralığı -0.0169 / +0.0226, 247 maç. Sonuç: örneklem küçük (en az 500 eşli maç gerekir): üstünlük iddiası yok.

Eşleşme kapsamı (sonuç bekleyenler dahil): Pro kaydı yok 1459; eşit pencere dışında 104; ilk kapanış kaydı 67; eşzamanlı araştırma kaydı 181.
Eşzamanlı araştırma kaydı varsa ilk Kapanış tahmini değişmez; kıyasta o turda hesaplanan ve Pro ile birlikte arşivlenen Kapanış tahmini kullanılır.

## Aynı karar penceresinde ortak gol pazarları

Yalnız yeni maç önü Pro ve Kapanış kayıtları; eski tahminler sonuçtan geri üretilmez. İkili bir pazarda Alt/Yok, Üst/Var olasılığının tümleyenidir; aynı maç iki kez sayılmaz. Yarı Motoru ayrı ölçülür. Bu tablo bahis getirisi ölçmez.

| Pazar | Maç | Pro doğru/yanlış | Kapanış doğru/yanlış | Log-loss Pro / Kapanış |
|---|---:|---:|---:|---:|
| 1.5 Üst | 167 | 133/34 | 133/34 | 0.5152 / 0.5173 |
| 2.5 Üst | 167 | 100/67 | 97/70 | 0.6823 / 0.6775 |
| 3.5 Üst | 167 | 109/58 | 110/57 | 0.6257 / 0.6267 |
| 4.5 Üst | 167 | 134/33 | 134/33 | 0.4834 / 0.4831 |
| KG Var | 167 | 98/69 | 103/64 | 0.6742 / 0.6624 |
| Ev 1.5 Üst | 167 | 96/71 | 98/69 | 0.6620 / 0.6695 |
| Dep 1.5 Üst | 167 | 109/58 | 108/59 | 0.6222 / 0.6260 |

## Nesine oran hareketleri

Başlama gününe göre son veri bulunan günde, maç öncesi ilk ve son kayıt arasında en çok değişen 10 oran. Son üç günün en büyük değişimleri (gün başına 300) ve iki gözlem saati [panel verisinde](panel.json); ham oranlar `nesine.jsonl` defterinde.

| Gün (TSİ) | Maç | Pazar | İlk | Son | Değişim |
|---|---|---|---:|---:|---:|
| 2026-12-29 | Arnett Gardens – Cavalier | Hnd(-1) 1 | 2.92 | 2.73 | -6.51% |
| 2026-12-29 | Arnett Gardens – Cavalier | Ev 1.5 Alt | 1.60 | 1.70 | +6.25% |
| 2026-12-29 | Dubai United FC – Khor Fakkan Club | MS X + 4.5 Üst | 34.00 | 32.00 | -5.88% |
| 2026-12-29 | Arnett Gardens – Cavalier | 2.5 Alt | 1.75 | 1.85 | +5.71% |
| 2026-12-29 | Melbourne Victory – Wellington Phoenix | Skor 3-3 | 47.00 | 44.50 | -5.32% |
| 2026-12-29 | Melbourne Victory – Wellington Phoenix | 6+ Gol | 11.40 | 10.80 | -5.26% |
| 2026-12-29 | Arnett Gardens – Cavalier | Ev 1.5 Üst | 1.60 | 1.52 | -5.00% |
| 2026-12-29 | Melbourne Victory – Wellington Phoenix | Skor 4-2 | 60.00 | 57.00 | -5.00% |
| 2026-12-29 | Arnett Gardens – Cavalier | 2.5 Üst | 1.48 | 1.41 | -4.73% |
| 2026-12-29 | Arnett Gardens – Cavalier | İY 1.5 Üst | 2.14 | 2.04 | -4.67% |
