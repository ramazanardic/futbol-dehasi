# Motor ve oran paneli

[Etkileşimli paneli indir](https://raw.githubusercontent.com/ramazanardic/futbol-dehasi/main/reports/ileri_kayit/panel.html). İndirilen HTML dosyasını tarayıcıda açınca veriler dakikada bir yenilenir.

Son kayıt turu (UTC) 2026-12-22T17:16:50+00:00.
Maç öncesi tahmin 1462, doğrulanmış sonuç 1153.

## Aynı karar penceresinde 1X2 kör testi

Her iki tahmin de maçtan en az 60 dakika önce ve en fazla 5 dakika arayla kaydedilmiş olmalı.
Öğrenen karışım eşit ağırlıkla, Log-Pool Kapanış ile başlar. İkisi de ağırlığı yalnız karar anından önce bilinen sonuçlardan öğrenir. Brier ve log-loss düştükçe olasılık tahmini iyileşir.

| Motor | Maç | İsabet | Brier | Log-loss |
|---|---:|---:|---:|---:|
| Pro | 166 | %57.2 | 0.5647 | 0.9528 |
| Kapanış | 166 | %54.2 | 0.5584 | 0.9462 |
| Öğrenen karışım | 166 | %53.6 | 0.5600 | 0.9477 |
| Log-Pool karışım | 166 | %53.6 | 0.5584 | 0.9460 |

Eşli log-loss farkı (Pro − Kapanış, negatif = Pro iyi): +0.0066, gün kümeli bootstrap 95% aralığı -0.0296 / +0.0299, 166 maç. Sonuç: örneklem küçük (en az 500 eşli maç gerekir): üstünlük iddiası yok.

Eşleşme kapsamı (sonuç bekleyenler dahil): Pro kaydı yok 1187; eşit pencere dışında 104; ilk kapanış kaydı 67; eşzamanlı araştırma kaydı 104.
Eşzamanlı araştırma kaydı varsa ilk Kapanış tahmini değişmez; kıyasta o turda hesaplanan ve Pro ile birlikte arşivlenen Kapanış tahmini kullanılır.

## Aynı karar penceresinde ortak gol pazarları

Yalnız yeni maç önü Pro ve Kapanış kayıtları; eski tahminler sonuçtan geri üretilmez. İkili bir pazarda Alt/Yok, Üst/Var olasılığının tümleyenidir; aynı maç iki kez sayılmaz. Yarı Motoru ayrı ölçülür. Bu tablo bahis getirisi ölçmez.

| Pazar | Maç | Pro doğru/yanlış | Kapanış doğru/yanlış | Log-loss Pro / Kapanış |
|---|---:|---:|---:|---:|
| 1.5 Üst | 94 | 75/19 | 75/19 | 0.5082 / 0.5106 |
| 2.5 Üst | 94 | 57/37 | 59/35 | 0.6785 / 0.6620 |
| 3.5 Üst | 94 | 60/34 | 61/33 | 0.6280 / 0.6313 |
| 4.5 Üst | 94 | 72/22 | 72/22 | 0.5247 / 0.5160 |
| KG Var | 94 | 56/38 | 61/33 | 0.6730 / 0.6547 |
| Ev 1.5 Üst | 94 | 51/43 | 55/39 | 0.6818 / 0.6925 |
| Dep 1.5 Üst | 94 | 64/30 | 63/31 | 0.5978 / 0.5940 |

## Nesine oran hareketleri

Başlama gününe göre son veri bulunan günde, maç öncesi ilk ve son kayıt arasında en çok değişen 10 oran. Son üç günün en büyük değişimleri (gün başına 300) ve iki gözlem saati [panel verisinde](panel.json); ham oranlar `nesine.jsonl` defterinde.

| Gün (TSİ) | Maç | Pazar | İlk | Son | Değişim |
|---|---|---|---:|---:|---:|
| 2026-12-22 | Asyut Petroleum – ENPPI | MS 1 + 3.5 Üst | 19.10 | 26.50 | +38.74% |
| 2026-12-22 | Asyut Petroleum – ENPPI | MS 1 + 2.5 Üst | 7.16 | 9.13 | +27.51% |
| 2026-12-22 | Maroons FC – Express FC | MS 1 | 2.63 | 3.34 | +27.00% |
| 2026-12-22 | Maroons FC – Express FC | Hnd(+1) 2 | 4.09 | 3.08 | -24.69% |
| 2026-12-22 | Asyut Petroleum – ENPPI | MS 1 + KG Var | 8.36 | 10.40 | +24.40% |
| 2026-12-22 | FC Goa – Atlético de Kolkata | MS 1 + KG Yok | 5.45 | 6.62 | +21.47% |
| 2026-12-22 | Asyut Petroleum – ENPPI | MS X + 3.5 Üst | 15.80 | 18.95 | +19.94% |
| 2026-12-22 | Maroons FC – Express FC | 2Y 1 | 2.86 | 3.43 | +19.93% |
| 2026-12-22 | FC Goa – Atlético de Kolkata | MS 2 + 3.5 Üst | 4.77 | 3.82 | -19.92% |
| 2026-12-22 | Asyut Petroleum – ENPPI | MS X + 2.5 Üst | 16.00 | 19.15 | +19.69% |
