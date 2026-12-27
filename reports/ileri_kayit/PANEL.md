# Motor ve oran paneli

[Etkileşimli paneli indir](https://raw.githubusercontent.com/ramazanardic/futbol-dehasi/main/reports/ileri_kayit/panel.html). İndirilen HTML dosyasını tarayıcıda açınca veriler dakikada bir yenilenir.

Son kayıt turu (UTC) 2026-12-27T15:00:02+00:00.
Maç öncesi tahmin 1751, doğrulanmış sonuç 1606.

## Aynı karar penceresinde 1X2 kör testi

Her iki tahmin de maçtan en az 60 dakika önce ve en fazla 5 dakika arayla kaydedilmiş olmalı.
Öğrenen karışım eşit ağırlıkla, Log-Pool Kapanış ile başlar. İkisi de ağırlığı yalnız karar anından önce bilinen sonuçlardan öğrenir. Brier ve log-loss düştükçe olasılık tahmini iyileşir.

| Motor | Maç | İsabet | Brier | Log-loss |
|---|---:|---:|---:|---:|
| Pro | 228 | %52.6 | 0.5998 | 1.0015 |
| Kapanış | 228 | %50.4 | 0.5946 | 0.9951 |
| Öğrenen karışım | 228 | %50.9 | 0.5956 | 0.9962 |
| Log-Pool karışım | 228 | %50.9 | 0.5943 | 0.9946 |

Eşli log-loss farkı (Pro − Kapanış, negatif = Pro iyi): +0.0064, gün kümeli bootstrap 95% aralığı -0.0213 / +0.0246, 228 maç. Sonuç: örneklem küçük (en az 500 eşli maç gerekir): üstünlük iddiası yok.

Eşleşme kapsamı (sonuç bekleyenler dahil): Pro kaydı yok 1406; eşit pencere dışında 104; ilk kapanış kaydı 67; eşzamanlı araştırma kaydı 174.
Eşzamanlı araştırma kaydı varsa ilk Kapanış tahmini değişmez; kıyasta o turda hesaplanan ve Pro ile birlikte arşivlenen Kapanış tahmini kullanılır.

## Aynı karar penceresinde ortak gol pazarları

Yalnız yeni maç önü Pro ve Kapanış kayıtları; eski tahminler sonuçtan geri üretilmez. İkili bir pazarda Alt/Yok, Üst/Var olasılığının tümleyenidir; aynı maç iki kez sayılmaz. Yarı Motoru ayrı ölçülür. Bu tablo bahis getirisi ölçmez.

| Pazar | Maç | Pro doğru/yanlış | Kapanış doğru/yanlış | Log-loss Pro / Kapanış |
|---|---:|---:|---:|---:|
| 1.5 Üst | 148 | 117/31 | 117/31 | 0.5242 / 0.5250 |
| 2.5 Üst | 148 | 89/59 | 88/60 | 0.6834 / 0.6756 |
| 3.5 Üst | 148 | 95/53 | 95/53 | 0.6294 / 0.6288 |
| 4.5 Üst | 148 | 117/31 | 117/31 | 0.4974 / 0.4934 |
| KG Var | 148 | 87/61 | 94/54 | 0.6742 / 0.6606 |
| Ev 1.5 Üst | 148 | 85/63 | 88/60 | 0.6674 / 0.6748 |
| Dep 1.5 Üst | 148 | 96/52 | 93/55 | 0.6289 / 0.6349 |

## Nesine oran hareketleri

Başlama gününe göre son veri bulunan günde, maç öncesi ilk ve son kayıt arasında en çok değişen 10 oran. Son üç günün en büyük değişimleri (gün başına 300) ve iki gözlem saati [panel verisinde](panel.json); ham oranlar `nesine.jsonl` defterinde.

| Gün (TSİ) | Maç | Pazar | İlk | Son | Değişim |
|---|---|---|---:|---:|---:|
| 2026-12-27 | Al-Nassr Riyadh – Al-Wasl | Skor 5-1 | 74.00 | 130.00 | +75.68% |
| 2026-12-27 | Al-Nassr Riyadh – Al-Wasl | Skor 4-0 | 49.50 | 86.00 | +73.74% |
| 2026-12-27 | Al-Gharafa SC – Al-Ahli | MS 1 | 4.84 | 8.28 | +71.07% |
| 2026-12-27 | Melbourne City FC – Auckland FC | Skor 0-3 | 41.00 | 68.00 | +65.85% |
| 2026-12-27 | Al-Gharafa SC – Al-Ahli | 2Y 1 | 4.41 | 7.01 | +58.96% |
| 2026-12-27 | Al-Nassr Riyadh – Al-Wasl | Skor 3-0 | 22.70 | 35.00 | +54.19% |
| 2026-12-27 | Al-Nassr Riyadh – Al-Wasl | Skor 4-1 | 27.00 | 41.50 | +53.70% |
| 2026-12-27 | Melbourne City FC – Auckland FC | Skor 1-4 | 86.00 | 130.00 | +51.16% |
| 2026-12-27 | Al-Nassr Riyadh – Al-Wasl | Skor 0-5 | 130.00 | 69.00 | -46.92% |
| 2026-12-27 | Pyramids FC – Zamalek | MS 2 + 3.5 Üst | 17.90 | 26.00 | +45.25% |
