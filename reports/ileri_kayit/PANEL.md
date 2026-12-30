# Motor ve oran paneli

[Etkileşimli paneli indir](https://raw.githubusercontent.com/ramazanardic/futbol-dehasi/main/reports/ileri_kayit/panel.html). İndirilen HTML dosyasını tarayıcıda açınca veriler dakikada bir yenilenir.

Son kayıt turu (UTC) 2026-12-30T12:24:25+00:00.
Maç öncesi tahmin 1930, doğrulanmış sonuç 1769.

## Aynı karar penceresinde 1X2 kör testi

Her iki tahmin de maçtan en az 60 dakika önce ve en fazla 5 dakika arayla kaydedilmiş olmalı.
Öğrenen karışım eşit ağırlıkla, Log-Pool Kapanış ile başlar. İkisi de ağırlığı yalnız karar anından önce bilinen sonuçlardan öğrenir. Brier ve log-loss düştükçe olasılık tahmini iyileşir.

| Motor | Maç | İsabet | Brier | Log-loss |
|---|---:|---:|---:|---:|
| Pro | 270 | %52.2 | 0.5992 | 1.0012 |
| Kapanış | 270 | %50.4 | 0.5947 | 0.9954 |
| Öğrenen karışım | 270 | %51.1 | 0.5954 | 0.9962 |
| Log-Pool karışım | 270 | %51.1 | 0.5942 | 0.9947 |

Eşli log-loss farkı (Pro − Kapanış, negatif = Pro iyi): +0.0058, gün kümeli bootstrap 95% aralığı -0.0150 / +0.0205, 270 maç. Sonuç: örneklem küçük (en az 500 eşli maç gerekir): üstünlük iddiası yok.

Eşleşme kapsamı (sonuç bekleyenler dahil): Pro kaydı yok 1541; eşit pencere dışında 105; ilk kapanış kaydı 67; eşzamanlı araştırma kaydı 217.
Eşzamanlı araştırma kaydı varsa ilk Kapanış tahmini değişmez; kıyasta o turda hesaplanan ve Pro ile birlikte arşivlenen Kapanış tahmini kullanılır.

## Aynı karar penceresinde ortak gol pazarları

Yalnız yeni maç önü Pro ve Kapanış kayıtları; eski tahminler sonuçtan geri üretilmez. İkili bir pazarda Alt/Yok, Üst/Var olasılığının tümleyenidir; aynı maç iki kez sayılmaz. Yarı Motoru ayrı ölçülür. Bu tablo bahis getirisi ölçmez.

| Pazar | Maç | Pro doğru/yanlış | Kapanış doğru/yanlış | Log-loss Pro / Kapanış |
|---|---:|---:|---:|---:|
| 1.5 Üst | 190 | 150/40 | 150/40 | 0.5232 / 0.5247 |
| 2.5 Üst | 190 | 111/79 | 108/82 | 0.6823 / 0.6775 |
| 3.5 Üst | 190 | 124/66 | 125/65 | 0.6278 / 0.6322 |
| 4.5 Üst | 190 | 153/37 | 153/37 | 0.4796 / 0.4805 |
| KG Var | 190 | 112/78 | 116/74 | 0.6744 / 0.6636 |
| Ev 1.5 Üst | 190 | 110/80 | 112/78 | 0.6597 / 0.6676 |
| Dep 1.5 Üst | 190 | 122/68 | 120/70 | 0.6308 / 0.6370 |

## Nesine oran hareketleri

Başlama gününe göre son veri bulunan günde, maç öncesi ilk ve son kayıt arasında en çok değişen 10 oran. Son üç günün en büyük değişimleri (gün başına 300) ve iki gözlem saati [panel verisinde](panel.json); ham oranlar `nesine.jsonl` defterinde.

| Gün (TSİ) | Maç | Pazar | İlk | Son | Değişim |
|---|---|---|---:|---:|---:|
| 2026-12-30 | Widad Temara – Raja Casablanca | 6+ Gol | 24.45 | 34.50 | +41.10% |
| 2026-12-30 | Brisbane Roar – Perth Glory | Skor 5-0 | 94.00 | 125.00 | +32.98% |
| 2026-12-30 | Al Faisaly SC – Al-Salt SC | MS 2 | 5.93 | 4.11 | -30.69% |
| 2026-12-30 | Widad Temara – Raja Casablanca | 4-5 Gol | 4.42 | 5.65 | +27.83% |
| 2026-12-30 | Tersana SC – Tanta | MS 2 | 3.47 | 4.40 | +26.80% |
| 2026-12-30 | Brisbane Roar – Perth Glory | Skor 5-1 | 83.00 | 105.00 | +26.51% |
| 2026-12-30 | Al Faisaly SC – Al-Salt SC | 2Y 2 | 5.38 | 4.05 | -24.72% |
| 2026-12-30 | Al Faisaly SC – Al-Salt SC | İY 2 | 6.16 | 4.70 | -23.70% |
| 2026-12-30 | Widad Temara – Raja Casablanca | MS 1 + KG Var | 6.80 | 8.40 | +23.53% |
| 2026-12-30 | Widad Temara – Raja Casablanca | MS X + KG Yok | 7.07 | 5.45 | -22.91% |
