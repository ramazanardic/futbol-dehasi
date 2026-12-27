# Motor ve oran paneli

[Etkileşimli paneli indir](https://raw.githubusercontent.com/ramazanardic/futbol-dehasi/main/reports/ileri_kayit/panel.html). İndirilen HTML dosyasını tarayıcıda açınca veriler dakikada bir yenilenir.

Son kayıt turu (UTC) 2026-12-27T19:45:29+00:00.
Maç öncesi tahmin 1752, doğrulanmış sonuç 1628.

## Aynı karar penceresinde 1X2 kör testi

Her iki tahmin de maçtan en az 60 dakika önce ve en fazla 5 dakika arayla kaydedilmiş olmalı.
Öğrenen karışım eşit ağırlıkla, Log-Pool Kapanış ile başlar. İkisi de ağırlığı yalnız karar anından önce bilinen sonuçlardan öğrenir. Brier ve log-loss düştükçe olasılık tahmini iyileşir.

| Motor | Maç | İsabet | Brier | Log-loss |
|---|---:|---:|---:|---:|
| Pro | 237 | %52.3 | 0.5996 | 1.0015 |
| Kapanış | 237 | %50.6 | 0.5950 | 0.9966 |
| Öğrenen karışım | 237 | %51.1 | 0.5958 | 0.9973 |
| Log-Pool karışım | 237 | %51.1 | 0.5946 | 0.9957 |

Eşli log-loss farkı (Pro − Kapanış, negatif = Pro iyi): +0.0049, gün kümeli bootstrap 95% aralığı -0.0223 / +0.0220, 237 maç. Sonuç: örneklem küçük (en az 500 eşli maç gerekir): üstünlük iddiası yok.

Eşleşme kapsamı (sonuç bekleyenler dahil): Pro kaydı yok 1407; eşit pencere dışında 104; ilk kapanış kaydı 67; eşzamanlı araştırma kaydı 174.
Eşzamanlı araştırma kaydı varsa ilk Kapanış tahmini değişmez; kıyasta o turda hesaplanan ve Pro ile birlikte arşivlenen Kapanış tahmini kullanılır.

## Aynı karar penceresinde ortak gol pazarları

Yalnız yeni maç önü Pro ve Kapanış kayıtları; eski tahminler sonuçtan geri üretilmez. İkili bir pazarda Alt/Yok, Üst/Var olasılığının tümleyenidir; aynı maç iki kez sayılmaz. Yarı Motoru ayrı ölçülür. Bu tablo bahis getirisi ölçmez.

| Pazar | Maç | Pro doğru/yanlış | Kapanış doğru/yanlış | Log-loss Pro / Kapanış |
|---|---:|---:|---:|---:|
| 1.5 Üst | 157 | 123/34 | 123/34 | 0.5322 / 0.5366 |
| 2.5 Üst | 157 | 92/65 | 91/66 | 0.6850 / 0.6809 |
| 3.5 Üst | 157 | 102/55 | 102/55 | 0.6237 / 0.6253 |
| 4.5 Üst | 157 | 126/31 | 126/31 | 0.4776 / 0.4753 |
| KG Var | 157 | 90/67 | 96/61 | 0.6764 / 0.6640 |
| Ev 1.5 Üst | 157 | 90/67 | 92/65 | 0.6666 / 0.6768 |
| Dep 1.5 Üst | 157 | 104/53 | 101/56 | 0.6214 / 0.6257 |

## Nesine oran hareketleri

Başlama gününe göre son veri bulunan günde, maç öncesi ilk ve son kayıt arasında en çok değişen 10 oran. Son üç günün en büyük değişimleri (gün başına 300) ve iki gözlem saati [panel verisinde](panel.json); ham oranlar `nesine.jsonl` defterinde.

| Gün (TSİ) | Maç | Pazar | İlk | Son | Değişim |
|---|---|---|---:|---:|---:|
| 2026-12-27 | Al-Gharafa SC – Al-Ahli | MS 1 | 4.84 | 8.28 | +71.07% |
| 2026-12-27 | Melbourne City FC – Auckland FC | Skor 0-3 | 41.00 | 68.00 | +65.85% |
| 2026-12-27 | Al-Gharafa SC – Al-Ahli | 2Y 1 | 4.41 | 7.01 | +58.96% |
| 2026-12-27 | Melbourne City FC – Auckland FC | Skor 1-4 | 86.00 | 130.00 | +51.16% |
| 2026-12-27 | Pyramids FC – Zamalek | MS 2 + 3.5 Üst | 17.90 | 27.00 | +50.84% |
| 2026-12-27 | Sampdoria – Verona | Skor 0-4 | 70.00 | 105.00 | +50.00% |
| 2026-12-27 | Melbourne City FC – Auckland FC | Skor 5-0 | 115.00 | 65.00 | -43.48% |
| 2026-12-27 | Al-Gharafa SC – Al-Ahli | İY 1 | 4.79 | 6.87 | +43.42% |
| 2026-12-27 | Melbourne City FC – Auckland FC | Skor 1-3 | 25.50 | 36.50 | +43.14% |
| 2026-12-27 | Melbourne City FC – Auckland FC | Skor 0-2 | 16.25 | 23.15 | +42.46% |
