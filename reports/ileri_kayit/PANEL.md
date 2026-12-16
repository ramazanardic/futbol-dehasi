# Motor ve oran paneli

[Etkileşimli paneli indir](https://raw.githubusercontent.com/ramazanardic/futbol-dehasi/main/reports/ileri_kayit/panel.html). İndirilen HTML dosyasını tarayıcıda açınca veriler dakikada bir yenilenir.

Son kayıt turu (UTC) 2026-12-16T08:26:45+00:00.
Maç öncesi tahmin 759, doğrulanmış sonuç 642.

## Aynı maçlarda 1X2 kör testi

Karışım iki motora eşit ağırlıkla başlar. Bir maç için yalnız tahmin anından önce deftere giren sonuçlara göre ağırlık öğrenir. Brier ve log-loss düştükçe olasılık tahmini iyileşir.

| Motor | Maç | İsabet | Brier | Log-loss |
|---|---:|---:|---:|---:|
| Pro | 168 | %53.6 | 0.5847 | 0.9793 |
| Kapanış | 168 | %54.2 | 0.5638 | 0.9527 |
| Öğrenen karışım | 168 | %52.4 | 0.5733 | 0.9655 |
| Log-Pool karışım | 168 | %54.2 | 0.5638 | 0.9527 |

## Nesine oran hareketleri

Başlama gününe göre son veri bulunan günde, maç öncesi ilk ve son kayıt arasında en çok değişen 10 oran. Tüm değişimler ve iki gözlem saati [panel verisinde](panel.json).

| Gün (TSİ) | Maç | Pazar | İlk | Son | Değişim |
|---|---|---|---:|---:|---:|
| 2026-12-16 | Kashima Antlers – Machida Zelvia | Skor 4-0 | 67.00 | 105.00 | +56.72% |
| 2026-12-16 | Kashima Antlers – Machida Zelvia | Skor 4-1 | 54.00 | 80.00 | +48.15% |
| 2026-12-16 | Kashima Antlers – Machida Zelvia | Skor 4-2 | 90.00 | 125.00 | +38.89% |
| 2026-12-16 | Kashima Antlers – Machida Zelvia | MS 1 + 4.5 Üst | 14.00 | 19.10 | +36.43% |
| 2026-12-16 | Kashima Antlers – Machida Zelvia | Skor 3-0 | 22.30 | 30.00 | +34.53% |
| 2026-12-16 | Kashima Antlers – Machida Zelvia | MS 1 + 3.5 Üst | 7.77 | 10.40 | +33.85% |
| 2026-12-16 | Persija Jakarta – Madura United FC | MS 2 | 8.25 | 5.58 | -32.36% |
| 2026-12-16 | Kashima Antlers – Machida Zelvia | Skor 0-4 | 94.00 | 65.00 | -30.85% |
| 2026-12-16 | Persija Jakarta – Madura United FC | 2Y 2 | 6.78 | 4.92 | -27.43% |
| 2026-12-16 | Kashima Antlers – Machida Zelvia | Hnd(-1) 1 | 4.40 | 5.60 | +27.27% |
