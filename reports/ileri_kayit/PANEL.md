# Motor ve oran paneli

[Etkileşimli paneli indir](https://raw.githubusercontent.com/ramazanardic/futbol-dehasi/main/reports/ileri_kayit/panel.html). İndirilen HTML dosyasını tarayıcıda açınca veriler dakikada bir yenilenir.

Son kayıt turu (UTC) 2026-12-27T16:45:26+00:00.
Maç öncesi tahmin 1752, doğrulanmış sonuç 1617.

## Aynı karar penceresinde 1X2 kör testi

Her iki tahmin de maçtan en az 60 dakika önce ve en fazla 5 dakika arayla kaydedilmiş olmalı.
Öğrenen karışım eşit ağırlıkla, Log-Pool Kapanış ile başlar. İkisi de ağırlığı yalnız karar anından önce bilinen sonuçlardan öğrenir. Brier ve log-loss düştükçe olasılık tahmini iyileşir.

| Motor | Maç | İsabet | Brier | Log-loss |
|---|---:|---:|---:|---:|
| Pro | 233 | %52.4 | 0.5998 | 1.0016 |
| Kapanış | 233 | %50.6 | 0.5936 | 0.9938 |
| Öğrenen karışım | 233 | %51.1 | 0.5947 | 0.9951 |
| Log-Pool karışım | 233 | %51.1 | 0.5934 | 0.9935 |

Eşli log-loss farkı (Pro − Kapanış, negatif = Pro iyi): +0.0078, gün kümeli bootstrap 95% aralığı -0.0166 / +0.0262, 233 maç. Sonuç: örneklem küçük (en az 500 eşli maç gerekir): üstünlük iddiası yok.

Eşleşme kapsamı (sonuç bekleyenler dahil): Pro kaydı yok 1407; eşit pencere dışında 104; ilk kapanış kaydı 67; eşzamanlı araştırma kaydı 174.
Eşzamanlı araştırma kaydı varsa ilk Kapanış tahmini değişmez; kıyasta o turda hesaplanan ve Pro ile birlikte arşivlenen Kapanış tahmini kullanılır.

## Aynı karar penceresinde ortak gol pazarları

Yalnız yeni maç önü Pro ve Kapanış kayıtları; eski tahminler sonuçtan geri üretilmez. İkili bir pazarda Alt/Yok, Üst/Var olasılığının tümleyenidir; aynı maç iki kez sayılmaz. Yarı Motoru ayrı ölçülür. Bu tablo bahis getirisi ölçmez.

| Pazar | Maç | Pro doğru/yanlış | Kapanış doğru/yanlış | Log-loss Pro / Kapanış |
|---|---:|---:|---:|---:|
| 1.5 Üst | 153 | 120/33 | 120/33 | 0.5308 / 0.5319 |
| 2.5 Üst | 153 | 91/62 | 90/63 | 0.6843 / 0.6772 |
| 3.5 Üst | 153 | 99/54 | 99/54 | 0.6236 / 0.6231 |
| 4.5 Üst | 153 | 122/31 | 122/31 | 0.4860 / 0.4826 |
| KG Var | 153 | 90/63 | 96/57 | 0.6738 / 0.6603 |
| Ev 1.5 Üst | 153 | 89/64 | 91/62 | 0.6636 / 0.6704 |
| Dep 1.5 Üst | 153 | 100/53 | 97/56 | 0.6281 / 0.6324 |

## Nesine oran hareketleri

Başlama gününe göre son veri bulunan günde, maç öncesi ilk ve son kayıt arasında en çok değişen 10 oran. Son üç günün en büyük değişimleri (gün başına 300) ve iki gözlem saati [panel verisinde](panel.json); ham oranlar `nesine.jsonl` defterinde.

| Gün (TSİ) | Maç | Pazar | İlk | Son | Değişim |
|---|---|---|---:|---:|---:|
| 2026-12-27 | Al-Gharafa SC – Al-Ahli | MS 1 | 4.84 | 8.28 | +71.07% |
| 2026-12-27 | Melbourne City FC – Auckland FC | Skor 0-3 | 41.00 | 68.00 | +65.85% |
| 2026-12-27 | Al-Gharafa SC – Al-Ahli | 2Y 1 | 4.41 | 7.01 | +58.96% |
| 2026-12-27 | Melbourne City FC – Auckland FC | Skor 1-4 | 86.00 | 130.00 | +51.16% |
| 2026-12-27 | Pyramids FC – Zamalek | MS 2 + 3.5 Üst | 17.90 | 26.00 | +45.25% |
| 2026-12-27 | Melbourne City FC – Auckland FC | Skor 5-0 | 115.00 | 65.00 | -43.48% |
| 2026-12-27 | Al-Gharafa SC – Al-Ahli | İY 1 | 4.79 | 6.87 | +43.42% |
| 2026-12-27 | Melbourne City FC – Auckland FC | Skor 1-3 | 25.50 | 36.50 | +43.14% |
| 2026-12-27 | Melbourne City FC – Auckland FC | Skor 0-2 | 16.25 | 23.15 | +42.46% |
| 2026-12-27 | Melbourne City FC – Auckland FC | MS 2 + 3.5 Üst | 10.55 | 14.80 | +40.28% |
