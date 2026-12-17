# Meta model · ileriye dönük denetim

meta-v1 · 22 pazar ailesi · 1449 tekil maç-pazar kaydı · 788 sonuçlanan kayıt.

Yalnız maç öncesinde dondurulan ilk tahmin ölçülür. Araştırma çıktısıdır. Canlı seçimleri değiştirmez. Az örnekte motor aynen korunur.

## Aynı maçlarda karşılaştırma

Kayıp ve Brier için küçük değer daha iyi. ECE, en olası sonucun 10 bantlı kalibrasyon hatasıdır. Fark aralığı meta eksi referans için gün bazlı %95 bootstrap aralığıdır. 30 günden önce aralık verilmez. Çoklu karşılaştırmalar keşif amaçlıdır.

| Pazar | Durum | Pro dahil | Maç | Kaynak | Log-loss | Brier | ECE | Fark aralığı |
|---|---|---|---:|---|---:|---:|---:|---|
| 1.5 | yetersiz_ornek | Hayır | 22 | meta | 0.7570 | 0.5514 | 0.2491 | — |
| 1.5 | yetersiz_ornek | Hayır | 22 | motor | 0.7570 | 0.5514 | 0.2491 | — |
| 1.5 | yetersiz_ornek | Hayır | 22 | nesine | 0.8728 | 0.6193 | 0.2326 | — |
| 2.5 | deneysel | Hayır | 55 | meta | 0.6576 | 0.4662 | 0.0558 | — |
| 2.5 | deneysel | Hayır | 55 | motor | 0.6576 | 0.4662 | 0.0558 | — |
| 2.5 | deneysel | Hayır | 55 | nesine | 0.6603 | 0.4695 | 0.0772 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 36 | meta | 1.1832 | 0.6576 | 0.0725 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 36 | motor | 1.1832 | 0.6576 | 0.0725 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 36 | nesine | 1.2010 | 0.6684 | 0.0734 | — |
| 2Y | deneysel | Hayır | 3 | meta | 0.9719 | 0.5650 | 0.4729 | — |
| 2Y | deneysel | Hayır | 3 | motor | 0.9716 | 0.5648 | 0.4725 | — |
| 2Y | deneysel | Hayır | 3 | nesine | 0.9674 | 0.5616 | 0.4662 | — |
| 2Y | yetersiz_ornek | Hayır | 57 | meta | 1.0124 | 0.6053 | 0.0816 | — |
| 2Y | yetersiz_ornek | Hayır | 57 | motor | 1.0124 | 0.6053 | 0.0816 | — |
| 2Y | yetersiz_ornek | Hayır | 57 | nesine | 1.0111 | 0.6043 | 0.0719 | — |
| 2Y KG | deneysel | Hayır | 2 | meta | 1.3686 | 1.1102 | 0.7448 | — |
| 2Y KG | deneysel | Hayır | 2 | motor | 1.3669 | 1.1089 | 0.7443 | — |
| 2Y KG | deneysel | Hayır | 2 | nesine | 1.9458 | 1.4495 | 0.8501 | — |
| 2Y KG | yetersiz_ornek | Hayır | 45 | meta | 0.5172 | 0.3338 | 0.0912 | — |
| 2Y KG | yetersiz_ornek | Hayır | 45 | motor | 0.5172 | 0.3338 | 0.0912 | — |
| 2Y KG | yetersiz_ornek | Hayır | 45 | nesine | 0.5003 | 0.3211 | 0.0719 | — |
| 3.5 | yetersiz_ornek | Hayır | 38 | meta | 0.5704 | 0.3832 | 0.1096 | — |
| 3.5 | yetersiz_ornek | Hayır | 38 | motor | 0.5704 | 0.3832 | 0.1096 | — |
| 3.5 | yetersiz_ornek | Hayır | 38 | nesine | 0.5438 | 0.3634 | 0.1006 | — |
| 4.5 | yetersiz_ornek | Hayır | 16 | meta | 0.7616 | 0.5551 | 0.2229 | — |
| 4.5 | yetersiz_ornek | Hayır | 16 | motor | 0.7616 | 0.5551 | 0.2229 | — |
| 4.5 | yetersiz_ornek | Hayır | 16 | nesine | 0.8999 | 0.6365 | 0.3417 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 34 | meta | 0.6381 | 0.4459 | 0.0914 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 34 | motor | 0.6381 | 0.4459 | 0.0914 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 34 | nesine | 0.6443 | 0.4459 | 0.1035 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 36 | meta | 1.0230 | 0.6148 | 0.0797 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 36 | motor | 1.0230 | 0.6148 | 0.0797 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 36 | nesine | 1.0187 | 0.6123 | 0.0610 | — |
| Ev 1.5 | deneysel | Hayır | 2 | meta | 0.5553 | 0.3649 | 0.4231 | — |
| Ev 1.5 | deneysel | Hayır | 2 | motor | 0.5557 | 0.3653 | 0.4233 | — |
| Ev 1.5 | deneysel | Hayır | 2 | nesine | 0.5036 | 0.3189 | 0.3889 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 44 | meta | 0.5963 | 0.4047 | 0.1258 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 44 | motor | 0.5963 | 0.4047 | 0.1258 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 44 | nesine | 0.5890 | 0.3927 | 0.1124 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 37 | meta | 1.2445 | 0.6926 | 0.0712 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 37 | motor | 1.2445 | 0.6926 | 0.0712 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 37 | nesine | 1.2656 | 0.7018 | 0.1168 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 32 | meta | 0.9101 | 0.5345 | 0.1310 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 32 | motor | 0.9101 | 0.5345 | 0.1310 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 32 | nesine | 0.9059 | 0.5317 | 0.1222 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 40 | meta | 0.9582 | 0.5733 | 0.1030 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 40 | motor | 0.9582 | 0.5733 | 0.1030 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 40 | nesine | 0.9738 | 0.5816 | 0.2326 | — |
| KG | deneysel | Hayır | 2 | meta | 0.6279 | 0.4349 | 0.4658 | — |
| KG | deneysel | Hayır | 2 | motor | 0.6278 | 0.4349 | 0.4658 | — |
| KG | deneysel | Hayır | 2 | nesine | 0.6179 | 0.4257 | 0.0531 | — |
| KG | yetersiz_ornek | Hayır | 62 | meta | 0.6646 | 0.4718 | 0.1043 | — |
| KG | yetersiz_ornek | Hayır | 62 | motor | 0.6646 | 0.4718 | 0.1043 | — |
| KG | yetersiz_ornek | Hayır | 62 | nesine | 0.6756 | 0.4794 | 0.0752 | — |
| MS | deneysel | Hayır | 54 | meta | 1.0150 | 0.6201 | 0.1266 | — |
| MS | deneysel | Hayır | 54 | motor | 1.0145 | 0.6198 | 0.1265 | — |
| MS | deneysel | Hayır | 54 | nesine | 1.0318 | 0.6339 | 0.1363 | — |
| MS | deneysel | Evet | 7 | meta | 0.9714 | 0.5746 | 0.2926 | — |
| MS | deneysel | Evet | 7 | motor | 0.9673 | 0.5712 | 0.4369 | — |
| MS | deneysel | Evet | 7 | nesine | 0.9418 | 0.5545 | 0.4253 | — |
| MS | deneysel | Evet | 7 | pro | 0.9970 | 0.5981 | 0.2388 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 26 | meta | 1.5813 | 0.7427 | 0.1675 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 26 | motor | 1.5813 | 0.7427 | 0.1675 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 26 | nesine | 1.5946 | 0.7458 | 0.2331 | — |
| MS & KG | yetersiz_ornek | Hayır | 36 | meta | 1.5756 | 0.7648 | 0.1270 | — |
| MS & KG | yetersiz_ornek | Hayır | 36 | motor | 1.5756 | 0.7648 | 0.1270 | — |
| MS & KG | yetersiz_ornek | Hayır | 36 | nesine | 2.0214 | 0.8780 | 0.0714 | — |
| İY | deneysel | Hayır | 13 | meta | 1.0847 | 0.6588 | 0.2119 | — |
| İY | deneysel | Hayır | 13 | motor | 1.0847 | 0.6588 | 0.2120 | — |
| İY | deneysel | Hayır | 13 | nesine | 1.0998 | 0.6703 | 0.0566 | — |
| İY 1.5 | deneysel | Hayır | 1 | meta | 0.4367 | 0.2504 | 0.3539 | — |
| İY 1.5 | deneysel | Hayır | 1 | motor | 0.4369 | 0.2506 | 0.3539 | — |
| İY 1.5 | deneysel | Hayır | 1 | nesine | 0.3832 | 0.2026 | 0.3183 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 46 | meta | 0.6177 | 0.4264 | 0.1351 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 46 | motor | 0.6177 | 0.4264 | 0.1351 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 46 | nesine | 0.6163 | 0.4249 | 0.1666 | — |
| İY KG | yetersiz_ornek | Hayır | 29 | meta | 0.5234 | 0.3436 | 0.0679 | — |
| İY KG | yetersiz_ornek | Hayır | 29 | motor | 0.5234 | 0.3436 | 0.0679 | — |
| İY KG | yetersiz_ornek | Hayır | 29 | nesine | 0.5474 | 0.3603 | 0.1256 | — |
| İY/MS | deneysel | Hayır | 13 | meta | 1.9434 | 0.8426 | 0.0639 | — |
| İY/MS | deneysel | Hayır | 13 | motor | 1.9425 | 0.8422 | 0.0618 | — |
| İY/MS | deneysel | Hayır | 13 | nesine | 1.9525 | 0.8513 | 0.2478 | — |

## İlk Motor ve piyasa motoru (yalnız ortak maçlar)

| Pazar | Maç | İlk log-loss | Temel log-loss | İlk Brier | Temel Brier |
|---|---:|---:|---:|---:|---:|
| 1.5 | 9 | 0.8508 | 0.7356 | 0.5686 | 0.5317 |
| 2.5 | 15 | 0.7170 | 0.6574 | 0.5173 | 0.4648 |
| 2.5 & KG | 14 | 1.2417 | 1.1569 | 0.6643 | 0.6381 |
| 2Y | 16 | 1.2138 | 1.1964 | 0.7708 | 0.7449 |
| 2Y KG | 9 | 0.4933 | 0.4625 | 0.2958 | 0.2804 |
| 3.5 | 11 | 0.6186 | 0.5511 | 0.4029 | 0.3646 |
| 4.5 | 4 | 0.4360 | 0.5751 | 0.2825 | 0.3842 |
| KG | 16 | 0.6351 | 0.6435 | 0.4446 | 0.4505 |
| MS | 15 | 1.2641 | 1.1835 | 0.7774 | 0.7443 |
| MS & 2.5 | 8 | 1.6848 | 1.7280 | 0.8159 | 0.8108 |
| İY | 5 | 1.1465 | 1.1988 | 0.7241 | 0.7293 |
| İY 1.5 | 10 | 0.7828 | 0.7204 | 0.5751 | 0.5249 |
| İY KG | 6 | 0.4592 | 0.4459 | 0.2845 | 0.2735 |
| İY/MS | 5 | 1.8744 | 1.9625 | 0.8531 | 0.8702 |

## İlk Motor, Kapanış ve Nesine (aynı üçlü örnek)

Yalnız sonuçlanmış ve tahmin dondurulurken kaynak zamanı doğrulanmış maçlar. Kapanış, o anda kayıtlı piyasa-temelli motordur; daha sonra oluşan kapanış fiyatı değildir. Nesine, aynı satırdaki marjı çıkarılmış olasılıktır. Sıra: İlk / Kapanış / Nesine. Daha düşük kayıp ve Brier daha iyi. Bu tablo kârlılık veya kaynak bağımsızlığı kanıtı değildir.

| Pazar | Ortak/taze | İlk doğru | Kapanış doğru | Nesine doğru | Log-loss (İ/K/N) | Brier (İ/K/N) |
|---|---:|---:|---:|---:|---:|---:|
| 1.5 | 9/22 | 6/9 | 5/9 | 5/9 | 0.8508 / 0.7356 / 0.8200 | 0.5686 / 0.5317 / 0.5825 |
| 2.5 | 15/55 | 8/15 | 10/15 | 10/15 | 0.7170 / 0.6574 / 0.6489 | 0.5173 / 0.4648 / 0.4571 |
| 2.5 & KG | 14/36 | 6/14 | 8/14 | 7/14 | 1.2417 / 1.1569 / 1.1518 | 0.6643 / 0.6381 / 0.6306 |
| 2Y | 16/60 | 3/16 | 4/16 | 3/16 | 1.2138 / 1.1964 / 1.2261 | 0.7708 / 0.7449 / 0.7636 |
| 2Y KG | 9/47 | 8/9 | 8/9 | 8/9 | 0.4933 / 0.4625 / 0.4142 | 0.2958 / 0.2804 / 0.2432 |
| 3.5 | 11/38 | 9/11 | 9/11 | 9/11 | 0.6186 / 0.5511 / 0.5110 | 0.4029 / 0.3646 / 0.3343 |
| 4.5 | 4/16 | 3/4 | 3/4 | 3/4 | 0.4360 / 0.5751 / 0.6909 | 0.2825 / 0.3842 / 0.4333 |
| Dep 1.5 | 0/34 | — | — | — | — | — |
| En Çok Gol Yarı | 0/36 | — | — | — | — | — |
| Ev 1.5 | 0/46 | — | — | — | — | — |
| Gol Aralığı | 0/37 | — | — | — | — | — |
| Hnd(+1) | 0/32 | — | — | — | — | — |
| Hnd(-1) | 0/40 | — | — | — | — | — |
| KG | 16/64 | 10/16 | 12/16 | 12/16 | 0.6351 / 0.6435 / 0.6240 | 0.4446 / 0.4505 / 0.4317 |
| MS | 15/61 | 7/15 | 4/15 | 4/15 | 1.2641 / 1.1835 / 1.2308 | 0.7774 / 0.7443 / 0.7765 |
| MS & 2.5 | 8/26 | 2/8 | 2/8 | 2/8 | 1.6848 / 1.7280 / 1.7222 | 0.8159 / 0.8108 / 0.8088 |
| MS & KG | 0/36 | — | — | — | — | — |
| İY | 5/13 | 1/5 | 2/5 | 1/5 | 1.1465 / 1.1988 / 1.2287 | 0.7241 / 0.7293 / 0.7489 |
| İY 1.5 | 10/47 | 5/10 | 5/10 | 5/10 | 0.7828 / 0.7204 / 0.7650 | 0.5751 / 0.5249 / 0.5623 |
| İY KG | 6/29 | 5/6 | 5/6 | 5/6 | 0.4592 / 0.4459 / 0.4072 | 0.2845 / 0.2735 / 0.2565 |
| İY/MS | 5/13 | 1/5 | 0/5 | 0/5 | 1.8744 / 1.9625 / 1.9268 | 0.8531 / 0.8702 / 0.8699 |

### Üçünün de en olası seçimi ≥ 1.25 olan ortak maçlar

| Pazar | Ortak maç | İlk doğru | Kapanış doğru | Nesine doğru |
|---|---:|---:|---:|---:|
| 1.5 | 3 | 2/3 | 1/3 | 1/3 |
| 2.5 | 13 | 6/13 | 8/13 | 8/13 |
| 2.5 & KG | 14 | 6/14 | 8/14 | 7/14 |
| 2Y | 15 | 3/15 | 4/15 | 3/15 |
| 2Y KG | 2 | 2/2 | 2/2 | 2/2 |
| 3.5 | 7 | 7/7 | 6/7 | 6/7 |
| 4.5 | 0 | — | — | — |
| KG | 15 | 9/15 | 11/15 | 11/15 |
| MS | 13 | 7/13 | 4/13 | 4/13 |
| MS & 2.5 | 8 | 2/8 | 2/8 | 2/8 |
| İY | 5 | 1/5 | 2/5 | 1/5 |
| İY 1.5 | 7 | 5/7 | 4/7 | 4/7 |
| İY KG | 0 | — | — | — |
| İY/MS | 5 | 1/5 | 0/5 | 0/5 |

## Meta modelin en olası sonucuna göre oran bantları

Alt sınır dahil. Bu tablo seçim veya getiri raporu değildir.

| Pazar | Durum | Pro dahil | Oran | Maç | İsabet | ECE |
|---|---|---|---|---:|---:|---:|
| 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 13 | 53.8% | 0.3477 |
| 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 3 | 100.0% | 0.3490 |
| 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 6 | 33.3% | 0.2630 |
| 2.5 | deneysel | Hayır | 1–1.25 | 10 | 80.0% | 0.0840 |
| 2.5 | deneysel | Hayır | 1.25–1.3 | 4 | 50.0% | 0.1422 |
| 2.5 | deneysel | Hayır | 1.3–1.5 | 31 | 58.1% | 0.0065 |
| 2.5 | deneysel | Hayır | 1.5–1.8 | 10 | 80.0% | 0.2787 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.3–1.5 | 3 | 33.3% | 0.2070 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.5–1.8 | 22 | 54.5% | 0.1194 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.8–2.2 | 9 | 33.3% | 0.0785 |
| 2.5 & KG | yetersiz_ornek | Hayır | 2.2–3 | 2 | 50.0% | 0.1207 |
| 2Y | deneysel | Hayır | 1.3–1.5 | 1 | 100.0% | 0.3928 |
| 2Y | deneysel | Hayır | 1.8–2.2 | 2 | 50.0% | 0.5130 |
| 2Y | yetersiz_ornek | Hayır | 1–1.25 | 5 | 80.0% | 0.3393 |
| 2Y | yetersiz_ornek | Hayır | 1.3–1.5 | 7 | 71.4% | 0.3230 |
| 2Y | yetersiz_ornek | Hayır | 1.5–1.8 | 10 | 40.0% | 0.1157 |
| 2Y | yetersiz_ornek | Hayır | 1.8–2.2 | 26 | 42.3% | 0.0604 |
| 2Y | yetersiz_ornek | Hayır | 2.2–3 | 9 | 33.3% | 0.0282 |
| 2Y KG | deneysel | Hayır | 1–1.25 | 2 | 0.0% | 0.7448 |
| 2Y KG | yetersiz_ornek | Hayır | 1–1.25 | 39 | 82.1% | 0.0963 |
| 2Y KG | yetersiz_ornek | Hayır | 1.25–1.3 | 3 | 66.7% | 0.0070 |
| 2Y KG | yetersiz_ornek | Hayır | 1.3–1.5 | 2 | 50.0% | 0.0644 |
| 2Y KG | yetersiz_ornek | Hayır | 1.5–1.8 | 1 | 100.0% | 0.4537 |
| 3.5 | yetersiz_ornek | Hayır | 1–1.25 | 10 | 80.0% | 0.1360 |
| 3.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 3 | 100.0% | 0.3478 |
| 3.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 23 | 73.9% | 0.1511 |
| 3.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 2 | 0.0% | 0.5358 |
| 4.5 | yetersiz_ornek | Hayır | 1–1.25 | 9 | 44.4% | 0.3152 |
| 4.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 2 | 100.0% | 0.3537 |
| 4.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 5 | 60.0% | 0.1045 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 7 | 85.7% | 0.1323 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 6 | 83.3% | 0.1889 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 13 | 46.2% | 0.1427 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 8 | 62.5% | 0.1007 |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 1.5–1.8 | 15 | 60.0% | 0.1368 |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 1.8–2.2 | 21 | 47.6% | 0.0390 |
| Ev 1.5 | deneysel | Hayır | 1.25–1.3 | 1 | 100.0% | 0.3641 |
| Ev 1.5 | deneysel | Hayır | 1.5–1.8 | 1 | 100.0% | 0.4820 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 10 | 80.0% | 0.1327 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 6 | 100.0% | 0.3606 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 17 | 76.5% | 0.1662 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 11 | 45.5% | 0.0709 |
| Gol Aralığı | yetersiz_ornek | Hayır | 1.5–1.8 | 21 | 42.9% | 0.0393 |
| Gol Aralığı | yetersiz_ornek | Hayır | 1.8–2.2 | 12 | 33.3% | 0.1041 |
| Gol Aralığı | yetersiz_ornek | Hayır | 2.2–3 | 4 | 50.0% | 0.1402 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1–1.25 | 7 | 71.4% | 0.2946 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.25–1.3 | 1 | 100.0% | 0.3569 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.3–1.5 | 10 | 60.0% | 0.1091 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.5–1.8 | 10 | 50.0% | 0.0692 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.8–2.2 | 4 | 50.0% | 0.2908 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1–1.25 | 8 | 62.5% | 0.1499 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.25–1.3 | 5 | 100.0% | 0.3745 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.3–1.5 | 12 | 58.3% | 0.0519 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.5–1.8 | 8 | 12.5% | 0.3643 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.8–2.2 | 7 | 57.1% | 0.2069 |
| KG | deneysel | Hayır | 1.3–1.5 | 1 | 100.0% | 0.4445 |
| KG | deneysel | Hayır | 1.5–1.8 | 1 | 100.0% | 0.4871 |
| KG | yetersiz_ornek | Hayır | 1–1.25 | 8 | 62.5% | 0.0826 |
| KG | yetersiz_ornek | Hayır | 1.25–1.3 | 2 | 50.0% | 0.1144 |
| KG | yetersiz_ornek | Hayır | 1.3–1.5 | 32 | 65.6% | 0.0943 |
| KG | yetersiz_ornek | Hayır | 1.5–1.8 | 20 | 65.0% | 0.1280 |
| MS | deneysel | Hayır | 1–1.25 | 10 | 70.0% | 0.0474 |
| MS | deneysel | Hayır | 1.25–1.3 | 2 | 50.0% | 0.1466 |
| MS | deneysel | Hayır | 1.3–1.5 | 7 | 14.3% | 0.4560 |
| MS | deneysel | Hayır | 1.5–1.8 | 14 | 64.3% | 0.1508 |
| MS | deneysel | Hayır | 1.8–2.2 | 19 | 31.6% | 0.0898 |
| MS | deneysel | Hayır | 2.2–3 | 2 | 0.0% | 0.3585 |
| MS | deneysel | Evet | 1.25–1.3 | 1 | 100.0% | 0.3595 |
| MS | deneysel | Evet | 1.5–1.8 | 2 | 100.0% | 0.4901 |
| MS | deneysel | Evet | 1.8–2.2 | 4 | 0.0% | 0.4351 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1–1.25 | 2 | 50.0% | 0.4840 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 2 | 100.0% | 0.4365 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1.8–2.2 | 3 | 66.7% | 0.2623 |
| MS & 2.5 | yetersiz_ornek | Hayır | 2.2–3 | 15 | 33.3% | 0.1964 |
| MS & 2.5 | yetersiz_ornek | Hayır | 3–5 | 4 | 25.0% | 0.0063 |
| MS & KG | yetersiz_ornek | Hayır | 1.5–1.8 | 1 | 0.0% | 0.4436 |
| MS & KG | yetersiz_ornek | Hayır | 1.8–2.2 | 3 | 33.3% | 0.2255 |
| MS & KG | yetersiz_ornek | Hayır | 2.2–3 | 4 | 50.0% | 0.3575 |
| MS & KG | yetersiz_ornek | Hayır | 3–5 | 12 | 33.3% | 0.0914 |
| MS & KG | yetersiz_ornek | Hayır | 5–10 | 10 | 20.0% | 0.1660 |
| MS & KG | yetersiz_ornek | Hayır | 10+ | 6 | 66.7% | 0.3849 |
| İY | deneysel | Hayır | 1.5–1.8 | 1 | 0.0% | 0.4666 |
| İY | deneysel | Hayır | 1.8–2.2 | 10 | 40.0% | 0.1045 |
| İY | deneysel | Hayır | 2.2–3 | 2 | 100.0% | 0.6214 |
| İY 1.5 | deneysel | Hayır | 1.25–1.3 | 1 | 100.0% | 0.3539 |
| İY 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 9 | 55.6% | 0.2536 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 4 | 100.0% | 0.3444 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 27 | 70.4% | 0.2147 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 6 | 50.0% | 0.0304 |
| İY KG | yetersiz_ornek | Hayır | 1–1.25 | 27 | 77.8% | 0.0622 |
| İY KG | yetersiz_ornek | Hayır | 1.25–1.3 | 1 | 0.0% | 0.6524 |
| İY KG | yetersiz_ornek | Hayır | 1.3–1.5 | 1 | 100.0% | 0.3625 |
| İY/MS | deneysel | Hayır | 1.8–2.2 | 3 | 0.0% | 0.3860 |
| İY/MS | deneysel | Hayır | 2.2–3 | 5 | 60.0% | 0.3105 |
| İY/MS | deneysel | Hayır | 3–5 | 5 | 0.0% | 0.2450 |

## Gerçek Nesine oranı ≥ 1.25: doğru, yanlış ve kapsama

Her motorun en olası sonucu alınır; bu sonuç eşik altındaysa alternatif seçilmez. İlk ve Pro karşılaştırmaları, her iki tahmin de mevcut ve her iki tercihin fiyatı eşik üstündeyken aynı maçlarda yapılır. Kapsama, ilgili sonuçlanmış gruptaki paydır. Bu tablo onay veya getiri değildir.

| Pazar | Motor | Maç | Doğru | Yanlış | İsabet | Kapsama |
|---|---|---:|---:|---:|---:|---:|
| 1.5 | Meta | 9 | 5 | 4 | 55.6% | 40.9% |
| 1.5 | Temel motor | 9 | 5 | 4 | 55.6% | 40.9% |
| 1.5 | Nesine | 9 | 5 | 4 | 55.6% | 40.9% |
| 1.5 | İlk Motor | 3 | 2 | 1 | 66.7% | 33.3% |
| 1.5 | Temel motor (aynı maçlar) | 3 | 1 | 2 | 33.3% | 33.3% |
| 2.5 | Meta | 45 | 28 | 17 | 62.2% | 81.8% |
| 2.5 | Temel motor | 45 | 28 | 17 | 62.2% | 81.8% |
| 2.5 | Nesine | 45 | 26 | 19 | 57.8% | 81.8% |
| 2.5 | İlk Motor | 13 | 6 | 7 | 46.2% | 86.7% |
| 2.5 | Temel motor (aynı maçlar) | 13 | 8 | 5 | 61.5% | 86.7% |
| 2.5 & KG | Meta | 36 | 17 | 19 | 47.2% | 100.0% |
| 2.5 & KG | Temel motor | 36 | 17 | 19 | 47.2% | 100.0% |
| 2.5 & KG | Nesine | 36 | 16 | 20 | 44.4% | 100.0% |
| 2.5 & KG | İlk Motor | 14 | 6 | 8 | 42.9% | 100.0% |
| 2.5 & KG | Temel motor (aynı maçlar) | 14 | 8 | 6 | 57.1% | 100.0% |
| 2Y | Meta | 55 | 25 | 30 | 45.5% | 91.7% |
| 2Y | Temel motor | 55 | 25 | 30 | 45.5% | 91.7% |
| 2Y | Nesine | 55 | 24 | 31 | 43.6% | 91.7% |
| 2Y | İlk Motor | 15 | 3 | 12 | 20.0% | 93.8% |
| 2Y | Temel motor (aynı maçlar) | 15 | 4 | 11 | 26.7% | 93.8% |
| 2Y KG | Meta | 6 | 4 | 2 | 66.7% | 12.8% |
| 2Y KG | Temel motor | 6 | 4 | 2 | 66.7% | 12.8% |
| 2Y KG | Nesine | 6 | 4 | 2 | 66.7% | 12.8% |
| 2Y KG | İlk Motor | 2 | 2 | 0 | 100.0% | 22.2% |
| 2Y KG | Temel motor (aynı maçlar) | 2 | 2 | 0 | 100.0% | 22.2% |
| 3.5 | Meta | 28 | 20 | 8 | 71.4% | 73.7% |
| 3.5 | Temel motor | 28 | 20 | 8 | 71.4% | 73.7% |
| 3.5 | Nesine | 28 | 20 | 8 | 71.4% | 73.7% |
| 3.5 | İlk Motor | 7 | 7 | 0 | 100.0% | 63.6% |
| 3.5 | Temel motor (aynı maçlar) | 7 | 6 | 1 | 85.7% | 63.6% |
| 4.5 | Meta | 7 | 5 | 2 | 71.4% | 43.8% |
| 4.5 | Temel motor | 7 | 5 | 2 | 71.4% | 43.8% |
| 4.5 | Nesine | 7 | 5 | 2 | 71.4% | 43.8% |
| 4.5 | İlk Motor | 0 | 0 | 0 | — | 0.0% |
| 4.5 | Temel motor (aynı maçlar) | 0 | 0 | 0 | — | 0.0% |
| Dep 1.5 | Meta | 27 | 16 | 11 | 59.3% | 79.4% |
| Dep 1.5 | Temel motor | 27 | 16 | 11 | 59.3% | 79.4% |
| Dep 1.5 | Nesine | 27 | 16 | 11 | 59.3% | 79.4% |
| En Çok Gol Yarı | Meta | 36 | 19 | 17 | 52.8% | 100.0% |
| En Çok Gol Yarı | Temel motor | 36 | 19 | 17 | 52.8% | 100.0% |
| En Çok Gol Yarı | Nesine | 36 | 19 | 17 | 52.8% | 100.0% |
| Ev 1.5 | Meta | 36 | 26 | 10 | 72.2% | 78.3% |
| Ev 1.5 | Temel motor | 36 | 26 | 10 | 72.2% | 78.3% |
| Ev 1.5 | Nesine | 36 | 26 | 10 | 72.2% | 78.3% |
| Gol Aralığı | Meta | 37 | 15 | 22 | 40.5% | 100.0% |
| Gol Aralığı | Temel motor | 37 | 15 | 22 | 40.5% | 100.0% |
| Gol Aralığı | Nesine | 37 | 15 | 22 | 40.5% | 100.0% |
| Hnd(+1) | Meta | 25 | 14 | 11 | 56.0% | 78.1% |
| Hnd(+1) | Temel motor | 25 | 14 | 11 | 56.0% | 78.1% |
| Hnd(+1) | Nesine | 25 | 15 | 10 | 60.0% | 78.1% |
| Hnd(-1) | Meta | 32 | 17 | 15 | 53.1% | 80.0% |
| Hnd(-1) | Temel motor | 32 | 17 | 15 | 53.1% | 80.0% |
| Hnd(-1) | Nesine | 32 | 18 | 14 | 56.2% | 80.0% |
| KG | Meta | 56 | 37 | 19 | 66.1% | 87.5% |
| KG | Temel motor | 56 | 37 | 19 | 66.1% | 87.5% |
| KG | Nesine | 56 | 36 | 20 | 64.3% | 87.5% |
| KG | İlk Motor | 15 | 9 | 6 | 60.0% | 93.8% |
| KG | Temel motor (aynı maçlar) | 15 | 11 | 4 | 73.3% | 93.8% |
| MS | Meta | 51 | 20 | 31 | 39.2% | 83.6% |
| MS | Temel motor | 51 | 20 | 31 | 39.2% | 83.6% |
| MS | Nesine | 51 | 20 | 31 | 39.2% | 83.6% |
| MS | İlk Motor | 13 | 7 | 6 | 53.8% | 86.7% |
| MS | Temel motor (aynı maçlar) | 13 | 4 | 9 | 30.8% | 86.7% |
| MS | Pro | 7 | 4 | 3 | 57.1% | 100.0% |
| MS | Temel motor (Pro ile aynı maçlar) | 7 | 3 | 4 | 42.9% | 100.0% |
| MS & 2.5 | Meta | 24 | 10 | 14 | 41.7% | 92.3% |
| MS & 2.5 | Temel motor | 24 | 10 | 14 | 41.7% | 92.3% |
| MS & 2.5 | Nesine | 24 | 10 | 14 | 41.7% | 92.3% |
| MS & 2.5 | İlk Motor | 8 | 2 | 6 | 25.0% | 100.0% |
| MS & 2.5 | Temel motor (aynı maçlar) | 8 | 2 | 6 | 25.0% | 100.0% |
| MS & KG | Meta | 36 | 13 | 23 | 36.1% | 100.0% |
| MS & KG | Temel motor | 36 | 13 | 23 | 36.1% | 100.0% |
| MS & KG | Nesine | 36 | 10 | 26 | 27.8% | 100.0% |
| İY | Meta | 13 | 6 | 7 | 46.2% | 100.0% |
| İY | Temel motor | 13 | 6 | 7 | 46.2% | 100.0% |
| İY | Nesine | 13 | 5 | 8 | 38.5% | 100.0% |
| İY | İlk Motor | 5 | 1 | 4 | 20.0% | 100.0% |
| İY | Temel motor (aynı maçlar) | 5 | 2 | 3 | 40.0% | 100.0% |
| İY 1.5 | Meta | 38 | 27 | 11 | 71.1% | 80.9% |
| İY 1.5 | Temel motor | 38 | 27 | 11 | 71.1% | 80.9% |
| İY 1.5 | Nesine | 38 | 27 | 11 | 71.1% | 80.9% |
| İY 1.5 | İlk Motor | 7 | 5 | 2 | 71.4% | 70.0% |
| İY 1.5 | Temel motor (aynı maçlar) | 7 | 4 | 3 | 57.1% | 70.0% |
| İY KG | Meta | 2 | 1 | 1 | 50.0% | 6.9% |
| İY KG | Temel motor | 2 | 1 | 1 | 50.0% | 6.9% |
| İY KG | Nesine | 2 | 1 | 1 | 50.0% | 6.9% |
| İY KG | İlk Motor | 0 | 0 | 0 | — | 0.0% |
| İY KG | Temel motor (aynı maçlar) | 0 | 0 | 0 | — | 0.0% |
| İY/MS | Meta | 13 | 3 | 10 | 23.1% | 100.0% |
| İY/MS | Temel motor | 13 | 3 | 10 | 23.1% | 100.0% |
| İY/MS | Nesine | 13 | 3 | 10 | 23.1% | 100.0% |
| İY/MS | İlk Motor | 5 | 1 | 4 | 20.0% | 100.0% |
| İY/MS | Temel motor (aynı maçlar) | 5 | 0 | 5 | 0.0% | 100.0% |

## Üretim değerlendirmesi

Kalibrasyon ve olasılık kalitesine ek olarak, 1,25+ ortak örnekte isabet artmalı ve kapsama düşmemeli.

Hiçbir grup inceleme eşiğini geçmedi. Mevcut motorlar korunuyor.
