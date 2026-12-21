# Meta model · ileriye dönük denetim

meta-v1 · 22 pazar ailesi · 7446 tekil maç-pazar kaydı · 6015 sonuçlanan kayıt.

Yalnız maç öncesinde dondurulan ilk tahmin ölçülür. Araştırma çıktısıdır. Canlı seçimleri değiştirmez. Az örnekte motor aynen korunur.

## Aynı maçlarda karşılaştırma

Kayıp ve Brier için küçük değer daha iyi. ECE, en olası sonucun 10 bantlı kalibrasyon hatasıdır. Fark aralığı meta eksi referans için gün bazlı %95 bootstrap aralığıdır. 30 günden önce aralık verilmez. Çoklu karşılaştırmalar keşif amaçlıdır.

| Pazar | Durum | Pro dahil | Maç | Kaynak | Log-loss | Brier | ECE | Fark aralığı |
|---|---|---|---:|---|---:|---:|---:|---|
| 1.5 | deneysel | Hayır | 113 | meta | 0.5344 | 0.3518 | 0.0579 | — |
| 1.5 | deneysel | Hayır | 113 | motor | 0.5339 | 0.3514 | 0.0622 | — |
| 1.5 | deneysel | Hayır | 113 | nesine | 0.5454 | 0.3590 | 0.0757 | — |
| 1.5 | yetersiz_ornek | Hayır | 58 | meta | 0.6418 | 0.4456 | 0.0866 | — |
| 1.5 | yetersiz_ornek | Hayır | 58 | motor | 0.6418 | 0.4456 | 0.0866 | — |
| 1.5 | yetersiz_ornek | Hayır | 58 | nesine | 0.7044 | 0.4785 | 0.1314 | — |
| 2.5 | deneysel | Hayır | 364 | meta | 0.6839 | 0.4898 | 0.0589 | — |
| 2.5 | deneysel | Hayır | 364 | motor | 0.6839 | 0.4898 | 0.0590 | — |
| 2.5 | deneysel | Hayır | 364 | nesine | 0.6977 | 0.4987 | 0.0679 | — |
| 2.5 & KG | deneysel | Hayır | 246 | meta | 1.1883 | 0.6478 | 0.0366 | — |
| 2.5 & KG | deneysel | Hayır | 246 | motor | 1.1882 | 0.6476 | 0.0398 | — |
| 2.5 & KG | deneysel | Hayır | 246 | nesine | 1.1975 | 0.6501 | 0.0172 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 67 | meta | 1.2754 | 0.7128 | 0.0949 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 67 | motor | 1.2754 | 0.7128 | 0.0949 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 67 | nesine | 1.3053 | 0.7313 | 0.1487 | — |
| 2Y | deneysel | Hayır | 325 | meta | 1.0481 | 0.6297 | 0.0293 | — |
| 2Y | deneysel | Hayır | 325 | motor | 1.0482 | 0.6297 | 0.0289 | — |
| 2Y | deneysel | Hayır | 325 | nesine | 1.0542 | 0.6308 | 0.0271 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | meta | 1.0198 | 0.6113 | 0.0858 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | motor | 1.0198 | 0.6113 | 0.0858 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | nesine | 1.0163 | 0.6094 | 0.0500 | — |
| 2Y KG | deneysel | Hayır | 274 | meta | 0.5807 | 0.3929 | 0.0239 | — |
| 2Y KG | deneysel | Hayır | 274 | motor | 0.5807 | 0.3929 | 0.0240 | — |
| 2Y KG | deneysel | Hayır | 274 | nesine | 0.5919 | 0.4004 | 0.0752 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | meta | 0.5416 | 0.3560 | 0.0675 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | motor | 0.5416 | 0.3560 | 0.0675 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | nesine | 0.5401 | 0.3532 | 0.1114 | — |
| 3.5 | deneysel | Hayır | 236 | meta | 0.6733 | 0.4811 | 0.0741 | — |
| 3.5 | deneysel | Hayır | 236 | motor | 0.6731 | 0.4809 | 0.0739 | — |
| 3.5 | deneysel | Hayır | 236 | nesine | 0.6950 | 0.4987 | 0.1235 | — |
| 3.5 | yetersiz_ornek | Hayır | 72 | meta | 0.5744 | 0.3859 | 0.1296 | — |
| 3.5 | yetersiz_ornek | Hayır | 72 | motor | 0.5744 | 0.3859 | 0.1296 | — |
| 3.5 | yetersiz_ornek | Hayır | 72 | nesine | 0.5456 | 0.3630 | 0.1097 | — |
| 4.5 | deneysel | Hayır | 31 | meta | 0.6858 | 0.4868 | 0.1750 | — |
| 4.5 | deneysel | Hayır | 31 | motor | 0.6871 | 0.4877 | 0.1765 | — |
| 4.5 | deneysel | Hayır | 31 | nesine | 0.7686 | 0.5364 | 0.2683 | — |
| 4.5 | yetersiz_ornek | Hayır | 87 | meta | 0.6157 | 0.4228 | 0.0774 | — |
| 4.5 | yetersiz_ornek | Hayır | 87 | motor | 0.6157 | 0.4228 | 0.0774 | — |
| 4.5 | yetersiz_ornek | Hayır | 87 | nesine | 0.6744 | 0.4535 | 0.1626 | — |
| Dep 1.5 | deneysel | Hayır | 214 | meta | 0.6480 | 0.4568 | 0.0221 | — |
| Dep 1.5 | deneysel | Hayır | 214 | motor | 0.6479 | 0.4567 | 0.0276 | — |
| Dep 1.5 | deneysel | Hayır | 214 | nesine | 0.6558 | 0.4635 | 0.0754 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 62 | meta | 0.6443 | 0.4520 | 0.0563 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 62 | motor | 0.6443 | 0.4520 | 0.0563 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 62 | nesine | 0.6493 | 0.4519 | 0.0924 | — |
| En Çok Gol Yarı | deneysel | Hayır | 242 | meta | 1.0508 | 0.6327 | 0.0441 | — |
| En Çok Gol Yarı | deneysel | Hayır | 242 | motor | 1.0507 | 0.6327 | 0.0442 | — |
| En Çok Gol Yarı | deneysel | Hayır | 242 | nesine | 1.0496 | 0.6313 | 0.0219 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 66 | meta | 1.0705 | 0.6481 | 0.0181 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 66 | motor | 1.0705 | 0.6481 | 0.0181 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 66 | nesine | 1.0716 | 0.6493 | 0.0309 | — |
| Ev 1.5 | deneysel | Hayır | 265 | meta | 0.6509 | 0.4594 | 0.0663 | — |
| Ev 1.5 | deneysel | Hayır | 265 | motor | 0.6509 | 0.4593 | 0.0662 | — |
| Ev 1.5 | deneysel | Hayır | 265 | nesine | 0.6479 | 0.4572 | 0.0224 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | meta | 0.6132 | 0.4214 | 0.1049 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | motor | 0.6132 | 0.4214 | 0.1049 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | nesine | 0.6065 | 0.4111 | 0.0899 | — |
| Gol Aralığı | deneysel | Hayır | 247 | meta | 1.2267 | 0.6830 | 0.0534 | — |
| Gol Aralığı | deneysel | Hayır | 247 | motor | 1.2266 | 0.6831 | 0.0548 | — |
| Gol Aralığı | deneysel | Hayır | 247 | nesine | 1.2306 | 0.6863 | 0.0832 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 68 | meta | 1.2827 | 0.6987 | 0.0222 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 68 | motor | 1.2827 | 0.6987 | 0.0222 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 68 | nesine | 1.3015 | 0.7050 | 0.0665 | — |
| Hnd(+1) | deneysel | Hayır | 163 | meta | 0.9056 | 0.5260 | 0.0562 | — |
| Hnd(+1) | deneysel | Hayır | 163 | motor | 0.9057 | 0.5261 | 0.0634 | — |
| Hnd(+1) | deneysel | Hayır | 163 | nesine | 0.9330 | 0.5382 | 0.0806 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 53 | meta | 0.9016 | 0.5254 | 0.1307 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 53 | motor | 0.9016 | 0.5254 | 0.1307 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 53 | nesine | 0.8968 | 0.5189 | 0.0608 | — |
| Hnd(-1) | deneysel | Hayır | 218 | meta | 0.9902 | 0.5873 | 0.0559 | — |
| Hnd(-1) | deneysel | Hayır | 218 | motor | 0.9903 | 0.5873 | 0.0560 | — |
| Hnd(-1) | deneysel | Hayır | 218 | nesine | 1.0136 | 0.5983 | 0.0759 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 73 | meta | 0.9331 | 0.5533 | 0.0552 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 73 | motor | 0.9331 | 0.5533 | 0.0552 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 73 | nesine | 0.9284 | 0.5502 | 0.0991 | — |
| KG | deneysel | Hayır | 304 | meta | 0.6670 | 0.4743 | 0.0410 | — |
| KG | deneysel | Hayır | 304 | motor | 0.6670 | 0.4743 | 0.0408 | — |
| KG | deneysel | Hayır | 304 | nesine | 0.6686 | 0.4755 | 0.0352 | — |
| KG | yetersiz_ornek | Hayır | 76 | meta | 0.6738 | 0.4809 | 0.0565 | — |
| KG | yetersiz_ornek | Hayır | 76 | motor | 0.6738 | 0.4809 | 0.0565 | — |
| KG | yetersiz_ornek | Hayır | 76 | nesine | 0.6879 | 0.4921 | 0.0710 | — |
| MS | deneysel | Hayır | 288 | meta | 0.9960 | 0.5987 | 0.0447 | — |
| MS | deneysel | Hayır | 288 | motor | 0.9958 | 0.5986 | 0.0465 | — |
| MS | deneysel | Hayır | 288 | nesine | 1.0070 | 0.6056 | 0.0847 | — |
| MS | deneysel | Evet | 95 | meta | 0.9792 | 0.5820 | 0.0953 | — |
| MS | deneysel | Evet | 95 | motor | 0.9777 | 0.5813 | 0.1129 | — |
| MS | deneysel | Evet | 95 | nesine | 0.9737 | 0.5776 | 0.0939 | — |
| MS | deneysel | Evet | 95 | pro | 0.9965 | 0.5952 | 0.0666 | — |
| MS & 2.5 | deneysel | Hayır | 174 | meta | 1.5787 | 0.7495 | 0.0655 | — |
| MS & 2.5 | deneysel | Hayır | 174 | motor | 1.5782 | 0.7493 | 0.0752 | — |
| MS & 2.5 | deneysel | Hayır | 174 | nesine | 1.5790 | 0.7480 | 0.0530 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 86 | meta | 1.6182 | 0.7795 | 0.1539 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 86 | motor | 1.6182 | 0.7795 | 0.1539 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 86 | nesine | 1.6357 | 0.7887 | 0.1382 | — |
| MS & KG | deneysel | Hayır | 246 | meta | 1.5922 | 0.7677 | 0.0421 | — |
| MS & KG | deneysel | Hayır | 246 | motor | 1.5919 | 0.7677 | 0.0420 | — |
| MS & KG | deneysel | Hayır | 246 | nesine | 1.5942 | 0.7674 | 0.0299 | — |
| MS & KG | yetersiz_ornek | Hayır | 67 | meta | 1.5759 | 0.7566 | 0.0206 | — |
| MS & KG | yetersiz_ornek | Hayır | 67 | motor | 1.5759 | 0.7566 | 0.0206 | — |
| MS & KG | yetersiz_ornek | Hayır | 67 | nesine | 1.9679 | 0.8603 | 0.0971 | — |
| İY | deneysel | Hayır | 211 | meta | 1.0217 | 0.6190 | 0.0403 | — |
| İY | deneysel | Hayır | 211 | motor | 1.0215 | 0.6190 | 0.0404 | — |
| İY | deneysel | Hayır | 211 | nesine | 1.0165 | 0.6169 | 0.0209 | — |
| İY 1.5 | deneysel | Hayır | 276 | meta | 0.6716 | 0.4788 | 0.0550 | — |
| İY 1.5 | deneysel | Hayır | 276 | motor | 0.6715 | 0.4787 | 0.0578 | — |
| İY 1.5 | deneysel | Hayır | 276 | nesine | 0.6817 | 0.4873 | 0.0571 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | meta | 0.6291 | 0.4365 | 0.1296 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | motor | 0.6291 | 0.4365 | 0.1296 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | nesine | 0.6346 | 0.4396 | 0.1799 | — |
| İY KG | deneysel | Hayır | 121 | meta | 0.5887 | 0.3973 | 0.0524 | — |
| İY KG | deneysel | Hayır | 121 | motor | 0.5885 | 0.3972 | 0.0515 | — |
| İY KG | deneysel | Hayır | 121 | nesine | 0.6579 | 0.4314 | 0.1552 | — |
| İY KG | yetersiz_ornek | Hayır | 82 | meta | 0.4815 | 0.3028 | 0.0573 | — |
| İY KG | yetersiz_ornek | Hayır | 82 | motor | 0.4815 | 0.3028 | 0.0573 | — |
| İY KG | yetersiz_ornek | Hayır | 82 | nesine | 0.4958 | 0.3066 | 0.0624 | — |
| İY/MS | deneysel | Hayır | 211 | meta | 1.9661 | 0.8273 | 0.0439 | — |
| İY/MS | deneysel | Hayır | 211 | motor | 1.9661 | 0.8271 | 0.0488 | — |
| İY/MS | deneysel | Hayır | 211 | nesine | 1.9828 | 0.8308 | 0.0603 | — |

## İlk Motor ve piyasa motoru (yalnız ortak maçlar)

| Pazar | Maç | İlk log-loss | Temel log-loss | İlk Brier | Temel Brier |
|---|---:|---:|---:|---:|---:|
| 1.5 | 109 | 0.6214 | 0.5911 | 0.4217 | 0.4017 |
| 2.5 | 213 | 0.7172 | 0.6697 | 0.5151 | 0.4755 |
| 2.5 & KG | 209 | 1.2378 | 1.1778 | 0.6708 | 0.6431 |
| 2Y | 218 | 1.0445 | 1.0378 | 0.6345 | 0.6271 |
| 2Y KG | 194 | 0.5872 | 0.5780 | 0.3978 | 0.3907 |
| 3.5 | 203 | 0.6875 | 0.6518 | 0.4894 | 0.4612 |
| 4.5 | 82 | 0.7144 | 0.6636 | 0.5006 | 0.4648 |
| KG | 214 | 0.6760 | 0.6572 | 0.4825 | 0.4647 |
| MS | 210 | 1.0145 | 0.9836 | 0.6099 | 0.5893 |
| MS & 2.5 | 195 | 1.6293 | 1.5738 | 0.7747 | 0.7525 |
| İY | 176 | 1.0429 | 1.0273 | 0.6331 | 0.6213 |
| İY 1.5 | 204 | 0.6888 | 0.6662 | 0.4935 | 0.4741 |
| İY KG | 138 | 0.5725 | 0.5595 | 0.3818 | 0.3713 |
| İY/MS | 176 | 1.9868 | 1.9552 | 0.8369 | 0.8221 |

## İlk Motor, Kapanış ve Nesine (aynı üçlü örnek)

Yalnız sonuçlanmış ve tahmin dondurulurken kaynak zamanı doğrulanmış maçlar. Kapanış, o anda kayıtlı piyasa-temelli motordur; daha sonra oluşan kapanış fiyatı değildir. Nesine, aynı satırdaki marjı çıkarılmış olasılıktır. Sıra: İlk / Kapanış / Nesine. Daha düşük kayıp ve Brier daha iyi. Bu tablo kârlılık veya kaynak bağımsızlığı kanıtı değildir.

| Pazar | Ortak/taze | İlk doğru | Kapanış doğru | Nesine doğru | Log-loss (İ/K/N) | Brier (İ/K/N) |
|---|---:|---:|---:|---:|---:|---:|
| 1.5 | 109/171 | 77/109 | 78/109 | 78/109 | 0.6214 / 0.5911 / 0.6413 | 0.4217 / 0.4017 / 0.4307 |
| 2.5 | 213/364 | 121/213 | 136/213 | 137/213 | 0.7172 / 0.6697 / 0.6767 | 0.5151 / 0.4755 / 0.4784 |
| 2.5 & KG | 209/313 | 97/209 | 105/209 | 105/209 | 1.2378 / 1.1778 / 1.1830 | 0.6708 / 0.6431 / 0.6432 |
| 2Y | 218/396 | 105/218 | 101/218 | 101/218 | 1.0445 / 1.0378 / 1.0374 | 0.6345 / 0.6271 / 0.6267 |
| 2Y KG | 194/328 | 141/194 | 140/194 | 140/194 | 0.5872 / 0.5780 / 0.5798 | 0.3978 / 0.3907 / 0.3928 |
| 3.5 | 203/308 | 123/203 | 123/203 | 123/203 | 0.6875 / 0.6518 / 0.6588 | 0.4894 / 0.4612 / 0.4686 |
| 4.5 | 82/118 | 52/82 | 55/82 | 55/82 | 0.7144 / 0.6636 / 0.7537 | 0.5006 / 0.4648 / 0.5122 |
| Dep 1.5 | 0/276 | — | — | — | — | — |
| En Çok Gol Yarı | 0/308 | — | — | — | — | — |
| Ev 1.5 | 0/319 | — | — | — | — | — |
| Gol Aralığı | 0/315 | — | — | — | — | — |
| Hnd(+1) | 0/216 | — | — | — | — | — |
| Hnd(-1) | 0/291 | — | — | — | — | — |
| KG | 214/380 | 129/214 | 136/214 | 135/214 | 0.6760 / 0.6572 / 0.6529 | 0.4825 / 0.4647 / 0.4608 |
| MS | 210/383 | 112/210 | 107/210 | 107/210 | 1.0145 / 0.9836 / 0.9825 | 0.6099 / 0.5893 / 0.5894 |
| MS & 2.5 | 195/260 | 70/195 | 68/195 | 69/195 | 1.6293 / 1.5738 / 1.5719 | 0.7747 / 0.7525 / 0.7525 |
| MS & KG | 0/313 | — | — | — | — | — |
| İY | 176/211 | 79/176 | 82/176 | 82/176 | 1.0429 / 1.0273 / 1.0221 | 0.6331 / 0.6213 / 0.6185 |
| İY 1.5 | 204/331 | 114/204 | 121/204 | 121/204 | 0.6888 / 0.6662 / 0.6725 | 0.4935 / 0.4741 / 0.4799 |
| İY KG | 138/203 | 105/138 | 105/138 | 105/138 | 0.5725 / 0.5595 / 0.6106 | 0.3818 / 0.3713 / 0.3953 |
| İY/MS | 176/211 | 48/176 | 52/176 | 52/176 | 1.9868 / 1.9552 / 1.9708 | 0.8369 / 0.8221 / 0.8238 |

### Üçünün de en olası seçimine gerçek Nesine oranı olan ortak maçlar

| Pazar | Ortak maç | İlk doğru | Kapanış doğru | Nesine doğru |
|---|---:|---:|---:|---:|
| 1.5 | 109 | 77/109 | 78/109 | 78/109 |
| 2.5 | 213 | 121/213 | 136/213 | 137/213 |
| 2.5 & KG | 209 | 97/209 | 105/209 | 105/209 |
| 2Y | 218 | 105/218 | 101/218 | 101/218 |
| 2Y KG | 194 | 141/194 | 140/194 | 140/194 |
| 3.5 | 203 | 123/203 | 123/203 | 123/203 |
| 4.5 | 82 | 52/82 | 55/82 | 55/82 |
| KG | 214 | 129/214 | 136/214 | 135/214 |
| MS | 210 | 112/210 | 107/210 | 107/210 |
| MS & 2.5 | 195 | 70/195 | 68/195 | 69/195 |
| İY | 176 | 79/176 | 82/176 | 82/176 |
| İY 1.5 | 204 | 114/204 | 121/204 | 121/204 |
| İY KG | 138 | 105/138 | 105/138 | 105/138 |
| İY/MS | 176 | 48/176 | 52/176 | 52/176 |

## Meta modelin en olası sonucuna göre oran bantları

Alt sınır dahil. Bu tablo seçim veya getiri raporu değildir.

| Pazar | Durum | Pro dahil | Oran | Maç | İsabet | ECE |
|---|---|---|---|---:|---:|---:|
| 1.5 | deneysel | Hayır | 1–1.25 | 104 | 78.8% | 0.0412 |
| 1.5 | deneysel | Hayır | 1.25–1.3 | 4 | 75.0% | 0.1075 |
| 1.5 | deneysel | Hayır | 1.3–1.5 | 5 | 0.0% | 0.6009 |
| 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 43 | 69.8% | 0.0800 |
| 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 4 | 100.0% | 0.3537 |
| 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 10 | 40.0% | 0.1994 |
| 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 1 | 100.0% | 0.4486 |
| 2.5 | deneysel | Hayır | 1–1.25 | 63 | 63.5% | 0.0774 |
| 2.5 | deneysel | Hayır | 1.25–1.3 | 20 | 70.0% | 0.0561 |
| 2.5 | deneysel | Hayır | 1.3–1.5 | 174 | 56.9% | 0.0535 |
| 2.5 | deneysel | Hayır | 1.5–1.8 | 107 | 60.7% | 0.0816 |
| 2.5 & KG | deneysel | Hayır | 1.25–1.3 | 1 | 100.0% | 0.3775 |
| 2.5 & KG | deneysel | Hayır | 1.3–1.5 | 31 | 51.6% | 0.0588 |
| 2.5 & KG | deneysel | Hayır | 1.5–1.8 | 106 | 51.9% | 0.0394 |
| 2.5 & KG | deneysel | Hayır | 1.8–2.2 | 107 | 45.8% | 0.0440 |
| 2.5 & KG | deneysel | Hayır | 2.2–3 | 1 | 0.0% | 0.3663 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.3–1.5 | 3 | 33.3% | 0.2070 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.5–1.8 | 39 | 41.0% | 0.0831 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.8–2.2 | 22 | 31.8% | 0.1190 |
| 2.5 & KG | yetersiz_ornek | Hayır | 2.2–3 | 3 | 33.3% | 0.0410 |
| 2Y | deneysel | Hayır | 1–1.25 | 12 | 66.7% | 0.1210 |
| 2Y | deneysel | Hayır | 1.25–1.3 | 6 | 50.0% | 0.1731 |
| 2Y | deneysel | Hayır | 1.3–1.5 | 24 | 62.5% | 0.1672 |
| 2Y | deneysel | Hayır | 1.5–1.8 | 66 | 59.1% | 0.0842 |
| 2Y | deneysel | Hayır | 1.8–2.2 | 143 | 42.7% | 0.0108 |
| 2Y | deneysel | Hayır | 2.2–3 | 74 | 33.8% | 0.0301 |
| 2Y | yetersiz_ornek | Hayır | 1–1.25 | 5 | 80.0% | 0.3393 |
| 2Y | yetersiz_ornek | Hayır | 1.3–1.5 | 9 | 66.7% | 0.2679 |
| 2Y | yetersiz_ornek | Hayır | 1.5–1.8 | 10 | 40.0% | 0.1157 |
| 2Y | yetersiz_ornek | Hayır | 1.8–2.2 | 37 | 40.5% | 0.0678 |
| 2Y | yetersiz_ornek | Hayır | 2.2–3 | 10 | 30.0% | 0.0603 |
| 2Y KG | deneysel | Hayır | 1–1.25 | 232 | 75.4% | 0.0310 |
| 2Y KG | deneysel | Hayır | 1.25–1.3 | 23 | 52.2% | 0.1366 |
| 2Y KG | deneysel | Hayır | 1.3–1.5 | 19 | 57.9% | 0.0660 |
| 2Y KG | yetersiz_ornek | Hayır | 1–1.25 | 48 | 79.2% | 0.0688 |
| 2Y KG | yetersiz_ornek | Hayır | 1.25–1.3 | 3 | 66.7% | 0.0070 |
| 2Y KG | yetersiz_ornek | Hayır | 1.3–1.5 | 2 | 50.0% | 0.0644 |
| 2Y KG | yetersiz_ornek | Hayır | 1.5–1.8 | 1 | 100.0% | 0.4537 |
| 3.5 | deneysel | Hayır | 1–1.25 | 103 | 65.0% | 0.0852 |
| 3.5 | deneysel | Hayır | 1.25–1.3 | 33 | 69.7% | 0.0340 |
| 3.5 | deneysel | Hayır | 1.3–1.5 | 62 | 43.5% | 0.1719 |
| 3.5 | deneysel | Hayır | 1.5–1.8 | 38 | 55.3% | 0.0217 |
| 3.5 | yetersiz_ornek | Hayır | 1–1.25 | 16 | 87.5% | 0.1599 |
| 3.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 7 | 85.7% | 0.2039 |
| 3.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 44 | 72.7% | 0.1363 |
| 3.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 5 | 40.0% | 0.1301 |
| 4.5 | deneysel | Hayır | 1–1.25 | 30 | 63.3% | 0.1664 |
| 4.5 | deneysel | Hayır | 1.3–1.5 | 1 | 100.0% | 0.4334 |
| 4.5 | yetersiz_ornek | Hayır | 1–1.25 | 73 | 69.9% | 0.0655 |
| 4.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 6 | 83.3% | 0.1889 |
| 4.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 8 | 62.5% | 0.1020 |
| Dep 1.5 | deneysel | Hayır | 1–1.25 | 79 | 75.9% | 0.0475 |
| Dep 1.5 | deneysel | Hayır | 1.25–1.3 | 30 | 60.0% | 0.0502 |
| Dep 1.5 | deneysel | Hayır | 1.3–1.5 | 72 | 50.0% | 0.0855 |
| Dep 1.5 | deneysel | Hayır | 1.5–1.8 | 33 | 60.6% | 0.0870 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 14 | 78.6% | 0.0656 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 11 | 90.9% | 0.2598 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 24 | 50.0% | 0.0899 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 13 | 46.2% | 0.0641 |
| En Çok Gol Yarı | deneysel | Hayır | 1.5–1.8 | 67 | 53.7% | 0.0741 |
| En Çok Gol Yarı | deneysel | Hayır | 1.8–2.2 | 175 | 47.4% | 0.0326 |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 1.5–1.8 | 22 | 45.5% | 0.0083 |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 1.8–2.2 | 44 | 43.2% | 0.0230 |
| Ev 1.5 | deneysel | Hayır | 1–1.25 | 50 | 74.0% | 0.0296 |
| Ev 1.5 | deneysel | Hayır | 1.25–1.3 | 28 | 64.3% | 0.0062 |
| Ev 1.5 | deneysel | Hayır | 1.3–1.5 | 114 | 63.2% | 0.1166 |
| Ev 1.5 | deneysel | Hayır | 1.5–1.8 | 73 | 56.2% | 0.0359 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 12 | 83.3% | 0.1650 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 7 | 85.7% | 0.2162 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 20 | 70.0% | 0.1022 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 15 | 53.3% | 0.0085 |
| Gol Aralığı | deneysel | Hayır | 1.5–1.8 | 136 | 41.2% | 0.0579 |
| Gol Aralığı | deneysel | Hayır | 1.8–2.2 | 105 | 39.0% | 0.0397 |
| Gol Aralığı | deneysel | Hayır | 2.2–3 | 6 | 16.7% | 0.1910 |
| Gol Aralığı | yetersiz_ornek | Hayır | 1.5–1.8 | 28 | 53.6% | 0.0679 |
| Gol Aralığı | yetersiz_ornek | Hayır | 1.8–2.2 | 33 | 36.4% | 0.0724 |
| Gol Aralığı | yetersiz_ornek | Hayır | 2.2–3 | 7 | 28.6% | 0.0711 |
| Hnd(+1) | deneysel | Hayır | 1–1.25 | 69 | 69.6% | 0.0826 |
| Hnd(+1) | deneysel | Hayır | 1.25–1.3 | 22 | 68.2% | 0.1021 |
| Hnd(+1) | deneysel | Hayır | 1.3–1.5 | 39 | 56.4% | 0.0175 |
| Hnd(+1) | deneysel | Hayır | 1.5–1.8 | 23 | 52.2% | 0.0530 |
| Hnd(+1) | deneysel | Hayır | 1.8–2.2 | 10 | 40.0% | 0.1763 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1–1.25 | 12 | 66.7% | 0.1814 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.25–1.3 | 3 | 100.0% | 0.3633 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.3–1.5 | 14 | 64.3% | 0.2180 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.5–1.8 | 17 | 58.8% | 0.1101 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.8–2.2 | 7 | 42.9% | 0.1310 |
| Hnd(-1) | deneysel | Hayır | 1–1.25 | 36 | 69.4% | 0.0974 |
| Hnd(-1) | deneysel | Hayır | 1.25–1.3 | 21 | 76.2% | 0.1296 |
| Hnd(-1) | deneysel | Hayır | 1.3–1.5 | 62 | 54.8% | 0.0345 |
| Hnd(-1) | deneysel | Hayır | 1.5–1.8 | 70 | 41.4% | 0.0589 |
| Hnd(-1) | deneysel | Hayır | 1.8–2.2 | 29 | 41.4% | 0.0816 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1–1.25 | 14 | 71.4% | 0.0127 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.25–1.3 | 7 | 100.0% | 0.3721 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.3–1.5 | 19 | 57.9% | 0.0956 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.5–1.8 | 20 | 40.0% | 0.1190 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.8–2.2 | 13 | 38.5% | 0.0534 |
| KG | deneysel | Hayır | 1–1.25 | 24 | 62.5% | 0.1513 |
| KG | deneysel | Hayır | 1.25–1.3 | 21 | 66.7% | 0.0313 |
| KG | deneysel | Hayır | 1.3–1.5 | 152 | 60.5% | 0.0332 |
| KG | deneysel | Hayır | 1.5–1.8 | 107 | 61.7% | 0.0902 |
| KG | yetersiz_ornek | Hayır | 1–1.25 | 8 | 62.5% | 0.0826 |
| KG | yetersiz_ornek | Hayır | 1.25–1.3 | 4 | 75.0% | 0.1326 |
| KG | yetersiz_ornek | Hayır | 1.3–1.5 | 39 | 59.0% | 0.0569 |
| KG | yetersiz_ornek | Hayır | 1.5–1.8 | 25 | 60.0% | 0.0776 |
| MS | deneysel | Hayır | 1–1.25 | 38 | 73.7% | 0.0160 |
| MS | deneysel | Hayır | 1.25–1.3 | 10 | 50.0% | 0.1487 |
| MS | deneysel | Hayır | 1.3–1.5 | 54 | 55.6% | 0.0318 |
| MS | deneysel | Hayır | 1.5–1.8 | 81 | 51.9% | 0.0711 |
| MS | deneysel | Hayır | 1.8–2.2 | 91 | 38.5% | 0.0342 |
| MS | deneysel | Hayır | 2.2–3 | 14 | 21.4% | 0.1479 |
| MS | deneysel | Evet | 1–1.25 | 11 | 81.8% | 0.2700 |
| MS | deneysel | Evet | 1.25–1.3 | 4 | 100.0% | 0.3516 |
| MS | deneysel | Evet | 1.3–1.5 | 8 | 62.5% | 0.3533 |
| MS | deneysel | Evet | 1.5–1.8 | 25 | 56.0% | 0.1166 |
| MS | deneysel | Evet | 1.8–2.2 | 40 | 42.5% | 0.0652 |
| MS | deneysel | Evet | 2.2–3 | 7 | 14.3% | 0.2342 |
| MS & 2.5 | deneysel | Hayır | 1–1.25 | 2 | 50.0% | 0.5352 |
| MS & 2.5 | deneysel | Hayır | 1.25–1.3 | 2 | 100.0% | 0.3612 |
| MS & 2.5 | deneysel | Hayır | 1.3–1.5 | 4 | 75.0% | 0.4795 |
| MS & 2.5 | deneysel | Hayır | 1.5–1.8 | 19 | 52.6% | 0.1608 |
| MS & 2.5 | deneysel | Hayır | 1.8–2.2 | 28 | 53.6% | 0.1269 |
| MS & 2.5 | deneysel | Hayır | 2.2–3 | 75 | 32.0% | 0.0888 |
| MS & 2.5 | deneysel | Hayır | 3–5 | 44 | 25.0% | 0.0066 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1–1.25 | 5 | 40.0% | 0.3094 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 1 | 100.0% | 0.3408 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 5 | 80.0% | 0.4671 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 9 | 44.4% | 0.2534 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1.8–2.2 | 13 | 23.1% | 0.1769 |
| MS & 2.5 | yetersiz_ornek | Hayır | 2.2–3 | 42 | 21.4% | 0.1055 |
| MS & 2.5 | yetersiz_ornek | Hayır | 3–5 | 11 | 18.2% | 0.0622 |
| MS & KG | deneysel | Hayır | 1–1.25 | 1 | 100.0% | 0.3212 |
| MS & KG | deneysel | Hayır | 1.3–1.5 | 3 | 66.7% | 0.2177 |
| MS & KG | deneysel | Hayır | 1.5–1.8 | 9 | 55.6% | 0.0772 |
| MS & KG | deneysel | Hayır | 1.8–2.2 | 21 | 38.1% | 0.1499 |
| MS & KG | deneysel | Hayır | 2.2–3 | 101 | 33.7% | 0.0277 |
| MS & KG | deneysel | Hayır | 3–5 | 111 | 28.8% | 0.0566 |
| MS & KG | yetersiz_ornek | Hayır | 1.3–1.5 | 3 | 33.3% | 0.2078 |
| MS & KG | yetersiz_ornek | Hayır | 1.5–1.8 | 4 | 50.0% | 0.0299 |
| MS & KG | yetersiz_ornek | Hayır | 1.8–2.2 | 4 | 50.0% | 0.3295 |
| MS & KG | yetersiz_ornek | Hayır | 2.2–3 | 11 | 27.3% | 0.0753 |
| MS & KG | yetersiz_ornek | Hayır | 3–5 | 22 | 22.7% | 0.0206 |
| MS & KG | yetersiz_ornek | Hayır | 5–10 | 11 | 18.2% | 0.1278 |
| MS & KG | yetersiz_ornek | Hayır | 10+ | 12 | 58.3% | 0.2534 |
| İY | deneysel | Hayır | 1.3–1.5 | 6 | 83.3% | 0.2549 |
| İY | deneysel | Hayır | 1.5–1.8 | 44 | 56.8% | 0.1323 |
| İY | deneysel | Hayır | 1.8–2.2 | 145 | 40.0% | 0.0152 |
| İY | deneysel | Hayır | 2.2–3 | 16 | 43.8% | 0.0665 |
| İY 1.5 | deneysel | Hayır | 1–1.25 | 65 | 66.2% | 0.0312 |
| İY 1.5 | deneysel | Hayır | 1.25–1.3 | 36 | 58.3% | 0.0718 |
| İY 1.5 | deneysel | Hayır | 1.3–1.5 | 127 | 59.1% | 0.0541 |
| İY 1.5 | deneysel | Hayır | 1.5–1.8 | 48 | 60.4% | 0.0769 |
| İY 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 11 | 45.5% | 0.2332 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 6 | 100.0% | 0.3477 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 32 | 71.9% | 0.2217 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 6 | 50.0% | 0.0304 |
| İY KG | deneysel | Hayır | 1–1.25 | 121 | 73.6% | 0.0524 |
| İY KG | yetersiz_ornek | Hayır | 1–1.25 | 80 | 82.5% | 0.0623 |
| İY KG | yetersiz_ornek | Hayır | 1.25–1.3 | 1 | 0.0% | 0.6524 |
| İY KG | yetersiz_ornek | Hayır | 1.3–1.5 | 1 | 100.0% | 0.3625 |
| İY/MS | deneysel | Hayır | 1.3–1.5 | 3 | 33.3% | 0.2386 |
| İY/MS | deneysel | Hayır | 1.5–1.8 | 23 | 56.5% | 0.0990 |
| İY/MS | deneysel | Hayır | 1.8–2.2 | 33 | 24.2% | 0.1425 |
| İY/MS | deneysel | Hayır | 2.2–3 | 89 | 31.5% | 0.0813 |
| İY/MS | deneysel | Hayır | 3–5 | 63 | 17.5% | 0.0822 |

## Gerçek Nesine oranı olan seçimler: doğru, yanlış ve kapsama

Her motorun en olası sonucu alınır; bu sonucun gerçek oranı yoksa alternatif seçilmez. İlk ve Pro karşılaştırmaları, her iki tahmin de mevcut ve her iki tercihin gerçek fiyatı varken aynı maçlarda yapılır. Kapsama, ilgili sonuçlanmış gruptaki paydır. Bu tablo onay veya getiri değildir.

| Pazar | Motor | Maç | Doğru | Yanlış | İsabet | Kapsama |
|---|---|---:|---:|---:|---:|---:|
| 1.5 | Meta | 171 | 124 | 47 | 72.5% | 100.0% |
| 1.5 | Temel motor | 171 | 124 | 47 | 72.5% | 100.0% |
| 1.5 | Nesine | 171 | 124 | 47 | 72.5% | 100.0% |
| 1.5 | İlk Motor | 109 | 77 | 32 | 70.6% | 100.0% |
| 1.5 | Temel motor (aynı maçlar) | 109 | 78 | 31 | 71.6% | 100.0% |
| 2.5 | Meta | 364 | 218 | 146 | 59.9% | 100.0% |
| 2.5 | Temel motor | 364 | 218 | 146 | 59.9% | 100.0% |
| 2.5 | Nesine | 364 | 218 | 146 | 59.9% | 100.0% |
| 2.5 | İlk Motor | 213 | 121 | 92 | 56.8% | 100.0% |
| 2.5 | Temel motor (aynı maçlar) | 213 | 136 | 77 | 63.8% | 100.0% |
| 2.5 & KG | Meta | 313 | 146 | 167 | 46.6% | 100.0% |
| 2.5 & KG | Temel motor | 313 | 146 | 167 | 46.6% | 100.0% |
| 2.5 & KG | Nesine | 313 | 145 | 168 | 46.3% | 100.0% |
| 2.5 & KG | İlk Motor | 209 | 97 | 112 | 46.4% | 100.0% |
| 2.5 & KG | Temel motor (aynı maçlar) | 209 | 105 | 104 | 50.2% | 100.0% |
| 2Y | Meta | 396 | 183 | 213 | 46.2% | 100.0% |
| 2Y | Temel motor | 396 | 183 | 213 | 46.2% | 100.0% |
| 2Y | Nesine | 396 | 184 | 212 | 46.5% | 100.0% |
| 2Y | İlk Motor | 218 | 105 | 113 | 48.2% | 100.0% |
| 2Y | Temel motor (aynı maçlar) | 218 | 101 | 117 | 46.3% | 100.0% |
| 2Y KG | Meta | 328 | 240 | 88 | 73.2% | 100.0% |
| 2Y KG | Temel motor | 328 | 240 | 88 | 73.2% | 100.0% |
| 2Y KG | Nesine | 328 | 240 | 88 | 73.2% | 100.0% |
| 2Y KG | İlk Motor | 194 | 141 | 53 | 72.7% | 100.0% |
| 2Y KG | Temel motor (aynı maçlar) | 194 | 140 | 54 | 72.2% | 100.0% |
| 3.5 | Meta | 308 | 192 | 116 | 62.3% | 100.0% |
| 3.5 | Temel motor | 308 | 192 | 116 | 62.3% | 100.0% |
| 3.5 | Nesine | 308 | 191 | 117 | 62.0% | 100.0% |
| 3.5 | İlk Motor | 203 | 123 | 80 | 60.6% | 100.0% |
| 3.5 | Temel motor (aynı maçlar) | 203 | 123 | 80 | 60.6% | 100.0% |
| 4.5 | Meta | 118 | 81 | 37 | 68.6% | 100.0% |
| 4.5 | Temel motor | 118 | 81 | 37 | 68.6% | 100.0% |
| 4.5 | Nesine | 118 | 81 | 37 | 68.6% | 100.0% |
| 4.5 | İlk Motor | 82 | 52 | 30 | 63.4% | 100.0% |
| 4.5 | Temel motor (aynı maçlar) | 82 | 55 | 27 | 67.1% | 100.0% |
| Dep 1.5 | Meta | 276 | 173 | 103 | 62.7% | 100.0% |
| Dep 1.5 | Temel motor | 276 | 173 | 103 | 62.7% | 100.0% |
| Dep 1.5 | Nesine | 276 | 168 | 108 | 60.9% | 100.0% |
| En Çok Gol Yarı | Meta | 308 | 148 | 160 | 48.1% | 100.0% |
| En Çok Gol Yarı | Temel motor | 308 | 148 | 160 | 48.1% | 100.0% |
| En Çok Gol Yarı | Nesine | 308 | 148 | 160 | 48.1% | 100.0% |
| Ev 1.5 | Meta | 319 | 206 | 113 | 64.6% | 100.0% |
| Ev 1.5 | Temel motor | 319 | 206 | 113 | 64.6% | 100.0% |
| Ev 1.5 | Nesine | 319 | 203 | 116 | 63.6% | 100.0% |
| Gol Aralığı | Meta | 315 | 127 | 188 | 40.3% | 100.0% |
| Gol Aralığı | Temel motor | 315 | 127 | 188 | 40.3% | 100.0% |
| Gol Aralığı | Nesine | 315 | 127 | 188 | 40.3% | 100.0% |
| Hnd(+1) | Meta | 216 | 134 | 82 | 62.0% | 100.0% |
| Hnd(+1) | Temel motor | 216 | 134 | 82 | 62.0% | 100.0% |
| Hnd(+1) | Nesine | 216 | 135 | 81 | 62.5% | 100.0% |
| Hnd(-1) | Meta | 291 | 157 | 134 | 54.0% | 100.0% |
| Hnd(-1) | Temel motor | 291 | 157 | 134 | 54.0% | 100.0% |
| Hnd(-1) | Nesine | 291 | 159 | 132 | 54.6% | 100.0% |
| KG | Meta | 380 | 233 | 147 | 61.3% | 100.0% |
| KG | Temel motor | 380 | 233 | 147 | 61.3% | 100.0% |
| KG | Nesine | 380 | 227 | 153 | 59.7% | 100.0% |
| KG | İlk Motor | 214 | 129 | 85 | 60.3% | 100.0% |
| KG | Temel motor (aynı maçlar) | 214 | 136 | 78 | 63.6% | 100.0% |
| MS | Meta | 383 | 193 | 190 | 50.4% | 100.0% |
| MS | Temel motor | 383 | 194 | 189 | 50.7% | 100.0% |
| MS | Nesine | 383 | 195 | 188 | 50.9% | 100.0% |
| MS | İlk Motor | 210 | 112 | 98 | 53.3% | 100.0% |
| MS | Temel motor (aynı maçlar) | 210 | 107 | 103 | 51.0% | 100.0% |
| MS | Pro | 95 | 52 | 43 | 54.7% | 100.0% |
| MS | Temel motor (Pro ile aynı maçlar) | 95 | 51 | 44 | 53.7% | 100.0% |
| MS & 2.5 | Meta | 260 | 91 | 169 | 35.0% | 100.0% |
| MS & 2.5 | Temel motor | 260 | 91 | 169 | 35.0% | 100.0% |
| MS & 2.5 | Nesine | 260 | 92 | 168 | 35.4% | 100.0% |
| MS & 2.5 | İlk Motor | 195 | 70 | 125 | 35.9% | 100.0% |
| MS & 2.5 | Temel motor (aynı maçlar) | 195 | 68 | 127 | 34.9% | 100.0% |
| MS & KG | Meta | 313 | 104 | 209 | 33.2% | 100.0% |
| MS & KG | Temel motor | 313 | 104 | 209 | 33.2% | 100.0% |
| MS & KG | Nesine | 313 | 94 | 219 | 30.0% | 100.0% |
| İY | Meta | 211 | 95 | 116 | 45.0% | 100.0% |
| İY | Temel motor | 211 | 95 | 116 | 45.0% | 100.0% |
| İY | Nesine | 211 | 96 | 115 | 45.5% | 100.0% |
| İY | İlk Motor | 176 | 79 | 97 | 44.9% | 100.0% |
| İY | Temel motor (aynı maçlar) | 176 | 82 | 94 | 46.6% | 100.0% |
| İY 1.5 | Meta | 331 | 205 | 126 | 61.9% | 100.0% |
| İY 1.5 | Temel motor | 331 | 205 | 126 | 61.9% | 100.0% |
| İY 1.5 | Nesine | 331 | 205 | 126 | 61.9% | 100.0% |
| İY 1.5 | İlk Motor | 204 | 114 | 90 | 55.9% | 100.0% |
| İY 1.5 | Temel motor (aynı maçlar) | 204 | 121 | 83 | 59.3% | 100.0% |
| İY KG | Meta | 203 | 156 | 47 | 76.8% | 100.0% |
| İY KG | Temel motor | 203 | 156 | 47 | 76.8% | 100.0% |
| İY KG | Nesine | 203 | 156 | 47 | 76.8% | 100.0% |
| İY KG | İlk Motor | 138 | 105 | 33 | 76.1% | 100.0% |
| İY KG | Temel motor (aynı maçlar) | 138 | 105 | 33 | 76.1% | 100.0% |
| İY/MS | Meta | 211 | 61 | 150 | 28.9% | 100.0% |
| İY/MS | Temel motor | 211 | 61 | 150 | 28.9% | 100.0% |
| İY/MS | Nesine | 211 | 61 | 150 | 28.9% | 100.0% |
| İY/MS | İlk Motor | 176 | 48 | 128 | 27.3% | 100.0% |
| İY/MS | Temel motor (aynı maçlar) | 176 | 52 | 124 | 29.5% | 100.0% |

## Üretim değerlendirmesi

Kalibrasyon ve olasılık kalitesine ek olarak, fiyatlı ortak örnekte isabet artmalı ve kapsama düşmemeli.

Hiçbir grup inceleme eşiğini geçmedi. Mevcut motorlar korunuyor.
