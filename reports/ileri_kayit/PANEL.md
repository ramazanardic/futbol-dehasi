# Motor ve oran paneli

[Etkileşimli paneli indir](https://raw.githubusercontent.com/ramazanardic/futbol-dehasi/main/reports/ileri_kayit/panel.html). İndirilen HTML dosyasını tarayıcıda açınca veriler dakikada bir yenilenir.

Son kayıt turu (UTC) 2026-12-17T12:15:02+00:00.
Maç öncesi tahmin 816, doğrulanmış sonuç 697.

## Aynı karar penceresinde 1X2 kör testi

Her iki tahmin de maçtan en az 60 dakika önce ve en fazla 5 dakika arayla kaydedilmiş olmalı.
Öğrenen karışım eşit ağırlıkla, Log-Pool Kapanış ile başlar. İkisi de ağırlığı yalnız karar anından önce bilinen sonuçlardan öğrenir. Brier ve log-loss düştükçe olasılık tahmini iyileşir.

| Motor | Maç | İsabet | Brier | Log-loss |
|---|---:|---:|---:|---:|
| Pro | 67 | %61.2 | 0.5331 | 0.9068 |
| Kapanış | 67 | %53.7 | 0.5364 | 0.9157 |
| Öğrenen karışım | 67 | %56.7 | 0.5326 | 0.9079 |
| Log-Pool karışım | 67 | %53.7 | 0.5358 | 0.9143 |

Eşleşme kapsamı (sonuç bekleyenler dahil): Pro kaydı yok 646; eşit pencere dışında 103; ilk kapanış kaydı 67; eşzamanlı araştırma kaydı 0.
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
| 2026-12-17 | Al-Hilal Riyadh – Abha | MS X + KG Var | 1.37 | 13.50 | +885.40% |
| 2026-12-17 | Atalanta BC – Mjällby AIF | MS X + KG Var | 1.79 | 10.20 | +469.83% |
| 2026-12-17 | Atalanta BC – Mjällby AIF | MS 2 + KG Var | 8.83 | 26.50 | +200.11% |
| 2026-12-17 | Al-Hilal Riyadh – Abha | MS 2 + KG Var | 15.20 | 34.50 | +126.97% |
| 2026-12-17 | Persib Bandung – Johor Darul Ta'zim | MS 2 + KG Var | 5.37 | 11.80 | +119.74% |
| 2026-12-17 | Persib Bandung – Johor Darul Ta'zim | MS 2 + 1.5 Üst | 3.97 | 8.70 | +119.14% |
| 2026-12-17 | Al-Hilal Riyadh – Abha | MS 1 + KG Yok | 34.50 | 1.47 | -95.74% |
| 2026-12-17 | Atalanta BC – Mjällby AIF | MS 1 + KG Yok | 29.00 | 1.66 | -94.28% |
| 2026-12-17 | Persib Bandung – Johor Darul Ta'zim | 2Y 2 | 3.08 | 5.48 | +77.92% |
| 2026-12-17 | Persib Bandung – Johor Darul Ta'zim | MS 2 + KG Yok | 7.86 | 13.25 | +68.58% |
