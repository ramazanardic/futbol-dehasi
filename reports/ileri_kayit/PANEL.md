# Motor ve oran paneli

[Etkileşimli paneli indir](https://raw.githubusercontent.com/ramazanardic/futbol-dehasi/main/reports/ileri_kayit/panel.html). İndirilen HTML dosyasını tarayıcıda açınca veriler dakikada bir yenilenir.

Son kayıt turu (UTC) 2026-12-14T09:07:48+00:00.
Maç öncesi tahmin 642, doğrulanmış sonuç 402.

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
| 2026-12-14 | Antigua GFC – Xelajú MC | 2.5 Üst | 1.43 | 1.69 | +18.18% |
| 2026-12-14 | Marathón – Motagua | MS 2 | 3.58 | 4.23 | +18.16% |
| 2026-12-14 | Antigua GFC – Xelajú MC | 2.5 Alt | 1.82 | 1.53 | -15.93% |
| 2026-12-14 | Persik Kediri – Persijap Jepara | MS 2 | 6.36 | 7.09 | +11.48% |
| 2026-12-14 | Antigua GFC – Xelajú MC | MS X | 3.82 | 3.48 | -8.90% |
| 2026-12-14 | Police Tero F.C. – Chiangmai United | MS 1 | 2.02 | 2.18 | +7.92% |
| 2026-12-14 | PSIM Yogyakarta – Arema | MS 2 | 2.81 | 3.01 | +7.12% |
| 2026-12-14 | Al Sadd – Al-Rayyan | 2.5 Alt | 2.87 | 2.67 | -6.97% |
| 2026-12-14 | FC ZED – Petrojet | MS 2 + 3.5 Üst | 15.30 | 14.30 | -6.54% |
| 2026-12-14 | CD Guadalajara – Cruz Azul | İY/MS 0/2 | 6.58 | 7.01 | +6.53% |
