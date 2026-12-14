# Motor ve oran paneli

[Etkileşimli paneli indir](https://raw.githubusercontent.com/ramazanardic/futbol-dehasi/main/reports/ileri_kayit/panel.html). İndirilen HTML dosyasını tarayıcıda açınca veriler dakikada bir yenilenir.

Son kayıt turu (UTC) 2026-12-14T21:53:51+00:00.
Maç öncesi tahmin 659, doğrulanmış sonuç 611.

## Aynı maçlarda 1X2 kör testi

Karışım iki motora eşit ağırlıkla başlar. Bir maç için yalnız tahmin anından önce deftere giren sonuçlara göre ağırlık öğrenir. Brier ve log-loss düştükçe olasılık tahmini iyileşir.

| Motor | Maç | İsabet | Brier | Log-loss |
|---|---:|---:|---:|---:|
| Pro | 158 | %53.2 | 0.5867 | 0.9821 |
| Kapanış | 158 | %55.1 | 0.5634 | 0.9518 |
| Öğrenen karışım | 158 | %53.2 | 0.5735 | 0.9655 |

## Nesine oran hareketleri

Başlama gününe göre son veri bulunan günde, maç öncesi ilk ve son kayıt arasında en çok değişen 10 oran. Tüm değişimler ve iki gözlem saati [panel verisinde](panel.json).

| Gün (TSİ) | Maç | Pazar | İlk | Son | Değişim |
|---|---|---|---:|---:|---:|
| 2026-12-14 | Blackburn Rovers U21 – Norwich City U21 | MS 2 | 1.94 | 2.68 | +38.14% |
| 2026-12-14 | FC Nordsjælland – Lyngby BK | MS 2 + KG Yok | 15.50 | 20.40 | +31.61% |
| 2026-12-14 | Piast Gliwice – Zaglebie Lubin | Skor 1-4 | 63.00 | 81.00 | +28.57% |
| 2026-12-14 | Piast Gliwice – Zaglebie Lubin | Skor 2-4 | 78.00 | 99.00 | +26.92% |
| 2026-12-14 | Al Sadd – Al-Rayyan | MS 1 + 3.5 Üst | 4.35 | 5.51 | +26.67% |
| 2026-12-14 | Felgueiras 1932 – SC União Torreense | MS 2 + KG Yok | 3.99 | 5.05 | +26.57% |
| 2026-12-14 | Felgueiras 1932 – SC União Torreense | MS 2 | 2.23 | 2.80 | +25.56% |
| 2026-12-14 | Felgueiras 1932 – SC União Torreense | MS X + KG Yok | 4.59 | 5.74 | +25.05% |
| 2026-12-14 | Blackburn Rovers U21 – Norwich City U21 | MS 1 | 2.20 | 1.65 | -25.00% |
| 2026-12-14 | Piast Gliwice – Zaglebie Lubin | Skor 0-4 | 105.00 | 130.00 | +23.81% |
