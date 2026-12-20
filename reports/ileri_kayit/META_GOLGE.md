# Meta model · ileriye dönük denetim

meta-v1 · 22 pazar ailesi · 7073 tekil maç-pazar kaydı · 5426 sonuçlanan kayıt.

Yalnız maç öncesinde dondurulan ilk tahmin ölçülür. Araştırma çıktısıdır. Canlı seçimleri değiştirmez. Az örnekte motor aynen korunur.

## Aynı maçlarda karşılaştırma

Kayıp ve Brier için küçük değer daha iyi. ECE, en olası sonucun 10 bantlı kalibrasyon hatasıdır. Fark aralığı meta eksi referans için gün bazlı %95 bootstrap aralığıdır. 30 günden önce aralık verilmez. Çoklu karşılaştırmalar keşif amaçlıdır.

| Pazar | Durum | Pro dahil | Maç | Kaynak | Log-loss | Brier | ECE | Fark aralığı |
|---|---|---|---:|---|---:|---:|---:|---|
| 1.5 | deneysel | Hayır | 95 | meta | 0.4956 | 0.3168 | 0.0816 | — |
| 1.5 | deneysel | Hayır | 95 | motor | 0.4950 | 0.3164 | 0.0868 | — |
| 1.5 | deneysel | Hayır | 95 | nesine | 0.4849 | 0.3116 | 0.0784 | — |
| 1.5 | yetersiz_ornek | Hayır | 58 | meta | 0.6418 | 0.4456 | 0.0866 | — |
| 1.5 | yetersiz_ornek | Hayır | 58 | motor | 0.6418 | 0.4456 | 0.0866 | — |
| 1.5 | yetersiz_ornek | Hayır | 58 | nesine | 0.7044 | 0.4785 | 0.1314 | — |
| 2.5 | deneysel | Hayır | 328 | meta | 0.6911 | 0.4971 | 0.0633 | — |
| 2.5 | deneysel | Hayır | 328 | motor | 0.6912 | 0.4971 | 0.0634 | — |
| 2.5 | deneysel | Hayır | 328 | nesine | 0.7071 | 0.5087 | 0.0768 | — |
| 2.5 & KG | deneysel | Hayır | 215 | meta | 1.2082 | 0.6578 | 0.0219 | — |
| 2.5 & KG | deneysel | Hayır | 215 | motor | 1.2084 | 0.6578 | 0.0269 | — |
| 2.5 & KG | deneysel | Hayır | 215 | nesine | 1.2236 | 0.6633 | 0.0402 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 67 | meta | 1.2754 | 0.7128 | 0.0949 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 67 | motor | 1.2754 | 0.7128 | 0.0949 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 67 | nesine | 1.3053 | 0.7313 | 0.1487 | — |
| 2Y | deneysel | Hayır | 286 | meta | 1.0538 | 0.6333 | 0.0498 | — |
| 2Y | deneysel | Hayır | 286 | motor | 1.0540 | 0.6333 | 0.0494 | — |
| 2Y | deneysel | Hayır | 286 | nesine | 1.0609 | 0.6346 | 0.0484 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | meta | 1.0198 | 0.6113 | 0.0858 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | motor | 1.0198 | 0.6113 | 0.0858 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | nesine | 1.0163 | 0.6094 | 0.0500 | — |
| 2Y KG | deneysel | Hayır | 242 | meta | 0.5800 | 0.3917 | 0.0262 | — |
| 2Y KG | deneysel | Hayır | 242 | motor | 0.5800 | 0.3917 | 0.0268 | — |
| 2Y KG | deneysel | Hayır | 242 | nesine | 0.5915 | 0.3986 | 0.0676 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | meta | 0.5416 | 0.3560 | 0.0675 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | motor | 0.5416 | 0.3560 | 0.0675 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | nesine | 0.5401 | 0.3532 | 0.1114 | — |
| 3.5 | deneysel | Hayır | 207 | meta | 0.6883 | 0.4947 | 0.0793 | — |
| 3.5 | deneysel | Hayır | 207 | motor | 0.6881 | 0.4946 | 0.0790 | — |
| 3.5 | deneysel | Hayır | 207 | nesine | 0.7173 | 0.5172 | 0.1285 | — |
| 3.5 | yetersiz_ornek | Hayır | 72 | meta | 0.5744 | 0.3859 | 0.1296 | — |
| 3.5 | yetersiz_ornek | Hayır | 72 | motor | 0.5744 | 0.3859 | 0.1296 | — |
| 3.5 | yetersiz_ornek | Hayır | 72 | nesine | 0.5456 | 0.3630 | 0.1097 | — |
| 4.5 | deneysel | Hayır | 19 | meta | 0.6911 | 0.4906 | 0.1127 | — |
| 4.5 | deneysel | Hayır | 19 | motor | 0.6926 | 0.4917 | 0.1150 | — |
| 4.5 | deneysel | Hayır | 19 | nesine | 0.7908 | 0.5489 | 0.2183 | — |
| 4.5 | yetersiz_ornek | Hayır | 87 | meta | 0.6157 | 0.4228 | 0.0774 | — |
| 4.5 | yetersiz_ornek | Hayır | 87 | motor | 0.6157 | 0.4228 | 0.0774 | — |
| 4.5 | yetersiz_ornek | Hayır | 87 | nesine | 0.6744 | 0.4535 | 0.1626 | — |
| Dep 1.5 | deneysel | Hayır | 185 | meta | 0.6510 | 0.4598 | 0.0280 | — |
| Dep 1.5 | deneysel | Hayır | 185 | motor | 0.6510 | 0.4598 | 0.0344 | — |
| Dep 1.5 | deneysel | Hayır | 185 | nesine | 0.6561 | 0.4652 | 0.0789 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 62 | meta | 0.6443 | 0.4520 | 0.0563 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 62 | motor | 0.6443 | 0.4520 | 0.0563 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 62 | nesine | 0.6493 | 0.4519 | 0.0924 | — |
| En Çok Gol Yarı | deneysel | Hayır | 212 | meta | 1.0609 | 0.6396 | 0.0241 | — |
| En Çok Gol Yarı | deneysel | Hayır | 212 | motor | 1.0610 | 0.6396 | 0.0242 | — |
| En Çok Gol Yarı | deneysel | Hayır | 212 | nesine | 1.0619 | 0.6396 | 0.0016 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 66 | meta | 1.0705 | 0.6481 | 0.0181 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 66 | motor | 1.0705 | 0.6481 | 0.0181 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 66 | nesine | 1.0716 | 0.6493 | 0.0309 | — |
| Ev 1.5 | deneysel | Hayır | 233 | meta | 0.6565 | 0.4646 | 0.0671 | — |
| Ev 1.5 | deneysel | Hayır | 233 | motor | 0.6564 | 0.4646 | 0.0670 | — |
| Ev 1.5 | deneysel | Hayır | 233 | nesine | 0.6552 | 0.4637 | 0.0282 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | meta | 0.6132 | 0.4214 | 0.1049 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | motor | 0.6132 | 0.4214 | 0.1049 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | nesine | 0.6065 | 0.4111 | 0.0899 | — |
| Gol Aralığı | deneysel | Hayır | 216 | meta | 1.2301 | 0.6848 | 0.0526 | — |
| Gol Aralığı | deneysel | Hayır | 216 | motor | 1.2301 | 0.6848 | 0.0540 | — |
| Gol Aralığı | deneysel | Hayır | 216 | nesine | 1.2360 | 0.6888 | 0.0811 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 68 | meta | 1.2827 | 0.6987 | 0.0222 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 68 | motor | 1.2827 | 0.6987 | 0.0222 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 68 | nesine | 1.3015 | 0.7050 | 0.0665 | — |
| Hnd(+1) | deneysel | Hayır | 145 | meta | 0.9131 | 0.5320 | 0.0471 | — |
| Hnd(+1) | deneysel | Hayır | 145 | motor | 0.9133 | 0.5321 | 0.0486 | — |
| Hnd(+1) | deneysel | Hayır | 145 | nesine | 0.9439 | 0.5462 | 0.0935 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 53 | meta | 0.9016 | 0.5254 | 0.1307 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 53 | motor | 0.9016 | 0.5254 | 0.1307 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 53 | nesine | 0.8968 | 0.5189 | 0.0608 | — |
| Hnd(-1) | deneysel | Hayır | 189 | meta | 0.9811 | 0.5806 | 0.0513 | — |
| Hnd(-1) | deneysel | Hayır | 189 | motor | 0.9811 | 0.5806 | 0.0514 | — |
| Hnd(-1) | deneysel | Hayır | 189 | nesine | 1.0016 | 0.5891 | 0.0595 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 73 | meta | 0.9331 | 0.5533 | 0.0552 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 73 | motor | 0.9331 | 0.5533 | 0.0552 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 73 | nesine | 0.9284 | 0.5502 | 0.0991 | — |
| KG | deneysel | Hayır | 268 | meta | 0.6710 | 0.4782 | 0.0248 | — |
| KG | deneysel | Hayır | 268 | motor | 0.6710 | 0.4782 | 0.0246 | — |
| KG | deneysel | Hayır | 268 | nesine | 0.6759 | 0.4825 | 0.0367 | — |
| KG | yetersiz_ornek | Hayır | 76 | meta | 0.6738 | 0.4809 | 0.0565 | — |
| KG | yetersiz_ornek | Hayır | 76 | motor | 0.6738 | 0.4809 | 0.0565 | — |
| KG | yetersiz_ornek | Hayır | 76 | nesine | 0.6879 | 0.4921 | 0.0710 | — |
| MS | deneysel | Hayır | 268 | meta | 0.9998 | 0.6012 | 0.0372 | — |
| MS | deneysel | Hayır | 268 | motor | 0.9996 | 0.6011 | 0.0377 | — |
| MS | deneysel | Hayır | 268 | nesine | 1.0129 | 0.6091 | 0.0821 | — |
| MS | deneysel | Evet | 79 | meta | 0.9982 | 0.5960 | 0.0827 | — |
| MS | deneysel | Evet | 79 | motor | 0.9993 | 0.5971 | 0.1085 | — |
| MS | deneysel | Evet | 79 | nesine | 0.9982 | 0.5952 | 0.0971 | — |
| MS | deneysel | Evet | 79 | pro | 1.0068 | 0.6030 | 0.0974 | — |
| MS & 2.5 | deneysel | Hayır | 147 | meta | 1.6281 | 0.7665 | 0.0529 | — |
| MS & 2.5 | deneysel | Hayır | 147 | motor | 1.6281 | 0.7664 | 0.0647 | — |
| MS & 2.5 | deneysel | Hayır | 147 | nesine | 1.6319 | 0.7655 | 0.0384 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 86 | meta | 1.6182 | 0.7795 | 0.1539 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 86 | motor | 1.6182 | 0.7795 | 0.1539 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 86 | nesine | 1.6357 | 0.7887 | 0.1382 | — |
| MS & KG | deneysel | Hayır | 215 | meta | 1.6227 | 0.7819 | 0.0357 | — |
| MS & KG | deneysel | Hayır | 215 | motor | 1.6225 | 0.7819 | 0.0383 | — |
| MS & KG | deneysel | Hayır | 215 | nesine | 1.6286 | 0.7839 | 0.0364 | — |
| MS & KG | yetersiz_ornek | Hayır | 67 | meta | 1.5759 | 0.7566 | 0.0206 | — |
| MS & KG | yetersiz_ornek | Hayır | 67 | motor | 1.5759 | 0.7566 | 0.0206 | — |
| MS & KG | yetersiz_ornek | Hayır | 67 | nesine | 1.9679 | 0.8603 | 0.0971 | — |
| İY | deneysel | Hayır | 188 | meta | 1.0330 | 0.6262 | 0.0520 | — |
| İY | deneysel | Hayır | 188 | motor | 1.0328 | 0.6262 | 0.0500 | — |
| İY | deneysel | Hayır | 188 | nesine | 1.0307 | 0.6258 | 0.0246 | — |
| İY 1.5 | deneysel | Hayır | 245 | meta | 0.6773 | 0.4842 | 0.0731 | — |
| İY 1.5 | deneysel | Hayır | 245 | motor | 0.6772 | 0.4841 | 0.0763 | — |
| İY 1.5 | deneysel | Hayır | 245 | nesine | 0.6903 | 0.4948 | 0.0769 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | meta | 0.6291 | 0.4365 | 0.1296 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | motor | 0.6291 | 0.4365 | 0.1296 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | nesine | 0.6346 | 0.4396 | 0.1799 | — |
| İY KG | deneysel | Hayır | 105 | meta | 0.5941 | 0.4017 | 0.0548 | — |
| İY KG | deneysel | Hayır | 105 | motor | 0.5939 | 0.4016 | 0.0538 | — |
| İY KG | deneysel | Hayır | 105 | nesine | 0.6684 | 0.4380 | 0.1691 | — |
| İY KG | yetersiz_ornek | Hayır | 82 | meta | 0.4815 | 0.3028 | 0.0573 | — |
| İY KG | yetersiz_ornek | Hayır | 82 | motor | 0.4815 | 0.3028 | 0.0573 | — |
| İY KG | yetersiz_ornek | Hayır | 82 | nesine | 0.4958 | 0.3066 | 0.0624 | — |
| İY/MS | deneysel | Hayır | 188 | meta | 2.0063 | 0.8375 | 0.0471 | — |
| İY/MS | deneysel | Hayır | 188 | motor | 2.0068 | 0.8374 | 0.0523 | — |
| İY/MS | deneysel | Hayır | 188 | nesine | 2.0283 | 0.8420 | 0.0628 | — |

## İlk Motor ve piyasa motoru (yalnız ortak maçlar)

| Pazar | Maç | İlk log-loss | Temel log-loss | İlk Brier | Temel Brier |
|---|---:|---:|---:|---:|---:|
| 1.5 | 97 | 0.5908 | 0.5597 | 0.3953 | 0.3736 |
| 2.5 | 187 | 0.7215 | 0.6758 | 0.5206 | 0.4819 |
| 2.5 & KG | 184 | 1.2472 | 1.1877 | 0.6749 | 0.6480 |
| 2Y | 191 | 1.0585 | 1.0472 | 0.6429 | 0.6340 |
| 2Y KG | 170 | 0.5760 | 0.5693 | 0.3873 | 0.3821 |
| 3.5 | 178 | 0.6969 | 0.6632 | 0.4968 | 0.4715 |
| 4.5 | 70 | 0.7019 | 0.6611 | 0.4871 | 0.4620 |
| KG | 188 | 0.6792 | 0.6594 | 0.4855 | 0.4669 |
| MS | 186 | 1.0207 | 1.0005 | 0.6135 | 0.6010 |
| MS & 2.5 | 171 | 1.6509 | 1.6113 | 0.7818 | 0.7663 |
| İY | 155 | 1.0482 | 1.0381 | 0.6351 | 0.6277 |
| İY 1.5 | 178 | 0.6968 | 0.6764 | 0.5007 | 0.4838 |
| İY KG | 123 | 0.5794 | 0.5686 | 0.3880 | 0.3789 |
| İY/MS | 155 | 2.0184 | 1.9997 | 0.8437 | 0.8337 |

## İlk Motor, Kapanış ve Nesine (aynı üçlü örnek)

Yalnız sonuçlanmış ve tahmin dondurulurken kaynak zamanı doğrulanmış maçlar. Kapanış, o anda kayıtlı piyasa-temelli motordur; daha sonra oluşan kapanış fiyatı değildir. Nesine, aynı satırdaki marjı çıkarılmış olasılıktır. Sıra: İlk / Kapanış / Nesine. Daha düşük kayıp ve Brier daha iyi. Bu tablo kârlılık veya kaynak bağımsızlığı kanıtı değildir.

| Pazar | Ortak/taze | İlk doğru | Kapanış doğru | Nesine doğru | Log-loss (İ/K/N) | Brier (İ/K/N) |
|---|---:|---:|---:|---:|---:|---:|
| 1.5 | 97/153 | 71/97 | 72/97 | 72/97 | 0.5908 / 0.5597 / 0.5907 | 0.3953 / 0.3736 / 0.3916 |
| 2.5 | 187/328 | 104/187 | 117/187 | 118/187 | 0.7215 / 0.6758 / 0.6837 | 0.5206 / 0.4819 / 0.4869 |
| 2.5 & KG | 184/282 | 84/184 | 91/184 | 90/184 | 1.2472 / 1.1877 / 1.1967 | 0.6749 / 0.6480 / 0.6502 |
| 2Y | 191/357 | 88/191 | 84/191 | 84/191 | 1.0585 / 1.0472 / 1.0473 | 0.6429 / 0.6340 / 0.6339 |
| 2Y KG | 170/296 | 126/170 | 125/170 | 125/170 | 0.5760 / 0.5693 / 0.5674 | 0.3873 / 0.3821 / 0.3807 |
| 3.5 | 178/279 | 107/178 | 108/178 | 108/178 | 0.6969 / 0.6632 / 0.6758 | 0.4968 / 0.4715 / 0.4826 |
| 4.5 | 70/106 | 46/70 | 47/70 | 47/70 | 0.7019 / 0.6611 / 0.7572 | 0.4871 / 0.4620 / 0.5114 |
| Dep 1.5 | 0/247 | — | — | — | — | — |
| En Çok Gol Yarı | 0/278 | — | — | — | — | — |
| Ev 1.5 | 0/287 | — | — | — | — | — |
| Gol Aralığı | 0/284 | — | — | — | — | — |
| Hnd(+1) | 0/198 | — | — | — | — | — |
| Hnd(-1) | 0/262 | — | — | — | — | — |
| KG | 188/344 | 112/188 | 118/188 | 117/188 | 0.6792 / 0.6594 / 0.6574 | 0.4855 / 0.4669 / 0.4651 |
| MS | 186/347 | 99/186 | 92/186 | 92/186 | 1.0207 / 1.0005 / 1.0013 | 0.6135 / 0.6010 / 0.6022 |
| MS & 2.5 | 171/233 | 59/171 | 57/171 | 58/171 | 1.6509 / 1.6113 / 1.6114 | 0.7818 / 0.7663 / 0.7667 |
| MS & KG | 0/282 | — | — | — | — | — |
| İY | 155/188 | 69/155 | 71/155 | 71/155 | 1.0482 / 1.0381 / 1.0354 | 0.6351 / 0.6277 / 0.6262 |
| İY 1.5 | 178/300 | 97/178 | 104/178 | 105/178 | 0.6968 / 0.6764 / 0.6871 | 0.5007 / 0.4838 / 0.4933 |
| İY KG | 123/187 | 93/123 | 93/123 | 93/123 | 0.5794 / 0.5686 / 0.6278 | 0.3880 / 0.3789 / 0.4064 |
| İY/MS | 155/188 | 41/155 | 44/155 | 44/155 | 2.0184 / 1.9997 / 2.0210 | 0.8437 / 0.8337 / 0.8365 |

### Üçünün de en olası seçimine gerçek Nesine oranı olan ortak maçlar

| Pazar | Ortak maç | İlk doğru | Kapanış doğru | Nesine doğru |
|---|---:|---:|---:|---:|
| 1.5 | 97 | 71/97 | 72/97 | 72/97 |
| 2.5 | 187 | 104/187 | 117/187 | 118/187 |
| 2.5 & KG | 184 | 84/184 | 91/184 | 90/184 |
| 2Y | 191 | 88/191 | 84/191 | 84/191 |
| 2Y KG | 170 | 126/170 | 125/170 | 125/170 |
| 3.5 | 178 | 107/178 | 108/178 | 108/178 |
| 4.5 | 70 | 46/70 | 47/70 | 47/70 |
| KG | 188 | 112/188 | 118/188 | 117/188 |
| MS | 186 | 99/186 | 92/186 | 92/186 |
| MS & 2.5 | 171 | 59/171 | 57/171 | 58/171 |
| İY | 155 | 69/155 | 71/155 | 71/155 |
| İY 1.5 | 178 | 97/178 | 104/178 | 105/178 |
| İY KG | 123 | 93/123 | 93/123 | 93/123 |
| İY/MS | 155 | 41/155 | 44/155 | 44/155 |

## Meta modelin en olası sonucuna göre oran bantları

Alt sınır dahil. Bu tablo seçim veya getiri raporu değildir.

| Pazar | Durum | Pro dahil | Oran | Maç | İsabet | ECE |
|---|---|---|---|---:|---:|---:|
| 1.5 | deneysel | Hayır | 1–1.25 | 88 | 81.8% | 0.0730 |
| 1.5 | deneysel | Hayır | 1.25–1.3 | 3 | 100.0% | 0.3603 |
| 1.5 | deneysel | Hayır | 1.3–1.5 | 4 | 0.0% | 0.6034 |
| 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 43 | 69.8% | 0.0800 |
| 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 4 | 100.0% | 0.3537 |
| 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 10 | 40.0% | 0.1994 |
| 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 1 | 100.0% | 0.4486 |
| 2.5 | deneysel | Hayır | 1–1.25 | 53 | 60.4% | 0.1035 |
| 2.5 | deneysel | Hayır | 1.25–1.3 | 19 | 68.4% | 0.0412 |
| 2.5 | deneysel | Hayır | 1.3–1.5 | 160 | 54.4% | 0.0475 |
| 2.5 | deneysel | Hayır | 1.5–1.8 | 96 | 61.5% | 0.0881 |
| 2.5 & KG | deneysel | Hayır | 1.25–1.3 | 1 | 100.0% | 0.3775 |
| 2.5 & KG | deneysel | Hayır | 1.3–1.5 | 27 | 48.1% | 0.0956 |
| 2.5 & KG | deneysel | Hayır | 1.5–1.8 | 95 | 49.5% | 0.0519 |
| 2.5 & KG | deneysel | Hayır | 1.8–2.2 | 92 | 43.5% | 0.0209 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.3–1.5 | 3 | 33.3% | 0.2070 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.5–1.8 | 39 | 41.0% | 0.0831 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.8–2.2 | 22 | 31.8% | 0.1190 |
| 2.5 & KG | yetersiz_ornek | Hayır | 2.2–3 | 3 | 33.3% | 0.0410 |
| 2Y | deneysel | Hayır | 1–1.25 | 10 | 60.0% | 0.1935 |
| 2Y | deneysel | Hayır | 1.25–1.3 | 5 | 40.0% | 0.2713 |
| 2Y | deneysel | Hayır | 1.3–1.5 | 20 | 70.0% | 0.1945 |
| 2Y | deneysel | Hayır | 1.5–1.8 | 60 | 60.0% | 0.0939 |
| 2Y | deneysel | Hayır | 1.8–2.2 | 123 | 39.0% | 0.0264 |
| 2Y | deneysel | Hayır | 2.2–3 | 68 | 32.4% | 0.0449 |
| 2Y | yetersiz_ornek | Hayır | 1–1.25 | 5 | 80.0% | 0.3393 |
| 2Y | yetersiz_ornek | Hayır | 1.3–1.5 | 9 | 66.7% | 0.2679 |
| 2Y | yetersiz_ornek | Hayır | 1.5–1.8 | 10 | 40.0% | 0.1157 |
| 2Y | yetersiz_ornek | Hayır | 1.8–2.2 | 37 | 40.5% | 0.0678 |
| 2Y | yetersiz_ornek | Hayır | 2.2–3 | 10 | 30.0% | 0.0603 |
| 2Y KG | deneysel | Hayır | 1–1.25 | 205 | 75.6% | 0.0342 |
| 2Y KG | deneysel | Hayır | 1.25–1.3 | 21 | 57.1% | 0.0860 |
| 2Y KG | deneysel | Hayır | 1.3–1.5 | 16 | 56.2% | 0.0720 |
| 2Y KG | yetersiz_ornek | Hayır | 1–1.25 | 48 | 79.2% | 0.0688 |
| 2Y KG | yetersiz_ornek | Hayır | 1.25–1.3 | 3 | 66.7% | 0.0070 |
| 2Y KG | yetersiz_ornek | Hayır | 1.3–1.5 | 2 | 50.0% | 0.0644 |
| 2Y KG | yetersiz_ornek | Hayır | 1.5–1.8 | 1 | 100.0% | 0.4537 |
| 3.5 | deneysel | Hayır | 1–1.25 | 89 | 61.8% | 0.1165 |
| 3.5 | deneysel | Hayır | 1.25–1.3 | 30 | 70.0% | 0.0372 |
| 3.5 | deneysel | Hayır | 1.3–1.5 | 58 | 43.1% | 0.1765 |
| 3.5 | deneysel | Hayır | 1.5–1.8 | 30 | 63.3% | 0.1023 |
| 3.5 | yetersiz_ornek | Hayır | 1–1.25 | 16 | 87.5% | 0.1599 |
| 3.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 7 | 85.7% | 0.2039 |
| 3.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 44 | 72.7% | 0.1363 |
| 3.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 5 | 40.0% | 0.1301 |
| 4.5 | deneysel | Hayır | 1–1.25 | 19 | 63.2% | 0.1127 |
| 4.5 | yetersiz_ornek | Hayır | 1–1.25 | 73 | 69.9% | 0.0655 |
| 4.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 6 | 83.3% | 0.1889 |
| 4.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 8 | 62.5% | 0.1020 |
| Dep 1.5 | deneysel | Hayır | 1–1.25 | 62 | 77.4% | 0.0666 |
| Dep 1.5 | deneysel | Hayır | 1.25–1.3 | 27 | 59.3% | 0.0578 |
| Dep 1.5 | deneysel | Hayır | 1.3–1.5 | 66 | 48.5% | 0.1008 |
| Dep 1.5 | deneysel | Hayır | 1.5–1.8 | 30 | 63.3% | 0.1147 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 14 | 78.6% | 0.0656 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 11 | 90.9% | 0.2598 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 24 | 50.0% | 0.0899 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 13 | 46.2% | 0.0641 |
| En Çok Gol Yarı | deneysel | Hayır | 1.5–1.8 | 62 | 54.8% | 0.0860 |
| En Çok Gol Yarı | deneysel | Hayır | 1.8–2.2 | 150 | 44.0% | 0.0095 |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 1.5–1.8 | 22 | 45.5% | 0.0083 |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 1.8–2.2 | 44 | 43.2% | 0.0230 |
| Ev 1.5 | deneysel | Hayır | 1–1.25 | 45 | 73.3% | 0.0217 |
| Ev 1.5 | deneysel | Hayır | 1.25–1.3 | 23 | 56.5% | 0.0836 |
| Ev 1.5 | deneysel | Hayır | 1.3–1.5 | 98 | 65.3% | 0.1445 |
| Ev 1.5 | deneysel | Hayır | 1.5–1.8 | 67 | 52.2% | 0.0033 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 12 | 83.3% | 0.1650 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 7 | 85.7% | 0.2162 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 20 | 70.0% | 0.1022 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 15 | 53.3% | 0.0085 |
| Gol Aralığı | deneysel | Hayır | 1.5–1.8 | 120 | 40.0% | 0.0693 |
| Gol Aralığı | deneysel | Hayır | 1.8–2.2 | 91 | 40.7% | 0.0274 |
| Gol Aralığı | deneysel | Hayır | 2.2–3 | 5 | 20.0% | 0.1584 |
| Gol Aralığı | yetersiz_ornek | Hayır | 1.5–1.8 | 28 | 53.6% | 0.0679 |
| Gol Aralığı | yetersiz_ornek | Hayır | 1.8–2.2 | 33 | 36.4% | 0.0724 |
| Gol Aralığı | yetersiz_ornek | Hayır | 2.2–3 | 7 | 28.6% | 0.0711 |
| Hnd(+1) | deneysel | Hayır | 1–1.25 | 63 | 68.3% | 0.0715 |
| Hnd(+1) | deneysel | Hayır | 1.25–1.3 | 19 | 63.2% | 0.0611 |
| Hnd(+1) | deneysel | Hayır | 1.3–1.5 | 34 | 58.8% | 0.0293 |
| Hnd(+1) | deneysel | Hayır | 1.5–1.8 | 20 | 55.0% | 0.0804 |
| Hnd(+1) | deneysel | Hayır | 1.8–2.2 | 9 | 44.4% | 0.2397 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1–1.25 | 12 | 66.7% | 0.1814 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.25–1.3 | 3 | 100.0% | 0.3633 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.3–1.5 | 14 | 64.3% | 0.2180 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.5–1.8 | 17 | 58.8% | 0.1101 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.8–2.2 | 7 | 42.9% | 0.1310 |
| Hnd(-1) | deneysel | Hayır | 1–1.25 | 32 | 68.8% | 0.1533 |
| Hnd(-1) | deneysel | Hayır | 1.25–1.3 | 18 | 77.8% | 0.1439 |
| Hnd(-1) | deneysel | Hayır | 1.3–1.5 | 52 | 55.8% | 0.0217 |
| Hnd(-1) | deneysel | Hayır | 1.5–1.8 | 62 | 43.5% | 0.0473 |
| Hnd(-1) | deneysel | Hayır | 1.8–2.2 | 25 | 48.0% | 0.1603 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1–1.25 | 14 | 71.4% | 0.0127 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.25–1.3 | 7 | 100.0% | 0.3721 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.3–1.5 | 19 | 57.9% | 0.0956 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.5–1.8 | 20 | 40.0% | 0.1190 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.8–2.2 | 13 | 38.5% | 0.0534 |
| KG | deneysel | Hayır | 1–1.25 | 23 | 60.9% | 0.1719 |
| KG | deneysel | Hayır | 1.25–1.3 | 19 | 68.4% | 0.0513 |
| KG | deneysel | Hayır | 1.3–1.5 | 138 | 58.0% | 0.0362 |
| KG | deneysel | Hayır | 1.5–1.8 | 88 | 61.4% | 0.0868 |
| KG | yetersiz_ornek | Hayır | 1–1.25 | 8 | 62.5% | 0.0826 |
| KG | yetersiz_ornek | Hayır | 1.25–1.3 | 4 | 75.0% | 0.1326 |
| KG | yetersiz_ornek | Hayır | 1.3–1.5 | 39 | 59.0% | 0.0569 |
| KG | yetersiz_ornek | Hayır | 1.5–1.8 | 25 | 60.0% | 0.0776 |
| MS | deneysel | Hayır | 1–1.25 | 36 | 72.2% | 0.0311 |
| MS | deneysel | Hayır | 1.25–1.3 | 9 | 55.6% | 0.0897 |
| MS | deneysel | Hayır | 1.3–1.5 | 51 | 54.9% | 0.0387 |
| MS | deneysel | Hayır | 1.5–1.8 | 76 | 51.3% | 0.0673 |
| MS | deneysel | Hayır | 1.8–2.2 | 84 | 38.1% | 0.0384 |
| MS | deneysel | Hayır | 2.2–3 | 12 | 25.0% | 0.1116 |
| MS | deneysel | Evet | 1–1.25 | 8 | 75.0% | 0.2538 |
| MS | deneysel | Evet | 1.25–1.3 | 4 | 100.0% | 0.3516 |
| MS | deneysel | Evet | 1.3–1.5 | 6 | 66.7% | 0.2966 |
| MS | deneysel | Evet | 1.5–1.8 | 21 | 47.6% | 0.0965 |
| MS | deneysel | Evet | 1.8–2.2 | 34 | 44.1% | 0.0472 |
| MS | deneysel | Evet | 2.2–3 | 6 | 16.7% | 0.2099 |
| MS & 2.5 | deneysel | Hayır | 1.25–1.3 | 1 | 100.0% | 0.3592 |
| MS & 2.5 | deneysel | Hayır | 1.3–1.5 | 3 | 66.7% | 0.4898 |
| MS & 2.5 | deneysel | Hayır | 1.5–1.8 | 14 | 50.0% | 0.1213 |
| MS & 2.5 | deneysel | Hayır | 1.8–2.2 | 24 | 54.2% | 0.1329 |
| MS & 2.5 | deneysel | Hayır | 2.2–3 | 66 | 31.8% | 0.0850 |
| MS & 2.5 | deneysel | Hayır | 3–5 | 39 | 23.1% | 0.0118 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1–1.25 | 5 | 40.0% | 0.3094 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 1 | 100.0% | 0.3408 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 5 | 80.0% | 0.4671 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 9 | 44.4% | 0.2534 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1.8–2.2 | 13 | 23.1% | 0.1769 |
| MS & 2.5 | yetersiz_ornek | Hayır | 2.2–3 | 42 | 21.4% | 0.1055 |
| MS & 2.5 | yetersiz_ornek | Hayır | 3–5 | 11 | 18.2% | 0.0622 |
| MS & KG | deneysel | Hayır | 1–1.25 | 1 | 100.0% | 0.3212 |
| MS & KG | deneysel | Hayır | 1.3–1.5 | 2 | 50.0% | 0.5406 |
| MS & KG | deneysel | Hayır | 1.5–1.8 | 7 | 42.9% | 0.0551 |
| MS & KG | deneysel | Hayır | 1.8–2.2 | 18 | 33.3% | 0.1548 |
| MS & KG | deneysel | Hayır | 2.2–3 | 87 | 27.6% | 0.0314 |
| MS & KG | deneysel | Hayır | 3–5 | 100 | 28.0% | 0.0476 |
| MS & KG | yetersiz_ornek | Hayır | 1.3–1.5 | 3 | 33.3% | 0.2078 |
| MS & KG | yetersiz_ornek | Hayır | 1.5–1.8 | 4 | 50.0% | 0.0299 |
| MS & KG | yetersiz_ornek | Hayır | 1.8–2.2 | 4 | 50.0% | 0.3295 |
| MS & KG | yetersiz_ornek | Hayır | 2.2–3 | 11 | 27.3% | 0.0753 |
| MS & KG | yetersiz_ornek | Hayır | 3–5 | 22 | 22.7% | 0.0206 |
| MS & KG | yetersiz_ornek | Hayır | 5–10 | 11 | 18.2% | 0.1278 |
| MS & KG | yetersiz_ornek | Hayır | 10+ | 12 | 58.3% | 0.2534 |
| İY | deneysel | Hayır | 1.3–1.5 | 5 | 80.0% | 0.2177 |
| İY | deneysel | Hayır | 1.5–1.8 | 37 | 56.8% | 0.1209 |
| İY | deneysel | Hayır | 1.8–2.2 | 131 | 38.2% | 0.0326 |
| İY | deneysel | Hayır | 2.2–3 | 15 | 46.7% | 0.0949 |
| İY 1.5 | deneysel | Hayır | 1–1.25 | 54 | 63.0% | 0.0624 |
| İY 1.5 | deneysel | Hayır | 1.25–1.3 | 31 | 58.1% | 0.0746 |
| İY 1.5 | deneysel | Hayır | 1.3–1.5 | 121 | 58.7% | 0.0559 |
| İY 1.5 | deneysel | Hayır | 1.5–1.8 | 39 | 66.7% | 0.1400 |
| İY 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 11 | 45.5% | 0.2332 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 6 | 100.0% | 0.3477 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 32 | 71.9% | 0.2217 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 6 | 50.0% | 0.0304 |
| İY KG | deneysel | Hayır | 1–1.25 | 105 | 73.3% | 0.0548 |
| İY KG | yetersiz_ornek | Hayır | 1–1.25 | 80 | 82.5% | 0.0623 |
| İY KG | yetersiz_ornek | Hayır | 1.25–1.3 | 1 | 0.0% | 0.6524 |
| İY KG | yetersiz_ornek | Hayır | 1.3–1.5 | 1 | 100.0% | 0.3625 |
| İY/MS | deneysel | Hayır | 1.3–1.5 | 3 | 33.3% | 0.2386 |
| İY/MS | deneysel | Hayır | 1.5–1.8 | 19 | 52.6% | 0.0903 |
| İY/MS | deneysel | Hayır | 1.8–2.2 | 30 | 26.7% | 0.1175 |
| İY/MS | deneysel | Hayır | 2.2–3 | 80 | 30.0% | 0.0765 |
| İY/MS | deneysel | Hayır | 3–5 | 56 | 17.9% | 0.0812 |

## Gerçek Nesine oranı olan seçimler: doğru, yanlış ve kapsama

Her motorun en olası sonucu alınır; bu sonucun gerçek oranı yoksa alternatif seçilmez. İlk ve Pro karşılaştırmaları, her iki tahmin de mevcut ve her iki tercihin gerçek fiyatı varken aynı maçlarda yapılır. Kapsama, ilgili sonuçlanmış gruptaki paydır. Bu tablo onay veya getiri değildir.

| Pazar | Motor | Maç | Doğru | Yanlış | İsabet | Kapsama |
|---|---|---:|---:|---:|---:|---:|
| 1.5 | Meta | 153 | 114 | 39 | 74.5% | 100.0% |
| 1.5 | Temel motor | 153 | 114 | 39 | 74.5% | 100.0% |
| 1.5 | Nesine | 153 | 114 | 39 | 74.5% | 100.0% |
| 1.5 | İlk Motor | 97 | 71 | 26 | 73.2% | 100.0% |
| 1.5 | Temel motor (aynı maçlar) | 97 | 72 | 25 | 74.2% | 100.0% |
| 2.5 | Meta | 328 | 191 | 137 | 58.2% | 100.0% |
| 2.5 | Temel motor | 328 | 191 | 137 | 58.2% | 100.0% |
| 2.5 | Nesine | 328 | 191 | 137 | 58.2% | 100.0% |
| 2.5 | İlk Motor | 187 | 104 | 83 | 55.6% | 100.0% |
| 2.5 | Temel motor (aynı maçlar) | 187 | 117 | 70 | 62.6% | 100.0% |
| 2.5 & KG | Meta | 282 | 126 | 156 | 44.7% | 100.0% |
| 2.5 & KG | Temel motor | 282 | 126 | 156 | 44.7% | 100.0% |
| 2.5 & KG | Nesine | 282 | 125 | 157 | 44.3% | 100.0% |
| 2.5 & KG | İlk Motor | 184 | 84 | 100 | 45.7% | 100.0% |
| 2.5 & KG | Temel motor (aynı maçlar) | 184 | 91 | 93 | 49.5% | 100.0% |
| 2Y | Meta | 357 | 160 | 197 | 44.8% | 100.0% |
| 2Y | Temel motor | 357 | 160 | 197 | 44.8% | 100.0% |
| 2Y | Nesine | 357 | 162 | 195 | 45.4% | 100.0% |
| 2Y | İlk Motor | 191 | 88 | 103 | 46.1% | 100.0% |
| 2Y | Temel motor (aynı maçlar) | 191 | 84 | 107 | 44.0% | 100.0% |
| 2Y KG | Meta | 296 | 218 | 78 | 73.6% | 100.0% |
| 2Y KG | Temel motor | 296 | 218 | 78 | 73.6% | 100.0% |
| 2Y KG | Nesine | 296 | 218 | 78 | 73.6% | 100.0% |
| 2Y KG | İlk Motor | 170 | 126 | 44 | 74.1% | 100.0% |
| 2Y KG | Temel motor (aynı maçlar) | 170 | 125 | 45 | 73.5% | 100.0% |
| 3.5 | Meta | 279 | 174 | 105 | 62.4% | 100.0% |
| 3.5 | Temel motor | 279 | 174 | 105 | 62.4% | 100.0% |
| 3.5 | Nesine | 279 | 173 | 106 | 62.0% | 100.0% |
| 3.5 | İlk Motor | 178 | 107 | 71 | 60.1% | 100.0% |
| 3.5 | Temel motor (aynı maçlar) | 178 | 108 | 70 | 60.7% | 100.0% |
| 4.5 | Meta | 106 | 73 | 33 | 68.9% | 100.0% |
| 4.5 | Temel motor | 106 | 73 | 33 | 68.9% | 100.0% |
| 4.5 | Nesine | 106 | 73 | 33 | 68.9% | 100.0% |
| 4.5 | İlk Motor | 70 | 46 | 24 | 65.7% | 100.0% |
| 4.5 | Temel motor (aynı maçlar) | 70 | 47 | 23 | 67.1% | 100.0% |
| Dep 1.5 | Meta | 247 | 154 | 93 | 62.3% | 100.0% |
| Dep 1.5 | Temel motor | 247 | 154 | 93 | 62.3% | 100.0% |
| Dep 1.5 | Nesine | 247 | 149 | 98 | 60.3% | 100.0% |
| En Çok Gol Yarı | Meta | 278 | 129 | 149 | 46.4% | 100.0% |
| En Çok Gol Yarı | Temel motor | 278 | 129 | 149 | 46.4% | 100.0% |
| En Çok Gol Yarı | Nesine | 278 | 129 | 149 | 46.4% | 100.0% |
| Ev 1.5 | Meta | 287 | 183 | 104 | 63.8% | 100.0% |
| Ev 1.5 | Temel motor | 287 | 183 | 104 | 63.8% | 100.0% |
| Ev 1.5 | Nesine | 287 | 181 | 106 | 63.1% | 100.0% |
| Gol Aralığı | Meta | 284 | 115 | 169 | 40.5% | 100.0% |
| Gol Aralığı | Temel motor | 284 | 115 | 169 | 40.5% | 100.0% |
| Gol Aralığı | Nesine | 284 | 115 | 169 | 40.5% | 100.0% |
| Hnd(+1) | Meta | 198 | 123 | 75 | 62.1% | 100.0% |
| Hnd(+1) | Temel motor | 198 | 123 | 75 | 62.1% | 100.0% |
| Hnd(+1) | Nesine | 198 | 124 | 74 | 62.6% | 100.0% |
| Hnd(-1) | Meta | 262 | 145 | 117 | 55.3% | 100.0% |
| Hnd(-1) | Temel motor | 262 | 145 | 117 | 55.3% | 100.0% |
| Hnd(-1) | Nesine | 262 | 147 | 115 | 56.1% | 100.0% |
| KG | Meta | 344 | 207 | 137 | 60.2% | 100.0% |
| KG | Temel motor | 344 | 207 | 137 | 60.2% | 100.0% |
| KG | Nesine | 344 | 201 | 143 | 58.4% | 100.0% |
| KG | İlk Motor | 188 | 112 | 76 | 59.6% | 100.0% |
| KG | Temel motor (aynı maçlar) | 188 | 118 | 70 | 62.8% | 100.0% |
| MS | Meta | 347 | 173 | 174 | 49.9% | 100.0% |
| MS | Temel motor | 347 | 174 | 173 | 50.1% | 100.0% |
| MS | Nesine | 347 | 174 | 173 | 50.1% | 100.0% |
| MS | İlk Motor | 186 | 99 | 87 | 53.2% | 100.0% |
| MS | Temel motor (aynı maçlar) | 186 | 92 | 94 | 49.5% | 100.0% |
| MS | Pro | 79 | 43 | 36 | 54.4% | 100.0% |
| MS | Temel motor (Pro ile aynı maçlar) | 79 | 41 | 38 | 51.9% | 100.0% |
| MS & 2.5 | Meta | 233 | 78 | 155 | 33.5% | 100.0% |
| MS & 2.5 | Temel motor | 233 | 78 | 155 | 33.5% | 100.0% |
| MS & 2.5 | Nesine | 233 | 79 | 154 | 33.9% | 100.0% |
| MS & 2.5 | İlk Motor | 171 | 59 | 112 | 34.5% | 100.0% |
| MS & 2.5 | Temel motor (aynı maçlar) | 171 | 57 | 114 | 33.3% | 100.0% |
| MS & KG | Meta | 282 | 85 | 197 | 30.1% | 100.0% |
| MS & KG | Temel motor | 282 | 85 | 197 | 30.1% | 100.0% |
| MS & KG | Nesine | 282 | 77 | 205 | 27.3% | 100.0% |
| İY | Meta | 188 | 82 | 106 | 43.6% | 100.0% |
| İY | Temel motor | 188 | 82 | 106 | 43.6% | 100.0% |
| İY | Nesine | 188 | 83 | 105 | 44.1% | 100.0% |
| İY | İlk Motor | 155 | 69 | 86 | 44.5% | 100.0% |
| İY | Temel motor (aynı maçlar) | 155 | 71 | 84 | 45.8% | 100.0% |
| İY 1.5 | Meta | 300 | 186 | 114 | 62.0% | 100.0% |
| İY 1.5 | Temel motor | 300 | 186 | 114 | 62.0% | 100.0% |
| İY 1.5 | Nesine | 300 | 187 | 113 | 62.3% | 100.0% |
| İY 1.5 | İlk Motor | 178 | 97 | 81 | 54.5% | 100.0% |
| İY 1.5 | Temel motor (aynı maçlar) | 178 | 104 | 74 | 58.4% | 100.0% |
| İY KG | Meta | 187 | 144 | 43 | 77.0% | 100.0% |
| İY KG | Temel motor | 187 | 144 | 43 | 77.0% | 100.0% |
| İY KG | Nesine | 187 | 144 | 43 | 77.0% | 100.0% |
| İY KG | İlk Motor | 123 | 93 | 30 | 75.6% | 100.0% |
| İY KG | Temel motor (aynı maçlar) | 123 | 93 | 30 | 75.6% | 100.0% |
| İY/MS | Meta | 188 | 53 | 135 | 28.2% | 100.0% |
| İY/MS | Temel motor | 188 | 53 | 135 | 28.2% | 100.0% |
| İY/MS | Nesine | 188 | 53 | 135 | 28.2% | 100.0% |
| İY/MS | İlk Motor | 155 | 41 | 114 | 26.5% | 100.0% |
| İY/MS | Temel motor (aynı maçlar) | 155 | 44 | 111 | 28.4% | 100.0% |

## Üretim değerlendirmesi

Kalibrasyon ve olasılık kalitesine ek olarak, fiyatlı ortak örnekte isabet artmalı ve kapsama düşmemeli.

Hiçbir grup inceleme eşiğini geçmedi. Mevcut motorlar korunuyor.
