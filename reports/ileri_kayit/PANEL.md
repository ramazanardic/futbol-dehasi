# Motor ve oran paneli

[Etkileşimli paneli indir](https://raw.githubusercontent.com/ramazanardic/futbol-dehasi/main/reports/ileri_kayit/panel.html). İndirilen HTML dosyasını tarayıcıda açınca veriler dakikada bir yenilenir.

Son kayıt turu (UTC) 2026-12-30T18:09:17+00:00.
Maç öncesi tahmin 1933, doğrulanmış sonuç 1787.

## Aynı karar penceresinde 1X2 kör testi

Her iki tahmin de maçtan en az 60 dakika önce ve en fazla 5 dakika arayla kaydedilmiş olmalı.
Öğrenen karışım eşit ağırlıkla, Log-Pool Kapanış ile başlar. İkisi de ağırlığı yalnız karar anından önce bilinen sonuçlardan öğrenir. Brier ve log-loss düştükçe olasılık tahmini iyileşir.

| Motor | Maç | İsabet | Brier | Log-loss |
|---|---:|---:|---:|---:|
| Pro | 270 | %52.2 | 0.5992 | 1.0012 |
| Kapanış | 270 | %50.4 | 0.5947 | 0.9954 |
| Öğrenen karışım | 270 | %51.1 | 0.5954 | 0.9962 |
| Log-Pool karışım | 270 | %51.1 | 0.5942 | 0.9947 |

Eşli log-loss farkı (Pro − Kapanış, negatif = Pro iyi): +0.0058, gün kümeli bootstrap 95% aralığı -0.0150 / +0.0205, 270 maç. Sonuç: örneklem küçük (en az 500 eşli maç gerekir): üstünlük iddiası yok.

Eşleşme kapsamı (sonuç bekleyenler dahil): Pro kaydı yok 1544; eşit pencere dışında 105; ilk kapanış kaydı 67; eşzamanlı araştırma kaydı 217.
Eşzamanlı araştırma kaydı varsa ilk Kapanış tahmini değişmez; kıyasta o turda hesaplanan ve Pro ile birlikte arşivlenen Kapanış tahmini kullanılır.

## Aynı karar penceresinde ortak gol pazarları

Yalnız yeni maç önü Pro ve Kapanış kayıtları; eski tahminler sonuçtan geri üretilmez. İkili bir pazarda Alt/Yok, Üst/Var olasılığının tümleyenidir; aynı maç iki kez sayılmaz. Yarı Motoru ayrı ölçülür. Bu tablo bahis getirisi ölçmez.

| Pazar | Maç | Pro doğru/yanlış | Kapanış doğru/yanlış | Log-loss Pro / Kapanış |
|---|---:|---:|---:|---:|
| 1.5 Üst | 190 | 150/40 | 150/40 | 0.5232 / 0.5247 |
| 2.5 Üst | 190 | 111/79 | 108/82 | 0.6823 / 0.6775 |
| 3.5 Üst | 190 | 124/66 | 125/65 | 0.6278 / 0.6322 |
| 4.5 Üst | 190 | 153/37 | 153/37 | 0.4796 / 0.4805 |
| KG Var | 190 | 112/78 | 116/74 | 0.6744 / 0.6636 |
| Ev 1.5 Üst | 190 | 110/80 | 112/78 | 0.6597 / 0.6676 |
| Dep 1.5 Üst | 190 | 122/68 | 120/70 | 0.6308 / 0.6370 |

## Nesine oran hareketleri

Başlama gününe göre son veri bulunan günde, maç öncesi ilk ve son kayıt arasında en çok değişen 10 oran. Son üç günün en büyük değişimleri (gün başına 300) ve iki gözlem saati [panel verisinde](panel.json); ham oranlar `nesine.jsonl` defterinde.

| Gün (TSİ) | Maç | Pazar | İlk | Son | Değişim |
|---|---|---|---:|---:|---:|
| 2026-12-31 | C.S. Cartaginés – Deportivo Saprissa | MS 1 | 2.45 | 2.74 | +11.84% |
| 2026-12-31 | C.S. Cartaginés – Deportivo Saprissa | Hnd(+1) 2 | 4.58 | 4.05 | -11.57% |
| 2026-12-31 | C.S. Cartaginés – Deportivo Saprissa | İY 1 | 3.16 | 3.49 | +10.44% |
| 2026-12-31 | C.S. Cartaginés – Deportivo Saprissa | MS 2 | 2.19 | 1.99 | -9.13% |
| 2026-12-31 | C.S. Cartaginés – Deportivo Saprissa | 2Y 1 | 2.78 | 3.03 | +8.99% |
| 2026-12-31 | C.S. Cartaginés – Deportivo Saprissa | Ev 0.5 Alt | 2.31 | 2.14 | -7.36% |
| 2026-12-31 | C.S. Cartaginés – Deportivo Saprissa | İY 2 | 2.87 | 2.67 | -6.97% |
| 2026-12-31 | C.S. Cartaginés – Deportivo Saprissa | 2Y 2 | 2.54 | 2.38 | -6.30% |
| 2026-12-31 | C.S. Cartaginés – Deportivo Saprissa | Hnd(+1) 1 | 1.26 | 1.33 | +5.56% |
| 2026-12-31 | C.S. Cartaginés – Deportivo Saprissa | Dep 1.5 Üst | 2.36 | 2.24 | -5.08% |
