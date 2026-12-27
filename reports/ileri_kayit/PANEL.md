# Motor ve oran paneli

[Etkileşimli paneli indir](https://raw.githubusercontent.com/ramazanardic/futbol-dehasi/main/reports/ileri_kayit/panel.html). İndirilen HTML dosyasını tarayıcıda açınca veriler dakikada bir yenilenir.

Son kayıt turu (UTC) 2026-12-27T14:03:20+00:00.
Maç öncesi tahmin 1751, doğrulanmış sonuç 1600.

## Aynı karar penceresinde 1X2 kör testi

Her iki tahmin de maçtan en az 60 dakika önce ve en fazla 5 dakika arayla kaydedilmiş olmalı.
Öğrenen karışım eşit ağırlıkla, Log-Pool Kapanış ile başlar. İkisi de ağırlığı yalnız karar anından önce bilinen sonuçlardan öğrenir. Brier ve log-loss düştükçe olasılık tahmini iyileşir.

| Motor | Maç | İsabet | Brier | Log-loss |
|---|---:|---:|---:|---:|
| Pro | 227 | %52.9 | 0.5983 | 0.9995 |
| Kapanış | 227 | %50.7 | 0.5932 | 0.9932 |
| Öğrenen karışım | 227 | %51.1 | 0.5941 | 0.9943 |
| Log-Pool karışım | 227 | %51.1 | 0.5928 | 0.9926 |

Eşli log-loss farkı (Pro − Kapanış, negatif = Pro iyi): +0.0062, gün kümeli bootstrap 95% aralığı -0.0220 / +0.0246, 227 maç. Sonuç: örneklem küçük (en az 500 eşli maç gerekir): üstünlük iddiası yok.

Eşleşme kapsamı (sonuç bekleyenler dahil): Pro kaydı yok 1406; eşit pencere dışında 104; ilk kapanış kaydı 67; eşzamanlı araştırma kaydı 174.
Eşzamanlı araştırma kaydı varsa ilk Kapanış tahmini değişmez; kıyasta o turda hesaplanan ve Pro ile birlikte arşivlenen Kapanış tahmini kullanılır.

## Aynı karar penceresinde ortak gol pazarları

Yalnız yeni maç önü Pro ve Kapanış kayıtları; eski tahminler sonuçtan geri üretilmez. İkili bir pazarda Alt/Yok, Üst/Var olasılığının tümleyenidir; aynı maç iki kez sayılmaz. Yarı Motoru ayrı ölçülür. Bu tablo bahis getirisi ölçmez.

| Pazar | Maç | Pro doğru/yanlış | Kapanış doğru/yanlış | Log-loss Pro / Kapanış |
|---|---:|---:|---:|---:|
| 1.5 Üst | 147 | 116/31 | 116/31 | 0.5260 / 0.5274 |
| 2.5 Üst | 147 | 88/59 | 87/60 | 0.6839 / 0.6770 |
| 3.5 Üst | 147 | 95/52 | 95/52 | 0.6261 / 0.6269 |
| 4.5 Üst | 147 | 116/31 | 116/31 | 0.4995 / 0.4951 |
| KG Var | 147 | 86/61 | 93/54 | 0.6748 / 0.6618 |
| Ev 1.5 Üst | 147 | 84/63 | 87/60 | 0.6677 / 0.6759 |
| Dep 1.5 Üst | 147 | 96/51 | 93/54 | 0.6247 / 0.6321 |

## Nesine oran hareketleri

Başlama gününe göre son veri bulunan günde, maç öncesi ilk ve son kayıt arasında en çok değişen 10 oran. Son üç günün en büyük değişimleri (gün başına 300) ve iki gözlem saati [panel verisinde](panel.json); ham oranlar `nesine.jsonl` defterinde.

| Gün (TSİ) | Maç | Pazar | İlk | Son | Değişim |
|---|---|---|---:|---:|---:|
| 2026-12-27 | Al-Gharafa SC – Al-Ahli | MS 1 | 4.84 | 8.28 | +71.07% |
| 2026-12-27 | Melbourne City FC – Auckland FC | Skor 0-3 | 41.00 | 68.00 | +65.85% |
| 2026-12-27 | Al-Gharafa SC – Al-Ahli | 2Y 1 | 4.41 | 7.01 | +58.96% |
| 2026-12-27 | Melbourne City FC – Auckland FC | Skor 1-4 | 86.00 | 130.00 | +51.16% |
| 2026-12-27 | Melbourne City FC – Auckland FC | Skor 5-0 | 115.00 | 65.00 | -43.48% |
| 2026-12-27 | Al-Gharafa SC – Al-Ahli | İY 1 | 4.79 | 6.87 | +43.42% |
| 2026-12-27 | Melbourne City FC – Auckland FC | Skor 1-3 | 25.50 | 36.50 | +43.14% |
| 2026-12-27 | Melbourne City FC – Auckland FC | Skor 0-2 | 16.25 | 23.15 | +42.46% |
| 2026-12-27 | Melbourne City FC – Auckland FC | MS 2 + 3.5 Üst | 10.55 | 14.80 | +40.28% |
| 2026-12-27 | Al-Nassr Riyadh – Al-Wasl | Skor 4-0 | 49.50 | 68.00 | +37.37% |
