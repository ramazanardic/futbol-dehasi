# Motor ve oran paneli

[Etkileşimli paneli indir](https://raw.githubusercontent.com/ramazanardic/futbol-dehasi/main/reports/ileri_kayit/panel.html). İndirilen HTML dosyasını tarayıcıda açınca veriler dakikada bir yenilenir.

Son kayıt turu (UTC) 2026-12-16T15:58:24+00:00.
Maç öncesi tahmin 768, doğrulanmış sonuç 649.

## Aynı karar penceresinde 1X2 kör testi

Her iki tahmin de maçtan en az 60 dakika önce ve en fazla 5 dakika arayla kaydedilmiş olmalı.
Öğrenen karışım eşit ağırlıkla, Log-Pool Kapanış ile başlar. İkisi de ağırlığı yalnız karar anından önce bilinen sonuçlardan öğrenir. Brier ve log-loss düştükçe olasılık tahmini iyileşir.

| Motor | Maç | İsabet | Brier | Log-loss |
|---|---:|---:|---:|---:|
| Pro | 66 | %60.6 | 0.5368 | 0.9119 |
| Kapanış | 66 | %53.0 | 0.5419 | 0.9233 |
| Öğrenen karışım | 66 | %56.1 | 0.5369 | 0.9138 |
| Log-Pool karışım | 66 | %53.0 | 0.5410 | 0.9217 |

Eşleşme kapsamı (sonuç bekleyenler dahil): Pro kaydı yok 598; eşit pencere dışında 103; ilk kapanış kaydı 67; eşzamanlı araştırma kaydı 0.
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
| 2026-12-16 | Kashima Antlers – Machida Zelvia | Skor 4-0 | 67.00 | 115.00 | +71.64% |
| 2026-12-16 | Kashima Antlers – Machida Zelvia | Skor 4-1 | 54.00 | 86.00 | +59.26% |
| 2026-12-16 | El-Masry – Ghazl Al-Mehalla | MS 1 + 3.5 Üst | 5.39 | 8.47 | +57.14% |
| 2026-12-16 | Kashima Antlers – Machida Zelvia | Skor 3-0 | 22.30 | 33.00 | +47.98% |
| 2026-12-16 | SC Vianense – CD Mafra | MS 1 | 2.26 | 3.33 | +47.35% |
| 2026-12-16 | El-Masry – Ghazl Al-Mehalla | 4-5 Gol | 4.48 | 6.54 | +45.98% |
| 2026-12-16 | Kashima Antlers – Machida Zelvia | MS 1 + 4.5 Üst | 14.00 | 20.40 | +45.71% |
| 2026-12-16 | Kashima Antlers – Machida Zelvia | Skor 4-2 | 90.00 | 130.00 | +44.44% |
| 2026-12-16 | El-Masry – Ghazl Al-Mehalla | MS X + 2.5 Üst | 19.75 | 28.50 | +44.30% |
| 2026-12-16 | Kashima Antlers – Machida Zelvia | MS 1 + 3.5 Üst | 7.77 | 11.20 | +44.14% |
