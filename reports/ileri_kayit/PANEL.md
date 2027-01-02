# Motor ve oran paneli

[Etkileşimli paneli indir](https://raw.githubusercontent.com/ramazanardic/futbol-dehasi/main/reports/ileri_kayit/panel.html). İndirilen HTML dosyasını tarayıcıda açınca veriler dakikada bir yenilenir.

Son kayıt turu (UTC) 2027-01-02T04:16:11+00:00.
Maç öncesi tahmin 2110, doğrulanmış sonuç 1885.

## Aynı karar penceresinde 1X2 kör testi

Her iki tahmin de maçtan en az 60 dakika önce ve en fazla 5 dakika arayla kaydedilmiş olmalı.
Öğrenen karışım eşit ağırlıkla, Log-Pool Kapanış ile başlar. İkisi de ağırlığı yalnız karar anından önce bilinen sonuçlardan öğrenir. Brier ve log-loss düştükçe olasılık tahmini iyileşir.

| Motor | Maç | İsabet | Brier | Log-loss |
|---|---:|---:|---:|---:|
| Pro | 304 | %53.6 | 0.5907 | 0.9896 |
| Kapanış | 304 | %52.0 | 0.5822 | 0.9781 |
| Öğrenen karışım | 304 | %52.6 | 0.5834 | 0.9797 |
| Log-Pool karışım | 304 | %52.6 | 0.5825 | 0.9786 |

Eşli log-loss farkı (Pro − Kapanış, negatif = Pro iyi): +0.0116, gün kümeli bootstrap 95% aralığı -0.0059 / +0.0306, 304 maç. Sonuç: örneklem küçük (en az 500 eşli maç gerekir): üstünlük iddiası yok.

Eşleşme kapsamı (sonuç bekleyenler dahil): Pro kaydı yok 1664; eşit pencere dışında 105; ilk kapanış kaydı 67; eşzamanlı araştırma kaydı 274.
Eşzamanlı araştırma kaydı varsa ilk Kapanış tahmini değişmez; kıyasta o turda hesaplanan ve Pro ile birlikte arşivlenen Kapanış tahmini kullanılır.

## Aynı karar penceresinde ortak gol pazarları

Yalnız yeni maç önü Pro ve Kapanış kayıtları; eski tahminler sonuçtan geri üretilmez. İkili bir pazarda Alt/Yok, Üst/Var olasılığının tümleyenidir; aynı maç iki kez sayılmaz. Yarı Motoru ayrı ölçülür. Bu tablo bahis getirisi ölçmez.

| Pazar | Maç | Pro doğru/yanlış | Kapanış doğru/yanlış | Log-loss Pro / Kapanış |
|---|---:|---:|---:|---:|
| 1.5 Üst | 224 | 178/46 | 178/46 | 0.5169 / 0.5152 |
| 2.5 Üst | 224 | 132/92 | 127/97 | 0.6820 / 0.6727 |
| 3.5 Üst | 224 | 150/74 | 149/75 | 0.6166 / 0.6218 |
| 4.5 Üst | 224 | 183/41 | 183/41 | 0.4612 / 0.4609 |
| KG Var | 224 | 130/94 | 134/90 | 0.6775 / 0.6641 |
| Ev 1.5 Üst | 224 | 136/88 | 138/86 | 0.6443 / 0.6487 |
| Dep 1.5 Üst | 224 | 148/76 | 148/76 | 0.6250 / 0.6210 |

## Nesine oran hareketleri

Başlama gününe göre son veri bulunan günde, maç öncesi ilk ve son kayıt arasında en çok değişen 10 oran. Son üç günün en büyük değişimleri (gün başına 300) ve iki gözlem saati [panel verisinde](panel.json); ham oranlar `nesine.jsonl` defterinde.

| Gün (TSİ) | Maç | Pazar | İlk | Son | Değişim |
|---|---|---|---:|---:|---:|
| 2027-01-02 | Wellington Phoenix – Newcastle United Jets | Skor 0-4 | 94.00 | 130.00 | +38.30% |
| 2027-01-02 | Wellington Phoenix – Newcastle United Jets | Skor 5-0 | 85.00 | 65.00 | -23.53% |
| 2027-01-02 | Wellington Phoenix – Newcastle United Jets | Skor 1-4 | 47.00 | 58.00 | +23.40% |
| 2027-01-02 | Wellington Phoenix – Newcastle United Jets | Skor 0-3 | 38.50 | 47.00 | +22.08% |
| 2027-01-02 | Wellington Phoenix – Newcastle United Jets | MS 2 + 4.5 Üst | 8.15 | 9.69 | +18.90% |
| 2027-01-02 | Wellington Phoenix – Newcastle United Jets | Skor 2-4 | 45.50 | 54.00 | +18.68% |
| 2027-01-02 | Wellington Phoenix – Newcastle United Jets | Skor 4-0 | 35.00 | 28.50 | -18.57% |
| 2027-01-02 | Wellington Phoenix – Newcastle United Jets | MS 2 + 3.5 Üst | 5.72 | 6.78 | +18.53% |
| 2027-01-02 | Wellington Phoenix – Newcastle United Jets | Hnd(+1) 2 | 5.28 | 6.25 | +18.37% |
| 2027-01-02 | Wellington Phoenix – Newcastle United Jets | Skor 5-1 | 53.00 | 43.50 | -17.92% |
