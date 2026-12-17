# Motor ve oran paneli

[Etkileşimli paneli indir](https://raw.githubusercontent.com/ramazanardic/futbol-dehasi/main/reports/ileri_kayit/panel.html). İndirilen HTML dosyasını tarayıcıda açınca veriler dakikada bir yenilenir.

Son kayıt turu (UTC) 2026-12-17T01:44:14+00:00.
Maç öncesi tahmin 771, doğrulanmış sonuç 691.

## Aynı karar penceresinde 1X2 kör testi

Her iki tahmin de maçtan en az 60 dakika önce ve en fazla 5 dakika arayla kaydedilmiş olmalı.
Öğrenen karışım eşit ağırlıkla, Log-Pool Kapanış ile başlar. İkisi de ağırlığı yalnız karar anından önce bilinen sonuçlardan öğrenir. Brier ve log-loss düştükçe olasılık tahmini iyileşir.

| Motor | Maç | İsabet | Brier | Log-loss |
|---|---:|---:|---:|---:|
| Pro | 67 | %61.2 | 0.5331 | 0.9068 |
| Kapanış | 67 | %53.7 | 0.5364 | 0.9157 |
| Öğrenen karışım | 67 | %56.7 | 0.5326 | 0.9079 |
| Log-Pool karışım | 67 | %53.7 | 0.5358 | 0.9143 |

Eşleşme kapsamı (sonuç bekleyenler dahil): Pro kaydı yok 601; eşit pencere dışında 103; ilk kapanış kaydı 67; eşzamanlı araştırma kaydı 0.
Eşzamanlı araştırma kaydı varsa ilk Kapanış tahmini değişmez; kıyasta o turda hesaplanan ve Pro ile birlikte arşivlenen Kapanış tahmini kullanılır.

## Aynı karar penceresinde ortak gol pazarları

Yalnız yeni maç önü Pro ve Kapanış kayıtları; eski tahminler sonuçtan geri üretilmez. İkili bir pazarda Alt/Yok, Üst/Var olasılığının tümleyenidir; aynı maç iki kez sayılmaz. Yarı Motoru ayrı ölçülür. Bu tablo bahis getirisi ölçmez.

| Pazar | Maç | Pro doğru/yanlış | Kapanış doğru/yanlış | Log-loss Pro / Kapanış |
|---|---:|---:|---:|---:|
| 1.5 Üst | 0 | — | — | — |
| 2.5 Üst | 0 | — | — | — |
| 3.5 Üst | 0 | — | — | — |
| 4.5 Üst | 0 | — | — | — |
| KG Var | 0 | — | — | — |
| Ev 1.5 Üst | 0 | — | — | — |
| Dep 1.5 Üst | 0 | — | — | — |

## Nesine oran hareketleri

Başlama gününe göre son veri bulunan günde, maç öncesi ilk ve son kayıt arasında en çok değişen 10 oran. Tüm değişimler ve iki gözlem saati [panel verisinde](panel.json).

| Gün (TSİ) | Maç | Pazar | İlk | Son | Değişim |
|---|---|---|---:|---:|---:|
| 2026-12-17 | Marathón – Olimpia | 2.5 Üst | 1.72 | 1.92 | +11.63% |
| 2026-12-17 | Marathón – Olimpia | 2.5 Alt | 1.50 | 1.38 | -8.00% |
| 2026-12-17 | Marathón – Olimpia | MS X | 2.68 | 2.54 | -5.22% |
| 2026-12-17 | Marathón – Olimpia | 2Y X | 2.13 | 2.03 | -4.69% |
| 2026-12-17 | Marathón – Olimpia | Hnd(-1) 1 | 4.25 | 4.06 | -4.47% |
| 2026-12-17 | Marathón – Olimpia | 2Y 1 | 2.30 | 2.40 | +4.35% |
| 2026-12-17 | Marathón – Olimpia | MS 2 | 2.64 | 2.73 | +3.41% |
| 2026-12-17 | PSM Makassar – Garudayaksa FC | MS X | 3.07 | 2.97 | -3.26% |
| 2026-12-17 | Marathón – Olimpia | Dep 0.5 Alt | 2.33 | 2.27 | -2.58% |
| 2026-12-17 | PSM Makassar – Garudayaksa FC | MS 1 | 1.60 | 1.64 | +2.50% |
