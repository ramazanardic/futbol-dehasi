# Motor ve oran paneli

[Etkileşimli paneli indir](https://raw.githubusercontent.com/ramazanardic/futbol-dehasi/main/reports/ileri_kayit/panel.html). İndirilen HTML dosyasını tarayıcıda açınca veriler dakikada bir yenilenir.

Son kayıt turu (UTC) 2027-01-02T15:55:04+00:00.
Maç öncesi tahmin 2157, doğrulanmış sonuç 1919.

## Aynı karar penceresinde 1X2 kör testi

Her iki tahmin de maçtan en az 60 dakika önce ve en fazla 5 dakika arayla kaydedilmiş olmalı.
Öğrenen karışım eşit ağırlıkla, Log-Pool Kapanış ile başlar. İkisi de ağırlığı yalnız karar anından önce bilinen sonuçlardan öğrenir. Brier ve log-loss düştükçe olasılık tahmini iyileşir.

| Motor | Maç | İsabet | Brier | Log-loss |
|---|---:|---:|---:|---:|
| Pro | 307 | %53.7 | 0.5896 | 0.9882 |
| Kapanış | 307 | %52.1 | 0.5818 | 0.9776 |
| Öğrenen karışım | 307 | %52.8 | 0.5830 | 0.9792 |
| Log-Pool karışım | 307 | %52.8 | 0.5821 | 0.9780 |

Eşli log-loss farkı (Pro − Kapanış, negatif = Pro iyi): +0.0107, gün kümeli bootstrap 95% aralığı -0.0076 / +0.0302, 307 maç. Sonuç: örneklem küçük (en az 500 eşli maç gerekir): üstünlük iddiası yok.

Eşleşme kapsamı (sonuç bekleyenler dahil): Pro kaydı yok 1701; eşit pencere dışında 105; ilk kapanış kaydı 67; eşzamanlı araştırma kaydı 284.
Eşzamanlı araştırma kaydı varsa ilk Kapanış tahmini değişmez; kıyasta o turda hesaplanan ve Pro ile birlikte arşivlenen Kapanış tahmini kullanılır.

## Aynı karar penceresinde ortak gol pazarları

Yalnız yeni maç önü Pro ve Kapanış kayıtları; eski tahminler sonuçtan geri üretilmez. İkili bir pazarda Alt/Yok, Üst/Var olasılığının tümleyenidir; aynı maç iki kez sayılmaz. Yarı Motoru ayrı ölçülür. Bu tablo bahis getirisi ölçmez.

| Pazar | Maç | Pro doğru/yanlış | Kapanış doğru/yanlış | Log-loss Pro / Kapanış |
|---|---:|---:|---:|---:|
| 1.5 Üst | 227 | 181/46 | 181/46 | 0.5135 / 0.5115 |
| 2.5 Üst | 227 | 134/93 | 129/98 | 0.6813 / 0.6717 |
| 3.5 Üst | 227 | 151/76 | 150/77 | 0.6192 / 0.6236 |
| 4.5 Üst | 227 | 185/42 | 185/42 | 0.4626 / 0.4625 |
| KG Var | 227 | 133/94 | 137/90 | 0.6766 / 0.6624 |
| Ev 1.5 Üst | 227 | 137/90 | 139/88 | 0.6458 / 0.6505 |
| Dep 1.5 Üst | 227 | 149/78 | 149/78 | 0.6277 / 0.6223 |

## Nesine oran hareketleri

Başlama gününe göre son veri bulunan günde, maç öncesi ilk ve son kayıt arasında en çok değişen 10 oran. Son üç günün en büyük değişimleri (gün başına 300) ve iki gözlem saati [panel verisinde](panel.json); ham oranlar `nesine.jsonl` defterinde.

| Gün (TSİ) | Maç | Pazar | İlk | Son | Değişim |
|---|---|---|---:|---:|---:|
| 2027-01-02 | Coleraine FC – Carrick Rangers | Skor 1-3 | 59.00 | 94.00 | +59.32% |
| 2027-01-02 | Queen of the South – Alloa | 6+ Gol | 7.46 | 11.75 | +57.51% |
| 2027-01-02 | Sydney FC – Brisbane Roar | Skor 0-3 | 60.00 | 94.00 | +56.67% |
| 2027-01-02 | Spalding United – Hereford United | 6+ Gol | 9.78 | 15.20 | +55.42% |
| 2027-01-02 | Southport – Chorley | 6+ Gol | 11.45 | 17.60 | +53.71% |
| 2027-01-02 | Coleraine FC – Carrick Rangers | Skor 3-3 | 59.00 | 90.00 | +52.54% |
| 2027-01-02 | Queen of the South – Alloa | MS 1 + 4.5 Üst | 7.12 | 10.85 | +52.39% |
| 2027-01-02 | Coleraine FC – Carrick Rangers | Skor 2-3 | 48.00 | 72.00 | +50.00% |
| 2027-01-02 | Hednesford Town – Macclesfield Town | 6+ Gol | 11.85 | 17.75 | +49.79% |
| 2027-01-02 | Coleraine FC – Carrick Rangers | MS 2 + 3.5 Üst | 23.15 | 34.50 | +49.03% |
