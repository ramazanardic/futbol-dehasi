# Motor ve oran paneli

[Etkileşimli paneli indir](https://raw.githubusercontent.com/ramazanardic/futbol-dehasi/main/reports/ileri_kayit/panel.html). İndirilen HTML dosyasını tarayıcıda açınca veriler dakikada bir yenilenir.

Son kayıt turu (UTC) 2027-01-02T14:33:21+00:00.
Maç öncesi tahmin 2157, doğrulanmış sonuç 1896.

## Aynı karar penceresinde 1X2 kör testi

Her iki tahmin de maçtan en az 60 dakika önce ve en fazla 5 dakika arayla kaydedilmiş olmalı.
Öğrenen karışım eşit ağırlıkla, Log-Pool Kapanış ile başlar. İkisi de ağırlığı yalnız karar anından önce bilinen sonuçlardan öğrenir. Brier ve log-loss düştükçe olasılık tahmini iyileşir.

| Motor | Maç | İsabet | Brier | Log-loss |
|---|---:|---:|---:|---:|
| Pro | 306 | %53.6 | 0.5902 | 0.9891 |
| Kapanış | 306 | %52.0 | 0.5821 | 0.9780 |
| Öğrenen karışım | 306 | %52.6 | 0.5833 | 0.9796 |
| Log-Pool karışım | 306 | %52.6 | 0.5824 | 0.9784 |

Eşli log-loss farkı (Pro − Kapanış, negatif = Pro iyi): +0.0111, gün kümeli bootstrap 95% aralığı -0.0065 / +0.0309, 306 maç. Sonuç: örneklem küçük (en az 500 eşli maç gerekir): üstünlük iddiası yok.

Eşleşme kapsamı (sonuç bekleyenler dahil): Pro kaydı yok 1701; eşit pencere dışında 105; ilk kapanış kaydı 67; eşzamanlı araştırma kaydı 284.
Eşzamanlı araştırma kaydı varsa ilk Kapanış tahmini değişmez; kıyasta o turda hesaplanan ve Pro ile birlikte arşivlenen Kapanış tahmini kullanılır.

## Aynı karar penceresinde ortak gol pazarları

Yalnız yeni maç önü Pro ve Kapanış kayıtları; eski tahminler sonuçtan geri üretilmez. İkili bir pazarda Alt/Yok, Üst/Var olasılığının tümleyenidir; aynı maç iki kez sayılmaz. Yarı Motoru ayrı ölçülür. Bu tablo bahis getirisi ölçmez.

| Pazar | Maç | Pro doğru/yanlış | Kapanış doğru/yanlış | Log-loss Pro / Kapanış |
|---|---:|---:|---:|---:|
| 1.5 Üst | 226 | 180/46 | 180/46 | 0.5144 / 0.5124 |
| 2.5 Üst | 226 | 134/92 | 129/97 | 0.6811 / 0.6714 |
| 3.5 Üst | 226 | 150/76 | 149/77 | 0.6206 / 0.6250 |
| 4.5 Üst | 226 | 184/42 | 184/42 | 0.4641 / 0.4640 |
| KG Var | 226 | 132/94 | 136/90 | 0.6768 / 0.6626 |
| Ev 1.5 Üst | 226 | 137/89 | 139/87 | 0.6452 / 0.6494 |
| Dep 1.5 Üst | 226 | 148/78 | 148/78 | 0.6291 / 0.6234 |

## Nesine oran hareketleri

Başlama gününe göre son veri bulunan günde, maç öncesi ilk ve son kayıt arasında en çok değişen 10 oran. Son üç günün en büyük değişimleri (gün başına 300) ve iki gözlem saati [panel verisinde](panel.json); ham oranlar `nesine.jsonl` defterinde.

| Gün (TSİ) | Maç | Pazar | İlk | Son | Değişim |
|---|---|---|---:|---:|---:|
| 2027-01-02 | Queen of the South – Alloa | 6+ Gol | 7.46 | 11.90 | +59.52% |
| 2027-01-02 | Coleraine FC – Carrick Rangers | Skor 1-3 | 59.00 | 94.00 | +59.32% |
| 2027-01-02 | Sydney FC – Brisbane Roar | Skor 0-3 | 60.00 | 94.00 | +56.67% |
| 2027-01-02 | Spalding United – Hereford United | 6+ Gol | 9.78 | 15.25 | +55.93% |
| 2027-01-02 | Coleraine FC – Carrick Rangers | Skor 3-3 | 59.00 | 90.00 | +52.54% |
| 2027-01-02 | Coleraine FC – Carrick Rangers | Skor 2-3 | 48.00 | 72.00 | +50.00% |
| 2027-01-02 | Hednesford Town – Macclesfield Town | 6+ Gol | 11.85 | 17.75 | +49.79% |
| 2027-01-02 | Coleraine FC – Carrick Rangers | MS 2 + 3.5 Üst | 23.15 | 34.50 | +49.03% |
| 2027-01-02 | Sydney FC – Brisbane Roar | Skor 0-2 | 20.65 | 30.50 | +47.70% |
| 2027-01-02 | Cambridge Utd – Mansfield | 6+ Gol | 12.40 | 18.15 | +46.37% |
