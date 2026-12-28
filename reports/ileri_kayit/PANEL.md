# Motor ve oran paneli

[Etkileşimli paneli indir](https://raw.githubusercontent.com/ramazanardic/futbol-dehasi/main/reports/ileri_kayit/panel.html). İndirilen HTML dosyasını tarayıcıda açınca veriler dakikada bir yenilenir.

Son kayıt turu (UTC) 2026-12-28T20:04:12+00:00.
Maç öncesi tahmin 1803, doğrulanmış sonuç 1690.

## Aynı karar penceresinde 1X2 kör testi

Her iki tahmin de maçtan en az 60 dakika önce ve en fazla 5 dakika arayla kaydedilmiş olmalı.
Öğrenen karışım eşit ağırlıkla, Log-Pool Kapanış ile başlar. İkisi de ağırlığı yalnız karar anından önce bilinen sonuçlardan öğrenir. Brier ve log-loss düştükçe olasılık tahmini iyileşir.

| Motor | Maç | İsabet | Brier | Log-loss |
|---|---:|---:|---:|---:|
| Pro | 246 | %52.0 | 0.5987 | 1.0001 |
| Kapanış | 246 | %50.8 | 0.5942 | 0.9950 |
| Öğrenen karışım | 246 | %51.2 | 0.5949 | 0.9957 |
| Log-Pool karışım | 246 | %51.2 | 0.5937 | 0.9942 |

Eşli log-loss farkı (Pro − Kapanış, negatif = Pro iyi): +0.0051, gün kümeli bootstrap 95% aralığı -0.0187 / +0.0219, 246 maç. Sonuç: örneklem küçük (en az 500 eşli maç gerekir): üstünlük iddiası yok.

Eşleşme kapsamı (sonuç bekleyenler dahil): Pro kaydı yok 1451; eşit pencere dışında 104; ilk kapanış kaydı 67; eşzamanlı araştırma kaydı 181.
Eşzamanlı araştırma kaydı varsa ilk Kapanış tahmini değişmez; kıyasta o turda hesaplanan ve Pro ile birlikte arşivlenen Kapanış tahmini kullanılır.

## Aynı karar penceresinde ortak gol pazarları

Yalnız yeni maç önü Pro ve Kapanış kayıtları; eski tahminler sonuçtan geri üretilmez. İkili bir pazarda Alt/Yok, Üst/Var olasılığının tümleyenidir; aynı maç iki kez sayılmaz. Yarı Motoru ayrı ölçülür. Bu tablo bahis getirisi ölçmez.

| Pazar | Maç | Pro doğru/yanlış | Kapanış doğru/yanlış | Log-loss Pro / Kapanış |
|---|---:|---:|---:|---:|
| 1.5 Üst | 166 | 132/34 | 132/34 | 0.5170 / 0.5197 |
| 2.5 Üst | 166 | 99/67 | 96/70 | 0.6829 / 0.6797 |
| 3.5 Üst | 166 | 109/57 | 109/57 | 0.6232 / 0.6265 |
| 4.5 Üst | 166 | 133/33 | 133/33 | 0.4850 / 0.4837 |
| KG Var | 166 | 97/69 | 103/63 | 0.6741 / 0.6611 |
| Ev 1.5 Üst | 166 | 95/71 | 97/69 | 0.6636 / 0.6724 |
| Dep 1.5 Üst | 166 | 108/58 | 107/59 | 0.6250 / 0.6291 |

## Nesine oran hareketleri

Başlama gününe göre son veri bulunan günde, maç öncesi ilk ve son kayıt arasında en çok değişen 10 oran. Son üç günün en büyük değişimleri (gün başına 300) ve iki gözlem saati [panel verisinde](panel.json); ham oranlar `nesine.jsonl` defterinde.

| Gün (TSİ) | Maç | Pazar | İlk | Son | Değişim |
|---|---|---|---:|---:|---:|
| 2026-12-29 | Arnett Gardens – Cavalier | Hnd(-1) 1 | 2.92 | 2.82 | -3.42% |
| 2026-12-29 | Arnett Gardens – Cavalier | MS 2 | 3.26 | 3.17 | -2.76% |
| 2026-12-29 | Arnett Gardens – Cavalier | ÇŞ X2 | 1.47 | 1.51 | +2.72% |
| 2026-12-29 | Arnett Gardens – Cavalier | İY 2 | 3.70 | 3.60 | -2.70% |
| 2026-12-29 | Arnett Gardens – Cavalier | Dep 1.5 Üst | 2.32 | 2.38 | +2.59% |
| 2026-12-29 | Arnett Gardens – Cavalier | MS 1 | 1.62 | 1.66 | +2.47% |
| 2026-12-29 | Arnett Gardens – Cavalier | İY 1 | 2.09 | 2.14 | +2.39% |
| 2026-12-29 | Arnett Gardens – Cavalier | 2Y 2 | 3.28 | 3.21 | -2.13% |
| 2026-12-29 | Arnett Gardens – Cavalier | Hnd(-1) 2 | 1.50 | 1.53 | +2.00% |
| 2026-12-29 | Arnett Gardens – Cavalier | Ev 1.5 Alt | 1.60 | 1.63 | +1.87% |
