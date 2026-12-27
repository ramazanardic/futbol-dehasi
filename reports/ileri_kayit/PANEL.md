# Motor ve oran paneli

[Etkileşimli paneli indir](https://raw.githubusercontent.com/ramazanardic/futbol-dehasi/main/reports/ileri_kayit/panel.html). İndirilen HTML dosyasını tarayıcıda açınca veriler dakikada bir yenilenir.

Son kayıt turu (UTC) 2026-12-27T06:44:31+00:00.
Maç öncesi tahmin 1725, doğrulanmış sonuç 1584.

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

Eşleşme kapsamı (sonuç bekleyenler dahil): Pro kaydı yok 1386; eşit pencere dışında 104; ilk kapanış kaydı 67; eşzamanlı araştırma kaydı 168.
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
| 2026-12-27 | Melbourne City FC – Auckland FC | Skor 0-3 | 41.00 | 68.00 | +65.85% |
| 2026-12-27 | Melbourne City FC – Auckland FC | Skor 1-4 | 86.00 | 130.00 | +51.16% |
| 2026-12-27 | Melbourne City FC – Auckland FC | Skor 5-0 | 115.00 | 65.00 | -43.48% |
| 2026-12-27 | Melbourne City FC – Auckland FC | Skor 1-3 | 25.50 | 36.50 | +43.14% |
| 2026-12-27 | Melbourne City FC – Auckland FC | Skor 0-2 | 16.25 | 23.15 | +42.46% |
| 2026-12-27 | Melbourne City FC – Auckland FC | MS 2 + 3.5 Üst | 10.55 | 14.80 | +40.28% |
| 2026-12-27 | Melbourne City FC – Auckland FC | İY Skor 0-2 | 20.75 | 28.50 | +37.35% |
| 2026-12-27 | Melbourne City FC – Auckland FC | MS 2 + KG Yok | 6.00 | 8.21 | +36.83% |
| 2026-12-27 | Melbourne City FC – Auckland FC | İY/MS 2/2 | 5.22 | 7.14 | +36.78% |
| 2026-12-27 | Melbourne City FC – Auckland FC | MS 2 + 4.5 Üst | 17.60 | 24.00 | +36.36% |
