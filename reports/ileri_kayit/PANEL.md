# Motor ve oran paneli

[Etkileşimli paneli indir](https://raw.githubusercontent.com/ramazanardic/futbol-dehasi/main/reports/ileri_kayit/panel.html). İndirilen HTML dosyasını tarayıcıda açınca veriler dakikada bir yenilenir.

Son kayıt turu (UTC) 2026-12-23T07:31:53+00:00.
Maç öncesi tahmin 1456, doğrulanmış sonuç 1295.

## Aynı karar penceresinde 1X2 kör testi

Her iki tahmin de maçtan en az 60 dakika önce ve en fazla 5 dakika arayla kaydedilmiş olmalı.
Öğrenen karışım eşit ağırlıkla, Log-Pool Kapanış ile başlar. İkisi de ağırlığı yalnız karar anından önce bilinen sonuçlardan öğrenir. Brier ve log-loss düştükçe olasılık tahmini iyileşir.

| Motor | Maç | İsabet | Brier | Log-loss |
|---|---:|---:|---:|---:|
| Pro | 170 | %57.1 | 0.5652 | 0.9541 |
| Kapanış | 170 | %54.1 | 0.5577 | 0.9455 |
| Öğrenen karışım | 170 | %53.5 | 0.5597 | 0.9477 |
| Log-Pool karışım | 170 | %53.5 | 0.5579 | 0.9456 |

Eşli log-loss farkı (Pro − Kapanış, negatif = Pro iyi): +0.0085, gün kümeli bootstrap 95% aralığı -0.0270 / +0.0316, 170 maç. Sonuç: örneklem küçük (en az 500 eşli maç gerekir): üstünlük iddiası yok.

Eşleşme kapsamı (sonuç bekleyenler dahil): Pro kaydı yok 1181; eşit pencere dışında 104; ilk kapanış kaydı 67; eşzamanlı araştırma kaydı 104.
Eşzamanlı araştırma kaydı varsa ilk Kapanış tahmini değişmez; kıyasta o turda hesaplanan ve Pro ile birlikte arşivlenen Kapanış tahmini kullanılır.

## Aynı karar penceresinde ortak gol pazarları

Yalnız yeni maç önü Pro ve Kapanış kayıtları; eski tahminler sonuçtan geri üretilmez. İkili bir pazarda Alt/Yok, Üst/Var olasılığının tümleyenidir; aynı maç iki kez sayılmaz. Yarı Motoru ayrı ölçülür. Bu tablo bahis getirisi ölçmez.

| Pazar | Maç | Pro doğru/yanlış | Kapanış doğru/yanlış | Log-loss Pro / Kapanış |
|---|---:|---:|---:|---:|
| 1.5 Üst | 98 | 79/19 | 79/19 | 0.4981 / 0.4988 |
| 2.5 Üst | 98 | 59/39 | 62/36 | 0.6766 / 0.6611 |
| 3.5 Üst | 98 | 62/36 | 63/35 | 0.6286 / 0.6355 |
| 4.5 Üst | 98 | 74/24 | 74/24 | 0.5378 / 0.5335 |
| KG Var | 98 | 60/38 | 64/34 | 0.6701 / 0.6533 |
| Ev 1.5 Üst | 98 | 54/44 | 57/41 | 0.6747 / 0.6873 |
| Dep 1.5 Üst | 98 | 66/32 | 65/33 | 0.6038 / 0.6058 |

## Nesine oran hareketleri

Başlama gününe göre son veri bulunan günde, maç öncesi ilk ve son kayıt arasında en çok değişen 10 oran. Son üç günün en büyük değişimleri (gün başına 300) ve iki gözlem saati [panel verisinde](panel.json); ham oranlar `nesine.jsonl` defterinde.

| Gün (TSİ) | Maç | Pazar | İlk | Son | Değişim |
|---|---|---|---:|---:|---:|
| 2026-12-23 | Erzurum FK – Antalyaspor | MS 2 + 3.5 Üst | 21.85 | 17.95 | -17.85% |
| 2026-12-23 | Johor Darul Ta'zim – Selangor FA | MS 2 | 6.55 | 7.65 | +16.79% |
| 2026-12-23 | Ntugasaze FC – UPDF FC | MS 1 | 2.86 | 3.28 | +14.69% |
| 2026-12-23 | Erzurum FK – Antalyaspor | MS X + KG Yok | 28.00 | 32.00 | +14.29% |
| 2026-12-23 | Ntugasaze FC – UPDF FC | 2Y 1 | 2.98 | 3.38 | +13.42% |
| 2026-12-23 | Madura United – Persita Tangerang | Hnd(+1) 2 | 4.18 | 3.64 | -12.92% |
| 2026-12-23 | Johor Darul Ta'zim – Selangor FA | 2Y 2 | 5.54 | 6.24 | +12.64% |
| 2026-12-23 | Erzurum FK – Antalyaspor | 0-1 Gol | 6.42 | 7.22 | +12.46% |
| 2026-12-23 | Ntugasaze FC – UPDF FC | 2.5 Üst | 1.54 | 1.73 | +12.34% |
| 2026-12-23 | Erzurum FK – Antalyaspor | MS 2 + 2.5 Üst | 10.70 | 9.43 | -11.87% |
