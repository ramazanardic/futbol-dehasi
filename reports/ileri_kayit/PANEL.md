# Motor ve oran paneli

[Etkileşimli paneli indir](https://raw.githubusercontent.com/ramazanardic/futbol-dehasi/main/reports/ileri_kayit/panel.html). İndirilen HTML dosyasını tarayıcıda açınca veriler dakikada bir yenilenir.

Son kayıt turu (UTC) 2026-12-27T19:13:47+00:00.
Maç öncesi tahmin 1752, doğrulanmış sonuç 1627.

## Aynı karar penceresinde 1X2 kör testi

Her iki tahmin de maçtan en az 60 dakika önce ve en fazla 5 dakika arayla kaydedilmiş olmalı.
Öğrenen karışım eşit ağırlıkla, Log-Pool Kapanış ile başlar. İkisi de ağırlığı yalnız karar anından önce bilinen sonuçlardan öğrenir. Brier ve log-loss düştükçe olasılık tahmini iyileşir.

| Motor | Maç | İsabet | Brier | Log-loss |
|---|---:|---:|---:|---:|
| Pro | 236 | %52.1 | 0.6010 | 1.0035 |
| Kapanış | 236 | %50.4 | 0.5965 | 0.9986 |
| Öğrenen karışım | 236 | %50.8 | 0.5973 | 0.9993 |
| Log-Pool karışım | 236 | %50.8 | 0.5960 | 0.9977 |

Eşli log-loss farkı (Pro − Kapanış, negatif = Pro iyi): +0.0049, gün kümeli bootstrap 95% aralığı -0.0226 / +0.0220, 236 maç. Sonuç: örneklem küçük (en az 500 eşli maç gerekir): üstünlük iddiası yok.

Eşleşme kapsamı (sonuç bekleyenler dahil): Pro kaydı yok 1407; eşit pencere dışında 104; ilk kapanış kaydı 67; eşzamanlı araştırma kaydı 174.
Eşzamanlı araştırma kaydı varsa ilk Kapanış tahmini değişmez; kıyasta o turda hesaplanan ve Pro ile birlikte arşivlenen Kapanış tahmini kullanılır.

## Aynı karar penceresinde ortak gol pazarları

Yalnız yeni maç önü Pro ve Kapanış kayıtları; eski tahminler sonuçtan geri üretilmez. İkili bir pazarda Alt/Yok, Üst/Var olasılığının tümleyenidir; aynı maç iki kez sayılmaz. Yarı Motoru ayrı ölçülür. Bu tablo bahis getirisi ölçmez.

| Pazar | Maç | Pro doğru/yanlış | Kapanış doğru/yanlış | Log-loss Pro / Kapanış |
|---|---:|---:|---:|---:|
| 1.5 Üst | 156 | 122/34 | 122/34 | 0.5340 / 0.5386 |
| 2.5 Üst | 156 | 91/65 | 90/66 | 0.6855 / 0.6815 |
| 3.5 Üst | 156 | 101/55 | 101/55 | 0.6252 / 0.6268 |
| 4.5 Üst | 156 | 125/31 | 125/31 | 0.4795 / 0.4772 |
| KG Var | 156 | 90/66 | 96/60 | 0.6757 / 0.6632 |
| Ev 1.5 Üst | 156 | 89/67 | 91/65 | 0.6672 / 0.6776 |
| Dep 1.5 Üst | 156 | 103/53 | 100/56 | 0.6235 / 0.6279 |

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
