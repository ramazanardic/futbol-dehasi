# Motor ve oran paneli

[Etkileşimli paneli indir](https://raw.githubusercontent.com/ramazanardic/futbol-dehasi/main/reports/ileri_kayit/panel.html). İndirilen HTML dosyasını tarayıcıda açınca veriler dakikada bir yenilenir.

Son kayıt turu (UTC) 2026-12-14T11:22:55+00:00.
Maç öncesi tahmin 658, doğrulanmış sonuç 404.

## Aynı maçlarda 1X2 kör testi

Karışım iki motora eşit ağırlıkla başlar. Bir maç için yalnız tahmin anından önce deftere giren sonuçlara göre ağırlık öğrenir. Brier ve log-loss düştükçe olasılık tahmini iyileşir.

| Motor | Maç | İsabet | Brier | Log-loss |
|---|---:|---:|---:|---:|
| Pro | 146 | %54.1 | 0.5805 | 0.9740 |
| Kapanış | 146 | %55.5 | 0.5589 | 0.9443 |
| Öğrenen karışım | 146 | %53.4 | 0.5675 | 0.9561 |

## Nesine oran hareketleri

Başlama gününe göre son veri bulunan günde, maç öncesi ilk ve son kayıt arasında en çok değişen 10 oran. Tüm değişimler ve iki gözlem saati [panel verisinde](panel.json).

| Gün (TSİ) | Maç | Pazar | İlk | Son | Değişim |
|---|---|---|---:|---:|---:|
| 2026-12-14 | PFK Turan Tovuz – Araz-Naxçivan PFK | MS 2 | 6.59 | 4.75 | -27.92% |
| 2026-12-14 | PFK Turan Tovuz – Araz-Naxçivan PFK | Hnd(-1) 1 | 1.68 | 2.11 | +25.60% |
| 2026-12-14 | PFK Turan Tovuz – Araz-Naxçivan PFK | Hnd(-1) 2 | 2.56 | 1.98 | -22.66% |
| 2026-12-14 | PFK Turan Tovuz – Araz-Naxçivan PFK | 2Y 2 | 5.72 | 4.43 | -22.55% |
| 2026-12-14 | PFK Turan Tovuz – Araz-Naxçivan PFK | MS X | 4.25 | 3.46 | -18.59% |
| 2026-12-14 | Antigua GFC – Xelajú MC | 2.5 Üst | 1.43 | 1.69 | +18.18% |
| 2026-12-14 | Marathón – Motagua | MS 2 | 3.58 | 4.23 | +18.16% |
| 2026-12-14 | Police Tero F.C. – Chiangmai United | 2.5 Alt | 1.67 | 1.94 | +16.17% |
| 2026-12-14 | Antigua GFC – Xelajú MC | 2.5 Alt | 1.82 | 1.53 | -15.93% |
| 2026-12-14 | PFK Turan Tovuz – Araz-Naxçivan PFK | MS 1 | 1.16 | 1.34 | +15.52% |
