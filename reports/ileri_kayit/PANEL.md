# Motor ve oran paneli

[Etkileşimli paneli indir](https://raw.githubusercontent.com/ramazanardic/futbol-dehasi/main/reports/ileri_kayit/panel.html). İndirilen HTML dosyasını tarayıcıda açınca veriler dakikada bir yenilenir.

Son kayıt turu (UTC) 2026-12-30T05:37:45+00:00.
Maç öncesi tahmin 1900, doğrulanmış sonuç 1768.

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

Eşleşme kapsamı (sonuç bekleyenler dahil): Pro kaydı yok 1524; eşit pencere dışında 105; ilk kapanış kaydı 67; eşzamanlı araştırma kaydı 204.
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
| 2026-12-30 | Brisbane Roar – Perth Glory | Skor 5-1 | 83.00 | 75.00 | -9.64% |
| 2026-12-30 | Brisbane Roar – Perth Glory | Skor 5-0 | 94.00 | 86.00 | -8.51% |
| 2026-12-30 | Brisbane Roar – Perth Glory | MS 1 + 4.5 Üst | 7.73 | 7.14 | -7.63% |
| 2026-12-30 | Brisbane Roar – Perth Glory | Skor 4-0 | 33.00 | 30.50 | -7.58% |
| 2026-12-30 | Brisbane Roar – Perth Glory | Hnd(-2) 1 | 6.25 | 5.81 | -7.04% |
| 2026-12-30 | Brisbane Roar – Perth Glory | Skor 4-1 | 28.50 | 26.50 | -7.02% |
| 2026-12-30 | Brisbane Roar – Perth Glory | Skor 0-2 | 17.90 | 19.10 | +6.70% |
| 2026-12-30 | Brisbane Roar – Perth Glory | MS 1 + 3.5 Üst | 4.54 | 4.24 | -6.61% |
| 2026-12-30 | Brisbane Roar – Perth Glory | Skor 0-3 | 46.50 | 49.50 | +6.45% |
| 2026-12-30 | Brisbane Roar – Perth Glory | MS 2 + KG Yok | 6.59 | 7.01 | +6.37% |
