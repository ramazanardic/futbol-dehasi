# Meta model · ileriye dönük denetim

meta-v1 · 22 pazar ailesi · 922 tekil maç-pazar kaydı · 450 sonuçlanan kayıt.

Yalnız maç öncesinde dondurulan ilk tahmin ölçülür. Araştırma çıktısıdır. Canlı seçimleri değiştirmez. Az örnekte motor aynen korunur.

## Aynı maçlarda karşılaştırma

Kayıp ve Brier için küçük değer daha iyi. ECE, en olası sonucun 10 bantlı kalibrasyon hatasıdır. Fark aralığı meta eksi referans için gün bazlı %95 bootstrap aralığıdır. 30 günden önce aralık verilmez. Çoklu karşılaştırmalar keşif amaçlıdır.

| Pazar | Durum | Pro dahil | Maç | Kaynak | Log-loss | Brier | ECE | Fark aralığı |
|---|---|---|---:|---|---:|---:|---:|---|
| 1.5 | yetersiz_ornek | Hayır | 14 | meta | 0.7377 | 0.5325 | 0.2787 | — |
| 1.5 | yetersiz_ornek | Hayır | 14 | motor | 0.7377 | 0.5325 | 0.2787 | — |
| 1.5 | yetersiz_ornek | Hayır | 14 | nesine | 0.8313 | 0.5871 | 0.2369 | — |
| 2.5 | deneysel | Hayır | 32 | meta | 0.6489 | 0.4581 | 0.0382 | — |
| 2.5 | deneysel | Hayır | 32 | motor | 0.6489 | 0.4580 | 0.0382 | — |
| 2.5 | deneysel | Hayır | 32 | nesine | 0.6429 | 0.4542 | 0.0634 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 24 | meta | 1.1488 | 0.6350 | 0.0810 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 24 | motor | 1.1488 | 0.6350 | 0.0810 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 24 | nesine | 1.1542 | 0.6357 | 0.0869 | — |
| 2Y | yetersiz_ornek | Hayır | 33 | meta | 1.1058 | 0.6674 | 0.1292 | — |
| 2Y | yetersiz_ornek | Hayır | 33 | motor | 1.1058 | 0.6674 | 0.1292 | — |
| 2Y | yetersiz_ornek | Hayır | 33 | nesine | 1.1142 | 0.6706 | 0.1037 | — |
| 2Y KG | yetersiz_ornek | Hayır | 24 | meta | 0.4617 | 0.2800 | 0.1613 | — |
| 2Y KG | yetersiz_ornek | Hayır | 24 | motor | 0.4617 | 0.2800 | 0.1613 | — |
| 2Y KG | yetersiz_ornek | Hayır | 24 | nesine | 0.4229 | 0.2473 | 0.1065 | — |
| 3.5 | yetersiz_ornek | Hayır | 23 | meta | 0.5460 | 0.3603 | 0.1358 | — |
| 3.5 | yetersiz_ornek | Hayır | 23 | motor | 0.5460 | 0.3603 | 0.1358 | — |
| 3.5 | yetersiz_ornek | Hayır | 23 | nesine | 0.5153 | 0.3394 | 0.1837 | — |
| 4.5 | yetersiz_ornek | Hayır | 7 | meta | 0.8424 | 0.6331 | 0.3051 | — |
| 4.5 | yetersiz_ornek | Hayır | 7 | motor | 0.8424 | 0.6331 | 0.3051 | — |
| 4.5 | yetersiz_ornek | Hayır | 7 | nesine | 1.0552 | 0.7654 | 0.4105 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 17 | meta | 0.6607 | 0.4695 | 0.0523 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 17 | motor | 0.6607 | 0.4695 | 0.0523 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 17 | nesine | 0.6561 | 0.4664 | 0.1144 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 24 | meta | 0.9975 | 0.5995 | 0.1282 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 24 | motor | 0.9975 | 0.5995 | 0.1282 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 24 | nesine | 0.9846 | 0.5921 | 0.0772 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 26 | meta | 0.5529 | 0.3650 | 0.1877 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 26 | motor | 0.5529 | 0.3650 | 0.1877 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 26 | nesine | 0.5158 | 0.3336 | 0.1502 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 24 | meta | 1.1900 | 0.6665 | 0.0489 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 24 | motor | 1.1900 | 0.6665 | 0.0489 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 24 | nesine | 1.1958 | 0.6690 | 0.1115 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 18 | meta | 0.9649 | 0.5712 | 0.1840 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 18 | motor | 0.9649 | 0.5712 | 0.1840 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 18 | nesine | 0.9721 | 0.5705 | 0.1282 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 22 | meta | 1.0184 | 0.6200 | 0.1333 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 22 | motor | 1.0184 | 0.6200 | 0.1333 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 22 | nesine | 1.0738 | 0.6496 | 0.1980 | — |
| KG | yetersiz_ornek | Hayır | 33 | meta | 0.6658 | 0.4727 | 0.1269 | — |
| KG | yetersiz_ornek | Hayır | 33 | motor | 0.6658 | 0.4727 | 0.1269 | — |
| KG | yetersiz_ornek | Hayır | 33 | nesine | 0.6621 | 0.4686 | 0.0652 | — |
| MS | deneysel | Hayır | 25 | meta | 1.1002 | 0.6895 | 0.1872 | — |
| MS | deneysel | Hayır | 25 | motor | 1.0991 | 0.6888 | 0.1868 | — |
| MS | deneysel | Hayır | 25 | nesine | 1.1434 | 0.7228 | 0.2348 | — |
| MS | deneysel | Evet | 6 | meta | 1.0591 | 0.6375 | 0.2814 | — |
| MS | deneysel | Evet | 6 | motor | 1.0592 | 0.6370 | 0.4530 | — |
| MS | deneysel | Evet | 6 | nesine | 1.0465 | 0.6284 | 0.4512 | — |
| MS | deneysel | Evet | 6 | pro | 1.0686 | 0.6502 | 0.2415 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 17 | meta | 1.6587 | 0.7501 | 0.1547 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 17 | motor | 1.6587 | 0.7501 | 0.1547 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 17 | nesine | 1.6639 | 0.7444 | 0.2568 | — |
| MS & KG | yetersiz_ornek | Hayır | 24 | meta | 1.6664 | 0.8016 | 0.1626 | — |
| MS & KG | yetersiz_ornek | Hayır | 24 | motor | 1.6664 | 0.8016 | 0.1626 | — |
| MS & KG | yetersiz_ornek | Hayır | 24 | nesine | 1.9690 | 0.8580 | 0.0943 | — |
| İY | deneysel | Hayır | 8 | meta | 1.0701 | 0.6453 | 0.2162 | — |
| İY | deneysel | Hayır | 8 | motor | 1.0701 | 0.6453 | 0.2161 | — |
| İY | deneysel | Hayır | 8 | nesine | 1.0729 | 0.6471 | 0.2658 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 25 | meta | 0.5923 | 0.4018 | 0.1888 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 25 | motor | 0.5923 | 0.4018 | 0.1888 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 25 | nesine | 0.5833 | 0.3937 | 0.1745 | — |
| İY KG | yetersiz_ornek | Hayır | 16 | meta | 0.4726 | 0.2974 | 0.0457 | — |
| İY KG | yetersiz_ornek | Hayır | 16 | motor | 0.4726 | 0.2974 | 0.0457 | — |
| İY KG | yetersiz_ornek | Hayır | 16 | nesine | 0.4711 | 0.3001 | 0.1119 | — |
| İY/MS | deneysel | Hayır | 8 | meta | 2.1292 | 0.9102 | 0.2706 | — |
| İY/MS | deneysel | Hayır | 8 | motor | 2.1264 | 0.9089 | 0.2686 | — |
| İY/MS | deneysel | Hayır | 8 | nesine | 2.1276 | 0.9172 | 0.2918 | — |

## İlk Motor ve piyasa motoru (yalnız ortak maçlar)

| Pazar | Maç | İlk log-loss | Temel log-loss | İlk Brier | Temel Brier |
|---|---:|---:|---:|---:|---:|
| 1.5 | 8 | 0.8843 | 0.7078 | 0.5909 | 0.5031 |
| 2.5 | 14 | 0.7536 | 0.6752 | 0.5493 | 0.4819 |
| 2.5 & KG | 13 | 1.3084 | 1.1934 | 0.7049 | 0.6599 |
| 2Y | 15 | 1.2162 | 1.1889 | 0.7708 | 0.7407 |
| 2Y KG | 9 | 0.4933 | 0.4625 | 0.2958 | 0.2804 |
| 3.5 | 11 | 0.6186 | 0.5511 | 0.4029 | 0.3646 |
| 4.5 | 4 | 0.4360 | 0.5751 | 0.2825 | 0.3842 |
| KG | 15 | 0.6564 | 0.6473 | 0.4645 | 0.4543 |
| MS | 14 | 1.2878 | 1.1831 | 0.7927 | 0.7456 |
| MS & 2.5 | 8 | 1.6848 | 1.7280 | 0.8159 | 0.8108 |
| İY | 5 | 1.1465 | 1.1988 | 0.7241 | 0.7293 |
| İY 1.5 | 10 | 0.7828 | 0.7204 | 0.5751 | 0.5249 |
| İY KG | 6 | 0.4592 | 0.4459 | 0.2845 | 0.2735 |
| İY/MS | 5 | 1.8744 | 1.9625 | 0.8531 | 0.8702 |

## İlk Motor, Kapanış ve Nesine (aynı üçlü örnek)

Yalnız sonuçlanmış ve tahmin dondurulurken kaynak zamanı doğrulanmış maçlar. Kapanış, o anda kayıtlı piyasa-temelli motordur; daha sonra oluşan kapanış fiyatı değildir. Nesine, aynı satırdaki marjı çıkarılmış olasılıktır. Sıra: İlk / Kapanış / Nesine. Daha düşük kayıp ve Brier daha iyi. Bu tablo kârlılık veya kaynak bağımsızlığı kanıtı değildir.

| Pazar | Ortak/taze | İlk doğru | Kapanış doğru | Nesine doğru | Log-loss (İ/K/N) | Brier (İ/K/N) |
|---|---:|---:|---:|---:|---:|---:|
| 1.5 | 8/14 | 5/8 | 5/8 | 5/8 | 0.8843 / 0.7078 / 0.7906 | 0.5909 / 0.5031 / 0.5490 |
| 2.5 | 14/32 | 7/14 | 9/14 | 9/14 | 0.7536 / 0.6752 / 0.6723 | 0.5493 / 0.4819 / 0.4790 |
| 2.5 & KG | 13/24 | 5/13 | 7/13 | 6/13 | 1.3084 / 1.1934 / 1.1980 | 0.7049 / 0.6599 / 0.6587 |
| 2Y | 15/33 | 3/15 | 4/15 | 3/15 | 1.2162 / 1.1889 / 1.2171 | 0.7708 / 0.7407 / 0.7586 |
| 2Y KG | 9/24 | 8/9 | 8/9 | 8/9 | 0.4933 / 0.4625 / 0.4142 | 0.2958 / 0.2804 / 0.2432 |
| 3.5 | 11/23 | 9/11 | 9/11 | 9/11 | 0.6186 / 0.5511 / 0.5110 | 0.4029 / 0.3646 / 0.3343 |
| 4.5 | 4/7 | 3/4 | 3/4 | 3/4 | 0.4360 / 0.5751 / 0.6909 | 0.2825 / 0.3842 / 0.4333 |
| Dep 1.5 | 0/17 | — | — | — | — | — |
| En Çok Gol Yarı | 0/24 | — | — | — | — | — |
| Ev 1.5 | 0/26 | — | — | — | — | — |
| Gol Aralığı | 0/24 | — | — | — | — | — |
| Hnd(+1) | 0/18 | — | — | — | — | — |
| Hnd(-1) | 0/22 | — | — | — | — | — |
| KG | 15/33 | 9/15 | 11/15 | 11/15 | 0.6564 / 0.6473 / 0.6324 | 0.4645 / 0.4543 / 0.4399 |
| MS | 14/31 | 6/14 | 4/14 | 4/14 | 1.2878 / 1.1831 / 1.2332 | 0.7927 / 0.7456 / 0.7797 |
| MS & 2.5 | 8/17 | 2/8 | 2/8 | 2/8 | 1.6848 / 1.7280 / 1.7222 | 0.8159 / 0.8108 / 0.8088 |
| MS & KG | 0/24 | — | — | — | — | — |
| İY | 5/8 | 1/5 | 2/5 | 1/5 | 1.1465 / 1.1988 / 1.2287 | 0.7241 / 0.7293 / 0.7489 |
| İY 1.5 | 10/25 | 5/10 | 5/10 | 5/10 | 0.7828 / 0.7204 / 0.7650 | 0.5751 / 0.5249 / 0.5623 |
| İY KG | 6/16 | 5/6 | 5/6 | 5/6 | 0.4592 / 0.4459 / 0.4072 | 0.2845 / 0.2735 / 0.2565 |
| İY/MS | 5/8 | 1/5 | 0/5 | 0/5 | 1.8744 / 1.9625 / 1.9268 | 0.8531 / 0.8702 / 0.8699 |

### Üçünün de en olası seçimi ≥ 1.25 olan ortak maçlar

| Pazar | Ortak maç | İlk doğru | Kapanış doğru | Nesine doğru |
|---|---:|---:|---:|---:|
| 1.5 | 2 | 1/2 | 1/2 | 1/2 |
| 2.5 | 13 | 6/13 | 8/13 | 8/13 |
| 2.5 & KG | 13 | 5/13 | 7/13 | 6/13 |
| 2Y | 14 | 3/14 | 4/14 | 3/14 |
| 2Y KG | 2 | 2/2 | 2/2 | 2/2 |
| 3.5 | 7 | 7/7 | 6/7 | 6/7 |
| 4.5 | 0 | — | — | — |
| KG | 14 | 8/14 | 10/14 | 10/14 |
| MS | 12 | 6/12 | 4/12 | 4/12 |
| MS & 2.5 | 8 | 2/8 | 2/8 | 2/8 |
| İY | 5 | 1/5 | 2/5 | 1/5 |
| İY 1.5 | 7 | 5/7 | 4/7 | 4/7 |
| İY KG | 0 | — | — | — |
| İY/MS | 5 | 1/5 | 0/5 | 0/5 |

## Meta modelin en olası sonucuna göre oran bantları

Alt sınır dahil. Bu tablo seçim veya getiri raporu değildir.

| Pazar | Durum | Pro dahil | Oran | Maç | İsabet | ECE |
|---|---|---|---|---:|---:|---:|
| 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 10 | 60.0% | 0.3238 |
| 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 2 | 100.0% | 0.3481 |
| 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 2 | 0.0% | 0.5939 |
| 2.5 | deneysel | Hayır | 1–1.25 | 4 | 100.0% | 0.2885 |
| 2.5 | deneysel | Hayır | 1.25–1.3 | 3 | 33.3% | 0.3129 |
| 2.5 | deneysel | Hayır | 1.3–1.5 | 19 | 57.9% | 0.0245 |
| 2.5 | deneysel | Hayır | 1.5–1.8 | 6 | 66.7% | 0.1446 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.3–1.5 | 2 | 50.0% | 0.0487 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.5–1.8 | 14 | 57.1% | 0.1255 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.8–2.2 | 7 | 42.9% | 0.0489 |
| 2.5 & KG | yetersiz_ornek | Hayır | 2.2–3 | 1 | 0.0% | 0.3617 |
| 2Y | yetersiz_ornek | Hayır | 1–1.25 | 2 | 50.0% | 0.4723 |
| 2Y | yetersiz_ornek | Hayır | 1.3–1.5 | 4 | 75.0% | 0.2381 |
| 2Y | yetersiz_ornek | Hayır | 1.5–1.8 | 7 | 14.3% | 0.3707 |
| 2Y | yetersiz_ornek | Hayır | 1.8–2.2 | 14 | 50.0% | 0.0893 |
| 2Y | yetersiz_ornek | Hayır | 2.2–3 | 6 | 50.0% | 0.1347 |
| 2Y KG | yetersiz_ornek | Hayır | 1–1.25 | 22 | 86.4% | 0.1443 |
| 2Y KG | yetersiz_ornek | Hayır | 1.25–1.3 | 2 | 100.0% | 0.3491 |
| 3.5 | yetersiz_ornek | Hayır | 1–1.25 | 8 | 75.0% | 0.1792 |
| 3.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 2 | 100.0% | 0.3491 |
| 3.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 13 | 76.9% | 0.1760 |
| 4.5 | yetersiz_ornek | Hayır | 1–1.25 | 6 | 50.0% | 0.2554 |
| 4.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 1 | 0.0% | 0.6027 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 1 | 100.0% | 0.2640 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 5 | 80.0% | 0.1510 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 6 | 33.3% | 0.2514 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 5 | 60.0% | 0.0736 |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 1.5–1.8 | 10 | 70.0% | 0.2386 |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 1.8–2.2 | 14 | 42.9% | 0.0493 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 6 | 83.3% | 0.1167 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 5 | 100.0% | 0.3598 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 10 | 90.0% | 0.2991 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 5 | 40.0% | 0.1222 |
| Gol Aralığı | yetersiz_ornek | Hayır | 1.5–1.8 | 15 | 46.7% | 0.0023 |
| Gol Aralığı | yetersiz_ornek | Hayır | 1.8–2.2 | 8 | 37.5% | 0.0612 |
| Gol Aralığı | yetersiz_ornek | Hayır | 2.2–3 | 1 | 100.0% | 0.6491 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1–1.25 | 3 | 33.3% | 0.3430 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.25–1.3 | 1 | 100.0% | 0.3569 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.3–1.5 | 7 | 71.4% | 0.2051 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.5–1.8 | 5 | 60.0% | 0.1177 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.8–2.2 | 2 | 0.0% | 0.3974 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1–1.25 | 6 | 50.0% | 0.2006 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.3–1.5 | 9 | 66.7% | 0.1409 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.5–1.8 | 2 | 0.0% | 0.4814 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.8–2.2 | 5 | 60.0% | 0.2089 |
| KG | yetersiz_ornek | Hayır | 1–1.25 | 2 | 50.0% | 0.1432 |
| KG | yetersiz_ornek | Hayır | 1.3–1.5 | 21 | 71.4% | 0.1953 |
| KG | yetersiz_ornek | Hayır | 1.5–1.8 | 10 | 50.0% | 0.0201 |
| MS | deneysel | Hayır | 1–1.25 | 6 | 66.7% | 0.0775 |
| MS | deneysel | Hayır | 1.25–1.3 | 1 | 0.0% | 0.6651 |
| MS | deneysel | Hayır | 1.3–1.5 | 4 | 0.0% | 0.6144 |
| MS | deneysel | Hayır | 1.5–1.8 | 4 | 50.0% | 0.0288 |
| MS | deneysel | Hayır | 1.8–2.2 | 9 | 33.3% | 0.1744 |
| MS | deneysel | Hayır | 2.2–3 | 1 | 0.0% | 0.3633 |
| MS | deneysel | Evet | 1.5–1.8 | 2 | 100.0% | 0.4901 |
| MS | deneysel | Evet | 1.8–2.2 | 4 | 0.0% | 0.4351 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1–1.25 | 1 | 100.0% | 0.2722 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 1 | 100.0% | 0.4412 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1.8–2.2 | 1 | 100.0% | 0.6221 |
| MS & 2.5 | yetersiz_ornek | Hayır | 2.2–3 | 10 | 30.0% | 0.2513 |
| MS & 2.5 | yetersiz_ornek | Hayır | 3–5 | 4 | 25.0% | 0.0063 |
| MS & KG | yetersiz_ornek | Hayır | 1.8–2.2 | 1 | 0.0% | 0.4419 |
| MS & KG | yetersiz_ornek | Hayır | 2.2–3 | 3 | 66.7% | 0.5758 |
| MS & KG | yetersiz_ornek | Hayır | 3–5 | 9 | 33.3% | 0.0919 |
| MS & KG | yetersiz_ornek | Hayır | 5–10 | 7 | 28.6% | 0.2111 |
| MS & KG | yetersiz_ornek | Hayır | 10+ | 4 | 50.0% | 0.3864 |
| İY | deneysel | Hayır | 1.8–2.2 | 7 | 57.1% | 0.1570 |
| İY | deneysel | Hayır | 2.2–3 | 1 | 100.0% | 0.6308 |
| İY 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 6 | 66.7% | 0.2176 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 2 | 100.0% | 0.3576 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 15 | 73.3% | 0.2725 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 2 | 50.0% | 0.0420 |
| İY KG | yetersiz_ornek | Hayır | 1–1.25 | 16 | 81.2% | 0.0457 |
| İY/MS | deneysel | Hayır | 1.8–2.2 | 1 | 0.0% | 0.3746 |
| İY/MS | deneysel | Hayır | 2.2–3 | 2 | 0.0% | 0.2825 |
| İY/MS | deneysel | Hayır | 3–5 | 5 | 0.0% | 0.2450 |

## Gerçek Nesine oranı ≥ 1.25: doğru, yanlış ve kapsama

Her motorun en olası sonucu alınır; bu sonuç eşik altındaysa alternatif seçilmez. İlk ve Pro karşılaştırmaları, her iki tahmin de mevcut ve her iki tercihin fiyatı eşik üstündeyken aynı maçlarda yapılır. Kapsama, ilgili sonuçlanmış gruptaki paydır. Bu tablo onay veya getiri değildir.

| Pazar | Motor | Maç | Doğru | Yanlış | İsabet | Kapsama |
|---|---|---:|---:|---:|---:|---:|
| 1.5 | Meta | 4 | 2 | 2 | 50.0% | 28.6% |
| 1.5 | Temel motor | 4 | 2 | 2 | 50.0% | 28.6% |
| 1.5 | Nesine | 4 | 2 | 2 | 50.0% | 28.6% |
| 1.5 | İlk Motor | 2 | 1 | 1 | 50.0% | 25.0% |
| 1.5 | Temel motor (aynı maçlar) | 2 | 1 | 1 | 50.0% | 25.0% |
| 2.5 | Meta | 28 | 16 | 12 | 57.1% | 87.5% |
| 2.5 | Temel motor | 28 | 16 | 12 | 57.1% | 87.5% |
| 2.5 | Nesine | 28 | 16 | 12 | 57.1% | 87.5% |
| 2.5 | İlk Motor | 13 | 6 | 7 | 46.2% | 92.9% |
| 2.5 | Temel motor (aynı maçlar) | 13 | 8 | 5 | 61.5% | 92.9% |
| 2.5 & KG | Meta | 24 | 12 | 12 | 50.0% | 100.0% |
| 2.5 & KG | Temel motor | 24 | 12 | 12 | 50.0% | 100.0% |
| 2.5 & KG | Nesine | 24 | 12 | 12 | 50.0% | 100.0% |
| 2.5 & KG | İlk Motor | 13 | 5 | 8 | 38.5% | 100.0% |
| 2.5 & KG | Temel motor (aynı maçlar) | 13 | 7 | 6 | 53.8% | 100.0% |
| 2Y | Meta | 31 | 14 | 17 | 45.2% | 93.9% |
| 2Y | Temel motor | 31 | 14 | 17 | 45.2% | 93.9% |
| 2Y | Nesine | 31 | 13 | 18 | 41.9% | 93.9% |
| 2Y | İlk Motor | 14 | 3 | 11 | 21.4% | 93.3% |
| 2Y | Temel motor (aynı maçlar) | 14 | 4 | 10 | 28.6% | 93.3% |
| 2Y KG | Meta | 2 | 2 | 0 | 100.0% | 8.3% |
| 2Y KG | Temel motor | 2 | 2 | 0 | 100.0% | 8.3% |
| 2Y KG | Nesine | 2 | 2 | 0 | 100.0% | 8.3% |
| 2Y KG | İlk Motor | 2 | 2 | 0 | 100.0% | 22.2% |
| 2Y KG | Temel motor (aynı maçlar) | 2 | 2 | 0 | 100.0% | 22.2% |
| 3.5 | Meta | 15 | 12 | 3 | 80.0% | 65.2% |
| 3.5 | Temel motor | 15 | 12 | 3 | 80.0% | 65.2% |
| 3.5 | Nesine | 15 | 12 | 3 | 80.0% | 65.2% |
| 3.5 | İlk Motor | 7 | 7 | 0 | 100.0% | 63.6% |
| 3.5 | Temel motor (aynı maçlar) | 7 | 6 | 1 | 85.7% | 63.6% |
| 4.5 | Meta | 1 | 0 | 1 | 0.0% | 14.3% |
| 4.5 | Temel motor | 1 | 0 | 1 | 0.0% | 14.3% |
| 4.5 | Nesine | 1 | 0 | 1 | 0.0% | 14.3% |
| 4.5 | İlk Motor | 0 | 0 | 0 | — | 0.0% |
| 4.5 | Temel motor (aynı maçlar) | 0 | 0 | 0 | — | 0.0% |
| Dep 1.5 | Meta | 16 | 9 | 7 | 56.2% | 94.1% |
| Dep 1.5 | Temel motor | 16 | 9 | 7 | 56.2% | 94.1% |
| Dep 1.5 | Nesine | 16 | 9 | 7 | 56.2% | 94.1% |
| En Çok Gol Yarı | Meta | 24 | 13 | 11 | 54.2% | 100.0% |
| En Çok Gol Yarı | Temel motor | 24 | 13 | 11 | 54.2% | 100.0% |
| En Çok Gol Yarı | Nesine | 24 | 13 | 11 | 54.2% | 100.0% |
| Ev 1.5 | Meta | 20 | 16 | 4 | 80.0% | 76.9% |
| Ev 1.5 | Temel motor | 20 | 16 | 4 | 80.0% | 76.9% |
| Ev 1.5 | Nesine | 20 | 16 | 4 | 80.0% | 76.9% |
| Gol Aralığı | Meta | 24 | 11 | 13 | 45.8% | 100.0% |
| Gol Aralığı | Temel motor | 24 | 11 | 13 | 45.8% | 100.0% |
| Gol Aralığı | Nesine | 24 | 11 | 13 | 45.8% | 100.0% |
| Hnd(+1) | Meta | 15 | 9 | 6 | 60.0% | 83.3% |
| Hnd(+1) | Temel motor | 15 | 9 | 6 | 60.0% | 83.3% |
| Hnd(+1) | Nesine | 15 | 10 | 5 | 66.7% | 83.3% |
| Hnd(-1) | Meta | 16 | 9 | 7 | 56.2% | 72.7% |
| Hnd(-1) | Temel motor | 16 | 9 | 7 | 56.2% | 72.7% |
| Hnd(-1) | Nesine | 16 | 9 | 7 | 56.2% | 72.7% |
| KG | Meta | 31 | 20 | 11 | 64.5% | 93.9% |
| KG | Temel motor | 31 | 20 | 11 | 64.5% | 93.9% |
| KG | Nesine | 31 | 20 | 11 | 64.5% | 93.9% |
| KG | İlk Motor | 14 | 8 | 6 | 57.1% | 93.3% |
| KG | Temel motor (aynı maçlar) | 14 | 10 | 4 | 71.4% | 93.3% |
| MS | Meta | 25 | 7 | 18 | 28.0% | 80.6% |
| MS | Temel motor | 25 | 7 | 18 | 28.0% | 80.6% |
| MS | Nesine | 25 | 7 | 18 | 28.0% | 80.6% |
| MS | İlk Motor | 12 | 6 | 6 | 50.0% | 85.7% |
| MS | Temel motor (aynı maçlar) | 12 | 4 | 8 | 33.3% | 85.7% |
| MS | Pro | 6 | 3 | 3 | 50.0% | 100.0% |
| MS | Temel motor (Pro ile aynı maçlar) | 6 | 2 | 4 | 33.3% | 100.0% |
| MS & 2.5 | Meta | 16 | 6 | 10 | 37.5% | 94.1% |
| MS & 2.5 | Temel motor | 16 | 6 | 10 | 37.5% | 94.1% |
| MS & 2.5 | Nesine | 16 | 6 | 10 | 37.5% | 94.1% |
| MS & 2.5 | İlk Motor | 8 | 2 | 6 | 25.0% | 100.0% |
| MS & 2.5 | Temel motor (aynı maçlar) | 8 | 2 | 6 | 25.0% | 100.0% |
| MS & KG | Meta | 24 | 9 | 15 | 37.5% | 100.0% |
| MS & KG | Temel motor | 24 | 9 | 15 | 37.5% | 100.0% |
| MS & KG | Nesine | 24 | 7 | 17 | 29.2% | 100.0% |
| İY | Meta | 8 | 5 | 3 | 62.5% | 100.0% |
| İY | Temel motor | 8 | 5 | 3 | 62.5% | 100.0% |
| İY | Nesine | 8 | 4 | 4 | 50.0% | 100.0% |
| İY | İlk Motor | 5 | 1 | 4 | 20.0% | 100.0% |
| İY | Temel motor (aynı maçlar) | 5 | 2 | 3 | 40.0% | 100.0% |
| İY 1.5 | Meta | 19 | 14 | 5 | 73.7% | 76.0% |
| İY 1.5 | Temel motor | 19 | 14 | 5 | 73.7% | 76.0% |
| İY 1.5 | Nesine | 19 | 14 | 5 | 73.7% | 76.0% |
| İY 1.5 | İlk Motor | 7 | 5 | 2 | 71.4% | 70.0% |
| İY 1.5 | Temel motor (aynı maçlar) | 7 | 4 | 3 | 57.1% | 70.0% |
| İY KG | Meta | 0 | 0 | 0 | — | 0.0% |
| İY KG | Temel motor | 0 | 0 | 0 | — | 0.0% |
| İY KG | Nesine | 0 | 0 | 0 | — | 0.0% |
| İY KG | İlk Motor | 0 | 0 | 0 | — | 0.0% |
| İY KG | Temel motor (aynı maçlar) | 0 | 0 | 0 | — | 0.0% |
| İY/MS | Meta | 8 | 0 | 8 | 0.0% | 100.0% |
| İY/MS | Temel motor | 8 | 0 | 8 | 0.0% | 100.0% |
| İY/MS | Nesine | 8 | 0 | 8 | 0.0% | 100.0% |
| İY/MS | İlk Motor | 5 | 1 | 4 | 20.0% | 100.0% |
| İY/MS | Temel motor (aynı maçlar) | 5 | 0 | 5 | 0.0% | 100.0% |

## Üretim değerlendirmesi

Kalibrasyon ve olasılık kalitesine ek olarak, 1,25+ ortak örnekte isabet artmalı ve kapsama düşmemeli.

Hiçbir grup inceleme eşiğini geçmedi. Mevcut motorlar korunuyor.
