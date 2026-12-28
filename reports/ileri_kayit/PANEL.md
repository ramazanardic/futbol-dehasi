# Motor ve oran paneli

[Etkileşimli paneli indir](https://raw.githubusercontent.com/ramazanardic/futbol-dehasi/main/reports/ileri_kayit/panel.html). İndirilen HTML dosyasını tarayıcıda açınca veriler dakikada bir yenilenir.

Son kayıt turu (UTC) 2026-12-28T16:48:29+00:00.
Maç öncesi tahmin 1803, doğrulanmış sonuç 1652.

## Aynı karar penceresinde 1X2 kör testi

Her iki tahmin de maçtan en az 60 dakika önce ve en fazla 5 dakika arayla kaydedilmiş olmalı.
Öğrenen karışım eşit ağırlıkla, Log-Pool Kapanış ile başlar. İkisi de ağırlığı yalnız karar anından önce bilinen sonuçlardan öğrenir. Brier ve log-loss düştükçe olasılık tahmini iyileşir.

| Motor | Maç | İsabet | Brier | Log-loss |
|---|---:|---:|---:|---:|
| Pro | 240 | %51.7 | 0.6021 | 1.0048 |
| Kapanış | 240 | %50.4 | 0.5980 | 1.0003 |
| Öğrenen karışım | 240 | %50.8 | 0.5987 | 1.0008 |
| Log-Pool karışım | 240 | %50.8 | 0.5975 | 0.9993 |

Eşli log-loss farkı (Pro − Kapanış, negatif = Pro iyi): +0.0045, gün kümeli bootstrap 95% aralığı -0.0223 / +0.0209, 240 maç. Sonuç: örneklem küçük (en az 500 eşli maç gerekir): üstünlük iddiası yok.

Eşleşme kapsamı (sonuç bekleyenler dahil): Pro kaydı yok 1451; eşit pencere dışında 104; ilk kapanış kaydı 67; eşzamanlı araştırma kaydı 181.
Eşzamanlı araştırma kaydı varsa ilk Kapanış tahmini değişmez; kıyasta o turda hesaplanan ve Pro ile birlikte arşivlenen Kapanış tahmini kullanılır.

## Aynı karar penceresinde ortak gol pazarları

Yalnız yeni maç önü Pro ve Kapanış kayıtları; eski tahminler sonuçtan geri üretilmez. İkili bir pazarda Alt/Yok, Üst/Var olasılığının tümleyenidir; aynı maç iki kez sayılmaz. Yarı Motoru ayrı ölçülür. Bu tablo bahis getirisi ölçmez.

| Pazar | Maç | Pro doğru/yanlış | Kapanış doğru/yanlış | Log-loss Pro / Kapanış |
|---|---:|---:|---:|---:|
| 1.5 Üst | 160 | 126/34 | 126/34 | 0.5269 / 0.5315 |
| 2.5 Üst | 160 | 94/66 | 92/68 | 0.6859 / 0.6830 |
| 3.5 Üst | 160 | 104/56 | 104/56 | 0.6256 / 0.6276 |
| 4.5 Üst | 160 | 128/32 | 128/32 | 0.4844 / 0.4829 |
| KG Var | 160 | 93/67 | 99/61 | 0.6747 / 0.6631 |
| Ev 1.5 Üst | 160 | 91/69 | 93/67 | 0.6682 / 0.6788 |
| Dep 1.5 Üst | 160 | 105/55 | 102/58 | 0.6260 / 0.6307 |

## Nesine oran hareketleri

Başlama gününe göre son veri bulunan günde, maç öncesi ilk ve son kayıt arasında en çok değişen 10 oran. Son üç günün en büyük değişimleri (gün başına 300) ve iki gözlem saati [panel verisinde](panel.json); ham oranlar `nesine.jsonl` defterinde.

| Gün (TSİ) | Maç | Pazar | İlk | Son | Değişim |
|---|---|---|---:|---:|---:|
| 2026-12-28 | Al Shahaniya – Al-Mesaimeer | 2Y 2 | 5.35 | 9.35 | +74.77% |
| 2026-12-28 | Al-Arabi Doha – Lusail | MS 2 | 3.03 | 5.14 | +69.64% |
| 2026-12-28 | Al-Arabi Doha – Lusail | 2Y 2 | 3.06 | 4.55 | +48.69% |
| 2026-12-28 | Al-Arabi Doha – Lusail | İY 2 | 3.34 | 4.96 | +48.50% |
| 2026-12-28 | Hornchurch FC – Boreham Wood FC | Skor 3-0 | 64.00 | 86.00 | +34.38% |
| 2026-12-28 | Al Shahaniya – Al-Mesaimeer | 2.5 Alt | 2.40 | 3.21 | +33.75% |
| 2026-12-28 | Hornchurch FC – Boreham Wood FC | Skor 0-6 | 130.00 | 90.00 | -30.77% |
| 2026-12-28 | Al Shahaniya – Al-Mesaimeer | 2Y X | 2.86 | 3.66 | +27.97% |
| 2026-12-28 | Hornchurch FC – Boreham Wood FC | Skor 3-1 | 31.50 | 40.00 | +26.98% |
| 2026-12-28 | Carlisle United FC – Hartlepool United FC | MS 2 + 4.5 Üst | 30.50 | 22.30 | -26.89% |
