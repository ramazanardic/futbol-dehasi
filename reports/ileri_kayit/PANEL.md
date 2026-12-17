# Motor ve oran paneli

[Etkileşimli paneli indir](https://raw.githubusercontent.com/ramazanardic/futbol-dehasi/main/reports/ileri_kayit/panel.html). İndirilen HTML dosyasını tarayıcıda açınca veriler dakikada bir yenilenir.

Son kayıt turu (UTC) 2026-12-17T15:15:26+00:00.
Maç öncesi tahmin 818, doğrulanmış sonuç 701.

## Aynı karar penceresinde 1X2 kör testi

Her iki tahmin de maçtan en az 60 dakika önce ve en fazla 5 dakika arayla kaydedilmiş olmalı.
Öğrenen karışım eşit ağırlıkla, Log-Pool Kapanış ile başlar. İkisi de ağırlığı yalnız karar anından önce bilinen sonuçlardan öğrenir. Brier ve log-loss düştükçe olasılık tahmini iyileşir.

| Motor | Maç | İsabet | Brier | Log-loss |
|---|---:|---:|---:|---:|
| Pro | 67 | %61.2 | 0.5331 | 0.9068 |
| Kapanış | 67 | %53.7 | 0.5364 | 0.9157 |
| Öğrenen karışım | 67 | %56.7 | 0.5326 | 0.9079 |
| Log-Pool karışım | 67 | %53.7 | 0.5358 | 0.9143 |

Eşleşme kapsamı (sonuç bekleyenler dahil): Pro kaydı yok 648; eşit pencere dışında 103; ilk kapanış kaydı 67; eşzamanlı araştırma kaydı 0.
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
| 2026-12-17 | Persib Bandung – Johor Darul Ta'zim | MS 2 + KG Var | 5.37 | 11.80 | +119.74% |
| 2026-12-17 | Persib Bandung – Johor Darul Ta'zim | MS 2 + 1.5 Üst | 3.97 | 8.70 | +119.14% |
| 2026-12-17 | Persib Bandung – Johor Darul Ta'zim | 2Y 2 | 3.08 | 5.48 | +77.92% |
| 2026-12-17 | Persib Bandung – Johor Darul Ta'zim | MS 2 + KG Yok | 7.86 | 13.25 | +68.58% |
| 2026-12-17 | Persib Bandung – Johor Darul Ta'zim | Hnd(-1) 2 | 1.65 | 2.59 | +56.97% |
| 2026-12-17 | Persib Bandung – Johor Darul Ta'zim | MS X + KG Var | 3.94 | 5.79 | +46.95% |
| 2026-12-17 | Inter Club d'Escaldes – AGF Aarhus | MS 1 + 3.5 Üst | 18.80 | 27.50 | +46.28% |
| 2026-12-17 | Persib Bandung – Johor Darul Ta'zim | MS X + 1.5 Üst | 3.88 | 5.63 | +45.10% |
| 2026-12-17 | Inter Club d'Escaldes – AGF Aarhus | Skor 3-1 | 49.00 | 71.00 | +44.90% |
| 2026-12-17 | Persib Bandung – Johor Darul Ta'zim | 2.5 Üst + KG Yok | 7.11 | 4.17 | -41.35% |
