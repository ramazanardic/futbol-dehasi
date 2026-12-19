# Meta model · ileriye dönük denetim

meta-v1 · 22 pazar ailesi · 5388 tekil maç-pazar kaydı · 4434 sonuçlanan kayıt.

Yalnız maç öncesinde dondurulan ilk tahmin ölçülür. Araştırma çıktısıdır. Canlı seçimleri değiştirmez. Az örnekte motor aynen korunur.

## Aynı maçlarda karşılaştırma

Kayıp ve Brier için küçük değer daha iyi. ECE, en olası sonucun 10 bantlı kalibrasyon hatasıdır. Fark aralığı meta eksi referans için gün bazlı %95 bootstrap aralığıdır. 30 günden önce aralık verilmez. Çoklu karşılaştırmalar keşif amaçlıdır.

| Pazar | Durum | Pro dahil | Maç | Kaynak | Log-loss | Brier | ECE | Fark aralığı |
|---|---|---|---:|---|---:|---:|---:|---|
| 1.5 | deneysel | Hayır | 66 | meta | 0.4964 | 0.3172 | 0.0948 | — |
| 1.5 | deneysel | Hayır | 66 | motor | 0.4958 | 0.3168 | 0.0935 | — |
| 1.5 | deneysel | Hayır | 66 | nesine | 0.4860 | 0.3114 | 0.1151 | — |
| 1.5 | yetersiz_ornek | Hayır | 58 | meta | 0.6418 | 0.4456 | 0.0866 | — |
| 1.5 | yetersiz_ornek | Hayır | 58 | motor | 0.6418 | 0.4456 | 0.0866 | — |
| 1.5 | yetersiz_ornek | Hayır | 58 | nesine | 0.7044 | 0.4785 | 0.1314 | — |
| 2.5 | deneysel | Hayır | 270 | meta | 0.7028 | 0.5084 | 0.0681 | — |
| 2.5 | deneysel | Hayır | 270 | motor | 0.7029 | 0.5084 | 0.0682 | — |
| 2.5 | deneysel | Hayır | 270 | nesine | 0.7240 | 0.5242 | 0.0962 | — |
| 2.5 & KG | deneysel | Hayır | 162 | meta | 1.2359 | 0.6694 | 0.0300 | — |
| 2.5 & KG | deneysel | Hayır | 162 | motor | 1.2366 | 0.6694 | 0.0319 | — |
| 2.5 & KG | deneysel | Hayır | 162 | nesine | 1.2590 | 0.6779 | 0.0811 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 67 | meta | 1.2754 | 0.7128 | 0.0949 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 67 | motor | 1.2754 | 0.7128 | 0.0949 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 67 | nesine | 1.3053 | 0.7313 | 0.1487 | — |
| 2Y | deneysel | Hayır | 224 | meta | 1.0705 | 0.6459 | 0.0548 | — |
| 2Y | deneysel | Hayır | 224 | motor | 1.0709 | 0.6461 | 0.0548 | — |
| 2Y | deneysel | Hayır | 224 | nesine | 1.0801 | 0.6488 | 0.0487 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | meta | 1.0198 | 0.6113 | 0.0858 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | motor | 1.0198 | 0.6113 | 0.0858 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | nesine | 1.0163 | 0.6094 | 0.0500 | — |
| 2Y KG | deneysel | Hayır | 188 | meta | 0.5545 | 0.3681 | 0.0500 | — |
| 2Y KG | deneysel | Hayır | 188 | motor | 0.5546 | 0.3682 | 0.0505 | — |
| 2Y KG | deneysel | Hayır | 188 | nesine | 0.5546 | 0.3674 | 0.0523 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | meta | 0.5416 | 0.3560 | 0.0675 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | motor | 0.5416 | 0.3560 | 0.0675 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | nesine | 0.5401 | 0.3532 | 0.1114 | — |
| 3.5 | deneysel | Hayır | 153 | meta | 0.6849 | 0.4915 | 0.0753 | — |
| 3.5 | deneysel | Hayır | 153 | motor | 0.6847 | 0.4913 | 0.0747 | — |
| 3.5 | deneysel | Hayır | 153 | nesine | 0.7110 | 0.5122 | 0.1207 | — |
| 3.5 | yetersiz_ornek | Hayır | 72 | meta | 0.5744 | 0.3859 | 0.1296 | — |
| 3.5 | yetersiz_ornek | Hayır | 72 | motor | 0.5744 | 0.3859 | 0.1296 | — |
| 3.5 | yetersiz_ornek | Hayır | 72 | nesine | 0.5456 | 0.3630 | 0.1097 | — |
| 4.5 | yetersiz_ornek | Hayır | 85 | meta | 0.6074 | 0.4160 | 0.0721 | — |
| 4.5 | yetersiz_ornek | Hayır | 85 | motor | 0.6074 | 0.4160 | 0.0721 | — |
| 4.5 | yetersiz_ornek | Hayır | 85 | nesine | 0.6597 | 0.4442 | 0.1571 | — |
| Dep 1.5 | deneysel | Hayır | 141 | meta | 0.6489 | 0.4578 | 0.0516 | — |
| Dep 1.5 | deneysel | Hayır | 141 | motor | 0.6488 | 0.4577 | 0.0601 | — |
| Dep 1.5 | deneysel | Hayır | 141 | nesine | 0.6550 | 0.4642 | 0.0865 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 62 | meta | 0.6443 | 0.4520 | 0.0563 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 62 | motor | 0.6443 | 0.4520 | 0.0563 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 62 | nesine | 0.6493 | 0.4519 | 0.0924 | — |
| En Çok Gol Yarı | deneysel | Hayır | 159 | meta | 1.0758 | 0.6493 | 0.0055 | — |
| En Çok Gol Yarı | deneysel | Hayır | 159 | motor | 1.0759 | 0.6493 | 0.0057 | — |
| En Çok Gol Yarı | deneysel | Hayır | 159 | nesine | 1.0805 | 0.6515 | 0.0172 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 66 | meta | 1.0705 | 0.6481 | 0.0181 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 66 | motor | 1.0705 | 0.6481 | 0.0181 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 66 | nesine | 1.0716 | 0.6493 | 0.0309 | — |
| Ev 1.5 | deneysel | Hayır | 184 | meta | 0.6646 | 0.4723 | 0.1019 | — |
| Ev 1.5 | deneysel | Hayır | 184 | motor | 0.6646 | 0.4723 | 0.1018 | — |
| Ev 1.5 | deneysel | Hayır | 184 | nesine | 0.6675 | 0.4749 | 0.0482 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | meta | 0.6132 | 0.4214 | 0.1049 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | motor | 0.6132 | 0.4214 | 0.1049 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | nesine | 0.6065 | 0.4111 | 0.0899 | — |
| Gol Aralığı | deneysel | Hayır | 163 | meta | 1.2428 | 0.6886 | 0.0525 | — |
| Gol Aralığı | deneysel | Hayır | 163 | motor | 1.2431 | 0.6887 | 0.0537 | — |
| Gol Aralığı | deneysel | Hayır | 163 | nesine | 1.2522 | 0.6933 | 0.0843 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 68 | meta | 1.2827 | 0.6987 | 0.0222 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 68 | motor | 1.2827 | 0.6987 | 0.0222 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 68 | nesine | 1.3015 | 0.7050 | 0.0665 | — |
| Hnd(+1) | deneysel | Hayır | 108 | meta | 0.8842 | 0.5141 | 0.0654 | — |
| Hnd(+1) | deneysel | Hayır | 108 | motor | 0.8843 | 0.5142 | 0.0671 | — |
| Hnd(+1) | deneysel | Hayır | 108 | nesine | 0.9038 | 0.5244 | 0.0954 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 53 | meta | 0.9016 | 0.5254 | 0.1307 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 53 | motor | 0.9016 | 0.5254 | 0.1307 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 53 | nesine | 0.8968 | 0.5189 | 0.0608 | — |
| Hnd(-1) | deneysel | Hayır | 142 | meta | 1.0254 | 0.6114 | 0.0487 | — |
| Hnd(-1) | deneysel | Hayır | 142 | motor | 1.0257 | 0.6115 | 0.0486 | — |
| Hnd(-1) | deneysel | Hayır | 142 | nesine | 1.0586 | 0.6267 | 0.0909 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 73 | meta | 0.9331 | 0.5533 | 0.0552 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 73 | motor | 0.9331 | 0.5533 | 0.0552 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 73 | nesine | 0.9284 | 0.5502 | 0.0991 | — |
| KG | deneysel | Hayır | 209 | meta | 0.6763 | 0.4833 | 0.0252 | — |
| KG | deneysel | Hayır | 209 | motor | 0.6763 | 0.4833 | 0.0281 | — |
| KG | deneysel | Hayır | 209 | nesine | 0.6847 | 0.4908 | 0.0466 | — |
| KG | yetersiz_ornek | Hayır | 76 | meta | 0.6738 | 0.4809 | 0.0565 | — |
| KG | yetersiz_ornek | Hayır | 76 | motor | 0.6738 | 0.4809 | 0.0565 | — |
| KG | yetersiz_ornek | Hayır | 76 | nesine | 0.6879 | 0.4921 | 0.0710 | — |
| MS | deneysel | Hayır | 229 | meta | 1.0173 | 0.6143 | 0.0540 | — |
| MS | deneysel | Hayır | 229 | motor | 1.0173 | 0.6142 | 0.0545 | — |
| MS | deneysel | Hayır | 229 | nesine | 1.0352 | 0.6253 | 0.0952 | — |
| MS | deneysel | Evet | 59 | meta | 0.9883 | 0.5899 | 0.0963 | — |
| MS | deneysel | Evet | 59 | motor | 0.9906 | 0.5922 | 0.1073 | — |
| MS | deneysel | Evet | 59 | nesine | 0.9907 | 0.5905 | 0.1074 | — |
| MS | deneysel | Evet | 59 | pro | 0.9926 | 0.5926 | 0.1201 | — |
| MS & 2.5 | deneysel | Hayır | 102 | meta | 1.6668 | 0.7848 | 0.0766 | — |
| MS & 2.5 | deneysel | Hayır | 102 | motor | 1.6671 | 0.7849 | 0.0772 | — |
| MS & 2.5 | deneysel | Hayır | 102 | nesine | 1.6765 | 0.7872 | 0.0450 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 86 | meta | 1.6182 | 0.7795 | 0.1539 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 86 | motor | 1.6182 | 0.7795 | 0.1539 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 86 | nesine | 1.6357 | 0.7887 | 0.1382 | — |
| MS & KG | deneysel | Hayır | 162 | meta | 1.6318 | 0.7876 | 0.0323 | — |
| MS & KG | deneysel | Hayır | 162 | motor | 1.6315 | 0.7876 | 0.0330 | — |
| MS & KG | deneysel | Hayır | 162 | nesine | 1.6413 | 0.7913 | 0.0448 | — |
| MS & KG | yetersiz_ornek | Hayır | 67 | meta | 1.5759 | 0.7566 | 0.0206 | — |
| MS & KG | yetersiz_ornek | Hayır | 67 | motor | 1.5759 | 0.7566 | 0.0206 | — |
| MS & KG | yetersiz_ornek | Hayır | 67 | nesine | 1.9679 | 0.8603 | 0.0971 | — |
| İY | deneysel | Hayır | 149 | meta | 1.0312 | 0.6262 | 0.0479 | — |
| İY | deneysel | Hayır | 149 | motor | 1.0310 | 0.6262 | 0.0480 | — |
| İY | deneysel | Hayır | 149 | nesine | 1.0294 | 0.6266 | 0.0354 | — |
| İY 1.5 | deneysel | Hayır | 193 | meta | 0.6794 | 0.4861 | 0.0666 | — |
| İY 1.5 | deneysel | Hayır | 193 | motor | 0.6793 | 0.4860 | 0.0706 | — |
| İY 1.5 | deneysel | Hayır | 193 | nesine | 0.6952 | 0.4988 | 0.0708 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | meta | 0.6291 | 0.4365 | 0.1296 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | motor | 0.6291 | 0.4365 | 0.1296 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | nesine | 0.6346 | 0.4396 | 0.1799 | — |
| İY KG | deneysel | Hayır | 73 | meta | 0.5804 | 0.3904 | 0.0399 | — |
| İY KG | deneysel | Hayır | 73 | motor | 0.5802 | 0.3903 | 0.0386 | — |
| İY KG | deneysel | Hayır | 73 | nesine | 0.6483 | 0.4245 | 0.1475 | — |
| İY KG | yetersiz_ornek | Hayır | 82 | meta | 0.4815 | 0.3028 | 0.0573 | — |
| İY KG | yetersiz_ornek | Hayır | 82 | motor | 0.4815 | 0.3028 | 0.0573 | — |
| İY KG | yetersiz_ornek | Hayır | 82 | nesine | 0.4958 | 0.3066 | 0.0624 | — |
| İY/MS | deneysel | Hayır | 149 | meta | 2.0225 | 0.8455 | 0.0700 | — |
| İY/MS | deneysel | Hayır | 149 | motor | 2.0229 | 0.8455 | 0.0698 | — |
| İY/MS | deneysel | Hayır | 149 | nesine | 2.0463 | 0.8521 | 0.0765 | — |

## İlk Motor ve piyasa motoru (yalnız ortak maçlar)

| Pazar | Maç | İlk log-loss | Temel log-loss | İlk Brier | Temel Brier |
|---|---:|---:|---:|---:|---:|
| 1.5 | 78 | 0.6113 | 0.5756 | 0.4114 | 0.3873 |
| 2.5 | 147 | 0.7445 | 0.6891 | 0.5414 | 0.4949 |
| 2.5 & KG | 145 | 1.2564 | 1.1877 | 0.6796 | 0.6474 |
| 2Y | 149 | 1.0808 | 1.0680 | 0.6583 | 0.6491 |
| 2Y KG | 132 | 0.5792 | 0.5689 | 0.3891 | 0.3812 |
| 3.5 | 139 | 0.7046 | 0.6674 | 0.5020 | 0.4750 |
| 4.5 | 51 | 0.7056 | 0.6590 | 0.4860 | 0.4615 |
| KG | 148 | 0.6865 | 0.6661 | 0.4926 | 0.4734 |
| MS | 145 | 1.0279 | 1.0054 | 0.6178 | 0.6059 |
| MS & 2.5 | 133 | 1.6892 | 1.6380 | 0.8014 | 0.7810 |
| İY | 118 | 1.0362 | 1.0369 | 0.6295 | 0.6284 |
| İY 1.5 | 139 | 0.6924 | 0.6732 | 0.4958 | 0.4807 |
| İY KG | 94 | 0.5586 | 0.5536 | 0.3703 | 0.3660 |
| İY/MS | 118 | 2.0209 | 2.0044 | 0.8448 | 0.8386 |

## İlk Motor, Kapanış ve Nesine (aynı üçlü örnek)

Yalnız sonuçlanmış ve tahmin dondurulurken kaynak zamanı doğrulanmış maçlar. Kapanış, o anda kayıtlı piyasa-temelli motordur; daha sonra oluşan kapanış fiyatı değildir. Nesine, aynı satırdaki marjı çıkarılmış olasılıktır. Sıra: İlk / Kapanış / Nesine. Daha düşük kayıp ve Brier daha iyi. Bu tablo kârlılık veya kaynak bağımsızlığı kanıtı değildir.

| Pazar | Ortak/taze | İlk doğru | Kapanış doğru | Nesine doğru | Log-loss (İ/K/N) | Brier (İ/K/N) |
|---|---:|---:|---:|---:|---:|---:|
| 1.5 | 78/124 | 56/78 | 57/78 | 57/78 | 0.6113 / 0.5756 / 0.6146 | 0.4114 / 0.3873 / 0.4093 |
| 2.5 | 147/270 | 77/147 | 88/147 | 88/147 | 0.7445 / 0.6891 / 0.7017 | 0.5414 / 0.4949 / 0.5040 |
| 2.5 & KG | 145/229 | 63/145 | 70/145 | 69/145 | 1.2564 / 1.1877 / 1.1961 | 0.6796 / 0.6474 / 0.6492 |
| 2Y | 149/295 | 66/149 | 63/149 | 64/149 | 1.0808 / 1.0680 / 1.0708 | 0.6583 / 0.6491 / 0.6506 |
| 2Y KG | 132/242 | 98/132 | 98/132 | 98/132 | 0.5792 / 0.5689 / 0.5729 | 0.3891 / 0.3812 / 0.3828 |
| 3.5 | 139/225 | 82/139 | 84/139 | 84/139 | 0.7046 / 0.6674 / 0.6828 | 0.5020 / 0.4750 / 0.4879 |
| 4.5 | 51/85 | 34/51 | 34/51 | 34/51 | 0.7056 / 0.6590 / 0.7538 | 0.4860 / 0.4615 / 0.5116 |
| Dep 1.5 | 0/203 | — | — | — | — | — |
| En Çok Gol Yarı | 0/225 | — | — | — | — | — |
| Ev 1.5 | 0/238 | — | — | — | — | — |
| Gol Aralığı | 0/231 | — | — | — | — | — |
| Hnd(+1) | 0/161 | — | — | — | — | — |
| Hnd(-1) | 0/215 | — | — | — | — | — |
| KG | 148/285 | 84/148 | 89/148 | 88/148 | 0.6865 / 0.6661 / 0.6668 | 0.4926 / 0.4734 / 0.4742 |
| MS | 145/288 | 77/145 | 73/145 | 73/145 | 1.0279 / 1.0054 / 1.0087 | 0.6178 / 0.6059 / 0.6090 |
| MS & 2.5 | 133/188 | 41/133 | 43/133 | 44/133 | 1.6892 / 1.6380 / 1.6436 | 0.8014 / 0.7810 / 0.7845 |
| MS & KG | 0/229 | — | — | — | — | — |
| İY | 118/149 | 54/118 | 53/118 | 53/118 | 1.0362 / 1.0369 / 1.0352 | 0.6295 / 0.6284 / 0.6280 |
| İY 1.5 | 139/248 | 78/139 | 81/139 | 82/139 | 0.6924 / 0.6732 / 0.6844 | 0.4958 / 0.4807 / 0.4905 |
| İY KG | 94/155 | 72/94 | 72/94 | 72/94 | 0.5586 / 0.5536 / 0.6064 | 0.3703 / 0.3660 / 0.3903 |
| İY/MS | 118/149 | 32/118 | 34/118 | 34/118 | 2.0209 / 2.0044 / 2.0269 | 0.8448 / 0.8386 / 0.8429 |

### Üçünün de en olası seçimine gerçek Nesine oranı olan ortak maçlar

| Pazar | Ortak maç | İlk doğru | Kapanış doğru | Nesine doğru |
|---|---:|---:|---:|---:|
| 1.5 | 78 | 56/78 | 57/78 | 57/78 |
| 2.5 | 147 | 77/147 | 88/147 | 88/147 |
| 2.5 & KG | 145 | 63/145 | 70/145 | 69/145 |
| 2Y | 149 | 66/149 | 63/149 | 64/149 |
| 2Y KG | 132 | 98/132 | 98/132 | 98/132 |
| 3.5 | 139 | 82/139 | 84/139 | 84/139 |
| 4.5 | 51 | 34/51 | 34/51 | 34/51 |
| KG | 148 | 84/148 | 89/148 | 88/148 |
| MS | 145 | 77/145 | 73/145 | 73/145 |
| MS & 2.5 | 133 | 41/133 | 43/133 | 44/133 |
| İY | 118 | 54/118 | 53/118 | 53/118 |
| İY 1.5 | 139 | 78/139 | 81/139 | 82/139 |
| İY KG | 94 | 72/94 | 72/94 | 72/94 |
| İY/MS | 118 | 32/118 | 34/118 | 34/118 |

## Meta modelin en olası sonucuna göre oran bantları

Alt sınır dahil. Bu tablo seçim veya getiri raporu değildir.

| Pazar | Durum | Pro dahil | Oran | Maç | İsabet | ECE |
|---|---|---|---|---:|---:|---:|
| 1.5 | deneysel | Hayır | 1–1.25 | 59 | 83.1% | 0.0835 |
| 1.5 | deneysel | Hayır | 1.25–1.3 | 3 | 100.0% | 0.3603 |
| 1.5 | deneysel | Hayır | 1.3–1.5 | 4 | 0.0% | 0.6034 |
| 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 43 | 69.8% | 0.0800 |
| 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 4 | 100.0% | 0.3537 |
| 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 10 | 40.0% | 0.1994 |
| 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 1 | 100.0% | 0.4486 |
| 2.5 | deneysel | Hayır | 1–1.25 | 43 | 58.1% | 0.1284 |
| 2.5 | deneysel | Hayır | 1.25–1.3 | 16 | 62.5% | 0.0161 |
| 2.5 | deneysel | Hayır | 1.3–1.5 | 135 | 51.9% | 0.0708 |
| 2.5 | deneysel | Hayır | 1.5–1.8 | 76 | 60.5% | 0.0804 |
| 2.5 & KG | deneysel | Hayır | 1.25–1.3 | 1 | 100.0% | 0.3775 |
| 2.5 & KG | deneysel | Hayır | 1.3–1.5 | 21 | 47.6% | 0.0955 |
| 2.5 & KG | deneysel | Hayır | 1.5–1.8 | 75 | 49.3% | 0.0191 |
| 2.5 & KG | deneysel | Hayır | 1.8–2.2 | 65 | 35.4% | 0.0597 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.3–1.5 | 3 | 33.3% | 0.2070 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.5–1.8 | 39 | 41.0% | 0.0831 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.8–2.2 | 22 | 31.8% | 0.1190 |
| 2.5 & KG | yetersiz_ornek | Hayır | 2.2–3 | 3 | 33.3% | 0.0410 |
| 2Y | deneysel | Hayır | 1–1.25 | 8 | 50.0% | 0.3038 |
| 2Y | deneysel | Hayır | 1.25–1.3 | 4 | 50.0% | 0.1741 |
| 2Y | deneysel | Hayır | 1.3–1.5 | 16 | 68.8% | 0.1848 |
| 2Y | deneysel | Hayır | 1.5–1.8 | 52 | 53.8% | 0.0341 |
| 2Y | deneysel | Hayır | 1.8–2.2 | 99 | 36.4% | 0.0533 |
| 2Y | deneysel | Hayır | 2.2–3 | 45 | 31.1% | 0.0566 |
| 2Y | yetersiz_ornek | Hayır | 1–1.25 | 5 | 80.0% | 0.3393 |
| 2Y | yetersiz_ornek | Hayır | 1.3–1.5 | 9 | 66.7% | 0.2679 |
| 2Y | yetersiz_ornek | Hayır | 1.5–1.8 | 10 | 40.0% | 0.1157 |
| 2Y | yetersiz_ornek | Hayır | 1.8–2.2 | 37 | 40.5% | 0.0678 |
| 2Y | yetersiz_ornek | Hayır | 2.2–3 | 10 | 30.0% | 0.0603 |
| 2Y KG | deneysel | Hayır | 1–1.25 | 163 | 77.9% | 0.0586 |
| 2Y KG | deneysel | Hayır | 1.25–1.3 | 15 | 60.0% | 0.0526 |
| 2Y KG | deneysel | Hayır | 1.3–1.5 | 10 | 60.0% | 0.0628 |
| 2Y KG | yetersiz_ornek | Hayır | 1–1.25 | 48 | 79.2% | 0.0688 |
| 2Y KG | yetersiz_ornek | Hayır | 1.25–1.3 | 3 | 66.7% | 0.0070 |
| 2Y KG | yetersiz_ornek | Hayır | 1.3–1.5 | 2 | 50.0% | 0.0644 |
| 2Y KG | yetersiz_ornek | Hayır | 1.5–1.8 | 1 | 100.0% | 0.4537 |
| 3.5 | deneysel | Hayır | 1–1.25 | 64 | 62.5% | 0.1033 |
| 3.5 | deneysel | Hayır | 1.25–1.3 | 24 | 66.7% | 0.0032 |
| 3.5 | deneysel | Hayır | 1.3–1.5 | 46 | 47.8% | 0.1288 |
| 3.5 | deneysel | Hayır | 1.5–1.8 | 19 | 57.9% | 0.0494 |
| 3.5 | yetersiz_ornek | Hayır | 1–1.25 | 16 | 87.5% | 0.1599 |
| 3.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 7 | 85.7% | 0.2039 |
| 3.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 44 | 72.7% | 0.1363 |
| 3.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 5 | 40.0% | 0.1301 |
| 4.5 | yetersiz_ornek | Hayır | 1–1.25 | 71 | 70.4% | 0.0589 |
| 4.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 6 | 83.3% | 0.1889 |
| 4.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 8 | 62.5% | 0.1020 |
| Dep 1.5 | deneysel | Hayır | 1–1.25 | 49 | 75.5% | 0.0486 |
| Dep 1.5 | deneysel | Hayır | 1.25–1.3 | 21 | 61.9% | 0.0297 |
| Dep 1.5 | deneysel | Hayır | 1.3–1.5 | 48 | 47.9% | 0.1085 |
| Dep 1.5 | deneysel | Hayır | 1.5–1.8 | 23 | 69.6% | 0.1782 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 14 | 78.6% | 0.0656 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 11 | 90.9% | 0.2598 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 24 | 50.0% | 0.0899 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 13 | 46.2% | 0.0641 |
| En Çok Gol Yarı | deneysel | Hayır | 1.5–1.8 | 50 | 52.0% | 0.0583 |
| En Çok Gol Yarı | deneysel | Hayır | 1.8–2.2 | 109 | 42.2% | 0.0298 |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 1.5–1.8 | 22 | 45.5% | 0.0083 |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 1.8–2.2 | 44 | 43.2% | 0.0230 |
| Ev 1.5 | deneysel | Hayır | 1–1.25 | 40 | 70.0% | 0.0208 |
| Ev 1.5 | deneysel | Hayır | 1.25–1.3 | 20 | 50.0% | 0.1501 |
| Ev 1.5 | deneysel | Hayır | 1.3–1.5 | 75 | 65.3% | 0.1831 |
| Ev 1.5 | deneysel | Hayır | 1.5–1.8 | 49 | 55.1% | 0.0242 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 12 | 83.3% | 0.1650 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 7 | 85.7% | 0.2162 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 20 | 70.0% | 0.1022 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 15 | 53.3% | 0.0085 |
| Gol Aralığı | deneysel | Hayır | 1.5–1.8 | 93 | 39.8% | 0.0709 |
| Gol Aralığı | deneysel | Hayır | 1.8–2.2 | 66 | 40.9% | 0.0318 |
| Gol Aralığı | deneysel | Hayır | 2.2–3 | 4 | 25.0% | 0.1088 |
| Gol Aralığı | yetersiz_ornek | Hayır | 1.5–1.8 | 28 | 53.6% | 0.0679 |
| Gol Aralığı | yetersiz_ornek | Hayır | 1.8–2.2 | 33 | 36.4% | 0.0724 |
| Gol Aralığı | yetersiz_ornek | Hayır | 2.2–3 | 7 | 28.6% | 0.0711 |
| Hnd(+1) | deneysel | Hayır | 1–1.25 | 46 | 71.7% | 0.0958 |
| Hnd(+1) | deneysel | Hayır | 1.25–1.3 | 14 | 64.3% | 0.0973 |
| Hnd(+1) | deneysel | Hayır | 1.3–1.5 | 24 | 58.3% | 0.0471 |
| Hnd(+1) | deneysel | Hayır | 1.5–1.8 | 17 | 58.8% | 0.1256 |
| Hnd(+1) | deneysel | Hayır | 1.8–2.2 | 7 | 42.9% | 0.3313 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1–1.25 | 12 | 66.7% | 0.1814 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.25–1.3 | 3 | 100.0% | 0.3633 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.3–1.5 | 14 | 64.3% | 0.2180 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.5–1.8 | 17 | 58.8% | 0.1101 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.8–2.2 | 7 | 42.9% | 0.1310 |
| Hnd(-1) | deneysel | Hayır | 1–1.25 | 24 | 58.3% | 0.1696 |
| Hnd(-1) | deneysel | Hayır | 1.25–1.3 | 14 | 78.6% | 0.1526 |
| Hnd(-1) | deneysel | Hayır | 1.3–1.5 | 38 | 50.0% | 0.0694 |
| Hnd(-1) | deneysel | Hayır | 1.5–1.8 | 45 | 42.2% | 0.0893 |
| Hnd(-1) | deneysel | Hayır | 1.8–2.2 | 21 | 52.4% | 0.1199 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1–1.25 | 14 | 71.4% | 0.0127 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.25–1.3 | 7 | 100.0% | 0.3721 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.3–1.5 | 19 | 57.9% | 0.0956 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.5–1.8 | 20 | 40.0% | 0.1190 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.8–2.2 | 13 | 38.5% | 0.0534 |
| KG | deneysel | Hayır | 1–1.25 | 16 | 56.2% | 0.1835 |
| KG | deneysel | Hayır | 1.25–1.3 | 18 | 66.7% | 0.0340 |
| KG | deneysel | Hayır | 1.3–1.5 | 108 | 57.4% | 0.0250 |
| KG | deneysel | Hayır | 1.5–1.8 | 67 | 61.2% | 0.0842 |
| KG | yetersiz_ornek | Hayır | 1–1.25 | 8 | 62.5% | 0.0826 |
| KG | yetersiz_ornek | Hayır | 1.25–1.3 | 4 | 75.0% | 0.1326 |
| KG | yetersiz_ornek | Hayır | 1.3–1.5 | 39 | 59.0% | 0.0569 |
| KG | yetersiz_ornek | Hayır | 1.5–1.8 | 25 | 60.0% | 0.0776 |
| MS | deneysel | Hayır | 1–1.25 | 31 | 71.0% | 0.0264 |
| MS | deneysel | Hayır | 1.25–1.3 | 9 | 55.6% | 0.0897 |
| MS | deneysel | Hayır | 1.3–1.5 | 48 | 52.1% | 0.0665 |
| MS | deneysel | Hayır | 1.5–1.8 | 63 | 47.6% | 0.0819 |
| MS | deneysel | Hayır | 1.8–2.2 | 69 | 34.8% | 0.0709 |
| MS | deneysel | Hayır | 2.2–3 | 9 | 22.2% | 0.1405 |
| MS | deneysel | Evet | 1–1.25 | 7 | 71.4% | 0.2456 |
| MS | deneysel | Evet | 1.25–1.3 | 2 | 100.0% | 0.3474 |
| MS | deneysel | Evet | 1.3–1.5 | 4 | 50.0% | 0.2351 |
| MS | deneysel | Evet | 1.5–1.8 | 18 | 55.6% | 0.0879 |
| MS | deneysel | Evet | 1.8–2.2 | 23 | 56.5% | 0.1515 |
| MS | deneysel | Evet | 2.2–3 | 5 | 20.0% | 0.1732 |
| MS & 2.5 | deneysel | Hayır | 1.3–1.5 | 3 | 66.7% | 0.4898 |
| MS & 2.5 | deneysel | Hayır | 1.5–1.8 | 9 | 33.3% | 0.1420 |
| MS & 2.5 | deneysel | Hayır | 1.8–2.2 | 18 | 44.4% | 0.0335 |
| MS & 2.5 | deneysel | Hayır | 2.2–3 | 46 | 37.0% | 0.1293 |
| MS & 2.5 | deneysel | Hayır | 3–5 | 26 | 23.1% | 0.0107 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1–1.25 | 5 | 40.0% | 0.3094 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 1 | 100.0% | 0.3408 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 5 | 80.0% | 0.4671 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 9 | 44.4% | 0.2534 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1.8–2.2 | 13 | 23.1% | 0.1769 |
| MS & 2.5 | yetersiz_ornek | Hayır | 2.2–3 | 42 | 21.4% | 0.1055 |
| MS & 2.5 | yetersiz_ornek | Hayır | 3–5 | 11 | 18.2% | 0.0622 |
| MS & KG | deneysel | Hayır | 1.3–1.5 | 1 | 0.0% | 0.5533 |
| MS & KG | deneysel | Hayır | 1.5–1.8 | 6 | 50.0% | 0.0203 |
| MS & KG | deneysel | Hayır | 1.8–2.2 | 14 | 35.7% | 0.1919 |
| MS & KG | deneysel | Hayır | 2.2–3 | 68 | 25.0% | 0.0581 |
| MS & KG | deneysel | Hayır | 3–5 | 73 | 26.0% | 0.0285 |
| MS & KG | yetersiz_ornek | Hayır | 1.3–1.5 | 3 | 33.3% | 0.2078 |
| MS & KG | yetersiz_ornek | Hayır | 1.5–1.8 | 4 | 50.0% | 0.0299 |
| MS & KG | yetersiz_ornek | Hayır | 1.8–2.2 | 4 | 50.0% | 0.3295 |
| MS & KG | yetersiz_ornek | Hayır | 2.2–3 | 11 | 27.3% | 0.0753 |
| MS & KG | yetersiz_ornek | Hayır | 3–5 | 22 | 22.7% | 0.0206 |
| MS & KG | yetersiz_ornek | Hayır | 5–10 | 11 | 18.2% | 0.1278 |
| MS & KG | yetersiz_ornek | Hayır | 10+ | 12 | 58.3% | 0.2534 |
| İY | deneysel | Hayır | 1.3–1.5 | 5 | 80.0% | 0.2177 |
| İY | deneysel | Hayır | 1.5–1.8 | 31 | 51.6% | 0.1167 |
| İY | deneysel | Hayır | 1.8–2.2 | 104 | 38.5% | 0.0294 |
| İY | deneysel | Hayır | 2.2–3 | 9 | 44.4% | 0.0701 |
| İY 1.5 | deneysel | Hayır | 1–1.25 | 42 | 59.5% | 0.0961 |
| İY 1.5 | deneysel | Hayır | 1.25–1.3 | 24 | 54.2% | 0.1151 |
| İY 1.5 | deneysel | Hayır | 1.3–1.5 | 101 | 60.4% | 0.0266 |
| İY 1.5 | deneysel | Hayır | 1.5–1.8 | 26 | 65.4% | 0.1297 |
| İY 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 11 | 45.5% | 0.2332 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 6 | 100.0% | 0.3477 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 32 | 71.9% | 0.2217 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 6 | 50.0% | 0.0304 |
| İY KG | deneysel | Hayır | 1–1.25 | 73 | 74.0% | 0.0399 |
| İY KG | yetersiz_ornek | Hayır | 1–1.25 | 80 | 82.5% | 0.0623 |
| İY KG | yetersiz_ornek | Hayır | 1.25–1.3 | 1 | 0.0% | 0.6524 |
| İY KG | yetersiz_ornek | Hayır | 1.3–1.5 | 1 | 100.0% | 0.3625 |
| İY/MS | deneysel | Hayır | 1.3–1.5 | 3 | 33.3% | 0.2386 |
| İY/MS | deneysel | Hayır | 1.5–1.8 | 15 | 40.0% | 0.2600 |
| İY/MS | deneysel | Hayır | 1.8–2.2 | 27 | 25.9% | 0.1253 |
| İY/MS | deneysel | Hayır | 2.2–3 | 64 | 28.1% | 0.0646 |
| İY/MS | deneysel | Hayır | 3–5 | 40 | 22.5% | 0.0466 |

## Gerçek Nesine oranı olan seçimler: doğru, yanlış ve kapsama

Her motorun en olası sonucu alınır; bu sonucun gerçek oranı yoksa alternatif seçilmez. İlk ve Pro karşılaştırmaları, her iki tahmin de mevcut ve her iki tercihin gerçek fiyatı varken aynı maçlarda yapılır. Kapsama, ilgili sonuçlanmış gruptaki paydır. Bu tablo onay veya getiri değildir.

| Pazar | Motor | Maç | Doğru | Yanlış | İsabet | Kapsama |
|---|---|---:|---:|---:|---:|---:|
| 1.5 | Meta | 124 | 91 | 33 | 73.4% | 100.0% |
| 1.5 | Temel motor | 124 | 91 | 33 | 73.4% | 100.0% |
| 1.5 | Nesine | 124 | 91 | 33 | 73.4% | 100.0% |
| 1.5 | İlk Motor | 78 | 56 | 22 | 71.8% | 100.0% |
| 1.5 | Temel motor (aynı maçlar) | 78 | 57 | 21 | 73.1% | 100.0% |
| 2.5 | Meta | 270 | 151 | 119 | 55.9% | 100.0% |
| 2.5 | Temel motor | 270 | 151 | 119 | 55.9% | 100.0% |
| 2.5 | Nesine | 270 | 150 | 120 | 55.6% | 100.0% |
| 2.5 | İlk Motor | 147 | 77 | 70 | 52.4% | 100.0% |
| 2.5 | Temel motor (aynı maçlar) | 147 | 88 | 59 | 59.9% | 100.0% |
| 2.5 & KG | Meta | 229 | 96 | 133 | 41.9% | 100.0% |
| 2.5 & KG | Temel motor | 229 | 96 | 133 | 41.9% | 100.0% |
| 2.5 & KG | Nesine | 229 | 95 | 134 | 41.5% | 100.0% |
| 2.5 & KG | İlk Motor | 145 | 63 | 82 | 43.4% | 100.0% |
| 2.5 & KG | Temel motor (aynı maçlar) | 145 | 70 | 75 | 48.3% | 100.0% |
| 2Y | Meta | 295 | 127 | 168 | 43.1% | 100.0% |
| 2Y | Temel motor | 295 | 127 | 168 | 43.1% | 100.0% |
| 2Y | Nesine | 295 | 130 | 165 | 44.1% | 100.0% |
| 2Y | İlk Motor | 149 | 66 | 83 | 44.3% | 100.0% |
| 2Y | Temel motor (aynı maçlar) | 149 | 63 | 86 | 42.3% | 100.0% |
| 2Y KG | Meta | 242 | 184 | 58 | 76.0% | 100.0% |
| 2Y KG | Temel motor | 242 | 184 | 58 | 76.0% | 100.0% |
| 2Y KG | Nesine | 242 | 184 | 58 | 76.0% | 100.0% |
| 2Y KG | İlk Motor | 132 | 98 | 34 | 74.2% | 100.0% |
| 2Y KG | Temel motor (aynı maçlar) | 132 | 98 | 34 | 74.2% | 100.0% |
| 3.5 | Meta | 225 | 143 | 82 | 63.6% | 100.0% |
| 3.5 | Temel motor | 225 | 143 | 82 | 63.6% | 100.0% |
| 3.5 | Nesine | 225 | 143 | 82 | 63.6% | 100.0% |
| 3.5 | İlk Motor | 139 | 82 | 57 | 59.0% | 100.0% |
| 3.5 | Temel motor (aynı maçlar) | 139 | 84 | 55 | 60.4% | 100.0% |
| 4.5 | Meta | 85 | 60 | 25 | 70.6% | 100.0% |
| 4.5 | Temel motor | 85 | 60 | 25 | 70.6% | 100.0% |
| 4.5 | Nesine | 85 | 60 | 25 | 70.6% | 100.0% |
| 4.5 | İlk Motor | 51 | 34 | 17 | 66.7% | 100.0% |
| 4.5 | Temel motor (aynı maçlar) | 51 | 34 | 17 | 66.7% | 100.0% |
| Dep 1.5 | Meta | 203 | 128 | 75 | 63.1% | 100.0% |
| Dep 1.5 | Temel motor | 203 | 128 | 75 | 63.1% | 100.0% |
| Dep 1.5 | Nesine | 203 | 123 | 80 | 60.6% | 100.0% |
| En Çok Gol Yarı | Meta | 225 | 101 | 124 | 44.9% | 100.0% |
| En Çok Gol Yarı | Temel motor | 225 | 101 | 124 | 44.9% | 100.0% |
| En Çok Gol Yarı | Nesine | 225 | 101 | 124 | 44.9% | 100.0% |
| Ev 1.5 | Meta | 238 | 152 | 86 | 63.9% | 100.0% |
| Ev 1.5 | Temel motor | 238 | 152 | 86 | 63.9% | 100.0% |
| Ev 1.5 | Nesine | 238 | 151 | 87 | 63.4% | 100.0% |
| Gol Aralığı | Meta | 231 | 94 | 137 | 40.7% | 100.0% |
| Gol Aralığı | Temel motor | 231 | 94 | 137 | 40.7% | 100.0% |
| Gol Aralığı | Nesine | 231 | 94 | 137 | 40.7% | 100.0% |
| Hnd(+1) | Meta | 161 | 102 | 59 | 63.4% | 100.0% |
| Hnd(+1) | Temel motor | 161 | 102 | 59 | 63.4% | 100.0% |
| Hnd(+1) | Nesine | 161 | 103 | 58 | 64.0% | 100.0% |
| Hnd(-1) | Meta | 215 | 115 | 100 | 53.5% | 100.0% |
| Hnd(-1) | Temel motor | 215 | 115 | 100 | 53.5% | 100.0% |
| Hnd(-1) | Nesine | 215 | 117 | 98 | 54.4% | 100.0% |
| KG | Meta | 285 | 170 | 115 | 59.6% | 100.0% |
| KG | Temel motor | 285 | 170 | 115 | 59.6% | 100.0% |
| KG | Nesine | 285 | 163 | 122 | 57.2% | 100.0% |
| KG | İlk Motor | 148 | 84 | 64 | 56.8% | 100.0% |
| KG | Temel motor (aynı maçlar) | 148 | 89 | 59 | 60.1% | 100.0% |
| MS | Meta | 288 | 141 | 147 | 49.0% | 100.0% |
| MS | Temel motor | 288 | 142 | 146 | 49.3% | 100.0% |
| MS | Nesine | 288 | 142 | 146 | 49.3% | 100.0% |
| MS | İlk Motor | 145 | 77 | 68 | 53.1% | 100.0% |
| MS | Temel motor (aynı maçlar) | 145 | 73 | 72 | 50.3% | 100.0% |
| MS | Pro | 59 | 34 | 25 | 57.6% | 100.0% |
| MS | Temel motor (Pro ile aynı maçlar) | 59 | 34 | 25 | 57.6% | 100.0% |
| MS & 2.5 | Meta | 188 | 61 | 127 | 32.4% | 100.0% |
| MS & 2.5 | Temel motor | 188 | 61 | 127 | 32.4% | 100.0% |
| MS & 2.5 | Nesine | 188 | 62 | 126 | 33.0% | 100.0% |
| MS & 2.5 | İlk Motor | 133 | 41 | 92 | 30.8% | 100.0% |
| MS & 2.5 | Temel motor (aynı maçlar) | 133 | 43 | 90 | 32.3% | 100.0% |
| MS & KG | Meta | 229 | 66 | 163 | 28.8% | 100.0% |
| MS & KG | Temel motor | 229 | 66 | 163 | 28.8% | 100.0% |
| MS & KG | Nesine | 229 | 60 | 169 | 26.2% | 100.0% |
| İY | Meta | 149 | 64 | 85 | 43.0% | 100.0% |
| İY | Temel motor | 149 | 64 | 85 | 43.0% | 100.0% |
| İY | Nesine | 149 | 65 | 84 | 43.6% | 100.0% |
| İY | İlk Motor | 118 | 54 | 64 | 45.8% | 100.0% |
| İY | Temel motor (aynı maçlar) | 118 | 53 | 65 | 44.9% | 100.0% |
| İY 1.5 | Meta | 248 | 153 | 95 | 61.7% | 100.0% |
| İY 1.5 | Temel motor | 248 | 153 | 95 | 61.7% | 100.0% |
| İY 1.5 | Nesine | 248 | 154 | 94 | 62.1% | 100.0% |
| İY 1.5 | İlk Motor | 139 | 78 | 61 | 56.1% | 100.0% |
| İY 1.5 | Temel motor (aynı maçlar) | 139 | 81 | 58 | 58.3% | 100.0% |
| İY KG | Meta | 155 | 121 | 34 | 78.1% | 100.0% |
| İY KG | Temel motor | 155 | 121 | 34 | 78.1% | 100.0% |
| İY KG | Nesine | 155 | 121 | 34 | 78.1% | 100.0% |
| İY KG | İlk Motor | 94 | 72 | 22 | 76.6% | 100.0% |
| İY KG | Temel motor (aynı maçlar) | 94 | 72 | 22 | 76.6% | 100.0% |
| İY/MS | Meta | 149 | 41 | 108 | 27.5% | 100.0% |
| İY/MS | Temel motor | 149 | 41 | 108 | 27.5% | 100.0% |
| İY/MS | Nesine | 149 | 41 | 108 | 27.5% | 100.0% |
| İY/MS | İlk Motor | 118 | 32 | 86 | 27.1% | 100.0% |
| İY/MS | Temel motor (aynı maçlar) | 118 | 34 | 84 | 28.8% | 100.0% |

## Üretim değerlendirmesi

Kalibrasyon ve olasılık kalitesine ek olarak, fiyatlı ortak örnekte isabet artmalı ve kapsama düşmemeli.

Hiçbir grup inceleme eşiğini geçmedi. Mevcut motorlar korunuyor.
