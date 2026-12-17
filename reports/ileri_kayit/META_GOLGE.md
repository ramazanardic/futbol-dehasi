# Meta model · ileriye dönük denetim

meta-v1 · 22 pazar ailesi · 1457 tekil maç-pazar kaydı · 811 sonuçlanan kayıt.

Yalnız maç öncesinde dondurulan ilk tahmin ölçülür. Araştırma çıktısıdır. Canlı seçimleri değiştirmez. Az örnekte motor aynen korunur.

## Aynı maçlarda karşılaştırma

Kayıp ve Brier için küçük değer daha iyi. ECE, en olası sonucun 10 bantlı kalibrasyon hatasıdır. Fark aralığı meta eksi referans için gün bazlı %95 bootstrap aralığıdır. 30 günden önce aralık verilmez. Çoklu karşılaştırmalar keşif amaçlıdır.

| Pazar | Durum | Pro dahil | Maç | Kaynak | Log-loss | Brier | ECE | Fark aralığı |
|---|---|---|---:|---|---:|---:|---:|---|
| 1.5 | yetersiz_ornek | Hayır | 22 | meta | 0.7570 | 0.5514 | 0.2491 | — |
| 1.5 | yetersiz_ornek | Hayır | 22 | motor | 0.7570 | 0.5514 | 0.2491 | — |
| 1.5 | yetersiz_ornek | Hayır | 22 | nesine | 0.8728 | 0.6193 | 0.2326 | — |
| 2.5 | deneysel | Hayır | 57 | meta | 0.6605 | 0.4690 | 0.0512 | — |
| 2.5 | deneysel | Hayır | 57 | motor | 0.6605 | 0.4690 | 0.0512 | — |
| 2.5 | deneysel | Hayır | 57 | nesine | 0.6628 | 0.4719 | 0.0787 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 37 | meta | 1.1724 | 0.6513 | 0.0559 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 37 | motor | 1.1724 | 0.6513 | 0.0559 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 37 | nesine | 1.1858 | 0.6592 | 0.0841 | — |
| 2Y | deneysel | Hayır | 5 | meta | 0.8487 | 0.4851 | 0.3058 | — |
| 2Y | deneysel | Hayır | 5 | motor | 0.8478 | 0.4845 | 0.3050 | — |
| 2Y | deneysel | Hayır | 5 | nesine | 0.8251 | 0.4685 | 0.2835 | — |
| 2Y | yetersiz_ornek | Hayır | 57 | meta | 1.0124 | 0.6053 | 0.0816 | — |
| 2Y | yetersiz_ornek | Hayır | 57 | motor | 1.0124 | 0.6053 | 0.0816 | — |
| 2Y | yetersiz_ornek | Hayır | 57 | nesine | 1.0111 | 0.6043 | 0.0719 | — |
| 2Y KG | deneysel | Hayır | 4 | meta | 0.8318 | 0.6211 | 0.2451 | — |
| 2Y KG | deneysel | Hayır | 4 | motor | 0.8312 | 0.6207 | 0.2446 | — |
| 2Y KG | deneysel | Hayır | 4 | nesine | 1.0609 | 0.7544 | 0.5044 | — |
| 2Y KG | yetersiz_ornek | Hayır | 45 | meta | 0.5172 | 0.3338 | 0.0912 | — |
| 2Y KG | yetersiz_ornek | Hayır | 45 | motor | 0.5172 | 0.3338 | 0.0912 | — |
| 2Y KG | yetersiz_ornek | Hayır | 45 | nesine | 0.5003 | 0.3211 | 0.0719 | — |
| 3.5 | yetersiz_ornek | Hayır | 40 | meta | 0.5821 | 0.3942 | 0.0974 | — |
| 3.5 | yetersiz_ornek | Hayır | 40 | motor | 0.5821 | 0.3942 | 0.0974 | — |
| 3.5 | yetersiz_ornek | Hayır | 40 | nesine | 0.5564 | 0.3749 | 0.0875 | — |
| 4.5 | yetersiz_ornek | Hayır | 16 | meta | 0.7616 | 0.5551 | 0.2229 | — |
| 4.5 | yetersiz_ornek | Hayır | 16 | motor | 0.7616 | 0.5551 | 0.2229 | — |
| 4.5 | yetersiz_ornek | Hayır | 16 | nesine | 0.8999 | 0.6365 | 0.3417 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 35 | meta | 0.6532 | 0.4603 | 0.0692 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 35 | motor | 0.6532 | 0.4603 | 0.0692 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 35 | nesine | 0.6630 | 0.4633 | 0.0798 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 37 | meta | 1.0278 | 0.6185 | 0.0655 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 37 | motor | 1.0278 | 0.6185 | 0.0655 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 37 | nesine | 1.0243 | 0.6168 | 0.0465 | — |
| Ev 1.5 | deneysel | Hayır | 3 | meta | 0.5800 | 0.3887 | 0.4377 | — |
| Ev 1.5 | deneysel | Hayır | 3 | motor | 0.5803 | 0.3891 | 0.4379 | — |
| Ev 1.5 | deneysel | Hayır | 3 | nesine | 0.5234 | 0.3362 | 0.4028 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 44 | meta | 0.5963 | 0.4047 | 0.1258 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 44 | motor | 0.5963 | 0.4047 | 0.1258 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 44 | nesine | 0.5890 | 0.3927 | 0.1124 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 38 | meta | 1.2797 | 0.7053 | 0.0815 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 38 | motor | 1.2797 | 0.7053 | 0.0815 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 38 | nesine | 1.3022 | 0.7149 | 0.1263 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 32 | meta | 0.9101 | 0.5345 | 0.1310 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 32 | motor | 0.9101 | 0.5345 | 0.1310 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 32 | nesine | 0.9059 | 0.5317 | 0.1222 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 42 | meta | 0.9606 | 0.5753 | 0.0974 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 42 | motor | 0.9606 | 0.5753 | 0.0974 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 42 | nesine | 0.9723 | 0.5813 | 0.2222 | — |
| KG | deneysel | Hayır | 4 | meta | 0.6554 | 0.4624 | 0.2018 | — |
| KG | deneysel | Hayır | 4 | motor | 0.6553 | 0.4624 | 0.2017 | — |
| KG | deneysel | Hayır | 4 | nesine | 0.6363 | 0.4446 | 0.2618 | — |
| KG | yetersiz_ornek | Hayır | 62 | meta | 0.6646 | 0.4718 | 0.1043 | — |
| KG | yetersiz_ornek | Hayır | 62 | motor | 0.6646 | 0.4718 | 0.1043 | — |
| KG | yetersiz_ornek | Hayır | 62 | nesine | 0.6756 | 0.4794 | 0.0752 | — |
| MS | deneysel | Hayır | 56 | meta | 1.0366 | 0.6372 | 0.1412 | — |
| MS | deneysel | Hayır | 56 | motor | 1.0362 | 0.6370 | 0.1413 | — |
| MS | deneysel | Hayır | 56 | nesine | 1.0654 | 0.6570 | 0.1532 | — |
| MS | deneysel | Evet | 7 | meta | 0.9714 | 0.5746 | 0.2926 | — |
| MS | deneysel | Evet | 7 | motor | 0.9673 | 0.5712 | 0.4369 | — |
| MS | deneysel | Evet | 7 | nesine | 0.9418 | 0.5545 | 0.4253 | — |
| MS | deneysel | Evet | 7 | pro | 0.9970 | 0.5981 | 0.2388 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 26 | meta | 1.5813 | 0.7427 | 0.1675 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 26 | motor | 1.5813 | 0.7427 | 0.1675 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 26 | nesine | 1.5946 | 0.7458 | 0.2331 | — |
| MS & KG | yetersiz_ornek | Hayır | 37 | meta | 1.5790 | 0.7668 | 0.1165 | — |
| MS & KG | yetersiz_ornek | Hayır | 37 | motor | 1.5790 | 0.7668 | 0.1165 | — |
| MS & KG | yetersiz_ornek | Hayır | 37 | nesine | 2.0032 | 0.8730 | 0.0771 | — |
| İY | deneysel | Hayır | 13 | meta | 1.0847 | 0.6588 | 0.2119 | — |
| İY | deneysel | Hayır | 13 | motor | 1.0847 | 0.6588 | 0.2120 | — |
| İY | deneysel | Hayır | 13 | nesine | 1.0998 | 0.6703 | 0.0566 | — |
| İY 1.5 | deneysel | Hayır | 3 | meta | 0.6437 | 0.4513 | 0.0403 | — |
| İY 1.5 | deneysel | Hayır | 3 | motor | 0.6437 | 0.4514 | 0.0404 | — |
| İY 1.5 | deneysel | Hayır | 3 | nesine | 0.6239 | 0.4333 | 0.0121 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 46 | meta | 0.6177 | 0.4264 | 0.1351 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 46 | motor | 0.6177 | 0.4264 | 0.1351 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 46 | nesine | 0.6163 | 0.4249 | 0.1666 | — |
| İY KG | yetersiz_ornek | Hayır | 30 | meta | 0.5569 | 0.3730 | 0.0396 | — |
| İY KG | yetersiz_ornek | Hayır | 30 | motor | 0.5569 | 0.3730 | 0.0396 | — |
| İY KG | yetersiz_ornek | Hayır | 30 | nesine | 0.6006 | 0.4002 | 0.1508 | — |
| İY/MS | deneysel | Hayır | 13 | meta | 1.9434 | 0.8426 | 0.0639 | — |
| İY/MS | deneysel | Hayır | 13 | motor | 1.9425 | 0.8422 | 0.0618 | — |
| İY/MS | deneysel | Hayır | 13 | nesine | 1.9525 | 0.8513 | 0.2478 | — |

## İlk Motor ve piyasa motoru (yalnız ortak maçlar)

| Pazar | Maç | İlk log-loss | Temel log-loss | İlk Brier | Temel Brier |
|---|---:|---:|---:|---:|---:|
| 1.5 | 9 | 0.8508 | 0.7356 | 0.5686 | 0.5317 |
| 2.5 | 16 | 0.7123 | 0.6528 | 0.5129 | 0.4602 |
| 2.5 & KG | 15 | 1.2151 | 1.1321 | 0.6514 | 0.6240 |
| 2Y | 17 | 1.1945 | 1.1761 | 0.7563 | 0.7304 |
| 2Y KG | 10 | 0.4760 | 0.4505 | 0.2813 | 0.2691 |
| 3.5 | 12 | 0.6661 | 0.5968 | 0.4499 | 0.4083 |
| 4.5 | 4 | 0.4360 | 0.5751 | 0.2825 | 0.3842 |
| KG | 17 | 0.6326 | 0.6386 | 0.4420 | 0.4456 |
| MS | 16 | 1.2701 | 1.1979 | 0.7825 | 0.7540 |
| MS & 2.5 | 8 | 1.6848 | 1.7280 | 0.8159 | 0.8108 |
| İY | 5 | 1.1465 | 1.1988 | 0.7241 | 0.7293 |
| İY 1.5 | 11 | 0.8061 | 0.7449 | 0.5987 | 0.5490 |
| İY KG | 7 | 0.6203 | 0.6005 | 0.4247 | 0.4097 |
| İY/MS | 5 | 1.8744 | 1.9625 | 0.8531 | 0.8702 |

## İlk Motor, Kapanış ve Nesine (aynı üçlü örnek)

Yalnız sonuçlanmış ve tahmin dondurulurken kaynak zamanı doğrulanmış maçlar. Kapanış, o anda kayıtlı piyasa-temelli motordur; daha sonra oluşan kapanış fiyatı değildir. Nesine, aynı satırdaki marjı çıkarılmış olasılıktır. Sıra: İlk / Kapanış / Nesine. Daha düşük kayıp ve Brier daha iyi. Bu tablo kârlılık veya kaynak bağımsızlığı kanıtı değildir.

| Pazar | Ortak/taze | İlk doğru | Kapanış doğru | Nesine doğru | Log-loss (İ/K/N) | Brier (İ/K/N) |
|---|---:|---:|---:|---:|---:|---:|
| 1.5 | 9/22 | 6/9 | 5/9 | 5/9 | 0.8508 / 0.7356 / 0.8200 | 0.5686 / 0.5317 / 0.5825 |
| 2.5 | 16/57 | 9/16 | 11/16 | 11/16 | 0.7123 / 0.6528 / 0.6388 | 0.5129 / 0.4602 / 0.4472 |
| 2.5 & KG | 15/37 | 7/15 | 9/15 | 8/15 | 1.2151 / 1.1321 / 1.1175 | 0.6514 / 0.6240 / 0.6104 |
| 2Y | 17/62 | 4/17 | 5/17 | 4/17 | 1.1945 / 1.1761 / 1.2013 | 0.7563 / 0.7304 / 0.7460 |
| 2Y KG | 10/49 | 9/10 | 9/10 | 9/10 | 0.4760 / 0.4505 / 0.3983 | 0.2813 / 0.2691 / 0.2290 |
| 3.5 | 12/40 | 9/12 | 9/12 | 9/12 | 0.6661 / 0.5968 / 0.5638 | 0.4499 / 0.4083 / 0.3839 |
| 4.5 | 4/16 | 3/4 | 3/4 | 3/4 | 0.4360 / 0.5751 / 0.6909 | 0.2825 / 0.3842 / 0.4333 |
| Dep 1.5 | 0/35 | — | — | — | — | — |
| En Çok Gol Yarı | 0/37 | — | — | — | — | — |
| Ev 1.5 | 0/47 | — | — | — | — | — |
| Gol Aralığı | 0/38 | — | — | — | — | — |
| Hnd(+1) | 0/32 | — | — | — | — | — |
| Hnd(-1) | 0/42 | — | — | — | — | — |
| KG | 17/66 | 11/17 | 13/17 | 13/17 | 0.6326 / 0.6386 / 0.6144 | 0.4420 / 0.4456 / 0.4222 |
| MS | 16/63 | 7/16 | 4/16 | 4/16 | 1.2701 / 1.1979 / 1.2466 | 0.7825 / 0.7540 / 0.7878 |
| MS & 2.5 | 8/26 | 2/8 | 2/8 | 2/8 | 1.6848 / 1.7280 / 1.7222 | 0.8159 / 0.8108 / 0.8088 |
| MS & KG | 0/37 | — | — | — | — | — |
| İY | 5/13 | 1/5 | 2/5 | 1/5 | 1.1465 / 1.1988 / 1.2287 | 0.7241 / 0.7293 / 0.7489 |
| İY 1.5 | 11/49 | 5/11 | 5/11 | 5/11 | 0.8061 / 0.7449 / 0.7897 | 0.5987 / 0.5490 / 0.5869 |
| İY KG | 7/30 | 5/7 | 5/7 | 5/7 | 0.6203 / 0.6005 / 0.6553 | 0.4247 / 0.4097 / 0.4425 |
| İY/MS | 5/13 | 1/5 | 0/5 | 0/5 | 1.8744 / 1.9625 / 1.9268 | 0.8531 / 0.8702 / 0.8699 |

### Üçünün de en olası seçimine gerçek Nesine oranı olan ortak maçlar

| Pazar | Ortak maç | İlk doğru | Kapanış doğru | Nesine doğru |
|---|---:|---:|---:|---:|
| 1.5 | 9 | 6/9 | 5/9 | 5/9 |
| 2.5 | 16 | 9/16 | 11/16 | 11/16 |
| 2.5 & KG | 15 | 7/15 | 9/15 | 8/15 |
| 2Y | 17 | 4/17 | 5/17 | 4/17 |
| 2Y KG | 10 | 9/10 | 9/10 | 9/10 |
| 3.5 | 12 | 9/12 | 9/12 | 9/12 |
| 4.5 | 4 | 3/4 | 3/4 | 3/4 |
| KG | 17 | 11/17 | 13/17 | 13/17 |
| MS | 16 | 7/16 | 4/16 | 4/16 |
| MS & 2.5 | 8 | 2/8 | 2/8 | 2/8 |
| İY | 5 | 1/5 | 2/5 | 1/5 |
| İY 1.5 | 11 | 5/11 | 5/11 | 5/11 |
| İY KG | 7 | 5/7 | 5/7 | 5/7 |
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
| 2.5 | deneysel | Hayır | 1.3–1.5 | 33 | 57.6% | 0.0107 |
| 2.5 | deneysel | Hayır | 1.5–1.8 | 10 | 80.0% | 0.2787 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.3–1.5 | 3 | 33.3% | 0.2070 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.5–1.8 | 23 | 56.5% | 0.0905 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.8–2.2 | 9 | 33.3% | 0.0785 |
| 2.5 & KG | yetersiz_ornek | Hayır | 2.2–3 | 2 | 50.0% | 0.1207 |
| 2Y | deneysel | Hayır | 1.3–1.5 | 2 | 100.0% | 0.3856 |
| 2Y | deneysel | Hayır | 1.8–2.2 | 3 | 66.7% | 0.2527 |
| 2Y | yetersiz_ornek | Hayır | 1–1.25 | 5 | 80.0% | 0.3393 |
| 2Y | yetersiz_ornek | Hayır | 1.3–1.5 | 7 | 71.4% | 0.3230 |
| 2Y | yetersiz_ornek | Hayır | 1.5–1.8 | 10 | 40.0% | 0.1157 |
| 2Y | yetersiz_ornek | Hayır | 1.8–2.2 | 26 | 42.3% | 0.0604 |
| 2Y | yetersiz_ornek | Hayır | 2.2–3 | 9 | 33.3% | 0.0282 |
| 2Y KG | deneysel | Hayır | 1–1.25 | 4 | 50.0% | 0.2451 |
| 2Y KG | yetersiz_ornek | Hayır | 1–1.25 | 39 | 82.1% | 0.0963 |
| 2Y KG | yetersiz_ornek | Hayır | 1.25–1.3 | 3 | 66.7% | 0.0070 |
| 2Y KG | yetersiz_ornek | Hayır | 1.3–1.5 | 2 | 50.0% | 0.0644 |
| 2Y KG | yetersiz_ornek | Hayır | 1.5–1.8 | 1 | 100.0% | 0.4537 |
| 3.5 | yetersiz_ornek | Hayır | 1–1.25 | 10 | 80.0% | 0.1360 |
| 3.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 4 | 75.0% | 0.0942 |
| 3.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 24 | 75.0% | 0.1615 |
| 3.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 2 | 0.0% | 0.5358 |
| 4.5 | yetersiz_ornek | Hayır | 1–1.25 | 9 | 44.4% | 0.3152 |
| 4.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 2 | 100.0% | 0.3537 |
| 4.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 5 | 60.0% | 0.1045 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 8 | 75.0% | 0.0453 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 6 | 83.3% | 0.1889 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 13 | 46.2% | 0.1427 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 8 | 62.5% | 0.1007 |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 1.5–1.8 | 15 | 60.0% | 0.1368 |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 1.8–2.2 | 22 | 45.5% | 0.0168 |
| Ev 1.5 | deneysel | Hayır | 1.25–1.3 | 1 | 100.0% | 0.3641 |
| Ev 1.5 | deneysel | Hayır | 1.3–1.5 | 1 | 100.0% | 0.4671 |
| Ev 1.5 | deneysel | Hayır | 1.5–1.8 | 1 | 100.0% | 0.4820 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 10 | 80.0% | 0.1327 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 6 | 100.0% | 0.3606 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 17 | 76.5% | 0.1662 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 11 | 45.5% | 0.0709 |
| Gol Aralığı | yetersiz_ornek | Hayır | 1.5–1.8 | 21 | 42.9% | 0.0393 |
| Gol Aralığı | yetersiz_ornek | Hayır | 1.8–2.2 | 13 | 30.8% | 0.1316 |
| Gol Aralığı | yetersiz_ornek | Hayır | 2.2–3 | 4 | 50.0% | 0.1402 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1–1.25 | 7 | 71.4% | 0.2946 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.25–1.3 | 1 | 100.0% | 0.3569 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.3–1.5 | 10 | 60.0% | 0.1091 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.5–1.8 | 10 | 50.0% | 0.0692 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.8–2.2 | 4 | 50.0% | 0.2908 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1–1.25 | 8 | 62.5% | 0.1499 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.25–1.3 | 5 | 100.0% | 0.3745 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.3–1.5 | 12 | 58.3% | 0.0519 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.5–1.8 | 10 | 20.0% | 0.2886 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.8–2.2 | 7 | 57.1% | 0.2069 |
| KG | deneysel | Hayır | 1.3–1.5 | 3 | 66.7% | 0.1067 |
| KG | deneysel | Hayır | 1.5–1.8 | 1 | 100.0% | 0.4871 |
| KG | yetersiz_ornek | Hayır | 1–1.25 | 8 | 62.5% | 0.0826 |
| KG | yetersiz_ornek | Hayır | 1.25–1.3 | 2 | 50.0% | 0.1144 |
| KG | yetersiz_ornek | Hayır | 1.3–1.5 | 32 | 65.6% | 0.0943 |
| KG | yetersiz_ornek | Hayır | 1.5–1.8 | 20 | 65.0% | 0.1280 |
| MS | deneysel | Hayır | 1–1.25 | 11 | 63.6% | 0.0929 |
| MS | deneysel | Hayır | 1.25–1.3 | 2 | 50.0% | 0.1466 |
| MS | deneysel | Hayır | 1.3–1.5 | 7 | 14.3% | 0.4560 |
| MS | deneysel | Hayır | 1.5–1.8 | 15 | 60.0% | 0.1280 |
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
| MS & KG | yetersiz_ornek | Hayır | 10+ | 7 | 57.1% | 0.2924 |
| İY | deneysel | Hayır | 1.5–1.8 | 1 | 0.0% | 0.4666 |
| İY | deneysel | Hayır | 1.8–2.2 | 10 | 40.0% | 0.1045 |
| İY | deneysel | Hayır | 2.2–3 | 2 | 100.0% | 0.6214 |
| İY 1.5 | deneysel | Hayır | 1.25–1.3 | 1 | 100.0% | 0.3539 |
| İY 1.5 | deneysel | Hayır | 1.3–1.5 | 2 | 50.0% | 0.1166 |
| İY 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 9 | 55.6% | 0.2536 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 4 | 100.0% | 0.3444 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 27 | 70.4% | 0.2147 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 6 | 50.0% | 0.0304 |
| İY KG | yetersiz_ornek | Hayır | 1–1.25 | 28 | 75.0% | 0.0320 |
| İY KG | yetersiz_ornek | Hayır | 1.25–1.3 | 1 | 0.0% | 0.6524 |
| İY KG | yetersiz_ornek | Hayır | 1.3–1.5 | 1 | 100.0% | 0.3625 |
| İY/MS | deneysel | Hayır | 1.8–2.2 | 3 | 0.0% | 0.3860 |
| İY/MS | deneysel | Hayır | 2.2–3 | 5 | 60.0% | 0.3105 |
| İY/MS | deneysel | Hayır | 3–5 | 5 | 0.0% | 0.2450 |

## Gerçek Nesine oranı olan seçimler: doğru, yanlış ve kapsama

Her motorun en olası sonucu alınır; bu sonucun gerçek oranı yoksa alternatif seçilmez. İlk ve Pro karşılaştırmaları, her iki tahmin de mevcut ve her iki tercihin gerçek fiyatı varken aynı maçlarda yapılır. Kapsama, ilgili sonuçlanmış gruptaki paydır. Bu tablo onay veya getiri değildir.

| Pazar | Motor | Maç | Doğru | Yanlış | İsabet | Kapsama |
|---|---|---:|---:|---:|---:|---:|
| 1.5 | Meta | 22 | 12 | 10 | 54.5% | 100.0% |
| 1.5 | Temel motor | 22 | 12 | 10 | 54.5% | 100.0% |
| 1.5 | Nesine | 22 | 12 | 10 | 54.5% | 100.0% |
| 1.5 | İlk Motor | 9 | 6 | 3 | 66.7% | 100.0% |
| 1.5 | Temel motor (aynı maçlar) | 9 | 5 | 4 | 55.6% | 100.0% |
| 2.5 | Meta | 57 | 37 | 20 | 64.9% | 100.0% |
| 2.5 | Temel motor | 57 | 37 | 20 | 64.9% | 100.0% |
| 2.5 | Nesine | 57 | 35 | 22 | 61.4% | 100.0% |
| 2.5 | İlk Motor | 16 | 9 | 7 | 56.2% | 100.0% |
| 2.5 | Temel motor (aynı maçlar) | 16 | 11 | 5 | 68.8% | 100.0% |
| 2.5 & KG | Meta | 37 | 18 | 19 | 48.6% | 100.0% |
| 2.5 & KG | Temel motor | 37 | 18 | 19 | 48.6% | 100.0% |
| 2.5 & KG | Nesine | 37 | 17 | 20 | 45.9% | 100.0% |
| 2.5 & KG | İlk Motor | 15 | 7 | 8 | 46.7% | 100.0% |
| 2.5 & KG | Temel motor (aynı maçlar) | 15 | 9 | 6 | 60.0% | 100.0% |
| 2Y | Meta | 62 | 31 | 31 | 50.0% | 100.0% |
| 2Y | Temel motor | 62 | 31 | 31 | 50.0% | 100.0% |
| 2Y | Nesine | 62 | 30 | 32 | 48.4% | 100.0% |
| 2Y | İlk Motor | 17 | 4 | 13 | 23.5% | 100.0% |
| 2Y | Temel motor (aynı maçlar) | 17 | 5 | 12 | 29.4% | 100.0% |
| 2Y KG | Meta | 49 | 38 | 11 | 77.6% | 100.0% |
| 2Y KG | Temel motor | 49 | 38 | 11 | 77.6% | 100.0% |
| 2Y KG | Nesine | 49 | 38 | 11 | 77.6% | 100.0% |
| 2Y KG | İlk Motor | 10 | 9 | 1 | 90.0% | 100.0% |
| 2Y KG | Temel motor (aynı maçlar) | 10 | 9 | 1 | 90.0% | 100.0% |
| 3.5 | Meta | 40 | 29 | 11 | 72.5% | 100.0% |
| 3.5 | Temel motor | 40 | 29 | 11 | 72.5% | 100.0% |
| 3.5 | Nesine | 40 | 29 | 11 | 72.5% | 100.0% |
| 3.5 | İlk Motor | 12 | 9 | 3 | 75.0% | 100.0% |
| 3.5 | Temel motor (aynı maçlar) | 12 | 9 | 3 | 75.0% | 100.0% |
| 4.5 | Meta | 16 | 9 | 7 | 56.2% | 100.0% |
| 4.5 | Temel motor | 16 | 9 | 7 | 56.2% | 100.0% |
| 4.5 | Nesine | 16 | 9 | 7 | 56.2% | 100.0% |
| 4.5 | İlk Motor | 4 | 3 | 1 | 75.0% | 100.0% |
| 4.5 | Temel motor (aynı maçlar) | 4 | 3 | 1 | 75.0% | 100.0% |
| Dep 1.5 | Meta | 35 | 22 | 13 | 62.9% | 100.0% |
| Dep 1.5 | Temel motor | 35 | 22 | 13 | 62.9% | 100.0% |
| Dep 1.5 | Nesine | 35 | 22 | 13 | 62.9% | 100.0% |
| En Çok Gol Yarı | Meta | 37 | 19 | 18 | 51.4% | 100.0% |
| En Çok Gol Yarı | Temel motor | 37 | 19 | 18 | 51.4% | 100.0% |
| En Çok Gol Yarı | Nesine | 37 | 19 | 18 | 51.4% | 100.0% |
| Ev 1.5 | Meta | 47 | 35 | 12 | 74.5% | 100.0% |
| Ev 1.5 | Temel motor | 47 | 35 | 12 | 74.5% | 100.0% |
| Ev 1.5 | Nesine | 47 | 35 | 12 | 74.5% | 100.0% |
| Gol Aralığı | Meta | 38 | 15 | 23 | 39.5% | 100.0% |
| Gol Aralığı | Temel motor | 38 | 15 | 23 | 39.5% | 100.0% |
| Gol Aralığı | Nesine | 38 | 15 | 23 | 39.5% | 100.0% |
| Hnd(+1) | Meta | 32 | 19 | 13 | 59.4% | 100.0% |
| Hnd(+1) | Temel motor | 32 | 19 | 13 | 59.4% | 100.0% |
| Hnd(+1) | Nesine | 32 | 20 | 12 | 62.5% | 100.0% |
| Hnd(-1) | Meta | 42 | 23 | 19 | 54.8% | 100.0% |
| Hnd(-1) | Temel motor | 42 | 23 | 19 | 54.8% | 100.0% |
| Hnd(-1) | Nesine | 42 | 24 | 18 | 57.1% | 100.0% |
| KG | Meta | 66 | 43 | 23 | 65.2% | 100.0% |
| KG | Temel motor | 66 | 43 | 23 | 65.2% | 100.0% |
| KG | Nesine | 66 | 42 | 24 | 63.6% | 100.0% |
| KG | İlk Motor | 17 | 11 | 6 | 64.7% | 100.0% |
| KG | Temel motor (aynı maçlar) | 17 | 13 | 4 | 76.5% | 100.0% |
| MS | Meta | 63 | 27 | 36 | 42.9% | 100.0% |
| MS | Temel motor | 63 | 27 | 36 | 42.9% | 100.0% |
| MS | Nesine | 63 | 27 | 36 | 42.9% | 100.0% |
| MS | İlk Motor | 16 | 7 | 9 | 43.8% | 100.0% |
| MS | Temel motor (aynı maçlar) | 16 | 4 | 12 | 25.0% | 100.0% |
| MS | Pro | 7 | 4 | 3 | 57.1% | 100.0% |
| MS | Temel motor (Pro ile aynı maçlar) | 7 | 3 | 4 | 42.9% | 100.0% |
| MS & 2.5 | Meta | 26 | 11 | 15 | 42.3% | 100.0% |
| MS & 2.5 | Temel motor | 26 | 11 | 15 | 42.3% | 100.0% |
| MS & 2.5 | Nesine | 26 | 11 | 15 | 42.3% | 100.0% |
| MS & 2.5 | İlk Motor | 8 | 2 | 6 | 25.0% | 100.0% |
| MS & 2.5 | Temel motor (aynı maçlar) | 8 | 2 | 6 | 25.0% | 100.0% |
| MS & KG | Meta | 37 | 13 | 24 | 35.1% | 100.0% |
| MS & KG | Temel motor | 37 | 13 | 24 | 35.1% | 100.0% |
| MS & KG | Nesine | 37 | 10 | 27 | 27.0% | 100.0% |
| İY | Meta | 13 | 6 | 7 | 46.2% | 100.0% |
| İY | Temel motor | 13 | 6 | 7 | 46.2% | 100.0% |
| İY | Nesine | 13 | 5 | 8 | 38.5% | 100.0% |
| İY | İlk Motor | 5 | 1 | 4 | 20.0% | 100.0% |
| İY | Temel motor (aynı maçlar) | 5 | 2 | 3 | 40.0% | 100.0% |
| İY 1.5 | Meta | 49 | 33 | 16 | 67.3% | 100.0% |
| İY 1.5 | Temel motor | 49 | 33 | 16 | 67.3% | 100.0% |
| İY 1.5 | Nesine | 49 | 33 | 16 | 67.3% | 100.0% |
| İY 1.5 | İlk Motor | 11 | 5 | 6 | 45.5% | 100.0% |
| İY 1.5 | Temel motor (aynı maçlar) | 11 | 5 | 6 | 45.5% | 100.0% |
| İY KG | Meta | 30 | 22 | 8 | 73.3% | 100.0% |
| İY KG | Temel motor | 30 | 22 | 8 | 73.3% | 100.0% |
| İY KG | Nesine | 30 | 22 | 8 | 73.3% | 100.0% |
| İY KG | İlk Motor | 7 | 5 | 2 | 71.4% | 100.0% |
| İY KG | Temel motor (aynı maçlar) | 7 | 5 | 2 | 71.4% | 100.0% |
| İY/MS | Meta | 13 | 3 | 10 | 23.1% | 100.0% |
| İY/MS | Temel motor | 13 | 3 | 10 | 23.1% | 100.0% |
| İY/MS | Nesine | 13 | 3 | 10 | 23.1% | 100.0% |
| İY/MS | İlk Motor | 5 | 1 | 4 | 20.0% | 100.0% |
| İY/MS | Temel motor (aynı maçlar) | 5 | 0 | 5 | 0.0% | 100.0% |

## Üretim değerlendirmesi

Kalibrasyon ve olasılık kalitesine ek olarak, fiyatlı ortak örnekte isabet artmalı ve kapsama düşmemeli.

Hiçbir grup inceleme eşiğini geçmedi. Mevcut motorlar korunuyor.
