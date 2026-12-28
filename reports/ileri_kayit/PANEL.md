# Motor ve oran paneli

[Etkileşimli paneli indir](https://raw.githubusercontent.com/ramazanardic/futbol-dehasi/main/reports/ileri_kayit/panel.html). İndirilen HTML dosyasını tarayıcıda açınca veriler dakikada bir yenilenir.

Son kayıt turu (UTC) 2026-12-28T17:18:28+00:00.
Maç öncesi tahmin 1803, doğrulanmış sonuç 1686.

## Aynı karar penceresinde 1X2 kör testi

Her iki tahmin de maçtan en az 60 dakika önce ve en fazla 5 dakika arayla kaydedilmiş olmalı.
Öğrenen karışım eşit ağırlıkla, Log-Pool Kapanış ile başlar. İkisi de ağırlığı yalnız karar anından önce bilinen sonuçlardan öğrenir. Brier ve log-loss düştükçe olasılık tahmini iyileşir.

| Motor | Maç | İsabet | Brier | Log-loss |
|---|---:|---:|---:|---:|
| Pro | 245 | %51.8 | 0.5997 | 1.0014 |
| Kapanış | 245 | %50.6 | 0.5955 | 0.9968 |
| Öğrenen karışım | 245 | %51.0 | 0.5962 | 0.9974 |
| Log-Pool karışım | 245 | %51.0 | 0.5950 | 0.9959 |

Eşli log-loss farkı (Pro − Kapanış, negatif = Pro iyi): +0.0046, gün kümeli bootstrap 95% aralığı -0.0195 / +0.0213, 245 maç. Sonuç: örneklem küçük (en az 500 eşli maç gerekir): üstünlük iddiası yok.

Eşleşme kapsamı (sonuç bekleyenler dahil): Pro kaydı yok 1451; eşit pencere dışında 104; ilk kapanış kaydı 67; eşzamanlı araştırma kaydı 181.
Eşzamanlı araştırma kaydı varsa ilk Kapanış tahmini değişmez; kıyasta o turda hesaplanan ve Pro ile birlikte arşivlenen Kapanış tahmini kullanılır.

## Aynı karar penceresinde ortak gol pazarları

Yalnız yeni maç önü Pro ve Kapanış kayıtları; eski tahminler sonuçtan geri üretilmez. İkili bir pazarda Alt/Yok, Üst/Var olasılığının tümleyenidir; aynı maç iki kez sayılmaz. Yarı Motoru ayrı ölçülür. Bu tablo bahis getirisi ölçmez.

| Pazar | Maç | Pro doğru/yanlış | Kapanış doğru/yanlış | Log-loss Pro / Kapanış |
|---|---:|---:|---:|---:|
| 1.5 Üst | 165 | 131/34 | 131/34 | 0.5184 / 0.5213 |
| 2.5 Üst | 165 | 99/66 | 96/69 | 0.6826 / 0.6793 |
| 3.5 Üst | 165 | 108/57 | 108/57 | 0.6248 / 0.6281 |
| 4.5 Üst | 165 | 132/33 | 132/33 | 0.4870 / 0.4856 |
| KG Var | 165 | 97/68 | 103/62 | 0.6735 / 0.6606 |
| Ev 1.5 Üst | 165 | 94/71 | 96/69 | 0.6655 / 0.6748 |
| Dep 1.5 Üst | 165 | 108/57 | 106/59 | 0.6246 / 0.6293 |

## Nesine oran hareketleri

Başlama gününe göre son veri bulunan günde, maç öncesi ilk ve son kayıt arasında en çok değişen 10 oran. Son üç günün en büyük değişimleri (gün başına 300) ve iki gözlem saati [panel verisinde](panel.json); ham oranlar `nesine.jsonl` defterinde.

| Gün (TSİ) | Maç | Pazar | İlk | Son | Değişim |
|---|---|---|---:|---:|---:|
| 2026-12-29 | Arnett Gardens – Cavalier | MS 2 | 3.26 | 3.06 | -6.13% |
| 2026-12-29 | Arnett Gardens – Cavalier | İY 2 | 3.70 | 3.50 | -5.41% |
| 2026-12-29 | Arnett Gardens – Cavalier | MS 1 | 1.62 | 1.70 | +4.94% |
| 2026-12-29 | Arnett Gardens – Cavalier | 2Y 2 | 3.28 | 3.12 | -4.88% |
| 2026-12-29 | Arnett Gardens – Cavalier | İY 1 | 2.09 | 2.18 | +4.31% |
| 2026-12-29 | Arnett Gardens – Cavalier | 2Y 1 | 1.95 | 2.02 | +3.59% |
| 2026-12-29 | Arnett Gardens – Cavalier | MS X | 3.08 | 3.00 | -2.60% |
| 2026-12-29 | Arnett Gardens – Cavalier | 2.5 Alt | 1.75 | 1.74 | -0.57% |
| 2026-12-29 | Arnett Gardens – Cavalier | İY X | 2.00 | 1.99 | -0.50% |
| 2026-12-29 | Arnett Gardens – Cavalier | 2Y X | 2.33 | 2.32 | -0.43% |
