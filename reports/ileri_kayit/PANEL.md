# Motor ve oran paneli

[Etkileşimli paneli indir](https://raw.githubusercontent.com/ramazanardic/futbol-dehasi/main/reports/ileri_kayit/panel.html). İndirilen HTML dosyasını tarayıcıda açınca veriler dakikada bir yenilenir.

Son kayıt turu (UTC) 2026-12-29T21:38:44+00:00.
Maç öncesi tahmin 1879, doğrulanmış sonuç 1745.

## Aynı karar penceresinde 1X2 kör testi

Her iki tahmin de maçtan en az 60 dakika önce ve en fazla 5 dakika arayla kaydedilmiş olmalı.
Öğrenen karışım eşit ağırlıkla, Log-Pool Kapanış ile başlar. İkisi de ağırlığı yalnız karar anından önce bilinen sonuçlardan öğrenir. Brier ve log-loss düştükçe olasılık tahmini iyileşir.

| Motor | Maç | İsabet | Brier | Log-loss |
|---|---:|---:|---:|---:|
| Pro | 258 | %51.9 | 0.5982 | 0.9996 |
| Kapanış | 258 | %50.4 | 0.5944 | 0.9948 |
| Öğrenen karışım | 258 | %50.8 | 0.5949 | 0.9955 |
| Log-Pool karışım | 258 | %50.8 | 0.5937 | 0.9939 |

Eşli log-loss farkı (Pro − Kapanış, negatif = Pro iyi): +0.0048, gün kümeli bootstrap 95% aralığı -0.0167 / +0.0203, 258 maç. Sonuç: örneklem küçük (en az 500 eşli maç gerekir): üstünlük iddiası yok.

Eşleşme kapsamı (sonuç bekleyenler dahil): Pro kaydı yok 1503; eşit pencere dışında 105; ilk kapanış kaydı 67; eşzamanlı araştırma kaydı 204.
Eşzamanlı araştırma kaydı varsa ilk Kapanış tahmini değişmez; kıyasta o turda hesaplanan ve Pro ile birlikte arşivlenen Kapanış tahmini kullanılır.

## Aynı karar penceresinde ortak gol pazarları

Yalnız yeni maç önü Pro ve Kapanış kayıtları; eski tahminler sonuçtan geri üretilmez. İkili bir pazarda Alt/Yok, Üst/Var olasılığının tümleyenidir; aynı maç iki kez sayılmaz. Yarı Motoru ayrı ölçülür. Bu tablo bahis getirisi ölçmez.

| Pazar | Maç | Pro doğru/yanlış | Kapanış doğru/yanlış | Log-loss Pro / Kapanış |
|---|---:|---:|---:|---:|
| 1.5 Üst | 178 | 142/36 | 142/36 | 0.5151 / 0.5169 |
| 2.5 Üst | 178 | 104/74 | 101/77 | 0.6841 / 0.6803 |
| 3.5 Üst | 178 | 116/62 | 117/61 | 0.6278 / 0.6303 |
| 4.5 Üst | 178 | 144/34 | 144/34 | 0.4699 / 0.4705 |
| KG Var | 178 | 105/73 | 109/69 | 0.6742 / 0.6632 |
| Ev 1.5 Üst | 178 | 103/75 | 104/74 | 0.6598 / 0.6677 |
| Dep 1.5 Üst | 178 | 115/63 | 113/65 | 0.6261 / 0.6329 |

## Nesine oran hareketleri

Başlama gününe göre son veri bulunan günde, maç öncesi ilk ve son kayıt arasında en çok değişen 10 oran. Son üç günün en büyük değişimleri (gün başına 300) ve iki gözlem saati [panel verisinde](panel.json); ham oranlar `nesine.jsonl` defterinde.

| Gün (TSİ) | Maç | Pazar | İlk | Son | Değişim |
|---|---|---|---:|---:|---:|
| 2026-12-29 | Wycombe – Stevenage | Skor 0-3 | 40.50 | 64.00 | +58.02% |
| 2026-12-29 | Swansea – QPR | Skor 1-4 | 68.00 | 105.00 | +54.41% |
| 2026-12-29 | West Brom – Preston | 6+ Gol | 10.55 | 16.20 | +53.55% |
| 2026-12-29 | West Brom – Preston | Skor 3-3 | 86.00 | 130.00 | +51.16% |
| 2026-12-29 | Sharjah FC – Al-Nasr Dubai CSC | MS 2 + 3.5 Üst | 8.58 | 12.95 | +50.93% |
| 2026-12-29 | Tala'ea El Gaish SC – Ceramica Cleopatra Club | MS 1 + 3.5 Üst | 17.25 | 25.50 | +47.83% |
| 2026-12-29 | Wycombe – Stevenage | MS 2 + 3.5 Üst | 12.10 | 17.85 | +47.52% |
| 2026-12-29 | Swansea – QPR | Skor 2-4 | 78.00 | 115.00 | +47.44% |
| 2026-12-29 | Wycombe – Stevenage | Skor 1-3 | 25.50 | 37.50 | +47.06% |
| 2026-12-29 | Wycombe – Stevenage | MS 2 + 4.5 Üst | 20.55 | 30.00 | +45.99% |
