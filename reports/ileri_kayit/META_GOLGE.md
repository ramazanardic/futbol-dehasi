# Meta model · ileriye dönük denetim

meta-v1 · 22 pazar ailesi · 5384 tekil maç-pazar kaydı · 4180 sonuçlanan kayıt.

Yalnız maç öncesinde dondurulan ilk tahmin ölçülür. Araştırma çıktısıdır. Canlı seçimleri değiştirmez. Az örnekte motor aynen korunur.

## Aynı maçlarda karşılaştırma

Kayıp ve Brier için küçük değer daha iyi. ECE, en olası sonucun 10 bantlı kalibrasyon hatasıdır. Fark aralığı meta eksi referans için gün bazlı %95 bootstrap aralığıdır. 30 günden önce aralık verilmez. Çoklu karşılaştırmalar keşif amaçlıdır.

| Pazar | Durum | Pro dahil | Maç | Kaynak | Log-loss | Brier | ECE | Fark aralığı |
|---|---|---|---:|---|---:|---:|---:|---|
| 1.5 | deneysel | Hayır | 59 | meta | 0.4953 | 0.3154 | 0.0999 | — |
| 1.5 | deneysel | Hayır | 59 | motor | 0.4947 | 0.3149 | 0.0779 | — |
| 1.5 | deneysel | Hayır | 59 | nesine | 0.4884 | 0.3103 | 0.1285 | — |
| 1.5 | yetersiz_ornek | Hayır | 58 | meta | 0.6418 | 0.4456 | 0.0866 | — |
| 1.5 | yetersiz_ornek | Hayır | 58 | motor | 0.6418 | 0.4456 | 0.0866 | — |
| 1.5 | yetersiz_ornek | Hayır | 58 | nesine | 0.7044 | 0.4785 | 0.1314 | — |
| 2.5 | deneysel | Hayır | 257 | meta | 0.6992 | 0.5050 | 0.0666 | — |
| 2.5 | deneysel | Hayır | 257 | motor | 0.6993 | 0.5050 | 0.0666 | — |
| 2.5 | deneysel | Hayır | 257 | nesine | 0.7185 | 0.5193 | 0.1017 | — |
| 2.5 & KG | deneysel | Hayır | 149 | meta | 1.2490 | 0.6740 | 0.0293 | — |
| 2.5 & KG | deneysel | Hayır | 149 | motor | 1.2498 | 0.6741 | 0.0355 | — |
| 2.5 & KG | deneysel | Hayır | 149 | nesine | 1.2749 | 0.6827 | 0.0804 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 67 | meta | 1.2754 | 0.7128 | 0.0949 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 67 | motor | 1.2754 | 0.7128 | 0.0949 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 67 | nesine | 1.3053 | 0.7313 | 0.1487 | — |
| 2Y | deneysel | Hayır | 208 | meta | 1.0698 | 0.6450 | 0.0416 | — |
| 2Y | deneysel | Hayır | 208 | motor | 1.0702 | 0.6452 | 0.0362 | — |
| 2Y | deneysel | Hayır | 208 | nesine | 1.0809 | 0.6487 | 0.0392 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | meta | 1.0198 | 0.6113 | 0.0858 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | motor | 1.0198 | 0.6113 | 0.0858 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | nesine | 1.0163 | 0.6094 | 0.0500 | — |
| 2Y KG | deneysel | Hayır | 176 | meta | 0.5547 | 0.3683 | 0.0490 | — |
| 2Y KG | deneysel | Hayır | 176 | motor | 0.5548 | 0.3683 | 0.0495 | — |
| 2Y KG | deneysel | Hayır | 176 | nesine | 0.5565 | 0.3684 | 0.0447 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | meta | 0.5416 | 0.3560 | 0.0675 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | motor | 0.5416 | 0.3560 | 0.0675 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | nesine | 0.5401 | 0.3532 | 0.1114 | — |
| 3.5 | deneysel | Hayır | 141 | meta | 0.6832 | 0.4900 | 0.0844 | — |
| 3.5 | deneysel | Hayır | 141 | motor | 0.6829 | 0.4898 | 0.0838 | — |
| 3.5 | deneysel | Hayır | 141 | nesine | 0.7083 | 0.5101 | 0.1304 | — |
| 3.5 | yetersiz_ornek | Hayır | 72 | meta | 0.5744 | 0.3859 | 0.1296 | — |
| 3.5 | yetersiz_ornek | Hayır | 72 | motor | 0.5744 | 0.3859 | 0.1296 | — |
| 3.5 | yetersiz_ornek | Hayır | 72 | nesine | 0.5456 | 0.3630 | 0.1097 | — |
| 4.5 | yetersiz_ornek | Hayır | 79 | meta | 0.6308 | 0.4374 | 0.0972 | — |
| 4.5 | yetersiz_ornek | Hayır | 79 | motor | 0.6308 | 0.4374 | 0.0972 | — |
| 4.5 | yetersiz_ornek | Hayır | 79 | nesine | 0.6954 | 0.4733 | 0.1821 | — |
| Dep 1.5 | deneysel | Hayır | 129 | meta | 0.6559 | 0.4646 | 0.0498 | — |
| Dep 1.5 | deneysel | Hayır | 129 | motor | 0.6559 | 0.4646 | 0.0591 | — |
| Dep 1.5 | deneysel | Hayır | 129 | nesine | 0.6650 | 0.4735 | 0.1004 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 62 | meta | 0.6443 | 0.4520 | 0.0563 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 62 | motor | 0.6443 | 0.4520 | 0.0563 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 62 | nesine | 0.6493 | 0.4519 | 0.0924 | — |
| En Çok Gol Yarı | deneysel | Hayır | 146 | meta | 1.0882 | 0.6573 | 0.0238 | — |
| En Çok Gol Yarı | deneysel | Hayır | 146 | motor | 1.0882 | 0.6573 | 0.0236 | — |
| En Çok Gol Yarı | deneysel | Hayır | 146 | nesine | 1.0964 | 0.6618 | 0.0383 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 66 | meta | 1.0705 | 0.6481 | 0.0181 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 66 | motor | 1.0705 | 0.6481 | 0.0181 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 66 | nesine | 1.0716 | 0.6493 | 0.0309 | — |
| Ev 1.5 | deneysel | Hayır | 171 | meta | 0.6566 | 0.4647 | 0.1029 | — |
| Ev 1.5 | deneysel | Hayır | 171 | motor | 0.6565 | 0.4647 | 0.1028 | — |
| Ev 1.5 | deneysel | Hayır | 171 | nesine | 0.6559 | 0.4644 | 0.0458 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | meta | 0.6132 | 0.4214 | 0.1049 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | motor | 0.6132 | 0.4214 | 0.1049 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | nesine | 0.6065 | 0.4111 | 0.0899 | — |
| Gol Aralığı | deneysel | Hayır | 150 | meta | 1.2287 | 0.6824 | 0.0453 | — |
| Gol Aralığı | deneysel | Hayır | 150 | motor | 1.2288 | 0.6825 | 0.0466 | — |
| Gol Aralığı | deneysel | Hayır | 150 | nesine | 1.2357 | 0.6863 | 0.0779 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 68 | meta | 1.2827 | 0.6987 | 0.0222 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 68 | motor | 1.2827 | 0.6987 | 0.0222 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 68 | nesine | 1.3015 | 0.7050 | 0.0665 | — |
| Hnd(+1) | deneysel | Hayır | 99 | meta | 0.8886 | 0.5160 | 0.0630 | — |
| Hnd(+1) | deneysel | Hayır | 99 | motor | 0.8888 | 0.5162 | 0.0638 | — |
| Hnd(+1) | deneysel | Hayır | 99 | nesine | 0.9111 | 0.5273 | 0.0980 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 53 | meta | 0.9016 | 0.5254 | 0.1307 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 53 | motor | 0.9016 | 0.5254 | 0.1307 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 53 | nesine | 0.8968 | 0.5189 | 0.0608 | — |
| Hnd(-1) | deneysel | Hayır | 130 | meta | 1.0314 | 0.6165 | 0.0507 | — |
| Hnd(-1) | deneysel | Hayır | 130 | motor | 1.0317 | 0.6166 | 0.0507 | — |
| Hnd(-1) | deneysel | Hayır | 130 | nesine | 1.0651 | 0.6322 | 0.0919 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 73 | meta | 0.9331 | 0.5533 | 0.0552 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 73 | motor | 0.9331 | 0.5533 | 0.0552 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 73 | nesine | 0.9284 | 0.5502 | 0.0991 | — |
| KG | deneysel | Hayır | 196 | meta | 0.6767 | 0.4838 | 0.0249 | — |
| KG | deneysel | Hayır | 196 | motor | 0.6767 | 0.4838 | 0.0280 | — |
| KG | deneysel | Hayır | 196 | nesine | 0.6846 | 0.4909 | 0.0532 | — |
| KG | yetersiz_ornek | Hayır | 76 | meta | 0.6738 | 0.4809 | 0.0565 | — |
| KG | yetersiz_ornek | Hayır | 76 | motor | 0.6738 | 0.4809 | 0.0565 | — |
| KG | yetersiz_ornek | Hayır | 76 | nesine | 0.6879 | 0.4921 | 0.0710 | — |
| MS | deneysel | Hayır | 219 | meta | 1.0176 | 0.6148 | 0.0549 | — |
| MS | deneysel | Hayır | 219 | motor | 1.0175 | 0.6148 | 0.0554 | — |
| MS | deneysel | Hayır | 219 | nesine | 1.0369 | 0.6267 | 0.0960 | — |
| MS | deneysel | Evet | 53 | meta | 0.9905 | 0.5917 | 0.1066 | — |
| MS | deneysel | Evet | 53 | motor | 0.9917 | 0.5933 | 0.1402 | — |
| MS | deneysel | Evet | 53 | nesine | 0.9923 | 0.5917 | 0.1060 | — |
| MS | deneysel | Evet | 53 | pro | 0.9994 | 0.5976 | 0.1259 | — |
| MS & 2.5 | deneysel | Hayır | 89 | meta | 1.6336 | 0.7725 | 0.0905 | — |
| MS & 2.5 | deneysel | Hayır | 89 | motor | 1.6336 | 0.7725 | 0.0900 | — |
| MS & 2.5 | deneysel | Hayır | 89 | nesine | 1.6379 | 0.7727 | 0.0547 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 86 | meta | 1.6182 | 0.7795 | 0.1539 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 86 | motor | 1.6182 | 0.7795 | 0.1539 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 86 | nesine | 1.6357 | 0.7887 | 0.1382 | — |
| MS & KG | deneysel | Hayır | 149 | meta | 1.6287 | 0.7875 | 0.0293 | — |
| MS & KG | deneysel | Hayır | 149 | motor | 1.6282 | 0.7875 | 0.0300 | — |
| MS & KG | deneysel | Hayır | 149 | nesine | 1.6387 | 0.7919 | 0.0491 | — |
| MS & KG | yetersiz_ornek | Hayır | 67 | meta | 1.5759 | 0.7566 | 0.0206 | — |
| MS & KG | yetersiz_ornek | Hayır | 67 | motor | 1.5759 | 0.7566 | 0.0206 | — |
| MS & KG | yetersiz_ornek | Hayır | 67 | nesine | 1.9679 | 0.8603 | 0.0971 | — |
| İY | deneysel | Hayır | 136 | meta | 1.0265 | 0.6227 | 0.0485 | — |
| İY | deneysel | Hayır | 136 | motor | 1.0263 | 0.6226 | 0.0456 | — |
| İY | deneysel | Hayır | 136 | nesine | 1.0242 | 0.6225 | 0.0391 | — |
| İY 1.5 | deneysel | Hayır | 180 | meta | 0.6834 | 0.4896 | 0.0578 | — |
| İY 1.5 | deneysel | Hayır | 180 | motor | 0.6833 | 0.4895 | 0.0621 | — |
| İY 1.5 | deneysel | Hayır | 180 | nesine | 0.7010 | 0.5034 | 0.0604 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | meta | 0.6291 | 0.4365 | 0.1296 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | motor | 0.6291 | 0.4365 | 0.1296 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | nesine | 0.6346 | 0.4396 | 0.1799 | — |
| İY KG | deneysel | Hayır | 64 | meta | 0.5671 | 0.3787 | 0.0342 | — |
| İY KG | deneysel | Hayır | 64 | motor | 0.5670 | 0.3786 | 0.0330 | — |
| İY KG | deneysel | Hayır | 64 | nesine | 0.6322 | 0.4109 | 0.1442 | — |
| İY KG | yetersiz_ornek | Hayır | 82 | meta | 0.4815 | 0.3028 | 0.0573 | — |
| İY KG | yetersiz_ornek | Hayır | 82 | motor | 0.4815 | 0.3028 | 0.0573 | — |
| İY KG | yetersiz_ornek | Hayır | 82 | nesine | 0.4958 | 0.3066 | 0.0624 | — |
| İY/MS | deneysel | Hayır | 136 | meta | 2.0073 | 0.8417 | 0.0655 | — |
| İY/MS | deneysel | Hayır | 136 | motor | 2.0076 | 0.8416 | 0.0653 | — |
| İY/MS | deneysel | Hayır | 136 | nesine | 2.0300 | 0.8475 | 0.0739 | — |

## İlk Motor ve piyasa motoru (yalnız ortak maçlar)

| Pazar | Maç | İlk log-loss | Temel log-loss | İlk Brier | Temel Brier |
|---|---:|---:|---:|---:|---:|
| 1.5 | 72 | 0.6292 | 0.5881 | 0.4255 | 0.3982 |
| 2.5 | 135 | 0.7354 | 0.6791 | 0.5331 | 0.4854 |
| 2.5 & KG | 133 | 1.2642 | 1.1937 | 0.6813 | 0.6480 |
| 2Y | 136 | 1.0765 | 1.0636 | 0.6555 | 0.6460 |
| 2Y KG | 120 | 0.5813 | 0.5707 | 0.3914 | 0.3827 |
| 3.5 | 127 | 0.7050 | 0.6638 | 0.5013 | 0.4719 |
| 4.5 | 45 | 0.7533 | 0.7069 | 0.5258 | 0.5050 |
| KG | 136 | 0.6887 | 0.6643 | 0.4944 | 0.4717 |
| MS | 132 | 1.0178 | 1.0005 | 0.6121 | 0.6032 |
| MS & 2.5 | 121 | 1.6557 | 1.6060 | 0.7890 | 0.7699 |
| İY | 106 | 1.0184 | 1.0291 | 0.6165 | 0.6227 |
| İY 1.5 | 127 | 0.6940 | 0.6751 | 0.4968 | 0.4823 |
| İY KG | 85 | 0.5506 | 0.5409 | 0.3625 | 0.3547 |
| İY/MS | 106 | 1.9859 | 1.9781 | 0.8329 | 0.8324 |

## İlk Motor, Kapanış ve Nesine (aynı üçlü örnek)

Yalnız sonuçlanmış ve tahmin dondurulurken kaynak zamanı doğrulanmış maçlar. Kapanış, o anda kayıtlı piyasa-temelli motordur; daha sonra oluşan kapanış fiyatı değildir. Nesine, aynı satırdaki marjı çıkarılmış olasılıktır. Sıra: İlk / Kapanış / Nesine. Daha düşük kayıp ve Brier daha iyi. Bu tablo kârlılık veya kaynak bağımsızlığı kanıtı değildir.

| Pazar | Ortak/taze | İlk doğru | Kapanış doğru | Nesine doğru | Log-loss (İ/K/N) | Brier (İ/K/N) |
|---|---:|---:|---:|---:|---:|---:|
| 1.5 | 72/117 | 51/72 | 52/72 | 52/72 | 0.6292 / 0.5881 / 0.6357 | 0.4255 / 0.3982 / 0.4246 |
| 2.5 | 135/257 | 71/135 | 83/135 | 83/135 | 0.7354 / 0.6791 / 0.6864 | 0.5331 / 0.4854 / 0.4902 |
| 2.5 & KG | 133/216 | 58/133 | 65/133 | 64/133 | 1.2642 / 1.1937 / 1.2025 | 0.6813 / 0.6480 / 0.6485 |
| 2Y | 136/279 | 61/136 | 60/136 | 61/136 | 1.0765 / 1.0636 / 1.0679 | 0.6555 / 0.6460 / 0.6485 |
| 2Y KG | 120/230 | 89/120 | 89/120 | 89/120 | 0.5813 / 0.5707 / 0.5776 | 0.3914 / 0.3827 / 0.3858 |
| 3.5 | 127/213 | 77/127 | 76/127 | 76/127 | 0.7050 / 0.6638 / 0.6771 | 0.5013 / 0.4719 / 0.4832 |
| 4.5 | 45/79 | 28/45 | 28/45 | 28/45 | 0.7533 / 0.7069 / 0.8290 | 0.5258 / 0.5050 / 0.5717 |
| Dep 1.5 | 0/191 | — | — | — | — | — |
| En Çok Gol Yarı | 0/212 | — | — | — | — | — |
| Ev 1.5 | 0/225 | — | — | — | — | — |
| Gol Aralığı | 0/218 | — | — | — | — | — |
| Hnd(+1) | 0/152 | — | — | — | — | — |
| Hnd(-1) | 0/203 | — | — | — | — | — |
| KG | 136/272 | 78/136 | 82/136 | 80/136 | 0.6887 / 0.6643 / 0.6626 | 0.4944 / 0.4717 / 0.4705 |
| MS | 132/272 | 72/132 | 67/132 | 67/132 | 1.0178 / 1.0005 / 1.0043 | 0.6121 / 0.6032 / 0.6065 |
| MS & 2.5 | 121/175 | 39/121 | 40/121 | 41/121 | 1.6557 / 1.6060 / 1.6068 | 0.7890 / 0.7699 / 0.7717 |
| MS & KG | 0/216 | — | — | — | — | — |
| İY | 106/136 | 50/106 | 50/106 | 50/106 | 1.0184 / 1.0291 / 1.0263 | 0.6165 / 0.6227 / 0.6212 |
| İY 1.5 | 127/235 | 72/127 | 73/127 | 74/127 | 0.6940 / 0.6751 / 0.6873 | 0.4968 / 0.4823 / 0.4927 |
| İY KG | 85/146 | 66/85 | 66/85 | 66/85 | 0.5506 / 0.5409 / 0.5898 | 0.3625 / 0.3547 / 0.3764 |
| İY/MS | 106/136 | 30/106 | 31/106 | 31/106 | 1.9859 / 1.9781 / 1.9989 | 0.8329 / 0.8324 / 0.8357 |

### Üçünün de en olası seçimine gerçek Nesine oranı olan ortak maçlar

| Pazar | Ortak maç | İlk doğru | Kapanış doğru | Nesine doğru |
|---|---:|---:|---:|---:|
| 1.5 | 72 | 51/72 | 52/72 | 52/72 |
| 2.5 | 135 | 71/135 | 83/135 | 83/135 |
| 2.5 & KG | 133 | 58/133 | 65/133 | 64/133 |
| 2Y | 136 | 61/136 | 60/136 | 61/136 |
| 2Y KG | 120 | 89/120 | 89/120 | 89/120 |
| 3.5 | 127 | 77/127 | 76/127 | 76/127 |
| 4.5 | 45 | 28/45 | 28/45 | 28/45 |
| KG | 136 | 78/136 | 82/136 | 80/136 |
| MS | 132 | 72/132 | 67/132 | 67/132 |
| MS & 2.5 | 121 | 39/121 | 40/121 | 41/121 |
| İY | 106 | 50/106 | 50/106 | 50/106 |
| İY 1.5 | 127 | 72/127 | 73/127 | 74/127 |
| İY KG | 85 | 66/85 | 66/85 | 66/85 |
| İY/MS | 106 | 30/106 | 31/106 | 31/106 |

## Meta modelin en olası sonucuna göre oran bantları

Alt sınır dahil. Bu tablo seçim veya getiri raporu değildir.

| Pazar | Durum | Pro dahil | Oran | Maç | İsabet | ECE |
|---|---|---|---|---:|---:|---:|
| 1.5 | deneysel | Hayır | 1–1.25 | 53 | 83.0% | 0.0798 |
| 1.5 | deneysel | Hayır | 1.25–1.3 | 3 | 100.0% | 0.3603 |
| 1.5 | deneysel | Hayır | 1.3–1.5 | 3 | 0.0% | 0.5963 |
| 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 43 | 69.8% | 0.0800 |
| 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 4 | 100.0% | 0.3537 |
| 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 10 | 40.0% | 0.1994 |
| 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 1 | 100.0% | 0.4486 |
| 2.5 | deneysel | Hayır | 1–1.25 | 39 | 64.1% | 0.0715 |
| 2.5 | deneysel | Hayır | 1.25–1.3 | 15 | 60.0% | 0.0409 |
| 2.5 | deneysel | Hayır | 1.3–1.5 | 129 | 51.2% | 0.0774 |
| 2.5 | deneysel | Hayır | 1.5–1.8 | 74 | 60.8% | 0.0841 |
| 2.5 & KG | deneysel | Hayır | 1.25–1.3 | 1 | 100.0% | 0.3775 |
| 2.5 & KG | deneysel | Hayır | 1.3–1.5 | 17 | 52.9% | 0.0462 |
| 2.5 & KG | deneysel | Hayır | 1.5–1.8 | 69 | 47.8% | 0.0084 |
| 2.5 & KG | deneysel | Hayır | 1.8–2.2 | 62 | 35.5% | 0.0587 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.3–1.5 | 3 | 33.3% | 0.2070 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.5–1.8 | 39 | 41.0% | 0.0831 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.8–2.2 | 22 | 31.8% | 0.1190 |
| 2.5 & KG | yetersiz_ornek | Hayır | 2.2–3 | 3 | 33.3% | 0.0410 |
| 2Y | deneysel | Hayır | 1–1.25 | 8 | 50.0% | 0.3038 |
| 2Y | deneysel | Hayır | 1.25–1.3 | 4 | 50.0% | 0.1741 |
| 2Y | deneysel | Hayır | 1.3–1.5 | 16 | 68.8% | 0.1848 |
| 2Y | deneysel | Hayır | 1.5–1.8 | 45 | 53.3% | 0.0297 |
| 2Y | deneysel | Hayır | 1.8–2.2 | 95 | 37.9% | 0.0386 |
| 2Y | deneysel | Hayır | 2.2–3 | 40 | 32.5% | 0.0409 |
| 2Y | yetersiz_ornek | Hayır | 1–1.25 | 5 | 80.0% | 0.3393 |
| 2Y | yetersiz_ornek | Hayır | 1.3–1.5 | 9 | 66.7% | 0.2679 |
| 2Y | yetersiz_ornek | Hayır | 1.5–1.8 | 10 | 40.0% | 0.1157 |
| 2Y | yetersiz_ornek | Hayır | 1.8–2.2 | 37 | 40.5% | 0.0678 |
| 2Y | yetersiz_ornek | Hayır | 2.2–3 | 10 | 30.0% | 0.0603 |
| 2Y KG | deneysel | Hayır | 1–1.25 | 156 | 77.6% | 0.0550 |
| 2Y KG | deneysel | Hayır | 1.25–1.3 | 10 | 60.0% | 0.0581 |
| 2Y KG | deneysel | Hayır | 1.3–1.5 | 10 | 60.0% | 0.0628 |
| 2Y KG | yetersiz_ornek | Hayır | 1–1.25 | 48 | 79.2% | 0.0688 |
| 2Y KG | yetersiz_ornek | Hayır | 1.25–1.3 | 3 | 66.7% | 0.0070 |
| 2Y KG | yetersiz_ornek | Hayır | 1.3–1.5 | 2 | 50.0% | 0.0644 |
| 2Y KG | yetersiz_ornek | Hayır | 1.5–1.8 | 1 | 100.0% | 0.4537 |
| 3.5 | deneysel | Hayır | 1–1.25 | 61 | 62.3% | 0.1032 |
| 3.5 | deneysel | Hayır | 1.25–1.3 | 23 | 69.6% | 0.0329 |
| 3.5 | deneysel | Hayır | 1.3–1.5 | 40 | 45.0% | 0.1590 |
| 3.5 | deneysel | Hayır | 1.5–1.8 | 17 | 52.9% | 0.0004 |
| 3.5 | yetersiz_ornek | Hayır | 1–1.25 | 16 | 87.5% | 0.1599 |
| 3.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 7 | 85.7% | 0.2039 |
| 3.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 44 | 72.7% | 0.1363 |
| 3.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 5 | 40.0% | 0.1301 |
| 4.5 | yetersiz_ornek | Hayır | 1–1.25 | 65 | 67.7% | 0.0882 |
| 4.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 6 | 83.3% | 0.1889 |
| 4.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 8 | 62.5% | 0.1020 |
| Dep 1.5 | deneysel | Hayır | 1–1.25 | 46 | 73.9% | 0.0330 |
| Dep 1.5 | deneysel | Hayır | 1.25–1.3 | 18 | 61.1% | 0.0401 |
| Dep 1.5 | deneysel | Hayır | 1.3–1.5 | 45 | 46.7% | 0.1196 |
| Dep 1.5 | deneysel | Hayır | 1.5–1.8 | 20 | 65.0% | 0.1328 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 14 | 78.6% | 0.0656 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 11 | 90.9% | 0.2598 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 24 | 50.0% | 0.0899 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 13 | 46.2% | 0.0641 |
| En Çok Gol Yarı | deneysel | Hayır | 1.5–1.8 | 46 | 50.0% | 0.0392 |
| En Çok Gol Yarı | deneysel | Hayır | 1.8–2.2 | 100 | 40.0% | 0.0527 |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 1.5–1.8 | 22 | 45.5% | 0.0083 |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 1.8–2.2 | 44 | 43.2% | 0.0230 |
| Ev 1.5 | deneysel | Hayır | 1–1.25 | 37 | 75.7% | 0.0778 |
| Ev 1.5 | deneysel | Hayır | 1.25–1.3 | 19 | 52.6% | 0.1233 |
| Ev 1.5 | deneysel | Hayır | 1.3–1.5 | 67 | 64.2% | 0.2201 |
| Ev 1.5 | deneysel | Hayır | 1.5–1.8 | 48 | 56.2% | 0.0360 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 12 | 83.3% | 0.1650 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 7 | 85.7% | 0.2162 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 20 | 70.0% | 0.1022 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 15 | 53.3% | 0.0085 |
| Gol Aralığı | deneysel | Hayır | 1.5–1.8 | 88 | 40.9% | 0.0595 |
| Gol Aralığı | deneysel | Hayır | 1.8–2.2 | 58 | 41.4% | 0.0293 |
| Gol Aralığı | deneysel | Hayır | 2.2–3 | 4 | 25.0% | 0.1088 |
| Gol Aralığı | yetersiz_ornek | Hayır | 1.5–1.8 | 28 | 53.6% | 0.0679 |
| Gol Aralığı | yetersiz_ornek | Hayır | 1.8–2.2 | 33 | 36.4% | 0.0724 |
| Gol Aralığı | yetersiz_ornek | Hayır | 2.2–3 | 7 | 28.6% | 0.0711 |
| Hnd(+1) | deneysel | Hayır | 1–1.25 | 43 | 72.1% | 0.0977 |
| Hnd(+1) | deneysel | Hayır | 1.25–1.3 | 13 | 61.5% | 0.0786 |
| Hnd(+1) | deneysel | Hayır | 1.3–1.5 | 20 | 60.0% | 0.1101 |
| Hnd(+1) | deneysel | Hayır | 1.5–1.8 | 16 | 56.2% | 0.0977 |
| Hnd(+1) | deneysel | Hayır | 1.8–2.2 | 7 | 42.9% | 0.3313 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1–1.25 | 12 | 66.7% | 0.1814 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.25–1.3 | 3 | 100.0% | 0.3633 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.3–1.5 | 14 | 64.3% | 0.2180 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.5–1.8 | 17 | 58.8% | 0.1101 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.8–2.2 | 7 | 42.9% | 0.1310 |
| Hnd(-1) | deneysel | Hayır | 1–1.25 | 20 | 55.0% | 0.2208 |
| Hnd(-1) | deneysel | Hayır | 1.25–1.3 | 13 | 76.9% | 0.1350 |
| Hnd(-1) | deneysel | Hayır | 1.3–1.5 | 36 | 50.0% | 0.0690 |
| Hnd(-1) | deneysel | Hayır | 1.5–1.8 | 43 | 44.2% | 0.0722 |
| Hnd(-1) | deneysel | Hayır | 1.8–2.2 | 18 | 50.0% | 0.0967 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1–1.25 | 14 | 71.4% | 0.0127 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.25–1.3 | 7 | 100.0% | 0.3721 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.3–1.5 | 19 | 57.9% | 0.0956 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.5–1.8 | 20 | 40.0% | 0.1190 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.8–2.2 | 13 | 38.5% | 0.0534 |
| KG | deneysel | Hayır | 1–1.25 | 13 | 61.5% | 0.1543 |
| KG | deneysel | Hayır | 1.25–1.3 | 16 | 62.5% | 0.0050 |
| KG | deneysel | Hayır | 1.3–1.5 | 103 | 57.3% | 0.0232 |
| KG | deneysel | Hayır | 1.5–1.8 | 64 | 60.9% | 0.0810 |
| KG | yetersiz_ornek | Hayır | 1–1.25 | 8 | 62.5% | 0.0826 |
| KG | yetersiz_ornek | Hayır | 1.25–1.3 | 4 | 75.0% | 0.1326 |
| KG | yetersiz_ornek | Hayır | 1.3–1.5 | 39 | 59.0% | 0.0569 |
| KG | yetersiz_ornek | Hayır | 1.5–1.8 | 25 | 60.0% | 0.0776 |
| MS | deneysel | Hayır | 1–1.25 | 29 | 69.0% | 0.0363 |
| MS | deneysel | Hayır | 1.25–1.3 | 9 | 55.6% | 0.0897 |
| MS | deneysel | Hayır | 1.3–1.5 | 45 | 53.3% | 0.0537 |
| MS | deneysel | Hayır | 1.5–1.8 | 62 | 48.4% | 0.0912 |
| MS | deneysel | Hayır | 1.8–2.2 | 65 | 33.8% | 0.0794 |
| MS | deneysel | Hayır | 2.2–3 | 9 | 22.2% | 0.1405 |
| MS | deneysel | Evet | 1–1.25 | 6 | 66.7% | 0.2329 |
| MS | deneysel | Evet | 1.25–1.3 | 2 | 100.0% | 0.3474 |
| MS | deneysel | Evet | 1.3–1.5 | 3 | 66.7% | 0.5035 |
| MS | deneysel | Evet | 1.5–1.8 | 17 | 52.9% | 0.0637 |
| MS | deneysel | Evet | 1.8–2.2 | 21 | 57.1% | 0.1579 |
| MS | deneysel | Evet | 2.2–3 | 4 | 25.0% | 0.1201 |
| MS & 2.5 | deneysel | Hayır | 1.3–1.5 | 3 | 66.7% | 0.4898 |
| MS & 2.5 | deneysel | Hayır | 1.5–1.8 | 7 | 42.9% | 0.0478 |
| MS & 2.5 | deneysel | Hayır | 1.8–2.2 | 16 | 50.0% | 0.0926 |
| MS & 2.5 | deneysel | Hayır | 2.2–3 | 41 | 34.1% | 0.1448 |
| MS & 2.5 | deneysel | Hayır | 3–5 | 22 | 22.7% | 0.0137 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1–1.25 | 5 | 40.0% | 0.3094 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 1 | 100.0% | 0.3408 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 5 | 80.0% | 0.4671 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 9 | 44.4% | 0.2534 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1.8–2.2 | 13 | 23.1% | 0.1769 |
| MS & 2.5 | yetersiz_ornek | Hayır | 2.2–3 | 42 | 21.4% | 0.1055 |
| MS & 2.5 | yetersiz_ornek | Hayır | 3–5 | 11 | 18.2% | 0.0622 |
| MS & KG | deneysel | Hayır | 1.3–1.5 | 1 | 0.0% | 0.5533 |
| MS & KG | deneysel | Hayır | 1.5–1.8 | 6 | 50.0% | 0.0203 |
| MS & KG | deneysel | Hayır | 1.8–2.2 | 13 | 30.8% | 0.1621 |
| MS & KG | deneysel | Hayır | 2.2–3 | 63 | 25.4% | 0.0572 |
| MS & KG | deneysel | Hayır | 3–5 | 66 | 25.8% | 0.0261 |
| MS & KG | yetersiz_ornek | Hayır | 1.3–1.5 | 3 | 33.3% | 0.2078 |
| MS & KG | yetersiz_ornek | Hayır | 1.5–1.8 | 4 | 50.0% | 0.0299 |
| MS & KG | yetersiz_ornek | Hayır | 1.8–2.2 | 4 | 50.0% | 0.3295 |
| MS & KG | yetersiz_ornek | Hayır | 2.2–3 | 11 | 27.3% | 0.0753 |
| MS & KG | yetersiz_ornek | Hayır | 3–5 | 22 | 22.7% | 0.0206 |
| MS & KG | yetersiz_ornek | Hayır | 5–10 | 11 | 18.2% | 0.1278 |
| MS & KG | yetersiz_ornek | Hayır | 10+ | 12 | 58.3% | 0.2534 |
| İY | deneysel | Hayır | 1.3–1.5 | 5 | 80.0% | 0.2177 |
| İY | deneysel | Hayır | 1.5–1.8 | 28 | 53.6% | 0.1141 |
| İY | deneysel | Hayır | 1.8–2.2 | 95 | 38.9% | 0.0236 |
| İY | deneysel | Hayır | 2.2–3 | 8 | 50.0% | 0.1248 |
| İY 1.5 | deneysel | Hayır | 1–1.25 | 38 | 55.3% | 0.1356 |
| İY 1.5 | deneysel | Hayır | 1.25–1.3 | 24 | 54.2% | 0.1151 |
| İY 1.5 | deneysel | Hayır | 1.3–1.5 | 94 | 61.7% | 0.0136 |
| İY 1.5 | deneysel | Hayır | 1.5–1.8 | 24 | 62.5% | 0.1012 |
| İY 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 11 | 45.5% | 0.2332 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 6 | 100.0% | 0.3477 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 32 | 71.9% | 0.2217 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 6 | 50.0% | 0.0304 |
| İY KG | deneysel | Hayır | 1–1.25 | 64 | 75.0% | 0.0342 |
| İY KG | yetersiz_ornek | Hayır | 1–1.25 | 80 | 82.5% | 0.0623 |
| İY KG | yetersiz_ornek | Hayır | 1.25–1.3 | 1 | 0.0% | 0.6524 |
| İY KG | yetersiz_ornek | Hayır | 1.3–1.5 | 1 | 100.0% | 0.3625 |
| İY/MS | deneysel | Hayır | 1.3–1.5 | 3 | 33.3% | 0.2386 |
| İY/MS | deneysel | Hayır | 1.5–1.8 | 14 | 42.9% | 0.2472 |
| İY/MS | deneysel | Hayır | 1.8–2.2 | 23 | 30.4% | 0.0826 |
| İY/MS | deneysel | Hayır | 2.2–3 | 60 | 25.0% | 0.0600 |
| İY/MS | deneysel | Hayır | 3–5 | 36 | 25.0% | 0.0261 |

## Gerçek Nesine oranı olan seçimler: doğru, yanlış ve kapsama

Her motorun en olası sonucu alınır; bu sonucun gerçek oranı yoksa alternatif seçilmez. İlk ve Pro karşılaştırmaları, her iki tahmin de mevcut ve her iki tercihin gerçek fiyatı varken aynı maçlarda yapılır. Kapsama, ilgili sonuçlanmış gruptaki paydır. Bu tablo onay veya getiri değildir.

| Pazar | Motor | Maç | Doğru | Yanlış | İsabet | Kapsama |
|---|---|---:|---:|---:|---:|---:|
| 1.5 | Meta | 117 | 86 | 31 | 73.5% | 100.0% |
| 1.5 | Temel motor | 117 | 86 | 31 | 73.5% | 100.0% |
| 1.5 | Nesine | 117 | 86 | 31 | 73.5% | 100.0% |
| 1.5 | İlk Motor | 72 | 51 | 21 | 70.8% | 100.0% |
| 1.5 | Temel motor (aynı maçlar) | 72 | 52 | 20 | 72.2% | 100.0% |
| 2.5 | Meta | 257 | 145 | 112 | 56.4% | 100.0% |
| 2.5 | Temel motor | 257 | 145 | 112 | 56.4% | 100.0% |
| 2.5 | Nesine | 257 | 144 | 113 | 56.0% | 100.0% |
| 2.5 | İlk Motor | 135 | 71 | 64 | 52.6% | 100.0% |
| 2.5 | Temel motor (aynı maçlar) | 135 | 83 | 52 | 61.5% | 100.0% |
| 2.5 & KG | Meta | 216 | 90 | 126 | 41.7% | 100.0% |
| 2.5 & KG | Temel motor | 216 | 90 | 126 | 41.7% | 100.0% |
| 2.5 & KG | Nesine | 216 | 89 | 127 | 41.2% | 100.0% |
| 2.5 & KG | İlk Motor | 133 | 58 | 75 | 43.6% | 100.0% |
| 2.5 & KG | Temel motor (aynı maçlar) | 133 | 65 | 68 | 48.9% | 100.0% |
| 2Y | Meta | 279 | 122 | 157 | 43.7% | 100.0% |
| 2Y | Temel motor | 279 | 122 | 157 | 43.7% | 100.0% |
| 2Y | Nesine | 279 | 125 | 154 | 44.8% | 100.0% |
| 2Y | İlk Motor | 136 | 61 | 75 | 44.9% | 100.0% |
| 2Y | Temel motor (aynı maçlar) | 136 | 60 | 76 | 44.1% | 100.0% |
| 2Y KG | Meta | 230 | 175 | 55 | 76.1% | 100.0% |
| 2Y KG | Temel motor | 230 | 175 | 55 | 76.1% | 100.0% |
| 2Y KG | Nesine | 230 | 175 | 55 | 76.1% | 100.0% |
| 2Y KG | İlk Motor | 120 | 89 | 31 | 74.2% | 100.0% |
| 2Y KG | Temel motor (aynı maçlar) | 120 | 89 | 31 | 74.2% | 100.0% |
| 3.5 | Meta | 213 | 135 | 78 | 63.4% | 100.0% |
| 3.5 | Temel motor | 213 | 135 | 78 | 63.4% | 100.0% |
| 3.5 | Nesine | 213 | 135 | 78 | 63.4% | 100.0% |
| 3.5 | İlk Motor | 127 | 77 | 50 | 60.6% | 100.0% |
| 3.5 | Temel motor (aynı maçlar) | 127 | 76 | 51 | 59.8% | 100.0% |
| 4.5 | Meta | 79 | 54 | 25 | 68.4% | 100.0% |
| 4.5 | Temel motor | 79 | 54 | 25 | 68.4% | 100.0% |
| 4.5 | Nesine | 79 | 54 | 25 | 68.4% | 100.0% |
| 4.5 | İlk Motor | 45 | 28 | 17 | 62.2% | 100.0% |
| 4.5 | Temel motor (aynı maçlar) | 45 | 28 | 17 | 62.2% | 100.0% |
| Dep 1.5 | Meta | 191 | 118 | 73 | 61.8% | 100.0% |
| Dep 1.5 | Temel motor | 191 | 118 | 73 | 61.8% | 100.0% |
| Dep 1.5 | Nesine | 191 | 114 | 77 | 59.7% | 100.0% |
| En Çok Gol Yarı | Meta | 212 | 92 | 120 | 43.4% | 100.0% |
| En Çok Gol Yarı | Temel motor | 212 | 92 | 120 | 43.4% | 100.0% |
| En Çok Gol Yarı | Nesine | 212 | 92 | 120 | 43.4% | 100.0% |
| Ev 1.5 | Meta | 225 | 146 | 79 | 64.9% | 100.0% |
| Ev 1.5 | Temel motor | 225 | 146 | 79 | 64.9% | 100.0% |
| Ev 1.5 | Nesine | 225 | 145 | 80 | 64.4% | 100.0% |
| Gol Aralığı | Meta | 218 | 90 | 128 | 41.3% | 100.0% |
| Gol Aralığı | Temel motor | 218 | 90 | 128 | 41.3% | 100.0% |
| Gol Aralığı | Nesine | 218 | 90 | 128 | 41.3% | 100.0% |
| Hnd(+1) | Meta | 152 | 96 | 56 | 63.2% | 100.0% |
| Hnd(+1) | Temel motor | 152 | 96 | 56 | 63.2% | 100.0% |
| Hnd(+1) | Nesine | 152 | 97 | 55 | 63.8% | 100.0% |
| Hnd(-1) | Meta | 203 | 108 | 95 | 53.2% | 100.0% |
| Hnd(-1) | Temel motor | 203 | 108 | 95 | 53.2% | 100.0% |
| Hnd(-1) | Nesine | 203 | 110 | 93 | 54.2% | 100.0% |
| KG | Meta | 272 | 162 | 110 | 59.6% | 100.0% |
| KG | Temel motor | 272 | 162 | 110 | 59.6% | 100.0% |
| KG | Nesine | 272 | 154 | 118 | 56.6% | 100.0% |
| KG | İlk Motor | 136 | 78 | 58 | 57.4% | 100.0% |
| KG | Temel motor (aynı maçlar) | 136 | 82 | 54 | 60.3% | 100.0% |
| MS | Meta | 272 | 133 | 139 | 48.9% | 100.0% |
| MS | Temel motor | 272 | 134 | 138 | 49.3% | 100.0% |
| MS | Nesine | 272 | 134 | 138 | 49.3% | 100.0% |
| MS | İlk Motor | 132 | 72 | 60 | 54.5% | 100.0% |
| MS | Temel motor (aynı maçlar) | 132 | 67 | 65 | 50.8% | 100.0% |
| MS | Pro | 53 | 30 | 23 | 56.6% | 100.0% |
| MS | Temel motor (Pro ile aynı maçlar) | 53 | 31 | 22 | 58.5% | 100.0% |
| MS & 2.5 | Meta | 175 | 57 | 118 | 32.6% | 100.0% |
| MS & 2.5 | Temel motor | 175 | 57 | 118 | 32.6% | 100.0% |
| MS & 2.5 | Nesine | 175 | 58 | 117 | 33.1% | 100.0% |
| MS & 2.5 | İlk Motor | 121 | 39 | 82 | 32.2% | 100.0% |
| MS & 2.5 | Temel motor (aynı maçlar) | 121 | 40 | 81 | 33.1% | 100.0% |
| MS & KG | Meta | 216 | 62 | 154 | 28.7% | 100.0% |
| MS & KG | Temel motor | 216 | 62 | 154 | 28.7% | 100.0% |
| MS & KG | Nesine | 216 | 56 | 160 | 25.9% | 100.0% |
| İY | Meta | 136 | 60 | 76 | 44.1% | 100.0% |
| İY | Temel motor | 136 | 60 | 76 | 44.1% | 100.0% |
| İY | Nesine | 136 | 61 | 75 | 44.9% | 100.0% |
| İY | İlk Motor | 106 | 50 | 56 | 47.2% | 100.0% |
| İY | Temel motor (aynı maçlar) | 106 | 50 | 56 | 47.2% | 100.0% |
| İY 1.5 | Meta | 235 | 144 | 91 | 61.3% | 100.0% |
| İY 1.5 | Temel motor | 235 | 144 | 91 | 61.3% | 100.0% |
| İY 1.5 | Nesine | 235 | 145 | 90 | 61.7% | 100.0% |
| İY 1.5 | İlk Motor | 127 | 72 | 55 | 56.7% | 100.0% |
| İY 1.5 | Temel motor (aynı maçlar) | 127 | 73 | 54 | 57.5% | 100.0% |
| İY KG | Meta | 146 | 115 | 31 | 78.8% | 100.0% |
| İY KG | Temel motor | 146 | 115 | 31 | 78.8% | 100.0% |
| İY KG | Nesine | 146 | 115 | 31 | 78.8% | 100.0% |
| İY KG | İlk Motor | 85 | 66 | 19 | 77.6% | 100.0% |
| İY KG | Temel motor (aynı maçlar) | 85 | 66 | 19 | 77.6% | 100.0% |
| İY/MS | Meta | 136 | 38 | 98 | 27.9% | 100.0% |
| İY/MS | Temel motor | 136 | 38 | 98 | 27.9% | 100.0% |
| İY/MS | Nesine | 136 | 38 | 98 | 27.9% | 100.0% |
| İY/MS | İlk Motor | 106 | 30 | 76 | 28.3% | 100.0% |
| İY/MS | Temel motor (aynı maçlar) | 106 | 31 | 75 | 29.2% | 100.0% |

## Üretim değerlendirmesi

Kalibrasyon ve olasılık kalitesine ek olarak, fiyatlı ortak örnekte isabet artmalı ve kapsama düşmemeli.

Hiçbir grup inceleme eşiğini geçmedi. Mevcut motorlar korunuyor.
