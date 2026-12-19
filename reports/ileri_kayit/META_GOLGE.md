# Meta model · ileriye dönük denetim

meta-v1 · 22 pazar ailesi · 5354 tekil maç-pazar kaydı · 2766 sonuçlanan kayıt.

Yalnız maç öncesinde dondurulan ilk tahmin ölçülür. Araştırma çıktısıdır. Canlı seçimleri değiştirmez. Az örnekte motor aynen korunur.

## Aynı maçlarda karşılaştırma

Kayıp ve Brier için küçük değer daha iyi. ECE, en olası sonucun 10 bantlı kalibrasyon hatasıdır. Fark aralığı meta eksi referans için gün bazlı %95 bootstrap aralığıdır. 30 günden önce aralık verilmez. Çoklu karşılaştırmalar keşif amaçlıdır.

| Pazar | Durum | Pro dahil | Maç | Kaynak | Log-loss | Brier | ECE | Fark aralığı |
|---|---|---|---:|---|---:|---:|---:|---|
| 1.5 | deneysel | Hayır | 18 | meta | 0.4753 | 0.2987 | 0.1952 | — |
| 1.5 | deneysel | Hayır | 18 | motor | 0.4743 | 0.2980 | 0.1420 | — |
| 1.5 | deneysel | Hayır | 18 | nesine | 0.4329 | 0.2734 | 0.1575 | — |
| 1.5 | yetersiz_ornek | Hayır | 58 | meta | 0.6418 | 0.4456 | 0.0866 | — |
| 1.5 | yetersiz_ornek | Hayır | 58 | motor | 0.6418 | 0.4456 | 0.0866 | — |
| 1.5 | yetersiz_ornek | Hayır | 58 | nesine | 0.7044 | 0.4785 | 0.1314 | — |
| 2.5 | deneysel | Hayır | 178 | meta | 0.6962 | 0.5022 | 0.0475 | — |
| 2.5 | deneysel | Hayır | 178 | motor | 0.6961 | 0.5022 | 0.0475 | — |
| 2.5 | deneysel | Hayır | 178 | nesine | 0.7108 | 0.5130 | 0.1010 | — |
| 2.5 & KG | deneysel | Hayır | 71 | meta | 1.2387 | 0.6623 | 0.0745 | — |
| 2.5 & KG | deneysel | Hayır | 71 | motor | 1.2395 | 0.6623 | 0.0747 | — |
| 2.5 & KG | deneysel | Hayır | 71 | nesine | 1.2582 | 0.6643 | 0.0803 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 67 | meta | 1.2754 | 0.7128 | 0.0949 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 67 | motor | 1.2754 | 0.7128 | 0.0949 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 67 | nesine | 1.3053 | 0.7313 | 0.1487 | — |
| 2Y | deneysel | Hayır | 121 | meta | 1.0679 | 0.6466 | 0.1075 | — |
| 2Y | deneysel | Hayır | 121 | motor | 1.0683 | 0.6468 | 0.0976 | — |
| 2Y | deneysel | Hayır | 121 | nesine | 1.0833 | 0.6520 | 0.0872 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | meta | 1.0198 | 0.6113 | 0.0858 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | motor | 1.0198 | 0.6113 | 0.0858 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | nesine | 1.0163 | 0.6094 | 0.0500 | — |
| 2Y KG | deneysel | Hayır | 100 | meta | 0.5628 | 0.3757 | 0.0407 | — |
| 2Y KG | deneysel | Hayır | 100 | motor | 0.5629 | 0.3758 | 0.0412 | — |
| 2Y KG | deneysel | Hayır | 100 | nesine | 0.5700 | 0.3789 | 0.0625 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | meta | 0.5416 | 0.3560 | 0.0675 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | motor | 0.5416 | 0.3560 | 0.0675 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | nesine | 0.5401 | 0.3532 | 0.1114 | — |
| 3.5 | deneysel | Hayır | 65 | meta | 0.7059 | 0.5111 | 0.1294 | — |
| 3.5 | deneysel | Hayır | 65 | motor | 0.7056 | 0.5108 | 0.1289 | — |
| 3.5 | deneysel | Hayır | 65 | nesine | 0.7346 | 0.5324 | 0.1768 | — |
| 3.5 | yetersiz_ornek | Hayır | 72 | meta | 0.5744 | 0.3859 | 0.1296 | — |
| 3.5 | yetersiz_ornek | Hayır | 72 | motor | 0.5744 | 0.3859 | 0.1296 | — |
| 3.5 | yetersiz_ornek | Hayır | 72 | nesine | 0.5456 | 0.3630 | 0.1097 | — |
| 4.5 | yetersiz_ornek | Hayır | 58 | meta | 0.6474 | 0.4515 | 0.1285 | — |
| 4.5 | yetersiz_ornek | Hayır | 58 | motor | 0.6474 | 0.4515 | 0.1285 | — |
| 4.5 | yetersiz_ornek | Hayır | 58 | nesine | 0.7177 | 0.4892 | 0.1905 | — |
| Dep 1.5 | deneysel | Hayır | 61 | meta | 0.6500 | 0.4581 | 0.0325 | — |
| Dep 1.5 | deneysel | Hayır | 61 | motor | 0.6500 | 0.4581 | 0.0521 | — |
| Dep 1.5 | deneysel | Hayır | 61 | nesine | 0.6597 | 0.4655 | 0.0819 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 62 | meta | 0.6443 | 0.4520 | 0.0563 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 62 | motor | 0.6443 | 0.4520 | 0.0563 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 62 | nesine | 0.6493 | 0.4519 | 0.0924 | — |
| En Çok Gol Yarı | deneysel | Hayır | 67 | meta | 1.1049 | 0.6701 | 0.0760 | — |
| En Çok Gol Yarı | deneysel | Hayır | 67 | motor | 1.1049 | 0.6701 | 0.0758 | — |
| En Çok Gol Yarı | deneysel | Hayır | 67 | nesine | 1.1161 | 0.6771 | 0.0783 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 66 | meta | 1.0705 | 0.6481 | 0.0181 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 66 | motor | 1.0705 | 0.6481 | 0.0181 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 66 | nesine | 1.0716 | 0.6493 | 0.0309 | — |
| Ev 1.5 | deneysel | Hayır | 100 | meta | 0.6477 | 0.4571 | 0.1631 | — |
| Ev 1.5 | deneysel | Hayır | 100 | motor | 0.6477 | 0.4571 | 0.1630 | — |
| Ev 1.5 | deneysel | Hayır | 100 | nesine | 0.6389 | 0.4509 | 0.0939 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | meta | 0.6132 | 0.4214 | 0.1049 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | motor | 0.6132 | 0.4214 | 0.1049 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | nesine | 0.6065 | 0.4111 | 0.0899 | — |
| Gol Aralığı | deneysel | Hayır | 71 | meta | 1.2589 | 0.6845 | 0.0542 | — |
| Gol Aralığı | deneysel | Hayır | 71 | motor | 1.2600 | 0.6846 | 0.0554 | — |
| Gol Aralığı | deneysel | Hayır | 71 | nesine | 1.2675 | 0.6853 | 0.1140 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 68 | meta | 1.2827 | 0.6987 | 0.0222 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 68 | motor | 1.2827 | 0.6987 | 0.0222 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 68 | nesine | 1.3015 | 0.7050 | 0.0665 | — |
| Hnd(+1) | deneysel | Hayır | 47 | meta | 0.9124 | 0.5288 | 0.1288 | — |
| Hnd(+1) | deneysel | Hayır | 47 | motor | 0.9127 | 0.5290 | 0.1294 | — |
| Hnd(+1) | deneysel | Hayır | 47 | nesine | 0.9441 | 0.5430 | 0.1522 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 53 | meta | 0.9016 | 0.5254 | 0.1307 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 53 | motor | 0.9016 | 0.5254 | 0.1307 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 53 | nesine | 0.8968 | 0.5189 | 0.0608 | — |
| Hnd(-1) | deneysel | Hayır | 65 | meta | 1.0052 | 0.6054 | 0.0754 | — |
| Hnd(-1) | deneysel | Hayır | 65 | motor | 1.0052 | 0.6054 | 0.0755 | — |
| Hnd(-1) | deneysel | Hayır | 65 | nesine | 1.0242 | 0.6175 | 0.1484 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 73 | meta | 0.9331 | 0.5533 | 0.0552 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 73 | motor | 0.9331 | 0.5533 | 0.0552 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 73 | nesine | 0.9284 | 0.5502 | 0.0991 | — |
| KG | deneysel | Hayır | 118 | meta | 0.6723 | 0.4795 | 0.0439 | — |
| KG | deneysel | Hayır | 118 | motor | 0.6723 | 0.4794 | 0.0490 | — |
| KG | deneysel | Hayır | 118 | nesine | 0.6780 | 0.4845 | 0.0354 | — |
| KG | yetersiz_ornek | Hayır | 76 | meta | 0.6738 | 0.4809 | 0.0565 | — |
| KG | yetersiz_ornek | Hayır | 76 | motor | 0.6738 | 0.4809 | 0.0565 | — |
| KG | yetersiz_ornek | Hayır | 76 | nesine | 0.6879 | 0.4921 | 0.0710 | — |
| MS | deneysel | Hayır | 164 | meta | 1.0153 | 0.6147 | 0.0563 | — |
| MS | deneysel | Hayır | 164 | motor | 1.0152 | 0.6146 | 0.0567 | — |
| MS | deneysel | Hayır | 164 | nesine | 1.0348 | 0.6271 | 0.1163 | — |
| MS | deneysel | Evet | 23 | meta | 0.9787 | 0.5859 | 0.1875 | — |
| MS | deneysel | Evet | 23 | motor | 0.9789 | 0.5872 | 0.2322 | — |
| MS | deneysel | Evet | 23 | nesine | 0.9769 | 0.5871 | 0.1435 | — |
| MS | deneysel | Evet | 23 | pro | 0.9899 | 0.5925 | 0.1058 | — |
| MS & 2.5 | deneysel | Hayır | 21 | meta | 1.5701 | 0.7473 | 0.1750 | — |
| MS & 2.5 | deneysel | Hayır | 21 | motor | 1.5696 | 0.7470 | 0.1742 | — |
| MS & 2.5 | deneysel | Hayır | 21 | nesine | 1.5643 | 0.7410 | 0.1220 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 86 | meta | 1.6182 | 0.7795 | 0.1539 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 86 | motor | 1.6182 | 0.7795 | 0.1539 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 86 | nesine | 1.6357 | 0.7887 | 0.1382 | — |
| MS & KG | deneysel | Hayır | 71 | meta | 1.6328 | 0.7909 | 0.0553 | — |
| MS & KG | deneysel | Hayır | 71 | motor | 1.6325 | 0.7910 | 0.0637 | — |
| MS & KG | deneysel | Hayır | 71 | nesine | 1.6443 | 0.7947 | 0.0728 | — |
| MS & KG | yetersiz_ornek | Hayır | 67 | meta | 1.5759 | 0.7566 | 0.0206 | — |
| MS & KG | yetersiz_ornek | Hayır | 67 | motor | 1.5759 | 0.7566 | 0.0206 | — |
| MS & KG | yetersiz_ornek | Hayır | 67 | nesine | 1.9679 | 0.8603 | 0.0971 | — |
| İY | deneysel | Hayır | 82 | meta | 1.0216 | 0.6203 | 0.0429 | — |
| İY | deneysel | Hayır | 82 | motor | 1.0213 | 0.6203 | 0.0430 | — |
| İY | deneysel | Hayır | 82 | nesine | 1.0194 | 0.6209 | 0.0652 | — |
| İY 1.5 | deneysel | Hayır | 102 | meta | 0.6926 | 0.4989 | 0.0543 | — |
| İY 1.5 | deneysel | Hayır | 102 | motor | 0.6924 | 0.4987 | 0.0547 | — |
| İY 1.5 | deneysel | Hayır | 102 | nesine | 0.7087 | 0.5123 | 0.0790 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | meta | 0.6291 | 0.4365 | 0.1296 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | motor | 0.6291 | 0.4365 | 0.1296 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | nesine | 0.6346 | 0.4396 | 0.1799 | — |
| İY KG | deneysel | Hayır | 17 | meta | 0.9749 | 0.7421 | 0.3558 | — |
| İY KG | deneysel | Hayır | 17 | motor | 0.9723 | 0.7403 | 0.3545 | — |
| İY KG | deneysel | Hayır | 17 | nesine | 1.3102 | 0.9213 | 0.4623 | — |
| İY KG | yetersiz_ornek | Hayır | 82 | meta | 0.4815 | 0.3028 | 0.0573 | — |
| İY KG | yetersiz_ornek | Hayır | 82 | motor | 0.4815 | 0.3028 | 0.0573 | — |
| İY KG | yetersiz_ornek | Hayır | 82 | nesine | 0.4958 | 0.3066 | 0.0624 | — |
| İY/MS | deneysel | Hayır | 82 | meta | 1.9212 | 0.8148 | 0.0947 | — |
| İY/MS | deneysel | Hayır | 82 | motor | 1.9209 | 0.8147 | 0.0944 | — |
| İY/MS | deneysel | Hayır | 82 | nesine | 1.9274 | 0.8175 | 0.0721 | — |

## İlk Motor ve piyasa motoru (yalnız ortak maçlar)

| Pazar | Maç | İlk log-loss | Temel log-loss | İlk Brier | Temel Brier |
|---|---:|---:|---:|---:|---:|
| 1.5 | 40 | 0.6656 | 0.6132 | 0.4530 | 0.4197 |
| 2.5 | 80 | 0.7422 | 0.6815 | 0.5378 | 0.4869 |
| 2.5 & KG | 78 | 1.2577 | 1.1732 | 0.6772 | 0.6385 |
| 2Y | 80 | 1.0783 | 1.0593 | 0.6637 | 0.6483 |
| 2Y KG | 65 | 0.6082 | 0.5925 | 0.4146 | 0.4029 |
| 3.5 | 72 | 0.7449 | 0.6840 | 0.5308 | 0.4908 |
| 4.5 | 33 | 0.7578 | 0.7034 | 0.5265 | 0.5005 |
| KG | 81 | 0.6904 | 0.6575 | 0.4960 | 0.4649 |
| MS | 76 | 1.0260 | 1.0061 | 0.6232 | 0.6106 |
| MS & 2.5 | 67 | 1.6244 | 1.5787 | 0.7713 | 0.7624 |
| İY | 60 | 0.9916 | 1.0221 | 0.5974 | 0.6189 |
| İY 1.5 | 72 | 0.7137 | 0.6936 | 0.5132 | 0.5002 |
| İY KG | 50 | 0.6045 | 0.5909 | 0.4083 | 0.3984 |
| İY/MS | 60 | 1.8493 | 1.8566 | 0.7910 | 0.7964 |

## İlk Motor, Kapanış ve Nesine (aynı üçlü örnek)

Yalnız sonuçlanmış ve tahmin dondurulurken kaynak zamanı doğrulanmış maçlar. Kapanış, o anda kayıtlı piyasa-temelli motordur; daha sonra oluşan kapanış fiyatı değildir. Nesine, aynı satırdaki marjı çıkarılmış olasılıktır. Sıra: İlk / Kapanış / Nesine. Daha düşük kayıp ve Brier daha iyi. Bu tablo kârlılık veya kaynak bağımsızlığı kanıtı değildir.

| Pazar | Ortak/taze | İlk doğru | Kapanış doğru | Nesine doğru | Log-loss (İ/K/N) | Brier (İ/K/N) |
|---|---:|---:|---:|---:|---:|---:|
| 1.5 | 40/76 | 27/40 | 28/40 | 28/40 | 0.6656 / 0.6132 / 0.6617 | 0.4530 / 0.4197 / 0.4454 |
| 2.5 | 80/178 | 43/80 | 48/80 | 48/80 | 0.7422 / 0.6815 / 0.6897 | 0.5378 / 0.4869 / 0.4908 |
| 2.5 & KG | 78/138 | 35/78 | 40/78 | 39/78 | 1.2577 / 1.1732 / 1.1773 | 0.6772 / 0.6385 / 0.6354 |
| 2Y | 80/192 | 34/80 | 32/80 | 33/80 | 1.0783 / 1.0593 / 1.0643 | 0.6637 / 0.6483 / 0.6523 |
| 2Y KG | 65/154 | 47/65 | 47/65 | 47/65 | 0.6082 / 0.5925 / 0.6064 | 0.4146 / 0.4029 / 0.4111 |
| 3.5 | 72/137 | 41/72 | 40/72 | 40/72 | 0.7449 / 0.6840 / 0.6994 | 0.5308 / 0.4908 / 0.5034 |
| 4.5 | 33/58 | 21/33 | 21/33 | 21/33 | 0.7578 / 0.7034 / 0.8232 | 0.5265 / 0.5005 / 0.5632 |
| Dep 1.5 | 0/123 | — | — | — | — | — |
| En Çok Gol Yarı | 0/133 | — | — | — | — | — |
| Ev 1.5 | 0/154 | — | — | — | — | — |
| Gol Aralığı | 0/139 | — | — | — | — | — |
| Hnd(+1) | 0/100 | — | — | — | — | — |
| Hnd(-1) | 0/138 | — | — | — | — | — |
| KG | 81/194 | 45/81 | 52/81 | 51/81 | 0.6904 / 0.6575 / 0.6532 | 0.4960 / 0.4649 / 0.4612 |
| MS | 76/187 | 43/76 | 38/76 | 38/76 | 1.0260 / 1.0061 / 1.0128 | 0.6232 / 0.6106 / 0.6184 |
| MS & 2.5 | 67/107 | 23/67 | 23/67 | 23/67 | 1.6244 / 1.5787 / 1.5796 | 0.7713 / 0.7624 / 0.7642 |
| MS & KG | 0/138 | — | — | — | — | — |
| İY | 60/82 | 31/60 | 31/60 | 30/60 | 0.9916 / 1.0221 / 1.0206 | 0.5974 / 0.6189 / 0.6188 |
| İY 1.5 | 72/157 | 39/72 | 38/72 | 39/72 | 0.7137 / 0.6936 / 0.7112 | 0.5132 / 0.5002 / 0.5151 |
| İY KG | 50/99 | 37/50 | 37/50 | 37/50 | 0.6045 / 0.5909 / 0.6745 | 0.4083 / 0.3984 / 0.4370 |
| İY/MS | 60/82 | 21/60 | 22/60 | 22/60 | 1.8493 / 1.8566 / 1.8585 | 0.7910 / 0.7964 / 0.7961 |

### Üçünün de en olası seçimine gerçek Nesine oranı olan ortak maçlar

| Pazar | Ortak maç | İlk doğru | Kapanış doğru | Nesine doğru |
|---|---:|---:|---:|---:|
| 1.5 | 40 | 27/40 | 28/40 | 28/40 |
| 2.5 | 80 | 43/80 | 48/80 | 48/80 |
| 2.5 & KG | 78 | 35/78 | 40/78 | 39/78 |
| 2Y | 80 | 34/80 | 32/80 | 33/80 |
| 2Y KG | 65 | 47/65 | 47/65 | 47/65 |
| 3.5 | 72 | 41/72 | 40/72 | 40/72 |
| 4.5 | 33 | 21/33 | 21/33 | 21/33 |
| KG | 81 | 45/81 | 52/81 | 51/81 |
| MS | 76 | 43/76 | 38/76 | 38/76 |
| MS & 2.5 | 67 | 23/67 | 23/67 | 23/67 |
| İY | 60 | 31/60 | 31/60 | 30/60 |
| İY 1.5 | 72 | 39/72 | 38/72 | 39/72 |
| İY KG | 50 | 37/50 | 37/50 | 37/50 |
| İY/MS | 60 | 21/60 | 22/60 | 22/60 |

## Meta modelin en olası sonucuna göre oran bantları

Alt sınır dahil. Bu tablo seçim veya getiri raporu değildir.

| Pazar | Durum | Pro dahil | Oran | Maç | İsabet | ECE |
|---|---|---|---|---:|---:|---:|
| 1.5 | deneysel | Hayır | 1–1.25 | 13 | 92.3% | 0.1692 |
| 1.5 | deneysel | Hayır | 1.25–1.3 | 2 | 100.0% | 0.3657 |
| 1.5 | deneysel | Hayır | 1.3–1.5 | 3 | 0.0% | 0.5963 |
| 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 43 | 69.8% | 0.0800 |
| 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 4 | 100.0% | 0.3537 |
| 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 10 | 40.0% | 0.1994 |
| 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 1 | 100.0% | 0.4486 |
| 2.5 | deneysel | Hayır | 1–1.25 | 30 | 66.7% | 0.1055 |
| 2.5 | deneysel | Hayır | 1.25–1.3 | 10 | 70.0% | 0.0510 |
| 2.5 | deneysel | Hayır | 1.3–1.5 | 94 | 52.1% | 0.0867 |
| 2.5 | deneysel | Hayır | 1.5–1.8 | 44 | 50.0% | 0.0239 |
| 2.5 & KG | deneysel | Hayır | 1.25–1.3 | 1 | 100.0% | 0.3775 |
| 2.5 & KG | deneysel | Hayır | 1.3–1.5 | 12 | 50.0% | 0.0763 |
| 2.5 & KG | deneysel | Hayır | 1.5–1.8 | 31 | 54.8% | 0.0603 |
| 2.5 & KG | deneysel | Hayır | 1.8–2.2 | 27 | 29.6% | 0.1173 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.3–1.5 | 3 | 33.3% | 0.2070 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.5–1.8 | 39 | 41.0% | 0.0831 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.8–2.2 | 22 | 31.8% | 0.1190 |
| 2.5 & KG | yetersiz_ornek | Hayır | 2.2–3 | 3 | 33.3% | 0.0410 |
| 2Y | deneysel | Hayır | 1–1.25 | 7 | 42.9% | 0.3204 |
| 2Y | deneysel | Hayır | 1.25–1.3 | 2 | 50.0% | 0.1643 |
| 2Y | deneysel | Hayır | 1.3–1.5 | 13 | 76.9% | 0.2034 |
| 2Y | deneysel | Hayır | 1.5–1.8 | 24 | 54.2% | 0.1979 |
| 2Y | deneysel | Hayır | 1.8–2.2 | 57 | 29.8% | 0.1174 |
| 2Y | deneysel | Hayır | 2.2–3 | 18 | 22.2% | 0.1435 |
| 2Y | yetersiz_ornek | Hayır | 1–1.25 | 5 | 80.0% | 0.3393 |
| 2Y | yetersiz_ornek | Hayır | 1.3–1.5 | 9 | 66.7% | 0.2679 |
| 2Y | yetersiz_ornek | Hayır | 1.5–1.8 | 10 | 40.0% | 0.1157 |
| 2Y | yetersiz_ornek | Hayır | 1.8–2.2 | 37 | 40.5% | 0.0678 |
| 2Y | yetersiz_ornek | Hayır | 2.2–3 | 10 | 30.0% | 0.0603 |
| 2Y KG | deneysel | Hayır | 1–1.25 | 86 | 75.6% | 0.0523 |
| 2Y KG | deneysel | Hayır | 1.25–1.3 | 7 | 71.4% | 0.0589 |
| 2Y KG | deneysel | Hayır | 1.3–1.5 | 7 | 71.4% | 0.1022 |
| 2Y KG | yetersiz_ornek | Hayır | 1–1.25 | 48 | 79.2% | 0.0688 |
| 2Y KG | yetersiz_ornek | Hayır | 1.25–1.3 | 3 | 66.7% | 0.0070 |
| 2Y KG | yetersiz_ornek | Hayır | 1.3–1.5 | 2 | 50.0% | 0.0644 |
| 2Y KG | yetersiz_ornek | Hayır | 1.5–1.8 | 1 | 100.0% | 0.4537 |
| 3.5 | deneysel | Hayır | 1–1.25 | 30 | 60.0% | 0.1243 |
| 3.5 | deneysel | Hayır | 1.25–1.3 | 9 | 77.8% | 0.1238 |
| 3.5 | deneysel | Hayır | 1.3–1.5 | 16 | 31.2% | 0.2828 |
| 3.5 | deneysel | Hayır | 1.5–1.8 | 10 | 40.0% | 0.1269 |
| 3.5 | yetersiz_ornek | Hayır | 1–1.25 | 16 | 87.5% | 0.1599 |
| 3.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 7 | 85.7% | 0.2039 |
| 3.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 44 | 72.7% | 0.1363 |
| 3.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 5 | 40.0% | 0.1301 |
| 4.5 | yetersiz_ornek | Hayır | 1–1.25 | 45 | 66.7% | 0.1309 |
| 4.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 6 | 83.3% | 0.1889 |
| 4.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 7 | 57.1% | 0.0617 |
| Dep 1.5 | deneysel | Hayır | 1–1.25 | 22 | 77.3% | 0.0647 |
| Dep 1.5 | deneysel | Hayır | 1.25–1.3 | 9 | 44.4% | 0.2042 |
| Dep 1.5 | deneysel | Hayır | 1.3–1.5 | 19 | 57.9% | 0.0371 |
| Dep 1.5 | deneysel | Hayır | 1.5–1.8 | 11 | 63.6% | 0.1172 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 14 | 78.6% | 0.0656 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 11 | 90.9% | 0.2598 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 24 | 50.0% | 0.0899 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 13 | 46.2% | 0.0641 |
| En Çok Gol Yarı | deneysel | Hayır | 1.5–1.8 | 18 | 44.4% | 0.0194 |
| En Çok Gol Yarı | deneysel | Hayır | 1.8–2.2 | 49 | 36.7% | 0.0967 |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 1.5–1.8 | 22 | 45.5% | 0.0083 |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 1.8–2.2 | 44 | 43.2% | 0.0230 |
| Ev 1.5 | deneysel | Hayır | 1–1.25 | 19 | 78.9% | 0.1577 |
| Ev 1.5 | deneysel | Hayır | 1.25–1.3 | 13 | 61.5% | 0.0335 |
| Ev 1.5 | deneysel | Hayır | 1.3–1.5 | 36 | 61.1% | 0.2448 |
| Ev 1.5 | deneysel | Hayır | 1.5–1.8 | 32 | 65.6% | 0.1270 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 12 | 83.3% | 0.1650 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 7 | 85.7% | 0.2162 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 20 | 70.0% | 0.1022 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 15 | 53.3% | 0.0085 |
| Gol Aralığı | deneysel | Hayır | 1.5–1.8 | 43 | 41.9% | 0.0485 |
| Gol Aralığı | deneysel | Hayır | 1.8–2.2 | 26 | 42.3% | 0.0567 |
| Gol Aralığı | deneysel | Hayır | 2.2–3 | 2 | 50.0% | 0.1445 |
| Gol Aralığı | yetersiz_ornek | Hayır | 1.5–1.8 | 28 | 53.6% | 0.0679 |
| Gol Aralığı | yetersiz_ornek | Hayır | 1.8–2.2 | 33 | 36.4% | 0.0724 |
| Gol Aralığı | yetersiz_ornek | Hayır | 2.2–3 | 7 | 28.6% | 0.0711 |
| Hnd(+1) | deneysel | Hayır | 1–1.25 | 20 | 70.0% | 0.2260 |
| Hnd(+1) | deneysel | Hayır | 1.25–1.3 | 4 | 75.0% | 0.1262 |
| Hnd(+1) | deneysel | Hayır | 1.3–1.5 | 13 | 53.8% | 0.1568 |
| Hnd(+1) | deneysel | Hayır | 1.5–1.8 | 8 | 62.5% | 0.1541 |
| Hnd(+1) | deneysel | Hayır | 1.8–2.2 | 2 | 0.0% | 0.4259 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1–1.25 | 12 | 66.7% | 0.1814 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.25–1.3 | 3 | 100.0% | 0.3633 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.3–1.5 | 14 | 64.3% | 0.2180 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.5–1.8 | 17 | 58.8% | 0.1101 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.8–2.2 | 7 | 42.9% | 0.1310 |
| Hnd(-1) | deneysel | Hayır | 1–1.25 | 7 | 57.1% | 0.1452 |
| Hnd(-1) | deneysel | Hayır | 1.25–1.3 | 8 | 75.0% | 0.1123 |
| Hnd(-1) | deneysel | Hayır | 1.3–1.5 | 19 | 36.8% | 0.1956 |
| Hnd(-1) | deneysel | Hayır | 1.5–1.8 | 21 | 57.1% | 0.0935 |
| Hnd(-1) | deneysel | Hayır | 1.8–2.2 | 10 | 60.0% | 0.1962 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1–1.25 | 14 | 71.4% | 0.0127 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.25–1.3 | 7 | 100.0% | 0.3721 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.3–1.5 | 19 | 57.9% | 0.0956 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.5–1.8 | 20 | 40.0% | 0.1190 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.8–2.2 | 13 | 38.5% | 0.0534 |
| KG | deneysel | Hayır | 1–1.25 | 11 | 63.6% | 0.1470 |
| KG | deneysel | Hayır | 1.25–1.3 | 9 | 66.7% | 0.0402 |
| KG | deneysel | Hayır | 1.3–1.5 | 62 | 56.5% | 0.0330 |
| KG | deneysel | Hayır | 1.5–1.8 | 36 | 69.4% | 0.1659 |
| KG | yetersiz_ornek | Hayır | 1–1.25 | 8 | 62.5% | 0.0826 |
| KG | yetersiz_ornek | Hayır | 1.25–1.3 | 4 | 75.0% | 0.1326 |
| KG | yetersiz_ornek | Hayır | 1.3–1.5 | 39 | 59.0% | 0.0569 |
| KG | yetersiz_ornek | Hayır | 1.5–1.8 | 25 | 60.0% | 0.0776 |
| MS | deneysel | Hayır | 1–1.25 | 25 | 72.0% | 0.0259 |
| MS | deneysel | Hayır | 1.25–1.3 | 7 | 42.9% | 0.2158 |
| MS | deneysel | Hayır | 1.3–1.5 | 30 | 53.3% | 0.0560 |
| MS | deneysel | Hayır | 1.5–1.8 | 44 | 43.2% | 0.1156 |
| MS | deneysel | Hayır | 1.8–2.2 | 50 | 38.0% | 0.0380 |
| MS | deneysel | Hayır | 2.2–3 | 8 | 25.0% | 0.1140 |
| MS | deneysel | Evet | 1–1.25 | 2 | 50.0% | 0.4475 |
| MS | deneysel | Evet | 1.25–1.3 | 1 | 100.0% | 0.3595 |
| MS | deneysel | Evet | 1.3–1.5 | 2 | 50.0% | 0.5297 |
| MS | deneysel | Evet | 1.5–1.8 | 8 | 62.5% | 0.1134 |
| MS | deneysel | Evet | 1.8–2.2 | 9 | 55.6% | 0.1307 |
| MS | deneysel | Evet | 2.2–3 | 1 | 100.0% | 0.6331 |
| MS & 2.5 | deneysel | Hayır | 1.5–1.8 | 2 | 50.0% | 0.0220 |
| MS & 2.5 | deneysel | Hayır | 1.8–2.2 | 4 | 50.0% | 0.0741 |
| MS & 2.5 | deneysel | Hayır | 2.2–3 | 11 | 45.5% | 0.2128 |
| MS & 2.5 | deneysel | Hayır | 3–5 | 4 | 50.0% | 0.2486 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1–1.25 | 5 | 40.0% | 0.3094 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 1 | 100.0% | 0.3408 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 5 | 80.0% | 0.4671 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 9 | 44.4% | 0.2534 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1.8–2.2 | 13 | 23.1% | 0.1769 |
| MS & 2.5 | yetersiz_ornek | Hayır | 2.2–3 | 42 | 21.4% | 0.1055 |
| MS & 2.5 | yetersiz_ornek | Hayır | 3–5 | 11 | 18.2% | 0.0622 |
| MS & KG | deneysel | Hayır | 1.3–1.5 | 1 | 0.0% | 0.5533 |
| MS & KG | deneysel | Hayır | 1.5–1.8 | 3 | 66.7% | 0.5063 |
| MS & KG | deneysel | Hayır | 1.8–2.2 | 8 | 25.0% | 0.1484 |
| MS & KG | deneysel | Hayır | 2.2–3 | 29 | 27.6% | 0.0336 |
| MS & KG | deneysel | Hayır | 3–5 | 30 | 26.7% | 0.0345 |
| MS & KG | yetersiz_ornek | Hayır | 1.3–1.5 | 3 | 33.3% | 0.2078 |
| MS & KG | yetersiz_ornek | Hayır | 1.5–1.8 | 4 | 50.0% | 0.0299 |
| MS & KG | yetersiz_ornek | Hayır | 1.8–2.2 | 4 | 50.0% | 0.3295 |
| MS & KG | yetersiz_ornek | Hayır | 2.2–3 | 11 | 27.3% | 0.0753 |
| MS & KG | yetersiz_ornek | Hayır | 3–5 | 22 | 22.7% | 0.0206 |
| MS & KG | yetersiz_ornek | Hayır | 5–10 | 11 | 18.2% | 0.1278 |
| MS & KG | yetersiz_ornek | Hayır | 10+ | 12 | 58.3% | 0.2534 |
| İY | deneysel | Hayır | 1.3–1.5 | 3 | 66.7% | 0.1036 |
| İY | deneysel | Hayır | 1.5–1.8 | 20 | 55.0% | 0.0698 |
| İY | deneysel | Hayır | 1.8–2.2 | 53 | 39.6% | 0.0133 |
| İY | deneysel | Hayır | 2.2–3 | 6 | 66.7% | 0.2946 |
| İY 1.5 | deneysel | Hayır | 1–1.25 | 18 | 55.6% | 0.1426 |
| İY 1.5 | deneysel | Hayır | 1.25–1.3 | 13 | 53.8% | 0.1166 |
| İY 1.5 | deneysel | Hayır | 1.3–1.5 | 54 | 57.4% | 0.0287 |
| İY 1.5 | deneysel | Hayır | 1.5–1.8 | 17 | 52.9% | 0.0058 |
| İY 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 11 | 45.5% | 0.2332 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 6 | 100.0% | 0.3477 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 32 | 71.9% | 0.2217 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 6 | 50.0% | 0.0304 |
| İY KG | deneysel | Hayır | 1–1.25 | 17 | 41.2% | 0.3558 |
| İY KG | yetersiz_ornek | Hayır | 1–1.25 | 80 | 82.5% | 0.0623 |
| İY KG | yetersiz_ornek | Hayır | 1.25–1.3 | 1 | 0.0% | 0.6524 |
| İY KG | yetersiz_ornek | Hayır | 1.3–1.5 | 1 | 100.0% | 0.3625 |
| İY/MS | deneysel | Hayır | 1.3–1.5 | 1 | 0.0% | 0.5601 |
| İY/MS | deneysel | Hayır | 1.5–1.8 | 11 | 45.5% | 0.2826 |
| İY/MS | deneysel | Hayır | 1.8–2.2 | 14 | 42.9% | 0.0634 |
| İY/MS | deneysel | Hayır | 2.2–3 | 38 | 26.3% | 0.0760 |
| İY/MS | deneysel | Hayır | 3–5 | 18 | 38.9% | 0.1570 |

## Gerçek Nesine oranı olan seçimler: doğru, yanlış ve kapsama

Her motorun en olası sonucu alınır; bu sonucun gerçek oranı yoksa alternatif seçilmez. İlk ve Pro karşılaştırmaları, her iki tahmin de mevcut ve her iki tercihin gerçek fiyatı varken aynı maçlarda yapılır. Kapsama, ilgili sonuçlanmış gruptaki paydır. Bu tablo onay veya getiri değildir.

| Pazar | Motor | Maç | Doğru | Yanlış | İsabet | Kapsama |
|---|---|---:|---:|---:|---:|---:|
| 1.5 | Meta | 76 | 53 | 23 | 69.7% | 100.0% |
| 1.5 | Temel motor | 76 | 53 | 23 | 69.7% | 100.0% |
| 1.5 | Nesine | 76 | 53 | 23 | 69.7% | 100.0% |
| 1.5 | İlk Motor | 40 | 27 | 13 | 67.5% | 100.0% |
| 1.5 | Temel motor (aynı maçlar) | 40 | 28 | 12 | 70.0% | 100.0% |
| 2.5 | Meta | 178 | 98 | 80 | 55.1% | 100.0% |
| 2.5 | Temel motor | 178 | 98 | 80 | 55.1% | 100.0% |
| 2.5 | Nesine | 178 | 98 | 80 | 55.1% | 100.0% |
| 2.5 | İlk Motor | 80 | 43 | 37 | 53.8% | 100.0% |
| 2.5 | Temel motor (aynı maçlar) | 80 | 48 | 32 | 60.0% | 100.0% |
| 2.5 & KG | Meta | 138 | 57 | 81 | 41.3% | 100.0% |
| 2.5 & KG | Temel motor | 138 | 57 | 81 | 41.3% | 100.0% |
| 2.5 & KG | Nesine | 138 | 57 | 81 | 41.3% | 100.0% |
| 2.5 & KG | İlk Motor | 78 | 35 | 43 | 44.9% | 100.0% |
| 2.5 & KG | Temel motor (aynı maçlar) | 78 | 40 | 38 | 51.3% | 100.0% |
| 2Y | Meta | 192 | 80 | 112 | 41.7% | 100.0% |
| 2Y | Temel motor | 192 | 80 | 112 | 41.7% | 100.0% |
| 2Y | Nesine | 192 | 83 | 109 | 43.2% | 100.0% |
| 2Y | İlk Motor | 80 | 34 | 46 | 42.5% | 100.0% |
| 2Y | Temel motor (aynı maçlar) | 80 | 32 | 48 | 40.0% | 100.0% |
| 2Y KG | Meta | 154 | 117 | 37 | 76.0% | 100.0% |
| 2Y KG | Temel motor | 154 | 117 | 37 | 76.0% | 100.0% |
| 2Y KG | Nesine | 154 | 117 | 37 | 76.0% | 100.0% |
| 2Y KG | İlk Motor | 65 | 47 | 18 | 72.3% | 100.0% |
| 2Y KG | Temel motor (aynı maçlar) | 65 | 47 | 18 | 72.3% | 100.0% |
| 3.5 | Meta | 137 | 88 | 49 | 64.2% | 100.0% |
| 3.5 | Temel motor | 137 | 88 | 49 | 64.2% | 100.0% |
| 3.5 | Nesine | 137 | 88 | 49 | 64.2% | 100.0% |
| 3.5 | İlk Motor | 72 | 41 | 31 | 56.9% | 100.0% |
| 3.5 | Temel motor (aynı maçlar) | 72 | 40 | 32 | 55.6% | 100.0% |
| 4.5 | Meta | 58 | 39 | 19 | 67.2% | 100.0% |
| 4.5 | Temel motor | 58 | 39 | 19 | 67.2% | 100.0% |
| 4.5 | Nesine | 58 | 39 | 19 | 67.2% | 100.0% |
| 4.5 | İlk Motor | 33 | 21 | 12 | 63.6% | 100.0% |
| 4.5 | Temel motor (aynı maçlar) | 33 | 21 | 12 | 63.6% | 100.0% |
| Dep 1.5 | Meta | 123 | 78 | 45 | 63.4% | 100.0% |
| Dep 1.5 | Temel motor | 123 | 78 | 45 | 63.4% | 100.0% |
| Dep 1.5 | Nesine | 123 | 75 | 48 | 61.0% | 100.0% |
| En Çok Gol Yarı | Meta | 133 | 55 | 78 | 41.4% | 100.0% |
| En Çok Gol Yarı | Temel motor | 133 | 55 | 78 | 41.4% | 100.0% |
| En Çok Gol Yarı | Nesine | 133 | 55 | 78 | 41.4% | 100.0% |
| Ev 1.5 | Meta | 154 | 104 | 50 | 67.5% | 100.0% |
| Ev 1.5 | Temel motor | 154 | 104 | 50 | 67.5% | 100.0% |
| Ev 1.5 | Nesine | 154 | 103 | 51 | 66.9% | 100.0% |
| Gol Aralığı | Meta | 139 | 59 | 80 | 42.4% | 100.0% |
| Gol Aralığı | Temel motor | 139 | 59 | 80 | 42.4% | 100.0% |
| Gol Aralığı | Nesine | 139 | 59 | 80 | 42.4% | 100.0% |
| Hnd(+1) | Meta | 100 | 62 | 38 | 62.0% | 100.0% |
| Hnd(+1) | Temel motor | 100 | 62 | 38 | 62.0% | 100.0% |
| Hnd(+1) | Nesine | 100 | 63 | 37 | 63.0% | 100.0% |
| Hnd(-1) | Meta | 138 | 76 | 62 | 55.1% | 100.0% |
| Hnd(-1) | Temel motor | 138 | 76 | 62 | 55.1% | 100.0% |
| Hnd(-1) | Nesine | 138 | 78 | 60 | 56.5% | 100.0% |
| KG | Meta | 194 | 119 | 75 | 61.3% | 100.0% |
| KG | Temel motor | 194 | 119 | 75 | 61.3% | 100.0% |
| KG | Nesine | 194 | 114 | 80 | 58.8% | 100.0% |
| KG | İlk Motor | 81 | 45 | 36 | 55.6% | 100.0% |
| KG | Temel motor (aynı maçlar) | 81 | 52 | 29 | 64.2% | 100.0% |
| MS | Meta | 187 | 91 | 96 | 48.7% | 100.0% |
| MS | Temel motor | 187 | 91 | 96 | 48.7% | 100.0% |
| MS | Nesine | 187 | 91 | 96 | 48.7% | 100.0% |
| MS | İlk Motor | 76 | 43 | 33 | 56.6% | 100.0% |
| MS | Temel motor (aynı maçlar) | 76 | 38 | 38 | 50.0% | 100.0% |
| MS | Pro | 23 | 13 | 10 | 56.5% | 100.0% |
| MS | Temel motor (Pro ile aynı maçlar) | 23 | 14 | 9 | 60.9% | 100.0% |
| MS & 2.5 | Meta | 107 | 35 | 72 | 32.7% | 100.0% |
| MS & 2.5 | Temel motor | 107 | 35 | 72 | 32.7% | 100.0% |
| MS & 2.5 | Nesine | 107 | 35 | 72 | 32.7% | 100.0% |
| MS & 2.5 | İlk Motor | 67 | 23 | 44 | 34.3% | 100.0% |
| MS & 2.5 | Temel motor (aynı maçlar) | 67 | 23 | 44 | 34.3% | 100.0% |
| MS & KG | Meta | 138 | 42 | 96 | 30.4% | 100.0% |
| MS & KG | Temel motor | 138 | 42 | 96 | 30.4% | 100.0% |
| MS & KG | Nesine | 138 | 35 | 103 | 25.4% | 100.0% |
| İY | Meta | 82 | 38 | 44 | 46.3% | 100.0% |
| İY | Temel motor | 82 | 38 | 44 | 46.3% | 100.0% |
| İY | Nesine | 82 | 38 | 44 | 46.3% | 100.0% |
| İY | İlk Motor | 60 | 31 | 29 | 51.7% | 100.0% |
| İY | Temel motor (aynı maçlar) | 60 | 31 | 29 | 51.7% | 100.0% |
| İY 1.5 | Meta | 157 | 94 | 63 | 59.9% | 100.0% |
| İY 1.5 | Temel motor | 157 | 94 | 63 | 59.9% | 100.0% |
| İY 1.5 | Nesine | 157 | 95 | 62 | 60.5% | 100.0% |
| İY 1.5 | İlk Motor | 72 | 39 | 33 | 54.2% | 100.0% |
| İY 1.5 | Temel motor (aynı maçlar) | 72 | 38 | 34 | 52.8% | 100.0% |
| İY KG | Meta | 99 | 74 | 25 | 74.7% | 100.0% |
| İY KG | Temel motor | 99 | 74 | 25 | 74.7% | 100.0% |
| İY KG | Nesine | 99 | 74 | 25 | 74.7% | 100.0% |
| İY KG | İlk Motor | 50 | 37 | 13 | 74.0% | 100.0% |
| İY KG | Temel motor (aynı maçlar) | 50 | 37 | 13 | 74.0% | 100.0% |
| İY/MS | Meta | 82 | 28 | 54 | 34.1% | 100.0% |
| İY/MS | Temel motor | 82 | 28 | 54 | 34.1% | 100.0% |
| İY/MS | Nesine | 82 | 28 | 54 | 34.1% | 100.0% |
| İY/MS | İlk Motor | 60 | 21 | 39 | 35.0% | 100.0% |
| İY/MS | Temel motor (aynı maçlar) | 60 | 22 | 38 | 36.7% | 100.0% |

## Üretim değerlendirmesi

Kalibrasyon ve olasılık kalitesine ek olarak, fiyatlı ortak örnekte isabet artmalı ve kapsama düşmemeli.

Hiçbir grup inceleme eşiğini geçmedi. Mevcut motorlar korunuyor.
