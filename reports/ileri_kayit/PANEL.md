# Motor ve oran paneli

[Etkileşimli paneli indir](https://raw.githubusercontent.com/ramazanardic/futbol-dehasi/main/reports/ileri_kayit/panel.html). İndirilen HTML dosyasını tarayıcıda açınca veriler dakikada bir yenilenir.

Son kayıt turu (UTC) 2026-12-17T07:59:51+00:00.
Maç öncesi tahmin 789, doğrulanmış sonuç 693.

## Aynı karar penceresinde 1X2 kör testi

Her iki tahmin de maçtan en az 60 dakika önce ve en fazla 5 dakika arayla kaydedilmiş olmalı.
Öğrenen karışım eşit ağırlıkla, Log-Pool Kapanış ile başlar. İkisi de ağırlığı yalnız karar anından önce bilinen sonuçlardan öğrenir. Brier ve log-loss düştükçe olasılık tahmini iyileşir.

| Motor | Maç | İsabet | Brier | Log-loss |
|---|---:|---:|---:|---:|
| Pro | 67 | %61.2 | 0.5331 | 0.9068 |
| Kapanış | 67 | %53.7 | 0.5364 | 0.9157 |
| Öğrenen karışım | 67 | %56.7 | 0.5326 | 0.9079 |
| Log-Pool karışım | 67 | %53.7 | 0.5358 | 0.9143 |

Eşleşme kapsamı (sonuç bekleyenler dahil): Pro kaydı yok 619; eşit pencere dışında 103; ilk kapanış kaydı 67; eşzamanlı araştırma kaydı 0.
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
| 2026-12-17 | Shan United – Port FC | 2Y 1 | 11.85 | 8.25 | -30.38% |
| 2026-12-17 | Persib Bandung – Johor Darul Ta'zim | MS 2 | 4.54 | 3.32 | -26.87% |
| 2026-12-17 | Persib Bandung – Johor Darul Ta'zim | MS 1 | 1.29 | 1.54 | +19.38% |
| 2026-12-17 | PSM Makassar – Garudayaksa FC | MS 2 | 3.37 | 3.99 | +18.40% |
| 2026-12-17 | PSM Makassar – Garudayaksa FC | 2Y 2 | 3.34 | 3.85 | +15.27% |
| 2026-12-17 | Persib Bandung – Johor Darul Ta'zim | MS X | 3.90 | 3.34 | -14.36% |
| 2026-12-17 | PSM Makassar – Garudayaksa FC | Hnd(-1) 1 | 2.74 | 2.36 | -13.87% |
| 2026-12-17 | PSM Makassar – Garudayaksa FC | Dep 0.5 Alt | 2.42 | 2.09 | -13.64% |
| 2026-12-17 | PSM Makassar – Garudayaksa FC | Hnd(-1) 2 | 1.57 | 1.78 | +13.38% |
| 2026-12-17 | Marathón – Olimpia | 2.5 Üst | 1.72 | 1.92 | +11.63% |
