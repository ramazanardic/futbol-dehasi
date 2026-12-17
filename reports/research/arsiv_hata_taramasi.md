# Arşiv hata taraması

Arşiv: 50193 maç (2020-07-01 – 2026-12-15), sızıntısız ileri yürüyen tahmin.

## Yanlışların kaynağı

- MS'te en olası sonucu seçmek: isabet %50,6, motorun kendi beklediği %50,5. İkisi neredeyse eşitse yanlışlar olasılığın söylediği kadardır.
- Yanlış bilinen 24778 maçın %52,5'i beraberlik, %47,4'i diğer takımın galibiyeti. Beraberlik en olası sonuç olarak 105 maçta seçildi.
- Brier ayrışımı (kalibrasyon hatası = düzeltilebilir pay, belirsizlik = futbolun şansı):

  - MS 1: Brier 0.2169; kalibrasyon hatası 0.00011 (Brier'in %0,1'i), ayırma 0.0279, belirsizlik 0.2451
  - MS X: Brier 0.1900; kalibrasyon hatası 0.00008 (Brier'in %0,0'i), ayırma 0.0025, belirsizlik 0.1925
  - MS 2: Brier 0.1902; kalibrasyon hatası 0.00013 (Brier'in %0,1'i), ayırma 0.0234, belirsizlik 0.2137
  - 2.5 Üst: Brier 0.2418; kalibrasyon hatası 0.00009 (Brier'in %0,0'i), ayırma 0.0081, belirsizlik 0.2499
  - KG Var: Brier 0.2459; kalibrasyon hatası 0.00014 (Brier'in %0,1'i), ayırma 0.0034, belirsizlik 0.2493
  - İY X: Brier 0.2393; kalibrasyon hatası 0.00009 (Brier'in %0,0'i), ayırma 0.0025, belirsizlik 0.2417
  - 2Y X: Brier 0.2260; kalibrasyon hatası 0.00011 (Brier'in %0,0'i), ayırma 0.0019, belirsizlik 0.2279

## Sistematik sapmalar

532 grup testi (en az 500 maç), Benjamini-Hochberg %5 sonrası anlamlı: 3. Sapma eksi ise motor az tahmin etmiş (gerçekleşme tahminden yüksek).

- KG Var, kalan lig maçı = 1-3 (3058 maç): tahmin %54,0, gerçek %57,8, sapma -3.77 puan (z -4.66); 6 sezonun 6'inde aynı yön
- MS 2, olasılık ondalığı = 0 (5020 maç): tahmin %9,3, gerçek %7,7, sapma +1.63 puan (z +4.06); 7 sezonun 6'inde aynı yön
- KG Var, ay = 5 (3354 maç): tahmin %53,8, gerçek %56,4, sapma -2.67 puan (z -3.63); 6 sezonun 6'inde aynı yön

Sınırda kalanlar (|z| ≥ 2,5, düzeltme sonrası anlamlı değil):

- 2.5 Üst, ay = 5 (3354 maç): sapma -2.55 puan (z -3.52); 6 sezonun 6'inde aynı yön
- MS X, lig = I2 (2511 maç): sapma -3.21 puan (z -3.40); 7 sezonun 7'inde aynı yön
- 2.5 Üst, kalan lig maçı = 1-3 (3058 maç): sapma -2.83 puan (z -3.31); 6 sezonun 5'inde aynı yön
- 2Y X, lig = E2 (3530 maç): sapma +2.48 puan (z +3.26); 7 sezonun 6'inde aynı yön
- KG Var, sezon = 2023 (7796 maç): sapma -1.52 puan (z -3.17); 1 sezonun 1'inde aynı yön
- KG Var, lig = I2 (2511 maç): sapma -3.13 puan (z -3.13); 7 sezonun 6'inde aynı yön
- MS 1, ay = 1 (4770 maç): sapma +2.03 puan (z +3.10); 6 sezonun 6'inde aynı yön
- MS 1, lig = G1 (1554 maç): sapma +3.51 puan (z +3.09); 7 sezonun 6'inde aynı yön
- MS 1, favori farkı ondalığı = 0 (5020 maç): sapma +1.92 puan (z +3.05); 7 sezonun 6'inde aynı yön
- MS X, lig = N1 (1977 maç): sapma -2.77 puan (z -2.92); 7 sezonun 6'inde aynı yön
