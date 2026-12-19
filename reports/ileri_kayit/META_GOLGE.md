# Meta model · ileriye dönük denetim

meta-v1 · 22 pazar ailesi · 5333 tekil maç-pazar kaydı · 2280 sonuçlanan kayıt.

Yalnız maç öncesinde dondurulan ilk tahmin ölçülür. Araştırma çıktısıdır. Canlı seçimleri değiştirmez. Az örnekte motor aynen korunur.

## Aynı maçlarda karşılaştırma

Kayıp ve Brier için küçük değer daha iyi. ECE, en olası sonucun 10 bantlı kalibrasyon hatasıdır. Fark aralığı meta eksi referans için gün bazlı %95 bootstrap aralığıdır. 30 günden önce aralık verilmez. Çoklu karşılaştırmalar keşif amaçlıdır.

| Pazar | Durum | Pro dahil | Maç | Kaynak | Log-loss | Brier | ECE | Fark aralığı |
|---|---|---|---:|---|---:|---:|---:|---|
| 1.5 | deneysel | Hayır | 2 | meta | 0.8595 | 0.6419 | 0.2847 | — |
| 1.5 | deneysel | Hayır | 2 | motor | 0.8625 | 0.6441 | 0.2869 | — |
| 1.5 | deneysel | Hayır | 2 | nesine | 1.0606 | 0.7624 | 0.4764 | — |
| 1.5 | yetersiz_ornek | Hayır | 58 | meta | 0.6418 | 0.4456 | 0.0866 | — |
| 1.5 | yetersiz_ornek | Hayır | 58 | motor | 0.6418 | 0.4456 | 0.0866 | — |
| 1.5 | yetersiz_ornek | Hayır | 58 | nesine | 0.7044 | 0.4785 | 0.1314 | — |
| 2.5 | deneysel | Hayır | 148 | meta | 0.7042 | 0.5102 | 0.0653 | — |
| 2.5 | deneysel | Hayır | 148 | motor | 0.7041 | 0.5102 | 0.0652 | — |
| 2.5 | deneysel | Hayır | 148 | nesine | 0.7220 | 0.5240 | 0.1116 | — |
| 2.5 & KG | deneysel | Hayır | 45 | meta | 1.2685 | 0.6960 | 0.1025 | — |
| 2.5 & KG | deneysel | Hayır | 45 | motor | 1.2687 | 0.6961 | 0.1030 | — |
| 2.5 & KG | deneysel | Hayır | 45 | nesine | 1.2985 | 0.7092 | 0.1628 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 67 | meta | 1.2754 | 0.7128 | 0.0949 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 67 | motor | 1.2754 | 0.7128 | 0.0949 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 67 | nesine | 1.3053 | 0.7313 | 0.1487 | — |
| 2Y | deneysel | Hayır | 90 | meta | 1.0364 | 0.6268 | 0.1481 | — |
| 2Y | deneysel | Hayır | 90 | motor | 1.0366 | 0.6269 | 0.1348 | — |
| 2Y | deneysel | Hayır | 90 | nesine | 1.0442 | 0.6279 | 0.0933 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | meta | 1.0198 | 0.6113 | 0.0858 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | motor | 1.0198 | 0.6113 | 0.0858 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | nesine | 1.0163 | 0.6094 | 0.0500 | — |
| 2Y KG | deneysel | Hayır | 75 | meta | 0.5472 | 0.3606 | 0.0637 | — |
| 2Y KG | deneysel | Hayır | 75 | motor | 0.5474 | 0.3608 | 0.0641 | — |
| 2Y KG | deneysel | Hayır | 75 | nesine | 0.5475 | 0.3574 | 0.0822 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | meta | 0.5416 | 0.3560 | 0.0675 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | motor | 0.5416 | 0.3560 | 0.0675 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | nesine | 0.5401 | 0.3532 | 0.1114 | — |
| 3.5 | deneysel | Hayır | 43 | meta | 0.6501 | 0.4579 | 0.0673 | — |
| 3.5 | deneysel | Hayır | 43 | motor | 0.6501 | 0.4578 | 0.0812 | — |
| 3.5 | deneysel | Hayır | 43 | nesine | 0.6581 | 0.4623 | 0.0921 | — |
| 3.5 | yetersiz_ornek | Hayır | 72 | meta | 0.5744 | 0.3859 | 0.1296 | — |
| 3.5 | yetersiz_ornek | Hayır | 72 | motor | 0.5744 | 0.3859 | 0.1296 | — |
| 3.5 | yetersiz_ornek | Hayır | 72 | nesine | 0.5456 | 0.3630 | 0.1097 | — |
| 4.5 | yetersiz_ornek | Hayır | 51 | meta | 0.5970 | 0.4080 | 0.1105 | — |
| 4.5 | yetersiz_ornek | Hayır | 51 | motor | 0.5970 | 0.4080 | 0.1105 | — |
| 4.5 | yetersiz_ornek | Hayır | 51 | nesine | 0.6306 | 0.4278 | 0.1582 | — |
| Dep 1.5 | deneysel | Hayır | 39 | meta | 0.6061 | 0.4165 | 0.0953 | — |
| Dep 1.5 | deneysel | Hayır | 39 | motor | 0.6060 | 0.4164 | 0.0950 | — |
| Dep 1.5 | deneysel | Hayır | 39 | nesine | 0.5861 | 0.4004 | 0.0752 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 62 | meta | 0.6443 | 0.4520 | 0.0563 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 62 | motor | 0.6443 | 0.4520 | 0.0563 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 62 | nesine | 0.6493 | 0.4519 | 0.0924 | — |
| En Çok Gol Yarı | deneysel | Hayır | 44 | meta | 1.0880 | 0.6578 | 0.0455 | — |
| En Çok Gol Yarı | deneysel | Hayır | 44 | motor | 1.0880 | 0.6579 | 0.0453 | — |
| En Çok Gol Yarı | deneysel | Hayır | 44 | nesine | 1.0962 | 0.6623 | 0.0373 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 66 | meta | 1.0705 | 0.6481 | 0.0181 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 66 | motor | 1.0705 | 0.6481 | 0.0181 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 66 | nesine | 1.0716 | 0.6493 | 0.0309 | — |
| Ev 1.5 | deneysel | Hayır | 72 | meta | 0.6264 | 0.4374 | 0.1827 | — |
| Ev 1.5 | deneysel | Hayır | 72 | motor | 0.6264 | 0.4374 | 0.1826 | — |
| Ev 1.5 | deneysel | Hayır | 72 | nesine | 0.6108 | 0.4265 | 0.0969 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | meta | 0.6132 | 0.4214 | 0.1049 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | motor | 0.6132 | 0.4214 | 0.1049 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | nesine | 0.6065 | 0.4111 | 0.0899 | — |
| Gol Aralığı | deneysel | Hayır | 45 | meta | 1.2814 | 0.6896 | 0.0177 | — |
| Gol Aralığı | deneysel | Hayır | 45 | motor | 1.2830 | 0.6898 | 0.0189 | — |
| Gol Aralığı | deneysel | Hayır | 45 | nesine | 1.2943 | 0.6903 | 0.0765 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 68 | meta | 1.2827 | 0.6987 | 0.0222 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 68 | motor | 1.2827 | 0.6987 | 0.0222 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 68 | nesine | 1.3015 | 0.7050 | 0.0665 | — |
| Hnd(+1) | deneysel | Hayır | 30 | meta | 0.7888 | 0.4426 | 0.2212 | — |
| Hnd(+1) | deneysel | Hayır | 30 | motor | 0.7898 | 0.4433 | 0.2218 | — |
| Hnd(+1) | deneysel | Hayır | 30 | nesine | 0.7632 | 0.4244 | 0.2646 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 53 | meta | 0.9016 | 0.5254 | 0.1307 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 53 | motor | 0.9016 | 0.5254 | 0.1307 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 53 | nesine | 0.8968 | 0.5189 | 0.0608 | — |
| Hnd(-1) | deneysel | Hayır | 40 | meta | 1.1058 | 0.6772 | 0.1585 | — |
| Hnd(-1) | deneysel | Hayır | 40 | motor | 1.1059 | 0.6773 | 0.1586 | — |
| Hnd(-1) | deneysel | Hayır | 40 | nesine | 1.1625 | 0.7131 | 0.2288 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 73 | meta | 0.9331 | 0.5533 | 0.0552 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 73 | motor | 0.9331 | 0.5533 | 0.0552 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 73 | nesine | 0.9284 | 0.5502 | 0.0991 | — |
| KG | deneysel | Hayır | 87 | meta | 0.6907 | 0.4976 | 0.0756 | — |
| KG | deneysel | Hayır | 87 | motor | 0.6908 | 0.4976 | 0.0825 | — |
| KG | deneysel | Hayır | 87 | nesine | 0.7060 | 0.5116 | 0.0744 | — |
| KG | yetersiz_ornek | Hayır | 76 | meta | 0.6738 | 0.4809 | 0.0565 | — |
| KG | yetersiz_ornek | Hayır | 76 | motor | 0.6738 | 0.4809 | 0.0565 | — |
| KG | yetersiz_ornek | Hayır | 76 | nesine | 0.6879 | 0.4921 | 0.0710 | — |
| MS | deneysel | Hayır | 146 | meta | 0.9976 | 0.6049 | 0.0601 | — |
| MS | deneysel | Hayır | 146 | motor | 0.9972 | 0.6048 | 0.0641 | — |
| MS | deneysel | Hayır | 146 | nesine | 1.0096 | 0.6151 | 0.1123 | — |
| MS | deneysel | Evet | 11 | meta | 0.9208 | 0.5429 | 0.1943 | — |
| MS | deneysel | Evet | 11 | motor | 0.9165 | 0.5423 | 0.2908 | — |
| MS | deneysel | Evet | 11 | nesine | 0.9065 | 0.5363 | 0.2946 | — |
| MS | deneysel | Evet | 11 | pro | 0.9472 | 0.5601 | 0.1583 | — |
| MS & 2.5 | deneysel | Hayır | 1 | meta | 1.2370 | 0.7495 | 0.4748 | — |
| MS & 2.5 | deneysel | Hayır | 1 | motor | 1.2315 | 0.7497 | 0.4780 | — |
| MS & 2.5 | deneysel | Hayır | 1 | nesine | 1.2632 | 0.7927 | 0.5103 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 86 | meta | 1.6182 | 0.7795 | 0.1539 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 86 | motor | 1.6182 | 0.7795 | 0.1539 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 86 | nesine | 1.6357 | 0.7887 | 0.1382 | — |
| MS & KG | deneysel | Hayır | 45 | meta | 1.6114 | 0.7805 | 0.0508 | — |
| MS & KG | deneysel | Hayır | 45 | motor | 1.6108 | 0.7804 | 0.0637 | — |
| MS & KG | deneysel | Hayır | 45 | nesine | 1.6167 | 0.7833 | 0.0919 | — |
| MS & KG | yetersiz_ornek | Hayır | 67 | meta | 1.5759 | 0.7566 | 0.0206 | — |
| MS & KG | yetersiz_ornek | Hayır | 67 | motor | 1.5759 | 0.7566 | 0.0206 | — |
| MS & KG | yetersiz_ornek | Hayır | 67 | nesine | 1.9679 | 0.8603 | 0.0971 | — |
| İY | deneysel | Hayır | 63 | meta | 1.0154 | 0.6167 | 0.0522 | — |
| İY | deneysel | Hayır | 63 | motor | 1.0151 | 0.6166 | 0.0522 | — |
| İY | deneysel | Hayır | 63 | nesine | 1.0138 | 0.6188 | 0.0976 | — |
| İY 1.5 | deneysel | Hayır | 76 | meta | 0.6431 | 0.4512 | 0.0363 | — |
| İY 1.5 | deneysel | Hayır | 76 | motor | 0.6431 | 0.4512 | 0.0410 | — |
| İY 1.5 | deneysel | Hayır | 76 | nesine | 0.6399 | 0.4485 | 0.0793 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | meta | 0.6291 | 0.4365 | 0.1296 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | motor | 0.6291 | 0.4365 | 0.1296 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | nesine | 0.6346 | 0.4396 | 0.1799 | — |
| İY KG | yetersiz_ornek | Hayır | 82 | meta | 0.4815 | 0.3028 | 0.0573 | — |
| İY KG | yetersiz_ornek | Hayır | 82 | motor | 0.4815 | 0.3028 | 0.0573 | — |
| İY KG | yetersiz_ornek | Hayır | 82 | nesine | 0.4958 | 0.3066 | 0.0624 | — |
| İY/MS | deneysel | Hayır | 63 | meta | 1.9228 | 0.8121 | 0.0633 | — |
| İY/MS | deneysel | Hayır | 63 | motor | 1.9226 | 0.8119 | 0.0630 | — |
| İY/MS | deneysel | Hayır | 63 | nesine | 1.9274 | 0.8147 | 0.0349 | — |

## İlk Motor ve piyasa motoru (yalnız ortak maçlar)

| Pazar | Maç | İlk log-loss | Temel log-loss | İlk Brier | Temel Brier |
|---|---:|---:|---:|---:|---:|
| 1.5 | 29 | 0.7279 | 0.7073 | 0.5001 | 0.5037 |
| 2.5 | 59 | 0.7197 | 0.6869 | 0.5198 | 0.4925 |
| 2.5 & KG | 57 | 1.2133 | 1.1670 | 0.6662 | 0.6488 |
| 2Y | 59 | 1.0571 | 1.0400 | 0.6506 | 0.6359 |
| 2Y KG | 47 | 0.5782 | 0.5613 | 0.3847 | 0.3731 |
| 3.5 | 53 | 0.6630 | 0.6321 | 0.4665 | 0.4413 |
| 4.5 | 26 | 0.6235 | 0.6196 | 0.4191 | 0.4283 |
| KG | 60 | 0.6790 | 0.6735 | 0.4854 | 0.4807 |
| MS | 56 | 1.0292 | 0.9950 | 0.6250 | 0.6038 |
| MS & 2.5 | 49 | 1.6090 | 1.5790 | 0.7767 | 0.7713 |
| İY | 42 | 0.9643 | 1.0240 | 0.5811 | 0.6194 |
| İY 1.5 | 53 | 0.6304 | 0.6279 | 0.4383 | 0.4371 |
| İY KG | 37 | 0.4535 | 0.4497 | 0.2756 | 0.2710 |
| İY/MS | 42 | 1.8100 | 1.8323 | 0.7707 | 0.7860 |

## İlk Motor, Kapanış ve Nesine (aynı üçlü örnek)

Yalnız sonuçlanmış ve tahmin dondurulurken kaynak zamanı doğrulanmış maçlar. Kapanış, o anda kayıtlı piyasa-temelli motordur; daha sonra oluşan kapanış fiyatı değildir. Nesine, aynı satırdaki marjı çıkarılmış olasılıktır. Sıra: İlk / Kapanış / Nesine. Daha düşük kayıp ve Brier daha iyi. Bu tablo kârlılık veya kaynak bağımsızlığı kanıtı değildir.

| Pazar | Ortak/taze | İlk doğru | Kapanış doğru | Nesine doğru | Log-loss (İ/K/N) | Brier (İ/K/N) |
|---|---:|---:|---:|---:|---:|---:|
| 1.5 | 29/60 | 19/29 | 18/29 | 18/29 | 0.7279 / 0.7073 / 0.8087 | 0.5001 / 0.5037 / 0.5606 |
| 2.5 | 59/148 | 33/59 | 35/59 | 35/59 | 0.7197 / 0.6869 / 0.6954 | 0.5198 / 0.4925 / 0.4974 |
| 2.5 & KG | 57/112 | 26/57 | 28/57 | 27/57 | 1.2133 / 1.1670 / 1.1684 | 0.6662 / 0.6488 / 0.6486 |
| 2Y | 59/161 | 26/59 | 24/59 | 24/59 | 1.0571 / 1.0400 / 1.0380 | 0.6506 / 0.6359 / 0.6360 |
| 2Y KG | 47/129 | 36/47 | 36/47 | 36/47 | 0.5782 / 0.5613 / 0.5555 | 0.3847 / 0.3731 / 0.3661 |
| 3.5 | 53/115 | 34/53 | 34/53 | 34/53 | 0.6630 / 0.6321 / 0.6259 | 0.4665 / 0.4413 / 0.4372 |
| 4.5 | 26/51 | 19/26 | 18/26 | 18/26 | 0.6235 / 0.6196 / 0.6808 | 0.4191 / 0.4283 / 0.4626 |
| Dep 1.5 | 0/101 | — | — | — | — | — |
| En Çok Gol Yarı | 0/110 | — | — | — | — | — |
| Ev 1.5 | 0/126 | — | — | — | — | — |
| Gol Aralığı | 0/113 | — | — | — | — | — |
| Hnd(+1) | 0/83 | — | — | — | — | — |
| Hnd(-1) | 0/113 | — | — | — | — | — |
| KG | 60/163 | 33/60 | 36/60 | 37/60 | 0.6790 / 0.6735 / 0.6723 | 0.4854 / 0.4807 / 0.4797 |
| MS | 56/157 | 31/56 | 27/56 | 27/56 | 1.0292 / 0.9950 / 1.0006 | 0.6250 / 0.6038 / 0.6110 |
| MS & 2.5 | 49/87 | 16/49 | 13/49 | 13/49 | 1.6090 / 1.5790 / 1.5826 | 0.7767 / 0.7713 / 0.7774 |
| MS & KG | 0/112 | — | — | — | — | — |
| İY | 42/63 | 22/42 | 23/42 | 21/42 | 0.9643 / 1.0240 / 1.0252 | 0.5811 / 0.6194 / 0.6221 |
| İY 1.5 | 53/131 | 34/53 | 34/53 | 35/53 | 0.6304 / 0.6279 / 0.6185 | 0.4383 / 0.4371 / 0.4293 |
| İY KG | 37/82 | 32/37 | 32/37 | 32/37 | 0.4535 / 0.4497 / 0.4470 | 0.2756 / 0.2710 / 0.2584 |
| İY/MS | 42/63 | 15/42 | 15/42 | 15/42 | 1.8100 / 1.8323 / 1.8288 | 0.7707 / 0.7860 / 0.7843 |

### Üçünün de en olası seçimine gerçek Nesine oranı olan ortak maçlar

| Pazar | Ortak maç | İlk doğru | Kapanış doğru | Nesine doğru |
|---|---:|---:|---:|---:|
| 1.5 | 29 | 19/29 | 18/29 | 18/29 |
| 2.5 | 59 | 33/59 | 35/59 | 35/59 |
| 2.5 & KG | 57 | 26/57 | 28/57 | 27/57 |
| 2Y | 59 | 26/59 | 24/59 | 24/59 |
| 2Y KG | 47 | 36/47 | 36/47 | 36/47 |
| 3.5 | 53 | 34/53 | 34/53 | 34/53 |
| 4.5 | 26 | 19/26 | 18/26 | 18/26 |
| KG | 60 | 33/60 | 36/60 | 37/60 |
| MS | 56 | 31/56 | 27/56 | 27/56 |
| MS & 2.5 | 49 | 16/49 | 13/49 | 13/49 |
| İY | 42 | 22/42 | 23/42 | 21/42 |
| İY 1.5 | 53 | 34/53 | 34/53 | 35/53 |
| İY KG | 37 | 32/37 | 32/37 | 32/37 |
| İY/MS | 42 | 15/42 | 15/42 | 15/42 |

## Meta modelin en olası sonucuna göre oran bantları

Alt sınır dahil. Bu tablo seçim veya getiri raporu değildir.

| Pazar | Durum | Pro dahil | Oran | Maç | İsabet | ECE |
|---|---|---|---|---:|---:|---:|
| 1.5 | deneysel | Hayır | 1–1.25 | 2 | 50.0% | 0.2847 |
| 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 43 | 69.8% | 0.0800 |
| 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 4 | 100.0% | 0.3537 |
| 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 10 | 40.0% | 0.1994 |
| 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 1 | 100.0% | 0.4486 |
| 2.5 | deneysel | Hayır | 1–1.25 | 26 | 65.4% | 0.0641 |
| 2.5 | deneysel | Hayır | 1.25–1.3 | 7 | 57.1% | 0.0740 |
| 2.5 | deneysel | Hayır | 1.3–1.5 | 79 | 50.6% | 0.0838 |
| 2.5 | deneysel | Hayır | 1.5–1.8 | 36 | 50.0% | 0.0241 |
| 2.5 & KG | deneysel | Hayır | 1.25–1.3 | 1 | 100.0% | 0.3775 |
| 2.5 & KG | deneysel | Hayır | 1.3–1.5 | 10 | 40.0% | 0.1842 |
| 2.5 & KG | deneysel | Hayır | 1.5–1.8 | 17 | 41.2% | 0.0673 |
| 2.5 & KG | deneysel | Hayır | 1.8–2.2 | 17 | 29.4% | 0.1179 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.3–1.5 | 3 | 33.3% | 0.2070 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.5–1.8 | 39 | 41.0% | 0.0831 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.8–2.2 | 22 | 31.8% | 0.1190 |
| 2.5 & KG | yetersiz_ornek | Hayır | 2.2–3 | 3 | 33.3% | 0.0410 |
| 2Y | deneysel | Hayır | 1–1.25 | 6 | 50.0% | 0.2441 |
| 2Y | deneysel | Hayır | 1.25–1.3 | 1 | 100.0% | 0.3058 |
| 2Y | deneysel | Hayır | 1.3–1.5 | 13 | 76.9% | 0.2034 |
| 2Y | deneysel | Hayır | 1.5–1.8 | 18 | 50.0% | 0.2009 |
| 2Y | deneysel | Hayır | 1.8–2.2 | 39 | 30.8% | 0.1078 |
| 2Y | deneysel | Hayır | 2.2–3 | 13 | 15.4% | 0.2140 |
| 2Y | yetersiz_ornek | Hayır | 1–1.25 | 5 | 80.0% | 0.3393 |
| 2Y | yetersiz_ornek | Hayır | 1.3–1.5 | 9 | 66.7% | 0.2679 |
| 2Y | yetersiz_ornek | Hayır | 1.5–1.8 | 10 | 40.0% | 0.1157 |
| 2Y | yetersiz_ornek | Hayır | 1.8–2.2 | 37 | 40.5% | 0.0678 |
| 2Y | yetersiz_ornek | Hayır | 2.2–3 | 10 | 30.0% | 0.0603 |
| 2Y KG | deneysel | Hayır | 1–1.25 | 63 | 77.8% | 0.0529 |
| 2Y KG | deneysel | Hayır | 1.25–1.3 | 5 | 80.0% | 0.1456 |
| 2Y KG | deneysel | Hayır | 1.3–1.5 | 7 | 71.4% | 0.1022 |
| 2Y KG | yetersiz_ornek | Hayır | 1–1.25 | 48 | 79.2% | 0.0688 |
| 2Y KG | yetersiz_ornek | Hayır | 1.25–1.3 | 3 | 66.7% | 0.0070 |
| 2Y KG | yetersiz_ornek | Hayır | 1.3–1.5 | 2 | 50.0% | 0.0644 |
| 2Y KG | yetersiz_ornek | Hayır | 1.5–1.8 | 1 | 100.0% | 0.4537 |
| 3.5 | deneysel | Hayır | 1–1.25 | 19 | 68.4% | 0.0447 |
| 3.5 | deneysel | Hayır | 1.25–1.3 | 8 | 87.5% | 0.2190 |
| 3.5 | deneysel | Hayır | 1.3–1.5 | 7 | 28.6% | 0.3068 |
| 3.5 | deneysel | Hayır | 1.5–1.8 | 9 | 44.4% | 0.0803 |
| 3.5 | yetersiz_ornek | Hayır | 1–1.25 | 16 | 87.5% | 0.1599 |
| 3.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 7 | 85.7% | 0.2039 |
| 3.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 44 | 72.7% | 0.1363 |
| 3.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 5 | 40.0% | 0.1301 |
| 4.5 | yetersiz_ornek | Hayır | 1–1.25 | 39 | 71.8% | 0.1133 |
| 4.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 5 | 80.0% | 0.1579 |
| 4.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 7 | 57.1% | 0.0617 |
| Dep 1.5 | deneysel | Hayır | 1–1.25 | 12 | 91.7% | 0.2094 |
| Dep 1.5 | deneysel | Hayır | 1.25–1.3 | 7 | 42.9% | 0.2222 |
| Dep 1.5 | deneysel | Hayır | 1.3–1.5 | 13 | 76.9% | 0.1850 |
| Dep 1.5 | deneysel | Hayır | 1.5–1.8 | 7 | 57.1% | 0.0505 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 14 | 78.6% | 0.0656 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 11 | 90.9% | 0.2598 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 24 | 50.0% | 0.0899 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 13 | 46.2% | 0.0641 |
| En Çok Gol Yarı | deneysel | Hayır | 1.5–1.8 | 15 | 46.7% | 0.0020 |
| En Çok Gol Yarı | deneysel | Hayır | 1.8–2.2 | 29 | 41.4% | 0.0701 |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 1.5–1.8 | 22 | 45.5% | 0.0083 |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 1.8–2.2 | 44 | 43.2% | 0.0230 |
| Ev 1.5 | deneysel | Hayır | 1–1.25 | 14 | 92.9% | 0.2003 |
| Ev 1.5 | deneysel | Hayır | 1.25–1.3 | 10 | 60.0% | 0.0450 |
| Ev 1.5 | deneysel | Hayır | 1.3–1.5 | 26 | 57.7% | 0.2587 |
| Ev 1.5 | deneysel | Hayır | 1.5–1.8 | 22 | 72.7% | 0.1982 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 12 | 83.3% | 0.1650 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 7 | 85.7% | 0.2162 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 20 | 70.0% | 0.1022 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 15 | 53.3% | 0.0085 |
| Gol Aralığı | deneysel | Hayır | 1.5–1.8 | 26 | 42.3% | 0.0449 |
| Gol Aralığı | deneysel | Hayır | 1.8–2.2 | 18 | 50.0% | 0.0768 |
| Gol Aralığı | deneysel | Hayır | 2.2–3 | 1 | 0.0% | 0.3499 |
| Gol Aralığı | yetersiz_ornek | Hayır | 1.5–1.8 | 28 | 53.6% | 0.0679 |
| Gol Aralığı | yetersiz_ornek | Hayır | 1.8–2.2 | 33 | 36.4% | 0.0724 |
| Gol Aralığı | yetersiz_ornek | Hayır | 2.2–3 | 7 | 28.6% | 0.0711 |
| Hnd(+1) | deneysel | Hayır | 1–1.25 | 12 | 75.0% | 0.2395 |
| Hnd(+1) | deneysel | Hayır | 1.25–1.3 | 3 | 100.0% | 0.3685 |
| Hnd(+1) | deneysel | Hayır | 1.3–1.5 | 8 | 75.0% | 0.1925 |
| Hnd(+1) | deneysel | Hayır | 1.5–1.8 | 5 | 60.0% | 0.1334 |
| Hnd(+1) | deneysel | Hayır | 1.8–2.2 | 2 | 0.0% | 0.4259 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1–1.25 | 12 | 66.7% | 0.1814 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.25–1.3 | 3 | 100.0% | 0.3633 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.3–1.5 | 14 | 64.3% | 0.2180 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.5–1.8 | 17 | 58.8% | 0.1101 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.8–2.2 | 7 | 42.9% | 0.1310 |
| Hnd(-1) | deneysel | Hayır | 1–1.25 | 5 | 40.0% | 0.3190 |
| Hnd(-1) | deneysel | Hayır | 1.25–1.3 | 5 | 60.0% | 0.0298 |
| Hnd(-1) | deneysel | Hayır | 1.3–1.5 | 12 | 25.0% | 0.3110 |
| Hnd(-1) | deneysel | Hayır | 1.5–1.8 | 13 | 53.8% | 0.0836 |
| Hnd(-1) | deneysel | Hayır | 1.8–2.2 | 5 | 80.0% | 0.3899 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1–1.25 | 14 | 71.4% | 0.0127 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.25–1.3 | 7 | 100.0% | 0.3721 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.3–1.5 | 19 | 57.9% | 0.0956 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.5–1.8 | 20 | 40.0% | 0.1190 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.8–2.2 | 13 | 38.5% | 0.0534 |
| KG | deneysel | Hayır | 1–1.25 | 11 | 63.6% | 0.1470 |
| KG | deneysel | Hayır | 1.25–1.3 | 5 | 40.0% | 0.2272 |
| KG | deneysel | Hayır | 1.3–1.5 | 42 | 50.0% | 0.0846 |
| KG | deneysel | Hayır | 1.5–1.8 | 29 | 72.4% | 0.1944 |
| KG | yetersiz_ornek | Hayır | 1–1.25 | 8 | 62.5% | 0.0826 |
| KG | yetersiz_ornek | Hayır | 1.25–1.3 | 4 | 75.0% | 0.1326 |
| KG | yetersiz_ornek | Hayır | 1.3–1.5 | 39 | 59.0% | 0.0569 |
| KG | yetersiz_ornek | Hayır | 1.5–1.8 | 25 | 60.0% | 0.0776 |
| MS | deneysel | Hayır | 1–1.25 | 24 | 75.0% | 0.0231 |
| MS | deneysel | Hayır | 1.25–1.3 | 6 | 33.3% | 0.3091 |
| MS | deneysel | Hayır | 1.3–1.5 | 24 | 54.2% | 0.0675 |
| MS | deneysel | Hayır | 1.5–1.8 | 39 | 43.6% | 0.1136 |
| MS | deneysel | Hayır | 1.8–2.2 | 45 | 40.0% | 0.0170 |
| MS | deneysel | Hayır | 2.2–3 | 8 | 25.0% | 0.1140 |
| MS | deneysel | Evet | 1–1.25 | 2 | 50.0% | 0.4475 |
| MS | deneysel | Evet | 1.25–1.3 | 1 | 100.0% | 0.3595 |
| MS | deneysel | Evet | 1.5–1.8 | 3 | 100.0% | 0.4800 |
| MS | deneysel | Evet | 1.8–2.2 | 5 | 20.0% | 0.2388 |
| MS & 2.5 | deneysel | Hayır | 1.5–1.8 | 1 | 0.0% | 0.4748 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1–1.25 | 5 | 40.0% | 0.3094 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 1 | 100.0% | 0.3408 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 5 | 80.0% | 0.4671 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 9 | 44.4% | 0.2534 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1.8–2.2 | 13 | 23.1% | 0.1769 |
| MS & 2.5 | yetersiz_ornek | Hayır | 2.2–3 | 42 | 21.4% | 0.1055 |
| MS & 2.5 | yetersiz_ornek | Hayır | 3–5 | 11 | 18.2% | 0.0622 |
| MS & KG | deneysel | Hayır | 1.5–1.8 | 3 | 66.7% | 0.5063 |
| MS & KG | deneysel | Hayır | 1.8–2.2 | 6 | 33.3% | 0.1527 |
| MS & KG | deneysel | Hayır | 2.2–3 | 18 | 27.8% | 0.1556 |
| MS & KG | deneysel | Hayır | 3–5 | 18 | 16.7% | 0.0622 |
| MS & KG | yetersiz_ornek | Hayır | 1.3–1.5 | 3 | 33.3% | 0.2078 |
| MS & KG | yetersiz_ornek | Hayır | 1.5–1.8 | 4 | 50.0% | 0.0299 |
| MS & KG | yetersiz_ornek | Hayır | 1.8–2.2 | 4 | 50.0% | 0.3295 |
| MS & KG | yetersiz_ornek | Hayır | 2.2–3 | 11 | 27.3% | 0.0753 |
| MS & KG | yetersiz_ornek | Hayır | 3–5 | 22 | 22.7% | 0.0206 |
| MS & KG | yetersiz_ornek | Hayır | 5–10 | 11 | 18.2% | 0.1278 |
| MS & KG | yetersiz_ornek | Hayır | 10+ | 12 | 58.3% | 0.2534 |
| İY | deneysel | Hayır | 1.3–1.5 | 3 | 66.7% | 0.1036 |
| İY | deneysel | Hayır | 1.5–1.8 | 15 | 53.3% | 0.1346 |
| İY | deneysel | Hayır | 1.8–2.2 | 40 | 42.5% | 0.0156 |
| İY | deneysel | Hayır | 2.2–3 | 5 | 60.0% | 0.2264 |
| İY 1.5 | deneysel | Hayır | 1–1.25 | 13 | 61.5% | 0.1982 |
| İY 1.5 | deneysel | Hayır | 1.25–1.3 | 11 | 63.6% | 0.0185 |
| İY 1.5 | deneysel | Hayır | 1.3–1.5 | 38 | 71.1% | 0.1105 |
| İY 1.5 | deneysel | Hayır | 1.5–1.8 | 14 | 50.0% | 0.0208 |
| İY 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 11 | 45.5% | 0.2332 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 6 | 100.0% | 0.3477 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 32 | 71.9% | 0.2217 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 6 | 50.0% | 0.0304 |
| İY KG | yetersiz_ornek | Hayır | 1–1.25 | 80 | 82.5% | 0.0623 |
| İY KG | yetersiz_ornek | Hayır | 1.25–1.3 | 1 | 0.0% | 0.6524 |
| İY KG | yetersiz_ornek | Hayır | 1.3–1.5 | 1 | 100.0% | 0.3625 |
| İY/MS | deneysel | Hayır | 1.3–1.5 | 1 | 0.0% | 0.5601 |
| İY/MS | deneysel | Hayır | 1.5–1.8 | 11 | 45.5% | 0.2826 |
| İY/MS | deneysel | Hayır | 1.8–2.2 | 9 | 44.4% | 0.0577 |
| İY/MS | deneysel | Hayır | 2.2–3 | 30 | 30.0% | 0.0579 |
| İY/MS | deneysel | Hayır | 3–5 | 12 | 25.0% | 0.1148 |

## Gerçek Nesine oranı olan seçimler: doğru, yanlış ve kapsama

Her motorun en olası sonucu alınır; bu sonucun gerçek oranı yoksa alternatif seçilmez. İlk ve Pro karşılaştırmaları, her iki tahmin de mevcut ve her iki tercihin gerçek fiyatı varken aynı maçlarda yapılır. Kapsama, ilgili sonuçlanmış gruptaki paydır. Bu tablo onay veya getiri değildir.

| Pazar | Motor | Maç | Doğru | Yanlış | İsabet | Kapsama |
|---|---|---:|---:|---:|---:|---:|
| 1.5 | Meta | 60 | 40 | 20 | 66.7% | 100.0% |
| 1.5 | Temel motor | 60 | 40 | 20 | 66.7% | 100.0% |
| 1.5 | Nesine | 60 | 40 | 20 | 66.7% | 100.0% |
| 1.5 | İlk Motor | 29 | 19 | 10 | 65.5% | 100.0% |
| 1.5 | Temel motor (aynı maçlar) | 29 | 18 | 11 | 62.1% | 100.0% |
| 2.5 | Meta | 148 | 79 | 69 | 53.4% | 100.0% |
| 2.5 | Temel motor | 148 | 79 | 69 | 53.4% | 100.0% |
| 2.5 | Nesine | 148 | 78 | 70 | 52.7% | 100.0% |
| 2.5 | İlk Motor | 59 | 33 | 26 | 55.9% | 100.0% |
| 2.5 | Temel motor (aynı maçlar) | 59 | 35 | 24 | 59.3% | 100.0% |
| 2.5 & KG | Meta | 112 | 42 | 70 | 37.5% | 100.0% |
| 2.5 & KG | Temel motor | 112 | 42 | 70 | 37.5% | 100.0% |
| 2.5 & KG | Nesine | 112 | 41 | 71 | 36.6% | 100.0% |
| 2.5 & KG | İlk Motor | 57 | 26 | 31 | 45.6% | 100.0% |
| 2.5 & KG | Temel motor (aynı maçlar) | 57 | 28 | 29 | 49.1% | 100.0% |
| 2Y | Meta | 161 | 69 | 92 | 42.9% | 100.0% |
| 2Y | Temel motor | 161 | 69 | 92 | 42.9% | 100.0% |
| 2Y | Nesine | 161 | 71 | 90 | 44.1% | 100.0% |
| 2Y | İlk Motor | 59 | 26 | 33 | 44.1% | 100.0% |
| 2Y | Temel motor (aynı maçlar) | 59 | 24 | 35 | 40.7% | 100.0% |
| 2Y KG | Meta | 129 | 100 | 29 | 77.5% | 100.0% |
| 2Y KG | Temel motor | 129 | 100 | 29 | 77.5% | 100.0% |
| 2Y KG | Nesine | 129 | 100 | 29 | 77.5% | 100.0% |
| 2Y KG | İlk Motor | 47 | 36 | 11 | 76.6% | 100.0% |
| 2Y KG | Temel motor (aynı maçlar) | 47 | 36 | 11 | 76.6% | 100.0% |
| 3.5 | Meta | 115 | 80 | 35 | 69.6% | 100.0% |
| 3.5 | Temel motor | 115 | 80 | 35 | 69.6% | 100.0% |
| 3.5 | Nesine | 115 | 80 | 35 | 69.6% | 100.0% |
| 3.5 | İlk Motor | 53 | 34 | 19 | 64.2% | 100.0% |
| 3.5 | Temel motor (aynı maçlar) | 53 | 34 | 19 | 64.2% | 100.0% |
| 4.5 | Meta | 51 | 36 | 15 | 70.6% | 100.0% |
| 4.5 | Temel motor | 51 | 36 | 15 | 70.6% | 100.0% |
| 4.5 | Nesine | 51 | 36 | 15 | 70.6% | 100.0% |
| 4.5 | İlk Motor | 26 | 19 | 7 | 73.1% | 100.0% |
| 4.5 | Temel motor (aynı maçlar) | 26 | 18 | 8 | 69.2% | 100.0% |
| Dep 1.5 | Meta | 101 | 67 | 34 | 66.3% | 100.0% |
| Dep 1.5 | Temel motor | 101 | 67 | 34 | 66.3% | 100.0% |
| Dep 1.5 | Nesine | 101 | 66 | 35 | 65.3% | 100.0% |
| En Çok Gol Yarı | Meta | 110 | 48 | 62 | 43.6% | 100.0% |
| En Çok Gol Yarı | Temel motor | 110 | 48 | 62 | 43.6% | 100.0% |
| En Çok Gol Yarı | Nesine | 110 | 48 | 62 | 43.6% | 100.0% |
| Ev 1.5 | Meta | 126 | 88 | 38 | 69.8% | 100.0% |
| Ev 1.5 | Temel motor | 126 | 88 | 38 | 69.8% | 100.0% |
| Ev 1.5 | Nesine | 126 | 86 | 40 | 68.3% | 100.0% |
| Gol Aralığı | Meta | 113 | 49 | 64 | 43.4% | 100.0% |
| Gol Aralığı | Temel motor | 113 | 49 | 64 | 43.4% | 100.0% |
| Gol Aralığı | Nesine | 113 | 49 | 64 | 43.4% | 100.0% |
| Hnd(+1) | Meta | 83 | 54 | 29 | 65.1% | 100.0% |
| Hnd(+1) | Temel motor | 83 | 54 | 29 | 65.1% | 100.0% |
| Hnd(+1) | Nesine | 83 | 55 | 28 | 66.3% | 100.0% |
| Hnd(-1) | Meta | 113 | 60 | 53 | 53.1% | 100.0% |
| Hnd(-1) | Temel motor | 113 | 60 | 53 | 53.1% | 100.0% |
| Hnd(-1) | Nesine | 113 | 61 | 52 | 54.0% | 100.0% |
| KG | Meta | 163 | 97 | 66 | 59.5% | 100.0% |
| KG | Temel motor | 163 | 97 | 66 | 59.5% | 100.0% |
| KG | Nesine | 163 | 93 | 70 | 57.1% | 100.0% |
| KG | İlk Motor | 60 | 33 | 27 | 55.0% | 100.0% |
| KG | Temel motor (aynı maçlar) | 60 | 36 | 24 | 60.0% | 100.0% |
| MS | Meta | 157 | 76 | 81 | 48.4% | 100.0% |
| MS | Temel motor | 157 | 76 | 81 | 48.4% | 100.0% |
| MS | Nesine | 157 | 76 | 81 | 48.4% | 100.0% |
| MS | İlk Motor | 56 | 31 | 25 | 55.4% | 100.0% |
| MS | Temel motor (aynı maçlar) | 56 | 27 | 29 | 48.2% | 100.0% |
| MS | Pro | 11 | 7 | 4 | 63.6% | 100.0% |
| MS | Temel motor (Pro ile aynı maçlar) | 11 | 6 | 5 | 54.5% | 100.0% |
| MS & 2.5 | Meta | 87 | 25 | 62 | 28.7% | 100.0% |
| MS & 2.5 | Temel motor | 87 | 25 | 62 | 28.7% | 100.0% |
| MS & 2.5 | Nesine | 87 | 25 | 62 | 28.7% | 100.0% |
| MS & 2.5 | İlk Motor | 49 | 16 | 33 | 32.7% | 100.0% |
| MS & 2.5 | Temel motor (aynı maçlar) | 49 | 13 | 36 | 26.5% | 100.0% |
| MS & KG | Meta | 112 | 34 | 78 | 30.4% | 100.0% |
| MS & KG | Temel motor | 112 | 34 | 78 | 30.4% | 100.0% |
| MS & KG | Nesine | 112 | 28 | 84 | 25.0% | 100.0% |
| İY | Meta | 63 | 30 | 33 | 47.6% | 100.0% |
| İY | Temel motor | 63 | 30 | 33 | 47.6% | 100.0% |
| İY | Nesine | 63 | 29 | 34 | 46.0% | 100.0% |
| İY | İlk Motor | 42 | 22 | 20 | 52.4% | 100.0% |
| İY | Temel motor (aynı maçlar) | 42 | 23 | 19 | 54.8% | 100.0% |
| İY 1.5 | Meta | 131 | 86 | 45 | 65.6% | 100.0% |
| İY 1.5 | Temel motor | 131 | 86 | 45 | 65.6% | 100.0% |
| İY 1.5 | Nesine | 131 | 87 | 44 | 66.4% | 100.0% |
| İY 1.5 | İlk Motor | 53 | 34 | 19 | 64.2% | 100.0% |
| İY 1.5 | Temel motor (aynı maçlar) | 53 | 34 | 19 | 64.2% | 100.0% |
| İY KG | Meta | 82 | 67 | 15 | 81.7% | 100.0% |
| İY KG | Temel motor | 82 | 67 | 15 | 81.7% | 100.0% |
| İY KG | Nesine | 82 | 67 | 15 | 81.7% | 100.0% |
| İY KG | İlk Motor | 37 | 32 | 5 | 86.5% | 100.0% |
| İY KG | Temel motor (aynı maçlar) | 37 | 32 | 5 | 86.5% | 100.0% |
| İY/MS | Meta | 63 | 21 | 42 | 33.3% | 100.0% |
| İY/MS | Temel motor | 63 | 21 | 42 | 33.3% | 100.0% |
| İY/MS | Nesine | 63 | 21 | 42 | 33.3% | 100.0% |
| İY/MS | İlk Motor | 42 | 15 | 27 | 35.7% | 100.0% |
| İY/MS | Temel motor (aynı maçlar) | 42 | 15 | 27 | 35.7% | 100.0% |

## Üretim değerlendirmesi

Kalibrasyon ve olasılık kalitesine ek olarak, fiyatlı ortak örnekte isabet artmalı ve kapsama düşmemeli.

Hiçbir grup inceleme eşiğini geçmedi. Mevcut motorlar korunuyor.
