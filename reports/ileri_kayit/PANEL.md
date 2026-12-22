# Motor ve oran paneli

[Etkileşimli paneli indir](https://raw.githubusercontent.com/ramazanardic/futbol-dehasi/main/reports/ileri_kayit/panel.html). İndirilen HTML dosyasını tarayıcıda açınca veriler dakikada bir yenilenir.

Son kayıt turu (UTC) 2026-12-22T21:00:07+00:00.
Maç öncesi tahmin 1464, doğrulanmış sonuç 1160.

## Aynı karar penceresinde 1X2 kör testi

Her iki tahmin de maçtan en az 60 dakika önce ve en fazla 5 dakika arayla kaydedilmiş olmalı.
Öğrenen karışım eşit ağırlıkla, Log-Pool Kapanış ile başlar. İkisi de ağırlığı yalnız karar anından önce bilinen sonuçlardan öğrenir. Brier ve log-loss düştükçe olasılık tahmini iyileşir.

| Motor | Maç | İsabet | Brier | Log-loss |
|---|---:|---:|---:|---:|
| Pro | 167 | %57.5 | 0.5638 | 0.9515 |
| Kapanış | 167 | %54.5 | 0.5560 | 0.9430 |
| Öğrenen karışım | 167 | %53.9 | 0.5579 | 0.9449 |
| Log-Pool karışım | 167 | %53.9 | 0.5562 | 0.9430 |

Eşli log-loss farkı (Pro − Kapanış, negatif = Pro iyi): +0.0086, gün kümeli bootstrap 95% aralığı -0.0263 / +0.0333, 167 maç. Sonuç: örneklem küçük (en az 500 eşli maç gerekir): üstünlük iddiası yok.

Eşleşme kapsamı (sonuç bekleyenler dahil): Pro kaydı yok 1189; eşit pencere dışında 104; ilk kapanış kaydı 67; eşzamanlı araştırma kaydı 104.
Eşzamanlı araştırma kaydı varsa ilk Kapanış tahmini değişmez; kıyasta o turda hesaplanan ve Pro ile birlikte arşivlenen Kapanış tahmini kullanılır.

## Aynı karar penceresinde ortak gol pazarları

Yalnız yeni maç önü Pro ve Kapanış kayıtları; eski tahminler sonuçtan geri üretilmez. İkili bir pazarda Alt/Yok, Üst/Var olasılığının tümleyenidir; aynı maç iki kez sayılmaz. Yarı Motoru ayrı ölçülür. Bu tablo bahis getirisi ölçmez.

| Pazar | Maç | Pro doğru/yanlış | Kapanış doğru/yanlış | Log-loss Pro / Kapanış |
|---|---:|---:|---:|---:|
| 1.5 Üst | 95 | 76/19 | 76/19 | 0.5057 / 0.5073 |
| 2.5 Üst | 95 | 58/37 | 60/35 | 0.6780 / 0.6603 |
| 3.5 Üst | 95 | 60/35 | 61/34 | 0.6335 / 0.6348 |
| 4.5 Üst | 95 | 72/23 | 72/23 | 0.5388 / 0.5271 |
| KG Var | 95 | 57/38 | 62/33 | 0.6723 / 0.6543 |
| Ev 1.5 Üst | 95 | 51/44 | 56/39 | 0.6821 / 0.6897 |
| Dep 1.5 Üst | 95 | 64/31 | 63/32 | 0.6031 / 0.6033 |

## Nesine oran hareketleri

Başlama gününe göre son veri bulunan günde, maç öncesi ilk ve son kayıt arasında en çok değişen 10 oran. Son üç günün en büyük değişimleri (gün başına 300) ve iki gözlem saati [panel verisinde](panel.json); ham oranlar `nesine.jsonl` defterinde.

| Gün (TSİ) | Maç | Pazar | İlk | Son | Değişim |
|---|---|---|---:|---:|---:|
| 2026-12-22 | Asyut Petroleum – ENPPI | MS 1 + 3.5 Üst | 19.10 | 26.50 | +38.74% |
| 2026-12-22 | West Ham U21 – Millwall U21 | MS 2 | 3.24 | 2.33 | -28.09% |
| 2026-12-22 | Asyut Petroleum – ENPPI | MS 1 + 2.5 Üst | 7.16 | 9.13 | +27.51% |
| 2026-12-22 | Maroons FC – Express FC | MS 1 | 2.63 | 3.34 | +27.00% |
| 2026-12-22 | West Ham U21 – Millwall U21 | MS 1 | 1.47 | 1.84 | +25.17% |
| 2026-12-22 | Maroons FC – Express FC | Hnd(+1) 2 | 4.09 | 3.08 | -24.69% |
| 2026-12-22 | Notts County – Blackpool | MS 2 + 2.5 Alt | 6.84 | 8.51 | +24.42% |
| 2026-12-22 | Asyut Petroleum – ENPPI | MS 1 + KG Var | 8.36 | 10.40 | +24.40% |
| 2026-12-22 | Notts County – Blackpool | MS 2 + 2.5 Üst | 4.77 | 5.93 | +24.32% |
| 2026-12-22 | West Ham U21 – Millwall U21 | 2Y 2 | 3.28 | 2.55 | -22.26% |
