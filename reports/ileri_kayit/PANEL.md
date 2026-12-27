# Motor ve oran paneli

[Etkileşimli paneli indir](https://raw.githubusercontent.com/ramazanardic/futbol-dehasi/main/reports/ileri_kayit/panel.html). İndirilen HTML dosyasını tarayıcıda açınca veriler dakikada bir yenilenir.

Son kayıt turu (UTC) 2026-12-27T04:58:21+00:00.
Maç öncesi tahmin 1717, doğrulanmış sonuç 1583.

## Aynı karar penceresinde 1X2 kör testi

Her iki tahmin de maçtan en az 60 dakika önce ve en fazla 5 dakika arayla kaydedilmiş olmalı.
Öğrenen karışım eşit ağırlıkla, Log-Pool Kapanış ile başlar. İkisi de ağırlığı yalnız karar anından önce bilinen sonuçlardan öğrenir. Brier ve log-loss düştükçe olasılık tahmini iyileşir.

| Motor | Maç | İsabet | Brier | Log-loss |
|---|---:|---:|---:|---:|
| Pro | 226 | %52.7 | 0.6000 | 1.0017 |
| Kapanış | 226 | %50.4 | 0.5949 | 0.9955 |
| Öğrenen karışım | 226 | %50.9 | 0.5958 | 0.9966 |
| Log-Pool karışım | 226 | %50.9 | 0.5945 | 0.9949 |

Eşli log-loss farkı (Pro − Kapanış, negatif = Pro iyi): +0.0062, gün kümeli bootstrap 95% aralığı -0.0211 / +0.0236, 226 maç. Sonuç: örneklem küçük (en az 500 eşli maç gerekir): üstünlük iddiası yok.

Eşleşme kapsamı (sonuç bekleyenler dahil): Pro kaydı yok 1378; eşit pencere dışında 104; ilk kapanış kaydı 67; eşzamanlı araştırma kaydı 168.
Eşzamanlı araştırma kaydı varsa ilk Kapanış tahmini değişmez; kıyasta o turda hesaplanan ve Pro ile birlikte arşivlenen Kapanış tahmini kullanılır.

## Aynı karar penceresinde ortak gol pazarları

Yalnız yeni maç önü Pro ve Kapanış kayıtları; eski tahminler sonuçtan geri üretilmez. İkili bir pazarda Alt/Yok, Üst/Var olasılığının tümleyenidir; aynı maç iki kez sayılmaz. Yarı Motoru ayrı ölçülür. Bu tablo bahis getirisi ölçmez.

| Pazar | Maç | Pro doğru/yanlış | Kapanış doğru/yanlış | Log-loss Pro / Kapanış |
|---|---:|---:|---:|---:|
| 1.5 Üst | 146 | 116/30 | 116/30 | 0.5179 / 0.5194 |
| 2.5 Üst | 146 | 88/58 | 87/59 | 0.6824 / 0.6755 |
| 3.5 Üst | 146 | 94/52 | 94/52 | 0.6270 / 0.6280 |
| 4.5 Üst | 146 | 115/31 | 115/31 | 0.5012 / 0.4970 |
| KG Var | 146 | 86/60 | 93/53 | 0.6736 / 0.6608 |
| Ev 1.5 Üst | 146 | 84/62 | 87/59 | 0.6657 / 0.6739 |
| Dep 1.5 Üst | 146 | 95/51 | 92/54 | 0.6266 / 0.6345 |

## Nesine oran hareketleri

Başlama gününe göre son veri bulunan günde, maç öncesi ilk ve son kayıt arasında en çok değişen 10 oran. Son üç günün en büyük değişimleri (gün başına 300) ve iki gözlem saati [panel verisinde](panel.json); ham oranlar `nesine.jsonl` defterinde.

| Gün (TSİ) | Maç | Pazar | İlk | Son | Değişim |
|---|---|---|---:|---:|---:|
| 2026-12-27 | Adelaide United FC – Central Coast Mariners FC | Skor 1-4 | 69.00 | 85.00 | +23.19% |
| 2026-12-27 | Adelaide United FC – Central Coast Mariners FC | Skor 0-3 | 49.50 | 59.00 | +19.19% |
| 2026-12-27 | Adelaide United FC – Central Coast Mariners FC | Skor 2-4 | 66.00 | 78.00 | +18.18% |
| 2026-12-27 | Adelaide United FC – Central Coast Mariners FC | Skor 5-0 | 64.00 | 53.00 | -17.19% |
| 2026-12-27 | Adelaide United FC – Central Coast Mariners FC | MS 2 + 3.5 Üst | 7.91 | 9.22 | +16.56% |
| 2026-12-27 | Adelaide United FC – Central Coast Mariners FC | MS 2 + 4.5 Üst | 11.60 | 13.50 | +16.38% |
| 2026-12-27 | Kashima Antlers – Yokohama FC | 6+ Gol | 9.00 | 10.40 | +15.56% |
| 2026-12-27 | Kashiwa Reysol – Gamba Osaka | MS 2 + 3.5 Üst | 8.75 | 7.41 | -15.31% |
| 2026-12-27 | Adelaide United FC – Central Coast Mariners FC | Hnd(+1) 2 | 6.82 | 7.85 | +15.10% |
| 2026-12-27 | Adelaide United FC – Central Coast Mariners FC | Skor 1-3 | 24.00 | 27.50 | +14.58% |
