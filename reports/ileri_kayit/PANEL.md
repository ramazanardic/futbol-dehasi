# Motor ve oran paneli

[Etkileşimli paneli indir](https://raw.githubusercontent.com/ramazanardic/futbol-dehasi/main/reports/ileri_kayit/panel.html). İndirilen HTML dosyasını tarayıcıda açınca veriler dakikada bir yenilenir.

Son kayıt turu (UTC) 2026-12-14T17:38:29+00:00.
Maç öncesi tahmin 659, doğrulanmış sonuç 589.

## Aynı maçlarda 1X2 kör testi

Karışım iki motora eşit ağırlıkla başlar. Bir maç için yalnız tahmin anından önce deftere giren sonuçlara göre ağırlık öğrenir. Brier ve log-loss düştükçe olasılık tahmini iyileşir.

| Motor | Maç | İsabet | Brier | Log-loss |
|---|---:|---:|---:|---:|
| Pro | 155 | %52.9 | 0.5878 | 0.9835 |
| Kapanış | 155 | %54.8 | 0.5623 | 0.9490 |
| Öğrenen karışım | 155 | %52.9 | 0.5726 | 0.9630 |

## Nesine oran hareketleri

Başlama gününe göre son veri bulunan günde, maç öncesi ilk ve son kayıt arasında en çok değişen 10 oran. Tüm değişimler ve iki gözlem saati [panel verisinde](panel.json).

| Gün (TSİ) | Maç | Pazar | İlk | Son | Değişim |
|---|---|---|---:|---:|---:|
| 2026-12-14 | FC Nordsjælland – Lyngby BK | MS 2 + KG Yok | 15.50 | 20.40 | +31.61% |
| 2026-12-14 | Piast Gliwice – Zaglebie Lubin | Skor 1-4 | 63.00 | 81.00 | +28.57% |
| 2026-12-14 | Piast Gliwice – Zaglebie Lubin | Skor 2-4 | 78.00 | 99.00 | +26.92% |
| 2026-12-14 | Al Sadd – Al-Rayyan | MS 1 + 3.5 Üst | 4.35 | 5.51 | +26.67% |
| 2026-12-14 | Piast Gliwice – Zaglebie Lubin | Skor 0-4 | 105.00 | 130.00 | +23.81% |
| 2026-12-14 | Al Sadd – Al-Rayyan | 6+ Gol | 4.37 | 5.33 | +21.97% |
| 2026-12-14 | Piast Gliwice – Zaglebie Lubin | MS 2 + 4.5 Üst | 14.20 | 17.30 | +21.83% |
| 2026-12-14 | FC Nordsjælland – Lyngby BK | MS 2 | 6.34 | 7.72 | +21.77% |
| 2026-12-14 | FC Nordsjælland – Lyngby BK | MS 1 + KG Yok | 23.15 | 28.00 | +20.95% |
| 2026-12-14 | FK Teplice – AC Sparta Praha | MS X + KG Var | 7.64 | 9.22 | +20.68% |
