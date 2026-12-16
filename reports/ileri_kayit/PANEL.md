# Motor ve oran paneli

[Etkileşimli paneli indir](https://raw.githubusercontent.com/ramazanardic/futbol-dehasi/main/reports/ileri_kayit/panel.html). İndirilen HTML dosyasını tarayıcıda açınca veriler dakikada bir yenilenir.

Son kayıt turu (UTC) 2026-12-16T09:26:45+00:00.
Maç öncesi tahmin 760, doğrulanmış sonuç 642.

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
| 2026-12-16 | Kashima Antlers – Machida Zelvia | Skor 4-0 | 67.00 | 115.00 | +71.64% |
| 2026-12-16 | Kashima Antlers – Machida Zelvia | Skor 4-1 | 54.00 | 86.00 | +59.26% |
| 2026-12-16 | Kashima Antlers – Machida Zelvia | Skor 3-0 | 22.30 | 33.00 | +47.98% |
| 2026-12-16 | Kashima Antlers – Machida Zelvia | MS 1 + 4.5 Üst | 14.00 | 20.40 | +45.71% |
| 2026-12-16 | Kashima Antlers – Machida Zelvia | Skor 4-2 | 90.00 | 130.00 | +44.44% |
| 2026-12-16 | Kashima Antlers – Machida Zelvia | MS 1 + 3.5 Üst | 7.77 | 11.20 | +44.14% |
| 2026-12-16 | Kashima Antlers – Machida Zelvia | Skor 0-4 | 94.00 | 59.00 | -37.23% |
| 2026-12-16 | Kashima Antlers – Machida Zelvia | Hnd(-1) 1 | 4.40 | 6.02 | +36.82% |
| 2026-12-16 | Kashima Antlers – Machida Zelvia | Skor 3-1 | 18.25 | 24.85 | +36.16% |
| 2026-12-16 | Kashima Antlers – Machida Zelvia | İY Skor 2-0 | 14.30 | 19.30 | +34.97% |
