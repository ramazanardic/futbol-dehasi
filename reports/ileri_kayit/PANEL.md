# Motor ve oran paneli

[Etkileşimli paneli indir](https://raw.githubusercontent.com/ramazanardic/futbol-dehasi/main/reports/ileri_kayit/panel.html). İndirilen HTML dosyasını tarayıcıda açınca veriler dakikada bir yenilenir.

Son kayıt turu (UTC) 2026-12-17T10:59:54+00:00.
Maç öncesi tahmin 817, doğrulanmış sonuç 696.

## Aynı karar penceresinde 1X2 kör testi

Her iki tahmin de maçtan en az 60 dakika önce ve en fazla 5 dakika arayla kaydedilmiş olmalı.
Öğrenen karışım eşit ağırlıkla, Log-Pool Kapanış ile başlar. İkisi de ağırlığı yalnız karar anından önce bilinen sonuçlardan öğrenir. Brier ve log-loss düştükçe olasılık tahmini iyileşir.

| Motor | Maç | İsabet | Brier | Log-loss |
|---|---:|---:|---:|---:|
| Pro | 67 | %61.2 | 0.5331 | 0.9068 |
| Kapanış | 67 | %53.7 | 0.5364 | 0.9157 |
| Öğrenen karışım | 67 | %56.7 | 0.5326 | 0.9079 |
| Log-Pool karışım | 67 | %53.7 | 0.5358 | 0.9143 |

Eşleşme kapsamı (sonuç bekleyenler dahil): Pro kaydı yok 647; eşit pencere dışında 103; ilk kapanış kaydı 67; eşzamanlı araştırma kaydı 0.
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
| 2026-12-17 | Persib Bandung – Johor Darul Ta'zim | MS X + KG Yok | 5.37 | 8.20 | +52.70% |
| 2026-12-17 | Persib Bandung – Johor Darul Ta'zim | MS 2 + 1.5 Üst | 3.97 | 6.05 | +52.39% |
| 2026-12-17 | Persib Bandung – Johor Darul Ta'zim | 2Y 2 | 3.08 | 4.30 | +39.61% |
| 2026-12-17 | Persib Bandung – Johor Darul Ta'zim | MS 2 + KG Yok | 7.86 | 10.25 | +30.41% |
| 2026-12-17 | Persib Bandung – Johor Darul Ta'zim | MS X + KG Var | 3.29 | 2.41 | -26.75% |
| 2026-12-17 | Persib Bandung – Johor Darul Ta'zim | Hnd(-1) 2 | 1.65 | 2.08 | +26.06% |
| 2026-12-17 | Persib Bandung – Johor Darul Ta'zim | 2.5 Üst + KG Yok | 7.11 | 5.33 | -25.04% |
| 2026-12-17 | Persib Bandung – Johor Darul Ta'zim | MS 2 + KG Var | 3.94 | 4.78 | +21.32% |
| 2026-12-17 | Persib Bandung – Johor Darul Ta'zim | Hnd(-1) 1 | 2.45 | 1.93 | -21.22% |
| 2026-12-17 | Persib Bandung – Johor Darul Ta'zim | MS X + 1.5 Üst | 3.88 | 4.68 | +20.62% |
