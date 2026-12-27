# Motor ve oran paneli

[Etkileşimli paneli indir](https://raw.githubusercontent.com/ramazanardic/futbol-dehasi/main/reports/ileri_kayit/panel.html). İndirilen HTML dosyasını tarayıcıda açınca veriler dakikada bir yenilenir.

Son kayıt turu (UTC) 2026-12-27T17:45:18+00:00.
Maç öncesi tahmin 1752, doğrulanmış sonuç 1621.

## Aynı karar penceresinde 1X2 kör testi

Her iki tahmin de maçtan en az 60 dakika önce ve en fazla 5 dakika arayla kaydedilmiş olmalı.
Öğrenen karışım eşit ağırlıkla, Log-Pool Kapanış ile başlar. İkisi de ağırlığı yalnız karar anından önce bilinen sonuçlardan öğrenir. Brier ve log-loss düştükçe olasılık tahmini iyileşir.

| Motor | Maç | İsabet | Brier | Log-loss |
|---|---:|---:|---:|---:|
| Pro | 235 | %52.3 | 0.6009 | 1.0034 |
| Kapanış | 235 | %50.6 | 0.5957 | 0.9975 |
| Öğrenen karışım | 235 | %51.1 | 0.5966 | 0.9984 |
| Log-Pool karışım | 235 | %51.1 | 0.5954 | 0.9968 |

Eşli log-loss farkı (Pro − Kapanış, negatif = Pro iyi): +0.0059, gün kümeli bootstrap 95% aralığı -0.0204 / +0.0231, 235 maç. Sonuç: örneklem küçük (en az 500 eşli maç gerekir): üstünlük iddiası yok.

Eşleşme kapsamı (sonuç bekleyenler dahil): Pro kaydı yok 1407; eşit pencere dışında 104; ilk kapanış kaydı 67; eşzamanlı araştırma kaydı 174.
Eşzamanlı araştırma kaydı varsa ilk Kapanış tahmini değişmez; kıyasta o turda hesaplanan ve Pro ile birlikte arşivlenen Kapanış tahmini kullanılır.

## Aynı karar penceresinde ortak gol pazarları

Yalnız yeni maç önü Pro ve Kapanış kayıtları; eski tahminler sonuçtan geri üretilmez. İkili bir pazarda Alt/Yok, Üst/Var olasılığının tümleyenidir; aynı maç iki kez sayılmaz. Yarı Motoru ayrı ölçülür. Bu tablo bahis getirisi ölçmez.

| Pazar | Maç | Pro doğru/yanlış | Kapanış doğru/yanlış | Log-loss Pro / Kapanış |
|---|---:|---:|---:|---:|
| 1.5 Üst | 155 | 121/34 | 121/34 | 0.5357 / 0.5404 |
| 2.5 Üst | 155 | 91/64 | 90/65 | 0.6851 / 0.6810 |
| 3.5 Üst | 155 | 100/55 | 100/55 | 0.6269 / 0.6284 |
| 4.5 Üst | 155 | 124/31 | 124/31 | 0.4816 / 0.4792 |
| KG Var | 155 | 90/65 | 96/59 | 0.6749 / 0.6618 |
| Ev 1.5 Üst | 155 | 89/66 | 91/64 | 0.6656 / 0.6752 |
| Dep 1.5 Üst | 155 | 102/53 | 99/56 | 0.6241 / 0.6279 |

## Nesine oran hareketleri

Başlama gününe göre son veri bulunan günde, maç öncesi ilk ve son kayıt arasında en çok değişen 10 oran. Son üç günün en büyük değişimleri (gün başına 300) ve iki gözlem saati [panel verisinde](panel.json); ham oranlar `nesine.jsonl` defterinde.

| Gün (TSİ) | Maç | Pazar | İlk | Son | Değişim |
|---|---|---|---:|---:|---:|
| 2026-12-27 | Al-Gharafa SC – Al-Ahli | MS 1 | 4.84 | 8.28 | +71.07% |
| 2026-12-27 | Melbourne City FC – Auckland FC | Skor 0-3 | 41.00 | 68.00 | +65.85% |
| 2026-12-27 | Al-Gharafa SC – Al-Ahli | 2Y 1 | 4.41 | 7.01 | +58.96% |
| 2026-12-27 | Melbourne City FC – Auckland FC | Skor 1-4 | 86.00 | 130.00 | +51.16% |
| 2026-12-27 | Pyramids FC – Zamalek | MS 2 + 3.5 Üst | 17.90 | 27.00 | +50.84% |
| 2026-12-27 | Melbourne City FC – Auckland FC | Skor 5-0 | 115.00 | 65.00 | -43.48% |
| 2026-12-27 | Al-Gharafa SC – Al-Ahli | İY 1 | 4.79 | 6.87 | +43.42% |
| 2026-12-27 | Melbourne City FC – Auckland FC | Skor 1-3 | 25.50 | 36.50 | +43.14% |
| 2026-12-27 | Melbourne City FC – Auckland FC | Skor 0-2 | 16.25 | 23.15 | +42.46% |
| 2026-12-27 | Melbourne City FC – Auckland FC | MS 2 + 3.5 Üst | 10.55 | 14.80 | +40.28% |
