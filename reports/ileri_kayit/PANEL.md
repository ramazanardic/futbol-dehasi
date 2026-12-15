# Motor ve oran paneli

[Etkileşimli paneli indir](https://raw.githubusercontent.com/ramazanardic/futbol-dehasi/main/reports/ileri_kayit/panel.html). İndirilen HTML dosyasını tarayıcıda açınca veriler dakikada bir yenilenir.

Son kayıt turu (UTC) 2026-12-15T13:39:58+00:00.
Maç öncesi tahmin 709, doğrulanmış sonuç 615.

## Aynı maçlarda 1X2 kör testi

Karışım iki motora eşit ağırlıkla başlar. Bir maç için yalnız tahmin anından önce deftere giren sonuçlara göre ağırlık öğrenir. Brier ve log-loss düştükçe olasılık tahmini iyileşir.

| Motor | Maç | İsabet | Brier | Log-loss |
|---|---:|---:|---:|---:|
| Pro | 161 | %53.4 | 0.5849 | 0.9797 |
| Kapanış | 161 | %54.7 | 0.5642 | 0.9532 |
| Öğrenen karışım | 161 | %52.8 | 0.5741 | 0.9666 |
| Log-Pool karışım | 161 | %54.7 | 0.5642 | 0.9532 |

## Nesine oran hareketleri

Başlama gününe göre son veri bulunan günde, maç öncesi ilk ve son kayıt arasında en çok değişen 10 oran. Tüm değişimler ve iki gözlem saati [panel verisinde](panel.json).

| Gün (TSİ) | Maç | Pazar | İlk | Son | Değişim |
|---|---|---|---:|---:|---:|
| 2026-12-15 | Colchester United U21 – Coventry City U21 | MS 1 | 3.04 | 5.44 | +78.95% |
| 2026-12-15 | Colchester United U21 – Coventry City U21 | 2Y 1 | 2.98 | 4.50 | +51.01% |
| 2026-12-15 | Colchester United U21 – Coventry City U21 | Hnd(+1) 1 | 1.72 | 2.26 | +31.40% |
| 2026-12-15 | Colchester United U21 – Coventry City U21 | Dep 2.5 Alt | 1.53 | 2.01 | +31.37% |
| 2026-12-15 | Colchester United U21 – Coventry City U21 | MS X | 4.06 | 5.20 | +28.08% |
| 2026-12-15 | Adelaide United – Brisbane Roar | Skor 5-1 | 86.00 | 110.00 | +27.91% |
| 2026-12-15 | Colchester United U21 – Coventry City U21 | Ev 1.5 Üst | 1.52 | 1.92 | +26.32% |
| 2026-12-15 | Fleetwood Town U21 – Sheffield United U21 | Hnd(+1) 2 | 2.74 | 3.43 | +25.18% |
| 2026-12-15 | Colchester United U21 – Coventry City U21 | Hnd(+1) 2 | 2.16 | 1.65 | -23.61% |
| 2026-12-15 | Colchester United U21 – Coventry City U21 | MS 2 | 1.49 | 1.15 | -22.82% |
