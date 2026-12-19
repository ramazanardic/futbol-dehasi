# Meta model · ileriye dönük denetim

meta-v1 · 22 pazar ailesi · 5335 tekil maç-pazar kaydı · 2313 sonuçlanan kayıt.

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
| 2.5 | deneysel | Hayır | 150 | meta | 0.7023 | 0.5084 | 0.0587 | — |
| 2.5 | deneysel | Hayır | 150 | motor | 0.7023 | 0.5084 | 0.0586 | — |
| 2.5 | deneysel | Hayır | 150 | nesine | 0.7192 | 0.5214 | 0.1047 | — |
| 2.5 & KG | deneysel | Hayır | 46 | meta | 1.2572 | 0.6896 | 0.0888 | — |
| 2.5 & KG | deneysel | Hayır | 46 | motor | 1.2573 | 0.6896 | 0.0893 | — |
| 2.5 & KG | deneysel | Hayır | 46 | nesine | 1.2847 | 0.7014 | 0.1488 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 67 | meta | 1.2754 | 0.7128 | 0.0949 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 67 | motor | 1.2754 | 0.7128 | 0.0949 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 67 | nesine | 1.3053 | 0.7313 | 0.1487 | — |
| 2Y | deneysel | Hayır | 93 | meta | 1.0536 | 0.6364 | 0.1248 | — |
| 2Y | deneysel | Hayır | 93 | motor | 1.0540 | 0.6366 | 0.1119 | — |
| 2Y | deneysel | Hayır | 93 | nesine | 1.0661 | 0.6391 | 0.0965 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | meta | 1.0198 | 0.6113 | 0.0858 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | motor | 1.0198 | 0.6113 | 0.0858 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | nesine | 1.0163 | 0.6094 | 0.0500 | — |
| 2Y KG | deneysel | Hayır | 78 | meta | 0.5501 | 0.3633 | 0.0596 | — |
| 2Y KG | deneysel | Hayır | 78 | motor | 0.5502 | 0.3635 | 0.0600 | — |
| 2Y KG | deneysel | Hayır | 78 | nesine | 0.5510 | 0.3610 | 0.0697 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | meta | 0.5416 | 0.3560 | 0.0675 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | motor | 0.5416 | 0.3560 | 0.0675 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | nesine | 0.5401 | 0.3532 | 0.1114 | — |
| 3.5 | deneysel | Hayır | 45 | meta | 0.6592 | 0.4665 | 0.0485 | — |
| 3.5 | deneysel | Hayır | 45 | motor | 0.6591 | 0.4665 | 0.0527 | — |
| 3.5 | deneysel | Hayır | 45 | nesine | 0.6700 | 0.4734 | 0.0940 | — |
| 3.5 | yetersiz_ornek | Hayır | 72 | meta | 0.5744 | 0.3859 | 0.1296 | — |
| 3.5 | yetersiz_ornek | Hayır | 72 | motor | 0.5744 | 0.3859 | 0.1296 | — |
| 3.5 | yetersiz_ornek | Hayır | 72 | nesine | 0.5456 | 0.3630 | 0.1097 | — |
| 4.5 | yetersiz_ornek | Hayır | 51 | meta | 0.5970 | 0.4080 | 0.1105 | — |
| 4.5 | yetersiz_ornek | Hayır | 51 | motor | 0.5970 | 0.4080 | 0.1105 | — |
| 4.5 | yetersiz_ornek | Hayır | 51 | nesine | 0.6306 | 0.4278 | 0.1582 | — |
| Dep 1.5 | deneysel | Hayır | 41 | meta | 0.6205 | 0.4305 | 0.0625 | — |
| Dep 1.5 | deneysel | Hayır | 41 | motor | 0.6204 | 0.4304 | 0.0625 | — |
| Dep 1.5 | deneysel | Hayır | 41 | nesine | 0.6075 | 0.4208 | 0.0493 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 62 | meta | 0.6443 | 0.4520 | 0.0563 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 62 | motor | 0.6443 | 0.4520 | 0.0563 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 62 | nesine | 0.6493 | 0.4519 | 0.0924 | — |
| En Çok Gol Yarı | deneysel | Hayır | 44 | meta | 1.0880 | 0.6578 | 0.0455 | — |
| En Çok Gol Yarı | deneysel | Hayır | 44 | motor | 1.0880 | 0.6579 | 0.0453 | — |
| En Çok Gol Yarı | deneysel | Hayır | 44 | nesine | 1.0962 | 0.6623 | 0.0373 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 66 | meta | 1.0705 | 0.6481 | 0.0181 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 66 | motor | 1.0705 | 0.6481 | 0.0181 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 66 | nesine | 1.0716 | 0.6493 | 0.0309 | — |
| Ev 1.5 | deneysel | Hayır | 74 | meta | 0.6350 | 0.4455 | 0.1801 | — |
| Ev 1.5 | deneysel | Hayır | 74 | motor | 0.6350 | 0.4455 | 0.1801 | — |
| Ev 1.5 | deneysel | Hayır | 74 | nesine | 0.6224 | 0.4370 | 0.1025 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | meta | 0.6132 | 0.4214 | 0.1049 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | motor | 0.6132 | 0.4214 | 0.1049 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | nesine | 0.6065 | 0.4111 | 0.0899 | — |
| Gol Aralığı | deneysel | Hayır | 46 | meta | 1.2830 | 0.6922 | 0.0273 | — |
| Gol Aralığı | deneysel | Hayır | 46 | motor | 1.2845 | 0.6924 | 0.0285 | — |
| Gol Aralığı | deneysel | Hayır | 46 | nesine | 1.2954 | 0.6933 | 0.0854 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 68 | meta | 1.2827 | 0.6987 | 0.0222 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 68 | motor | 1.2827 | 0.6987 | 0.0222 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 68 | nesine | 1.3015 | 0.7050 | 0.0665 | — |
| Hnd(+1) | deneysel | Hayır | 31 | meta | 0.7887 | 0.4427 | 0.1965 | — |
| Hnd(+1) | deneysel | Hayır | 31 | motor | 0.7898 | 0.4434 | 0.1970 | — |
| Hnd(+1) | deneysel | Hayır | 31 | nesine | 0.7620 | 0.4238 | 0.2509 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 53 | meta | 0.9016 | 0.5254 | 0.1307 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 53 | motor | 0.9016 | 0.5254 | 0.1307 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 53 | nesine | 0.8968 | 0.5189 | 0.0608 | — |
| Hnd(-1) | deneysel | Hayır | 41 | meta | 1.1154 | 0.6841 | 0.1682 | — |
| Hnd(-1) | deneysel | Hayır | 41 | motor | 1.1154 | 0.6842 | 0.1683 | — |
| Hnd(-1) | deneysel | Hayır | 41 | nesine | 1.1753 | 0.7217 | 0.2087 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 73 | meta | 0.9331 | 0.5533 | 0.0552 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 73 | motor | 0.9331 | 0.5533 | 0.0552 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 73 | nesine | 0.9284 | 0.5502 | 0.0991 | — |
| KG | deneysel | Hayır | 90 | meta | 0.6878 | 0.4947 | 0.0765 | — |
| KG | deneysel | Hayır | 90 | motor | 0.6878 | 0.4947 | 0.0832 | — |
| KG | deneysel | Hayır | 90 | nesine | 0.7012 | 0.5068 | 0.0689 | — |
| KG | yetersiz_ornek | Hayır | 76 | meta | 0.6738 | 0.4809 | 0.0565 | — |
| KG | yetersiz_ornek | Hayır | 76 | motor | 0.6738 | 0.4809 | 0.0565 | — |
| KG | yetersiz_ornek | Hayır | 76 | nesine | 0.6879 | 0.4921 | 0.0710 | — |
| MS | deneysel | Hayır | 149 | meta | 1.0104 | 0.6122 | 0.0669 | — |
| MS | deneysel | Hayır | 149 | motor | 1.0102 | 0.6121 | 0.0673 | — |
| MS | deneysel | Hayır | 149 | nesine | 1.0301 | 0.6246 | 0.1227 | — |
| MS | deneysel | Evet | 11 | meta | 0.9208 | 0.5429 | 0.1943 | — |
| MS | deneysel | Evet | 11 | motor | 0.9165 | 0.5423 | 0.2908 | — |
| MS | deneysel | Evet | 11 | nesine | 0.9065 | 0.5363 | 0.2946 | — |
| MS | deneysel | Evet | 11 | pro | 0.9472 | 0.5601 | 0.1583 | — |
| MS & 2.5 | deneysel | Hayır | 2 | meta | 1.2428 | 0.6836 | 0.5939 | — |
| MS & 2.5 | deneysel | Hayır | 2 | motor | 1.2386 | 0.6832 | 0.5951 | — |
| MS & 2.5 | deneysel | Hayır | 2 | nesine | 1.1895 | 0.6722 | 0.5914 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 86 | meta | 1.6182 | 0.7795 | 0.1539 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 86 | motor | 1.6182 | 0.7795 | 0.1539 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 86 | nesine | 1.6357 | 0.7887 | 0.1382 | — |
| MS & KG | deneysel | Hayır | 46 | meta | 1.6084 | 0.7794 | 0.0664 | — |
| MS & KG | deneysel | Hayır | 46 | motor | 1.6078 | 0.7793 | 0.0791 | — |
| MS & KG | deneysel | Hayır | 46 | nesine | 1.6119 | 0.7814 | 0.0735 | — |
| MS & KG | yetersiz_ornek | Hayır | 67 | meta | 1.5759 | 0.7566 | 0.0206 | — |
| MS & KG | yetersiz_ornek | Hayır | 67 | motor | 1.5759 | 0.7566 | 0.0206 | — |
| MS & KG | yetersiz_ornek | Hayır | 67 | nesine | 1.9679 | 0.8603 | 0.0971 | — |
| İY | deneysel | Hayır | 64 | meta | 1.0140 | 0.6157 | 0.0608 | — |
| İY | deneysel | Hayır | 64 | motor | 1.0137 | 0.6156 | 0.0608 | — |
| İY | deneysel | Hayır | 64 | nesine | 1.0117 | 0.6173 | 0.1052 | — |
| İY 1.5 | deneysel | Hayır | 79 | meta | 0.6513 | 0.4593 | 0.0511 | — |
| İY 1.5 | deneysel | Hayır | 79 | motor | 0.6513 | 0.4592 | 0.0611 | — |
| İY 1.5 | deneysel | Hayır | 79 | nesine | 0.6508 | 0.4589 | 0.0538 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | meta | 0.6291 | 0.4365 | 0.1296 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | motor | 0.6291 | 0.4365 | 0.1296 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | nesine | 0.6346 | 0.4396 | 0.1799 | — |
| İY KG | deneysel | Hayır | 2 | meta | 1.5022 | 1.2085 | 0.7773 | — |
| İY KG | deneysel | Hayır | 2 | motor | 1.4964 | 1.2045 | 0.7760 | — |
| İY KG | deneysel | Hayır | 2 | nesine | 2.3149 | 1.6238 | 0.9010 | — |
| İY KG | yetersiz_ornek | Hayır | 82 | meta | 0.4815 | 0.3028 | 0.0573 | — |
| İY KG | yetersiz_ornek | Hayır | 82 | motor | 0.4815 | 0.3028 | 0.0573 | — |
| İY KG | yetersiz_ornek | Hayır | 82 | nesine | 0.4958 | 0.3066 | 0.0624 | — |
| İY/MS | deneysel | Hayır | 64 | meta | 1.9230 | 0.8130 | 0.0582 | — |
| İY/MS | deneysel | Hayır | 64 | motor | 1.9228 | 0.8128 | 0.0578 | — |
| İY/MS | deneysel | Hayır | 64 | nesine | 1.9265 | 0.8155 | 0.0391 | — |

## İlk Motor ve piyasa motoru (yalnız ortak maçlar)

| Pazar | Maç | İlk log-loss | Temel log-loss | İlk Brier | Temel Brier |
|---|---:|---:|---:|---:|---:|
| 1.5 | 29 | 0.7279 | 0.7073 | 0.5001 | 0.5037 |
| 2.5 | 60 | 0.7136 | 0.6851 | 0.5141 | 0.4907 |
| 2.5 & KG | 58 | 1.2016 | 1.1597 | 0.6588 | 0.6445 |
| 2Y | 60 | 1.0517 | 1.0389 | 0.6466 | 0.6351 |
| 2Y KG | 48 | 0.5867 | 0.5745 | 0.3931 | 0.3856 |
| 3.5 | 54 | 0.6639 | 0.6408 | 0.4674 | 0.4497 |
| 4.5 | 26 | 0.6235 | 0.6196 | 0.4191 | 0.4283 |
| KG | 61 | 0.6743 | 0.6710 | 0.4809 | 0.4782 |
| MS | 57 | 1.0211 | 0.9919 | 0.6189 | 0.6014 |
| MS & 2.5 | 50 | 1.5929 | 1.5723 | 0.7686 | 0.7683 |
| İY | 43 | 0.9675 | 1.0217 | 0.5837 | 0.6178 |
| İY 1.5 | 54 | 0.6321 | 0.6346 | 0.4399 | 0.4435 |
| İY KG | 38 | 0.4741 | 0.4769 | 0.2948 | 0.2954 |
| İY/MS | 43 | 1.8114 | 1.8347 | 0.7735 | 0.7880 |

## İlk Motor, Kapanış ve Nesine (aynı üçlü örnek)

Yalnız sonuçlanmış ve tahmin dondurulurken kaynak zamanı doğrulanmış maçlar. Kapanış, o anda kayıtlı piyasa-temelli motordur; daha sonra oluşan kapanış fiyatı değildir. Nesine, aynı satırdaki marjı çıkarılmış olasılıktır. Sıra: İlk / Kapanış / Nesine. Daha düşük kayıp ve Brier daha iyi. Bu tablo kârlılık veya kaynak bağımsızlığı kanıtı değildir.

| Pazar | Ortak/taze | İlk doğru | Kapanış doğru | Nesine doğru | Log-loss (İ/K/N) | Brier (İ/K/N) |
|---|---:|---:|---:|---:|---:|---:|
| 1.5 | 29/60 | 19/29 | 18/29 | 18/29 | 0.7279 / 0.7073 / 0.8087 | 0.5001 / 0.5037 / 0.5606 |
| 2.5 | 60/150 | 34/60 | 36/60 | 36/60 | 0.7136 / 0.6851 / 0.6927 | 0.5141 / 0.4907 / 0.4947 |
| 2.5 & KG | 58/113 | 27/58 | 29/58 | 28/58 | 1.2016 / 1.1597 / 1.1596 | 0.6588 / 0.6445 / 0.6435 |
| 2Y | 60/164 | 27/60 | 25/60 | 25/60 | 1.0517 / 1.0389 / 1.0359 | 0.6466 / 0.6351 / 0.6344 |
| 2Y KG | 48/132 | 36/48 | 36/48 | 36/48 | 0.5867 / 0.5745 / 0.5751 | 0.3931 / 0.3856 / 0.3836 |
| 3.5 | 54/117 | 34/54 | 34/54 | 34/54 | 0.6639 / 0.6408 / 0.6377 | 0.4674 / 0.4497 / 0.4482 |
| 4.5 | 26/51 | 19/26 | 18/26 | 18/26 | 0.6235 / 0.6196 / 0.6808 | 0.4191 / 0.4283 / 0.4626 |
| Dep 1.5 | 0/103 | — | — | — | — | — |
| En Çok Gol Yarı | 0/110 | — | — | — | — | — |
| Ev 1.5 | 0/128 | — | — | — | — | — |
| Gol Aralığı | 0/114 | — | — | — | — | — |
| Hnd(+1) | 0/84 | — | — | — | — | — |
| Hnd(-1) | 0/114 | — | — | — | — | — |
| KG | 61/166 | 34/61 | 37/61 | 38/61 | 0.6743 / 0.6710 / 0.6690 | 0.4809 / 0.4782 / 0.4765 |
| MS | 57/160 | 32/57 | 28/57 | 28/57 | 1.0211 / 0.9919 / 0.9956 | 0.6189 / 0.6014 / 0.6071 |
| MS & 2.5 | 50/88 | 17/50 | 14/50 | 14/50 | 1.5929 / 1.5723 / 1.5732 | 0.7686 / 0.7683 / 0.7729 |
| MS & KG | 0/113 | — | — | — | — | — |
| İY | 43/64 | 22/43 | 24/43 | 22/43 | 0.9675 / 1.0217 / 1.0219 | 0.5837 / 0.6178 / 0.6198 |
| İY 1.5 | 54/134 | 34/54 | 34/54 | 35/54 | 0.6321 / 0.6346 / 0.6276 | 0.4399 / 0.4435 / 0.4380 |
| İY KG | 38/84 | 32/38 | 32/38 | 32/38 | 0.4741 / 0.4769 / 0.4945 | 0.2948 / 0.2954 / 0.2937 |
| İY/MS | 43/64 | 15/43 | 15/43 | 15/43 | 1.8114 / 1.8347 / 1.8298 | 0.7735 / 0.7880 / 0.7862 |

### Üçünün de en olası seçimine gerçek Nesine oranı olan ortak maçlar

| Pazar | Ortak maç | İlk doğru | Kapanış doğru | Nesine doğru |
|---|---:|---:|---:|---:|
| 1.5 | 29 | 19/29 | 18/29 | 18/29 |
| 2.5 | 60 | 34/60 | 36/60 | 36/60 |
| 2.5 & KG | 58 | 27/58 | 29/58 | 28/58 |
| 2Y | 60 | 27/60 | 25/60 | 25/60 |
| 2Y KG | 48 | 36/48 | 36/48 | 36/48 |
| 3.5 | 54 | 34/54 | 34/54 | 34/54 |
| 4.5 | 26 | 19/26 | 18/26 | 18/26 |
| KG | 61 | 34/61 | 37/61 | 38/61 |
| MS | 57 | 32/57 | 28/57 | 28/57 |
| MS & 2.5 | 50 | 17/50 | 14/50 | 14/50 |
| İY | 43 | 22/43 | 24/43 | 22/43 |
| İY 1.5 | 54 | 34/54 | 34/54 | 35/54 |
| İY KG | 38 | 32/38 | 32/38 | 32/38 |
| İY/MS | 43 | 15/43 | 15/43 | 15/43 |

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
| 2.5 | deneysel | Hayır | 1.3–1.5 | 81 | 51.9% | 0.0914 |
| 2.5 | deneysel | Hayır | 1.5–1.8 | 36 | 50.0% | 0.0241 |
| 2.5 & KG | deneysel | Hayır | 1.25–1.3 | 1 | 100.0% | 0.3775 |
| 2.5 & KG | deneysel | Hayır | 1.3–1.5 | 10 | 40.0% | 0.1842 |
| 2.5 & KG | deneysel | Hayır | 1.5–1.8 | 18 | 44.4% | 0.0343 |
| 2.5 & KG | deneysel | Hayır | 1.8–2.2 | 17 | 29.4% | 0.1179 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.3–1.5 | 3 | 33.3% | 0.2070 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.5–1.8 | 39 | 41.0% | 0.0831 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.8–2.2 | 22 | 31.8% | 0.1190 |
| 2.5 & KG | yetersiz_ornek | Hayır | 2.2–3 | 3 | 33.3% | 0.0410 |
| 2Y | deneysel | Hayır | 1–1.25 | 6 | 50.0% | 0.2441 |
| 2Y | deneysel | Hayır | 1.25–1.3 | 2 | 50.0% | 0.1643 |
| 2Y | deneysel | Hayır | 1.3–1.5 | 13 | 76.9% | 0.2034 |
| 2Y | deneysel | Hayır | 1.5–1.8 | 18 | 50.0% | 0.2009 |
| 2Y | deneysel | Hayır | 1.8–2.2 | 41 | 31.7% | 0.0985 |
| 2Y | deneysel | Hayır | 2.2–3 | 13 | 15.4% | 0.2140 |
| 2Y | yetersiz_ornek | Hayır | 1–1.25 | 5 | 80.0% | 0.3393 |
| 2Y | yetersiz_ornek | Hayır | 1.3–1.5 | 9 | 66.7% | 0.2679 |
| 2Y | yetersiz_ornek | Hayır | 1.5–1.8 | 10 | 40.0% | 0.1157 |
| 2Y | yetersiz_ornek | Hayır | 1.8–2.2 | 37 | 40.5% | 0.0678 |
| 2Y | yetersiz_ornek | Hayır | 2.2–3 | 10 | 30.0% | 0.0603 |
| 2Y KG | deneysel | Hayır | 1–1.25 | 66 | 77.3% | 0.0486 |
| 2Y KG | deneysel | Hayır | 1.25–1.3 | 5 | 80.0% | 0.1456 |
| 2Y KG | deneysel | Hayır | 1.3–1.5 | 7 | 71.4% | 0.1022 |
| 2Y KG | yetersiz_ornek | Hayır | 1–1.25 | 48 | 79.2% | 0.0688 |
| 2Y KG | yetersiz_ornek | Hayır | 1.25–1.3 | 3 | 66.7% | 0.0070 |
| 2Y KG | yetersiz_ornek | Hayır | 1.3–1.5 | 2 | 50.0% | 0.0644 |
| 2Y KG | yetersiz_ornek | Hayır | 1.5–1.8 | 1 | 100.0% | 0.4537 |
| 3.5 | deneysel | Hayır | 1–1.25 | 20 | 65.0% | 0.0760 |
| 3.5 | deneysel | Hayır | 1.25–1.3 | 8 | 87.5% | 0.2190 |
| 3.5 | deneysel | Hayır | 1.3–1.5 | 8 | 37.5% | 0.2119 |
| 3.5 | deneysel | Hayır | 1.5–1.8 | 9 | 44.4% | 0.0803 |
| 3.5 | yetersiz_ornek | Hayır | 1–1.25 | 16 | 87.5% | 0.1599 |
| 3.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 7 | 85.7% | 0.2039 |
| 3.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 44 | 72.7% | 0.1363 |
| 3.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 5 | 40.0% | 0.1301 |
| 4.5 | yetersiz_ornek | Hayır | 1–1.25 | 39 | 71.8% | 0.1133 |
| 4.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 5 | 80.0% | 0.1579 |
| 4.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 7 | 57.1% | 0.0617 |
| Dep 1.5 | deneysel | Hayır | 1–1.25 | 12 | 91.7% | 0.2094 |
| Dep 1.5 | deneysel | Hayır | 1.25–1.3 | 8 | 37.5% | 0.2724 |
| Dep 1.5 | deneysel | Hayır | 1.3–1.5 | 14 | 71.4% | 0.1317 |
| Dep 1.5 | deneysel | Hayır | 1.5–1.8 | 7 | 57.1% | 0.0505 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 14 | 78.6% | 0.0656 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 11 | 90.9% | 0.2598 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 24 | 50.0% | 0.0899 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 13 | 46.2% | 0.0641 |
| En Çok Gol Yarı | deneysel | Hayır | 1.5–1.8 | 15 | 46.7% | 0.0020 |
| En Çok Gol Yarı | deneysel | Hayır | 1.8–2.2 | 29 | 41.4% | 0.0701 |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 1.5–1.8 | 22 | 45.5% | 0.0083 |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 1.8–2.2 | 44 | 43.2% | 0.0230 |
| Ev 1.5 | deneysel | Hayır | 1–1.25 | 15 | 86.7% | 0.1536 |
| Ev 1.5 | deneysel | Hayır | 1.25–1.3 | 10 | 60.0% | 0.0450 |
| Ev 1.5 | deneysel | Hayır | 1.3–1.5 | 26 | 57.7% | 0.2587 |
| Ev 1.5 | deneysel | Hayır | 1.5–1.8 | 23 | 69.6% | 0.1672 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 12 | 83.3% | 0.1650 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 7 | 85.7% | 0.2162 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 20 | 70.0% | 0.1022 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 15 | 53.3% | 0.0085 |
| Gol Aralığı | deneysel | Hayır | 1.5–1.8 | 27 | 40.7% | 0.0604 |
| Gol Aralığı | deneysel | Hayır | 1.8–2.2 | 18 | 50.0% | 0.0768 |
| Gol Aralığı | deneysel | Hayır | 2.2–3 | 1 | 0.0% | 0.3499 |
| Gol Aralığı | yetersiz_ornek | Hayır | 1.5–1.8 | 28 | 53.6% | 0.0679 |
| Gol Aralığı | yetersiz_ornek | Hayır | 1.8–2.2 | 33 | 36.4% | 0.0724 |
| Gol Aralığı | yetersiz_ornek | Hayır | 2.2–3 | 7 | 28.6% | 0.0711 |
| Hnd(+1) | deneysel | Hayır | 1–1.25 | 12 | 75.0% | 0.2395 |
| Hnd(+1) | deneysel | Hayır | 1.25–1.3 | 3 | 100.0% | 0.3685 |
| Hnd(+1) | deneysel | Hayır | 1.3–1.5 | 8 | 75.0% | 0.1925 |
| Hnd(+1) | deneysel | Hayır | 1.5–1.8 | 6 | 66.7% | 0.2018 |
| Hnd(+1) | deneysel | Hayır | 1.8–2.2 | 2 | 0.0% | 0.4259 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1–1.25 | 12 | 66.7% | 0.1814 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.25–1.3 | 3 | 100.0% | 0.3633 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.3–1.5 | 14 | 64.3% | 0.2180 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.5–1.8 | 17 | 58.8% | 0.1101 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.8–2.2 | 7 | 42.9% | 0.1310 |
| Hnd(-1) | deneysel | Hayır | 1–1.25 | 5 | 40.0% | 0.3190 |
| Hnd(-1) | deneysel | Hayır | 1.25–1.3 | 5 | 60.0% | 0.0298 |
| Hnd(-1) | deneysel | Hayır | 1.3–1.5 | 13 | 23.1% | 0.3300 |
| Hnd(-1) | deneysel | Hayır | 1.5–1.8 | 13 | 53.8% | 0.0836 |
| Hnd(-1) | deneysel | Hayır | 1.8–2.2 | 5 | 80.0% | 0.3899 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1–1.25 | 14 | 71.4% | 0.0127 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.25–1.3 | 7 | 100.0% | 0.3721 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.3–1.5 | 19 | 57.9% | 0.0956 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.5–1.8 | 20 | 40.0% | 0.1190 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.8–2.2 | 13 | 38.5% | 0.0534 |
| KG | deneysel | Hayır | 1–1.25 | 11 | 63.6% | 0.1470 |
| KG | deneysel | Hayır | 1.25–1.3 | 5 | 40.0% | 0.2272 |
| KG | deneysel | Hayır | 1.3–1.5 | 44 | 52.3% | 0.0620 |
| KG | deneysel | Hayır | 1.5–1.8 | 30 | 70.0% | 0.1705 |
| KG | yetersiz_ornek | Hayır | 1–1.25 | 8 | 62.5% | 0.0826 |
| KG | yetersiz_ornek | Hayır | 1.25–1.3 | 4 | 75.0% | 0.1326 |
| KG | yetersiz_ornek | Hayır | 1.3–1.5 | 39 | 59.0% | 0.0569 |
| KG | yetersiz_ornek | Hayır | 1.5–1.8 | 25 | 60.0% | 0.0776 |
| MS | deneysel | Hayır | 1–1.25 | 25 | 72.0% | 0.0259 |
| MS | deneysel | Hayır | 1.25–1.3 | 6 | 33.3% | 0.3091 |
| MS | deneysel | Hayır | 1.3–1.5 | 25 | 52.0% | 0.0673 |
| MS | deneysel | Hayır | 1.5–1.8 | 40 | 45.0% | 0.1247 |
| MS | deneysel | Hayır | 1.8–2.2 | 45 | 40.0% | 0.0170 |
| MS | deneysel | Hayır | 2.2–3 | 8 | 25.0% | 0.1140 |
| MS | deneysel | Evet | 1–1.25 | 2 | 50.0% | 0.4475 |
| MS | deneysel | Evet | 1.25–1.3 | 1 | 100.0% | 0.3595 |
| MS | deneysel | Evet | 1.5–1.8 | 3 | 100.0% | 0.4800 |
| MS | deneysel | Evet | 1.8–2.2 | 5 | 20.0% | 0.2388 |
| MS & 2.5 | deneysel | Hayır | 1.5–1.8 | 1 | 0.0% | 0.4748 |
| MS & 2.5 | deneysel | Hayır | 2.2–3 | 1 | 100.0% | 0.7131 |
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
| MS & KG | deneysel | Hayır | 3–5 | 19 | 21.1% | 0.0183 |
| MS & KG | yetersiz_ornek | Hayır | 1.3–1.5 | 3 | 33.3% | 0.2078 |
| MS & KG | yetersiz_ornek | Hayır | 1.5–1.8 | 4 | 50.0% | 0.0299 |
| MS & KG | yetersiz_ornek | Hayır | 1.8–2.2 | 4 | 50.0% | 0.3295 |
| MS & KG | yetersiz_ornek | Hayır | 2.2–3 | 11 | 27.3% | 0.0753 |
| MS & KG | yetersiz_ornek | Hayır | 3–5 | 22 | 22.7% | 0.0206 |
| MS & KG | yetersiz_ornek | Hayır | 5–10 | 11 | 18.2% | 0.1278 |
| MS & KG | yetersiz_ornek | Hayır | 10+ | 12 | 58.3% | 0.2534 |
| İY | deneysel | Hayır | 1.3–1.5 | 3 | 66.7% | 0.1036 |
| İY | deneysel | Hayır | 1.5–1.8 | 15 | 53.3% | 0.1346 |
| İY | deneysel | Hayır | 1.8–2.2 | 41 | 43.9% | 0.0299 |
| İY | deneysel | Hayır | 2.2–3 | 5 | 60.0% | 0.2264 |
| İY 1.5 | deneysel | Hayır | 1–1.25 | 13 | 61.5% | 0.1982 |
| İY 1.5 | deneysel | Hayır | 1.25–1.3 | 11 | 63.6% | 0.0185 |
| İY 1.5 | deneysel | Hayır | 1.3–1.5 | 40 | 67.5% | 0.0738 |
| İY 1.5 | deneysel | Hayır | 1.5–1.8 | 15 | 53.3% | 0.0117 |
| İY 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 11 | 45.5% | 0.2332 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 6 | 100.0% | 0.3477 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 32 | 71.9% | 0.2217 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 6 | 50.0% | 0.0304 |
| İY KG | deneysel | Hayır | 1–1.25 | 2 | 0.0% | 0.7773 |
| İY KG | yetersiz_ornek | Hayır | 1–1.25 | 80 | 82.5% | 0.0623 |
| İY KG | yetersiz_ornek | Hayır | 1.25–1.3 | 1 | 0.0% | 0.6524 |
| İY KG | yetersiz_ornek | Hayır | 1.3–1.5 | 1 | 100.0% | 0.3625 |
| İY/MS | deneysel | Hayır | 1.3–1.5 | 1 | 0.0% | 0.5601 |
| İY/MS | deneysel | Hayır | 1.5–1.8 | 11 | 45.5% | 0.2826 |
| İY/MS | deneysel | Hayır | 1.8–2.2 | 9 | 44.4% | 0.0577 |
| İY/MS | deneysel | Hayır | 2.2–3 | 31 | 29.0% | 0.0474 |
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
| 2.5 | Meta | 150 | 81 | 69 | 54.0% | 100.0% |
| 2.5 | Temel motor | 150 | 81 | 69 | 54.0% | 100.0% |
| 2.5 | Nesine | 150 | 80 | 70 | 53.3% | 100.0% |
| 2.5 | İlk Motor | 60 | 34 | 26 | 56.7% | 100.0% |
| 2.5 | Temel motor (aynı maçlar) | 60 | 36 | 24 | 60.0% | 100.0% |
| 2.5 & KG | Meta | 113 | 43 | 70 | 38.1% | 100.0% |
| 2.5 & KG | Temel motor | 113 | 43 | 70 | 38.1% | 100.0% |
| 2.5 & KG | Nesine | 113 | 42 | 71 | 37.2% | 100.0% |
| 2.5 & KG | İlk Motor | 58 | 27 | 31 | 46.6% | 100.0% |
| 2.5 & KG | Temel motor (aynı maçlar) | 58 | 29 | 29 | 50.0% | 100.0% |
| 2Y | Meta | 164 | 70 | 94 | 42.7% | 100.0% |
| 2Y | Temel motor | 164 | 70 | 94 | 42.7% | 100.0% |
| 2Y | Nesine | 164 | 72 | 92 | 43.9% | 100.0% |
| 2Y | İlk Motor | 60 | 27 | 33 | 45.0% | 100.0% |
| 2Y | Temel motor (aynı maçlar) | 60 | 25 | 35 | 41.7% | 100.0% |
| 2Y KG | Meta | 132 | 102 | 30 | 77.3% | 100.0% |
| 2Y KG | Temel motor | 132 | 102 | 30 | 77.3% | 100.0% |
| 2Y KG | Nesine | 132 | 102 | 30 | 77.3% | 100.0% |
| 2Y KG | İlk Motor | 48 | 36 | 12 | 75.0% | 100.0% |
| 2Y KG | Temel motor (aynı maçlar) | 48 | 36 | 12 | 75.0% | 100.0% |
| 3.5 | Meta | 117 | 81 | 36 | 69.2% | 100.0% |
| 3.5 | Temel motor | 117 | 81 | 36 | 69.2% | 100.0% |
| 3.5 | Nesine | 117 | 81 | 36 | 69.2% | 100.0% |
| 3.5 | İlk Motor | 54 | 34 | 20 | 63.0% | 100.0% |
| 3.5 | Temel motor (aynı maçlar) | 54 | 34 | 20 | 63.0% | 100.0% |
| 4.5 | Meta | 51 | 36 | 15 | 70.6% | 100.0% |
| 4.5 | Temel motor | 51 | 36 | 15 | 70.6% | 100.0% |
| 4.5 | Nesine | 51 | 36 | 15 | 70.6% | 100.0% |
| 4.5 | İlk Motor | 26 | 19 | 7 | 73.1% | 100.0% |
| 4.5 | Temel motor (aynı maçlar) | 26 | 18 | 8 | 69.2% | 100.0% |
| Dep 1.5 | Meta | 103 | 67 | 36 | 65.0% | 100.0% |
| Dep 1.5 | Temel motor | 103 | 67 | 36 | 65.0% | 100.0% |
| Dep 1.5 | Nesine | 103 | 66 | 37 | 64.1% | 100.0% |
| En Çok Gol Yarı | Meta | 110 | 48 | 62 | 43.6% | 100.0% |
| En Çok Gol Yarı | Temel motor | 110 | 48 | 62 | 43.6% | 100.0% |
| En Çok Gol Yarı | Nesine | 110 | 48 | 62 | 43.6% | 100.0% |
| Ev 1.5 | Meta | 128 | 88 | 40 | 68.8% | 100.0% |
| Ev 1.5 | Temel motor | 128 | 88 | 40 | 68.8% | 100.0% |
| Ev 1.5 | Nesine | 128 | 87 | 41 | 68.0% | 100.0% |
| Gol Aralığı | Meta | 114 | 49 | 65 | 43.0% | 100.0% |
| Gol Aralığı | Temel motor | 114 | 49 | 65 | 43.0% | 100.0% |
| Gol Aralığı | Nesine | 114 | 49 | 65 | 43.0% | 100.0% |
| Hnd(+1) | Meta | 84 | 55 | 29 | 65.5% | 100.0% |
| Hnd(+1) | Temel motor | 84 | 55 | 29 | 65.5% | 100.0% |
| Hnd(+1) | Nesine | 84 | 56 | 28 | 66.7% | 100.0% |
| Hnd(-1) | Meta | 114 | 60 | 54 | 52.6% | 100.0% |
| Hnd(-1) | Temel motor | 114 | 60 | 54 | 52.6% | 100.0% |
| Hnd(-1) | Nesine | 114 | 61 | 53 | 53.5% | 100.0% |
| KG | Meta | 166 | 99 | 67 | 59.6% | 100.0% |
| KG | Temel motor | 166 | 99 | 67 | 59.6% | 100.0% |
| KG | Nesine | 166 | 95 | 71 | 57.2% | 100.0% |
| KG | İlk Motor | 61 | 34 | 27 | 55.7% | 100.0% |
| KG | Temel motor (aynı maçlar) | 61 | 37 | 24 | 60.7% | 100.0% |
| MS | Meta | 160 | 77 | 83 | 48.1% | 100.0% |
| MS | Temel motor | 160 | 77 | 83 | 48.1% | 100.0% |
| MS | Nesine | 160 | 77 | 83 | 48.1% | 100.0% |
| MS | İlk Motor | 57 | 32 | 25 | 56.1% | 100.0% |
| MS | Temel motor (aynı maçlar) | 57 | 28 | 29 | 49.1% | 100.0% |
| MS | Pro | 11 | 7 | 4 | 63.6% | 100.0% |
| MS | Temel motor (Pro ile aynı maçlar) | 11 | 6 | 5 | 54.5% | 100.0% |
| MS & 2.5 | Meta | 88 | 26 | 62 | 29.5% | 100.0% |
| MS & 2.5 | Temel motor | 88 | 26 | 62 | 29.5% | 100.0% |
| MS & 2.5 | Nesine | 88 | 26 | 62 | 29.5% | 100.0% |
| MS & 2.5 | İlk Motor | 50 | 17 | 33 | 34.0% | 100.0% |
| MS & 2.5 | Temel motor (aynı maçlar) | 50 | 14 | 36 | 28.0% | 100.0% |
| MS & KG | Meta | 113 | 35 | 78 | 31.0% | 100.0% |
| MS & KG | Temel motor | 113 | 35 | 78 | 31.0% | 100.0% |
| MS & KG | Nesine | 113 | 29 | 84 | 25.7% | 100.0% |
| İY | Meta | 64 | 31 | 33 | 48.4% | 100.0% |
| İY | Temel motor | 64 | 31 | 33 | 48.4% | 100.0% |
| İY | Nesine | 64 | 30 | 34 | 46.9% | 100.0% |
| İY | İlk Motor | 43 | 22 | 21 | 51.2% | 100.0% |
| İY | Temel motor (aynı maçlar) | 43 | 24 | 19 | 55.8% | 100.0% |
| İY 1.5 | Meta | 134 | 87 | 47 | 64.9% | 100.0% |
| İY 1.5 | Temel motor | 134 | 87 | 47 | 64.9% | 100.0% |
| İY 1.5 | Nesine | 134 | 88 | 46 | 65.7% | 100.0% |
| İY 1.5 | İlk Motor | 54 | 34 | 20 | 63.0% | 100.0% |
| İY 1.5 | Temel motor (aynı maçlar) | 54 | 34 | 20 | 63.0% | 100.0% |
| İY KG | Meta | 84 | 67 | 17 | 79.8% | 100.0% |
| İY KG | Temel motor | 84 | 67 | 17 | 79.8% | 100.0% |
| İY KG | Nesine | 84 | 67 | 17 | 79.8% | 100.0% |
| İY KG | İlk Motor | 38 | 32 | 6 | 84.2% | 100.0% |
| İY KG | Temel motor (aynı maçlar) | 38 | 32 | 6 | 84.2% | 100.0% |
| İY/MS | Meta | 64 | 21 | 43 | 32.8% | 100.0% |
| İY/MS | Temel motor | 64 | 21 | 43 | 32.8% | 100.0% |
| İY/MS | Nesine | 64 | 21 | 43 | 32.8% | 100.0% |
| İY/MS | İlk Motor | 43 | 15 | 28 | 34.9% | 100.0% |
| İY/MS | Temel motor (aynı maçlar) | 43 | 15 | 28 | 34.9% | 100.0% |

## Üretim değerlendirmesi

Kalibrasyon ve olasılık kalitesine ek olarak, fiyatlı ortak örnekte isabet artmalı ve kapsama düşmemeli.

Hiçbir grup inceleme eşiğini geçmedi. Mevcut motorlar korunuyor.
