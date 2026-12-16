# Motor ve oran paneli

[Etkileşimli paneli indir](https://raw.githubusercontent.com/ramazanardic/futbol-dehasi/main/reports/ileri_kayit/panel.html). İndirilen HTML dosyasını tarayıcıda açınca veriler dakikada bir yenilenir.

Son kayıt turu (UTC) 2026-12-16T04:11:21+00:00.
Maç öncesi tahmin 725, doğrulanmış sonuç 642.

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
| 2026-12-16 | Chennaiyin FC – Inter Kashi | MS X + KG Yok | 29.00 | 25.50 | -12.07% |
| 2026-12-16 | Chennaiyin FC – Inter Kashi | MS 2 + 1.5 Üst | 21.15 | 18.80 | -11.11% |
| 2026-12-16 | Persija Jakarta – Madura United FC | MS 2 | 8.25 | 7.63 | -7.52% |
| 2026-12-16 | Chennaiyin FC – Inter Kashi | MS 2 + KG Yok | 24.45 | 22.70 | -7.16% |
| 2026-12-16 | Persija Jakarta – Madura United FC | 2Y 2 | 6.78 | 6.35 | -6.34% |
| 2026-12-16 | Chennaiyin FC – Inter Kashi | 2Y 2 | 9.52 | 8.92 | -6.30% |
| 2026-12-16 | Persija Jakarta – Madura United FC | 2Y KG Var | 3.32 | 3.16 | -4.82% |
| 2026-12-16 | Chennaiyin FC – Inter Kashi | 2.5 Üst + KG Yok | 2.67 | 2.79 | +4.49% |
| 2026-12-16 | Persija Jakarta – Madura United FC | Dep 0.5 Alt | 1.58 | 1.65 | +4.43% |
| 2026-12-16 | Persija Jakarta – Madura United FC | Dep 0.5 Üst | 1.62 | 1.55 | -4.32% |
