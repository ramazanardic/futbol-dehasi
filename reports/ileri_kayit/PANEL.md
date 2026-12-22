# Motor ve oran paneli

[Etkileşimli paneli indir](https://raw.githubusercontent.com/ramazanardic/futbol-dehasi/main/reports/ileri_kayit/panel.html). İndirilen HTML dosyasını tarayıcıda açınca veriler dakikada bir yenilenir.

Son kayıt turu (UTC) 2026-12-22T10:14:01+00:00.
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
| 2026-12-22 | Asyut Petroleum – ENPPI | MS 1 + 3.5 Üst | 19.10 | 24.45 | +28.01% |
| 2026-12-22 | Inter Milan – Lazio | Skor 1-4 | 75.00 | 94.00 | +25.33% |
| 2026-12-22 | Inter Milan – Lazio | Skor 0-3 | 49.00 | 61.00 | +24.49% |
| 2026-12-22 | Inter Milan – Lazio | Skor 5-0 | 72.00 | 56.00 | -22.22% |
| 2026-12-22 | Asyut Petroleum – ENPPI | MS 1 + 2.5 Üst | 7.16 | 8.70 | +21.51% |
| 2026-12-22 | Inter Milan – Lazio | MS 2 + 3.5 Üst | 8.62 | 10.40 | +20.65% |
| 2026-12-22 | Inter Milan – Lazio | MS 2 + 4.5 Üst | 12.95 | 15.55 | +20.08% |
| 2026-12-22 | Inter Milan – Lazio | Skor 2-4 | 75.00 | 90.00 | +20.00% |
| 2026-12-22 | Asyut Petroleum – ENPPI | MS 1 + KG Var | 8.36 | 9.95 | +19.02% |
| 2026-12-22 | Inter Milan – Lazio | Skor 1-3 | 24.45 | 29.00 | +18.61% |
