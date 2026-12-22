# Motor ve oran paneli

[Etkileşimli paneli indir](https://raw.githubusercontent.com/ramazanardic/futbol-dehasi/main/reports/ileri_kayit/panel.html). İndirilen HTML dosyasını tarayıcıda açınca veriler dakikada bir yenilenir.

Son kayıt turu (UTC) 2026-12-22T09:13:39+00:00.
Maç öncesi tahmin 1460, doğrulanmış sonuç 1140.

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

Eşleşme kapsamı (sonuç bekleyenler dahil): Pro kaydı yok 1186; eşit pencere dışında 104; ilk kapanış kaydı 67; eşzamanlı araştırma kaydı 103.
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
| 2026-12-22 | Arnett Gardens – Racing United FC | Hnd(-1) 1 | 3.21 | 2.76 | -14.02% |
| 2026-12-22 | Arnett Gardens – Racing United FC | MS 2 | 2.74 | 3.08 | +12.41% |
| 2026-12-22 | Asyut Petroleum – ENPPI | MS 1 + 3.5 Üst | 19.10 | 21.45 | +12.30% |
| 2026-12-22 | Dewa United – Bali United | MS 2 | 3.57 | 4.00 | +12.04% |
| 2026-12-22 | Psim Yogyakarta – Garuda Yaksa | Hnd(-1) 1 | 2.80 | 2.50 | -10.71% |
| 2026-12-22 | Rayong FC – Sisaket United FC | Dep 1.5 Üst | 1.97 | 2.18 | +10.66% |
| 2026-12-22 | Psim Yogyakarta – Garuda Yaksa | MS 2 | 3.20 | 3.54 | +10.62% |
| 2026-12-22 | Asyut Petroleum – ENPPI | MS 1 + 1.5 Üst | 5.21 | 5.76 | +10.56% |
| 2026-12-22 | Dewa United – Bali United | Hnd(-1) 2 | 1.72 | 1.90 | +10.47% |
| 2026-12-22 | Asyut Petroleum – ENPPI | MS 1 + 2.5 Üst | 7.16 | 7.90 | +10.34% |
