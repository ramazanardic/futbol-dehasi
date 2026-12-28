# Motor ve oran paneli

[Etkileşimli paneli indir](https://raw.githubusercontent.com/ramazanardic/futbol-dehasi/main/reports/ileri_kayit/panel.html). İndirilen HTML dosyasını tarayıcıda açınca veriler dakikada bir yenilenir.

Son kayıt turu (UTC) 2026-12-28T06:16:57+00:00.
Maç öncesi tahmin 1761, doğrulanmış sonuç 1643.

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

Eşleşme kapsamı (sonuç bekleyenler dahil): Pro kaydı yok 1416; eşit pencere dışında 104; ilk kapanış kaydı 67; eşzamanlı araştırma kaydı 174.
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
| 2026-12-28 | Sydney FC – Macarthur FC | Skor 5-0 | 86.00 | 64.00 | -25.58% |
| 2026-12-28 | Sydney FC – Macarthur FC | Skor 5-1 | 75.00 | 57.00 | -24.00% |
| 2026-12-28 | Sydney FC – Macarthur FC | Skor 0-3 | 49.00 | 60.00 | +22.45% |
| 2026-12-28 | Sydney FC – Macarthur FC | Skor 4-0 | 31.00 | 24.85 | -19.84% |
| 2026-12-28 | Sydney FC – Macarthur FC | Skor 0-2 | 18.95 | 22.70 | +19.79% |
| 2026-12-28 | Sydney FC – Macarthur FC | Skor 4-1 | 27.00 | 21.85 | -19.07% |
| 2026-12-28 | Sydney FC – Macarthur FC | MS 2 + KG Yok | 6.95 | 8.27 | +18.99% |
| 2026-12-28 | Sydney FC – Macarthur FC | MS 1 + 4.5 Üst | 7.23 | 5.88 | -18.67% |
| 2026-12-28 | Sydney FC – Macarthur FC | MS 2 + 2.5 Alt | 8.27 | 9.78 | +18.26% |
| 2026-12-28 | Sydney FC – Macarthur FC | Skor 0-1 | 11.00 | 12.95 | +17.73% |
