# Motor ve oran paneli

[Etkileşimli paneli indir](https://raw.githubusercontent.com/ramazanardic/futbol-dehasi/main/reports/ileri_kayit/panel.html). İndirilen HTML dosyasını tarayıcıda açınca veriler dakikada bir yenilenir.

Son kayıt turu (UTC) 2027-01-02T13:34:15+00:00.
Maç öncesi tahmin 2157, doğrulanmış sonuç 1891.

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

Eşleşme kapsamı (sonuç bekleyenler dahil): Pro kaydı yok 1701; eşit pencere dışında 105; ilk kapanış kaydı 67; eşzamanlı araştırma kaydı 284.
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
| 2027-01-02 | Sydney FC – Brisbane Roar | Skor 0-3 | 60.00 | 94.00 | +56.67% |
| 2027-01-02 | Sydney FC – Brisbane Roar | Skor 0-2 | 20.65 | 30.50 | +47.70% |
| 2027-01-02 | Cambridge Utd – Mansfield | 6+ Gol | 12.40 | 18.15 | +46.37% |
| 2027-01-02 | Sydney FC – Brisbane Roar | Skor 5-0 | 78.00 | 43.50 | -44.23% |
| 2027-01-02 | Sydney FC – Brisbane Roar | MS 2 + KG Yok | 7.30 | 10.45 | +43.15% |
| 2027-01-02 | Coleraine FC – Carrick Rangers | MS 2 + 3.5 Üst | 23.15 | 33.00 | +42.55% |
| 2027-01-02 | Montrose – Cove Rangers | MS 1 + 3.5 Üst | 6.92 | 9.82 | +41.91% |
| 2027-01-02 | Sydney FC – Brisbane Roar | MS 2 + 2.5 Alt | 8.40 | 11.85 | +41.07% |
| 2027-01-02 | Sydney FC – Brisbane Roar | Skor 5-1 | 75.00 | 44.50 | -40.67% |
| 2027-01-02 | Cambridge Utd – Mansfield | Skor 2-4 | 86.00 | 120.00 | +39.53% |
