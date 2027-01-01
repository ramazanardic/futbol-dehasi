# Motor ve oran paneli

[Etkileşimli paneli indir](https://raw.githubusercontent.com/ramazanardic/futbol-dehasi/main/reports/ileri_kayit/panel.html). İndirilen HTML dosyasını tarayıcıda açınca veriler dakikada bir yenilenir.

Son kayıt turu (UTC) 2027-01-01T20:34:24+00:00.
Maç öncesi tahmin 2006, doğrulanmış sonuç 1884.

## Aynı karar penceresinde 1X2 kör testi

Her iki tahmin de maçtan en az 60 dakika önce ve en fazla 5 dakika arayla kaydedilmiş olmalı.
Öğrenen karışım eşit ağırlıkla, Log-Pool Kapanış ile başlar. İkisi de ağırlığı yalnız karar anından önce bilinen sonuçlardan öğrenir. Brier ve log-loss düştükçe olasılık tahmini iyileşir.

| Motor | Maç | İsabet | Brier | Log-loss |
|---|---:|---:|---:|---:|
| Pro | 303 | %53.5 | 0.5917 | 0.9911 |
| Kapanış | 303 | %51.8 | 0.5830 | 0.9792 |
| Öğrenen karışım | 303 | %52.5 | 0.5842 | 0.9808 |
| Log-Pool karışım | 303 | %52.5 | 0.5834 | 0.9797 |

Eşli log-loss farkı (Pro − Kapanış, negatif = Pro iyi): +0.0119, gün kümeli bootstrap 95% aralığı -0.0057 / +0.0308, 303 maç. Sonuç: örneklem küçük (en az 500 eşli maç gerekir): üstünlük iddiası yok.

Eşleşme kapsamı (sonuç bekleyenler dahil): Pro kaydı yok 1595; eşit pencere dışında 105; ilk kapanış kaydı 67; eşzamanlı araştırma kaydı 239.
Eşzamanlı araştırma kaydı varsa ilk Kapanış tahmini değişmez; kıyasta o turda hesaplanan ve Pro ile birlikte arşivlenen Kapanış tahmini kullanılır.

## Aynı karar penceresinde ortak gol pazarları

Yalnız yeni maç önü Pro ve Kapanış kayıtları; eski tahminler sonuçtan geri üretilmez. İkili bir pazarda Alt/Yok, Üst/Var olasılığının tümleyenidir; aynı maç iki kez sayılmaz. Yarı Motoru ayrı ölçülür. Bu tablo bahis getirisi ölçmez.

| Pazar | Maç | Pro doğru/yanlış | Kapanış doğru/yanlış | Log-loss Pro / Kapanış |
|---|---:|---:|---:|---:|
| 1.5 Üst | 223 | 177/46 | 177/46 | 0.5179 / 0.5159 |
| 2.5 Üst | 223 | 132/91 | 127/96 | 0.6816 / 0.6720 |
| 3.5 Üst | 223 | 150/73 | 149/74 | 0.6129 / 0.6180 |
| 4.5 Üst | 223 | 182/41 | 182/41 | 0.4627 / 0.4625 |
| KG Var | 223 | 130/93 | 134/89 | 0.6775 / 0.6639 |
| Ev 1.5 Üst | 223 | 135/88 | 138/85 | 0.6441 / 0.6481 |
| Dep 1.5 Üst | 223 | 147/76 | 147/76 | 0.6269 / 0.6227 |

## Nesine oran hareketleri

Başlama gününe göre son veri bulunan günde, maç öncesi ilk ve son kayıt arasında en çok değişen 10 oran. Son üç günün en büyük değişimleri (gün başına 300) ve iki gözlem saati [panel verisinde](panel.json); ham oranlar `nesine.jsonl` defterinde.

| Gün (TSİ) | Maç | Pazar | İlk | Son | Değişim |
|---|---|---|---:|---:|---:|
| 2027-01-02 | Wellington Phoenix – Newcastle United Jets | Skor 0-4 | 94.00 | 99.00 | +5.32% |
| 2027-01-02 | Wellington Phoenix – Newcastle United Jets | Skor 5-0 | 85.00 | 81.00 | -4.71% |
| 2027-01-02 | Wellington Phoenix – Newcastle United Jets | MS X + KG Yok | 25.50 | 26.50 | +3.92% |
| 2027-01-02 | Wellington Phoenix – Newcastle United Jets | Skor 0-3 | 38.50 | 40.00 | +3.90% |
| 2027-01-02 | Wellington Phoenix – Newcastle United Jets | Skor 5-1 | 53.00 | 51.00 | -3.77% |
| 2027-01-02 | Wellington Phoenix – Newcastle United Jets | Skor 3-3 | 24.00 | 24.85 | +3.54% |
| 2027-01-02 | Wellington Phoenix – Newcastle United Jets | Skor 3-0 | 18.25 | 17.65 | -3.29% |
| 2027-01-02 | Wellington Phoenix – Newcastle United Jets | MS X + 3.5 Üst | 7.26 | 7.49 | +3.17% |
| 2027-01-02 | Wellington Phoenix – Newcastle United Jets | Hnd(-2) 1 | 5.52 | 5.35 | -3.08% |
| 2027-01-02 | Wellington Phoenix – Newcastle United Jets | MS X + 2.5 Üst | 7.23 | 7.44 | +2.90% |
