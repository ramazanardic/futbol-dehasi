# Motor ve oran paneli

[Etkileşimli paneli indir](https://raw.githubusercontent.com/ramazanardic/futbol-dehasi/main/reports/ileri_kayit/panel.html). İndirilen HTML dosyasını tarayıcıda açınca veriler dakikada bir yenilenir.

Son kayıt turu (UTC) 2026-12-23T10:58:37+00:00.
Maç öncesi tahmin 1475, doğrulanmış sonuç 1296.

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

Eşleşme kapsamı (sonuç bekleyenler dahil): Pro kaydı yok 1194; eşit pencere dışında 104; ilk kapanış kaydı 67; eşzamanlı araştırma kaydı 110.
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
| 2026-12-23 | Erzurum FK – Antalyaspor | 0-1 Gol | 6.42 | 8.79 | +36.92% |
| 2026-12-23 | Erzurum FK – Antalyaspor | MS 2 + 2.5 Alt | 20.90 | 28.50 | +36.36% |
| 2026-12-23 | Machida Zelvia – Kashiwa Reysol | MS 1 + 3.5 Üst | 6.60 | 9.00 | +36.36% |
| 2026-12-23 | Erzurum FK – Antalyaspor | MS 2 + KG Yok | 18.95 | 25.50 | +34.56% |
| 2026-12-23 | Erzurum FK – Antalyaspor | MS X + 3.5 Alt | 8.47 | 11.20 | +32.23% |
| 2026-12-23 | Bandirmaspor – Gençlerbirligi SK | MS 1 + 2.5 Üst | 15.80 | 11.00 | -30.38% |
| 2026-12-23 | Erzurum FK – Antalyaspor | MS X + 2.5 Alt | 8.29 | 10.80 | +30.28% |
| 2026-12-23 | Bandirmaspor – Gençlerbirligi SK | MS 1 + 1.5 Üst | 12.40 | 8.75 | -29.44% |
| 2026-12-23 | Bandirmaspor – Gençlerbirligi SK | MS 1 + KG Var | 17.00 | 12.00 | -29.41% |
| 2026-12-23 | Ajman Club – Al Wasl FC | MS 1 + 3.5 Üst | 9.09 | 11.75 | +29.26% |
