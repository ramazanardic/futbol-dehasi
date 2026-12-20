# Meta model · ileriye dönük denetim

meta-v1 · 22 pazar ailesi · 7086 tekil maç-pazar kaydı · 5875 sonuçlanan kayıt.

Yalnız maç öncesinde dondurulan ilk tahmin ölçülür. Araştırma çıktısıdır. Canlı seçimleri değiştirmez. Az örnekte motor aynen korunur.

## Aynı maçlarda karşılaştırma

Kayıp ve Brier için küçük değer daha iyi. ECE, en olası sonucun 10 bantlı kalibrasyon hatasıdır. Fark aralığı meta eksi referans için gün bazlı %95 bootstrap aralığıdır. 30 günden önce aralık verilmez. Çoklu karşılaştırmalar keşif amaçlıdır.

| Pazar | Durum | Pro dahil | Maç | Kaynak | Log-loss | Brier | ECE | Fark aralığı |
|---|---|---|---:|---|---:|---:|---:|---|
| 1.5 | deneysel | Hayır | 110 | meta | 0.5189 | 0.3381 | 0.0710 | — |
| 1.5 | deneysel | Hayır | 110 | motor | 0.5183 | 0.3377 | 0.0754 | — |
| 1.5 | deneysel | Hayır | 110 | nesine | 0.5187 | 0.3395 | 0.0749 | — |
| 1.5 | yetersiz_ornek | Hayır | 58 | meta | 0.6418 | 0.4456 | 0.0866 | — |
| 1.5 | yetersiz_ornek | Hayır | 58 | motor | 0.6418 | 0.4456 | 0.0866 | — |
| 1.5 | yetersiz_ornek | Hayır | 58 | nesine | 0.7044 | 0.4785 | 0.1314 | — |
| 2.5 | deneysel | Hayır | 353 | meta | 0.6873 | 0.4930 | 0.0585 | — |
| 2.5 | deneysel | Hayır | 353 | motor | 0.6873 | 0.4930 | 0.0586 | — |
| 2.5 | deneysel | Hayır | 353 | nesine | 0.7028 | 0.5033 | 0.0698 | — |
| 2.5 & KG | deneysel | Hayır | 240 | meta | 1.1894 | 0.6478 | 0.0401 | — |
| 2.5 & KG | deneysel | Hayır | 240 | motor | 1.1893 | 0.6477 | 0.0434 | — |
| 2.5 & KG | deneysel | Hayır | 240 | nesine | 1.1991 | 0.6505 | 0.0230 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 67 | meta | 1.2754 | 0.7128 | 0.0949 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 67 | motor | 1.2754 | 0.7128 | 0.0949 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 67 | nesine | 1.3053 | 0.7313 | 0.1487 | — |
| 2Y | deneysel | Hayır | 314 | meta | 1.0482 | 0.6301 | 0.0398 | — |
| 2Y | deneysel | Hayır | 314 | motor | 1.0484 | 0.6301 | 0.0394 | — |
| 2Y | deneysel | Hayır | 314 | nesine | 1.0547 | 0.6314 | 0.0388 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | meta | 1.0198 | 0.6113 | 0.0858 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | motor | 1.0198 | 0.6113 | 0.0858 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | nesine | 1.0163 | 0.6094 | 0.0500 | — |
| 2Y KG | deneysel | Hayır | 265 | meta | 0.5857 | 0.3975 | 0.0222 | — |
| 2Y KG | deneysel | Hayır | 265 | motor | 0.5857 | 0.3975 | 0.0223 | — |
| 2Y KG | deneysel | Hayır | 265 | nesine | 0.5982 | 0.4060 | 0.0792 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | meta | 0.5416 | 0.3560 | 0.0675 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | motor | 0.5416 | 0.3560 | 0.0675 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | nesine | 0.5401 | 0.3532 | 0.1114 | — |
| 3.5 | deneysel | Hayır | 230 | meta | 0.6769 | 0.4844 | 0.0729 | — |
| 3.5 | deneysel | Hayır | 230 | motor | 0.6766 | 0.4842 | 0.0727 | — |
| 3.5 | deneysel | Hayır | 230 | nesine | 0.7005 | 0.5034 | 0.1227 | — |
| 3.5 | yetersiz_ornek | Hayır | 72 | meta | 0.5744 | 0.3859 | 0.1296 | — |
| 3.5 | yetersiz_ornek | Hayır | 72 | motor | 0.5744 | 0.3859 | 0.1296 | — |
| 3.5 | yetersiz_ornek | Hayır | 72 | nesine | 0.5456 | 0.3630 | 0.1097 | — |
| 4.5 | deneysel | Hayır | 28 | meta | 0.7222 | 0.5204 | 0.1810 | — |
| 4.5 | deneysel | Hayır | 28 | motor | 0.7239 | 0.5217 | 0.1827 | — |
| 4.5 | deneysel | Hayır | 28 | nesine | 0.8234 | 0.5828 | 0.2870 | — |
| 4.5 | yetersiz_ornek | Hayır | 87 | meta | 0.6157 | 0.4228 | 0.0774 | — |
| 4.5 | yetersiz_ornek | Hayır | 87 | motor | 0.6157 | 0.4228 | 0.0774 | — |
| 4.5 | yetersiz_ornek | Hayır | 87 | nesine | 0.6744 | 0.4535 | 0.1626 | — |
| Dep 1.5 | deneysel | Hayır | 207 | meta | 0.6543 | 0.4625 | 0.0222 | — |
| Dep 1.5 | deneysel | Hayır | 207 | motor | 0.6543 | 0.4625 | 0.0261 | — |
| Dep 1.5 | deneysel | Hayır | 207 | nesine | 0.6648 | 0.4710 | 0.0803 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 62 | meta | 0.6443 | 0.4520 | 0.0563 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 62 | motor | 0.6443 | 0.4520 | 0.0563 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 62 | nesine | 0.6493 | 0.4519 | 0.0924 | — |
| En Çok Gol Yarı | deneysel | Hayır | 236 | meta | 1.0523 | 0.6335 | 0.0442 | — |
| En Çok Gol Yarı | deneysel | Hayır | 236 | motor | 1.0523 | 0.6335 | 0.0442 | — |
| En Çok Gol Yarı | deneysel | Hayır | 236 | nesine | 1.0517 | 0.6324 | 0.0217 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 66 | meta | 1.0705 | 0.6481 | 0.0181 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 66 | motor | 1.0705 | 0.6481 | 0.0181 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 66 | nesine | 1.0716 | 0.6493 | 0.0309 | — |
| Ev 1.5 | deneysel | Hayır | 256 | meta | 0.6481 | 0.4566 | 0.0582 | — |
| Ev 1.5 | deneysel | Hayır | 256 | motor | 0.6480 | 0.4566 | 0.0581 | — |
| Ev 1.5 | deneysel | Hayır | 256 | nesine | 0.6444 | 0.4539 | 0.0184 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | meta | 0.6132 | 0.4214 | 0.1049 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | motor | 0.6132 | 0.4214 | 0.1049 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | nesine | 0.6065 | 0.4111 | 0.0899 | — |
| Gol Aralığı | deneysel | Hayır | 241 | meta | 1.2284 | 0.6834 | 0.0522 | — |
| Gol Aralığı | deneysel | Hayır | 241 | motor | 1.2284 | 0.6835 | 0.0536 | — |
| Gol Aralığı | deneysel | Hayır | 241 | nesine | 1.2328 | 0.6867 | 0.0773 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 68 | meta | 1.2827 | 0.6987 | 0.0222 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 68 | motor | 1.2827 | 0.6987 | 0.0222 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 68 | nesine | 1.3015 | 0.7050 | 0.0665 | — |
| Hnd(+1) | deneysel | Hayır | 159 | meta | 0.9171 | 0.5343 | 0.0486 | — |
| Hnd(+1) | deneysel | Hayır | 159 | motor | 0.9172 | 0.5344 | 0.0560 | — |
| Hnd(+1) | deneysel | Hayır | 159 | nesine | 0.9481 | 0.5487 | 0.0897 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 53 | meta | 0.9016 | 0.5254 | 0.1307 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 53 | motor | 0.9016 | 0.5254 | 0.1307 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 53 | nesine | 0.8968 | 0.5189 | 0.0608 | — |
| Hnd(-1) | deneysel | Hayır | 209 | meta | 0.9934 | 0.5897 | 0.0487 | — |
| Hnd(-1) | deneysel | Hayır | 209 | motor | 0.9935 | 0.5897 | 0.0488 | — |
| Hnd(-1) | deneysel | Hayır | 209 | nesine | 1.0192 | 0.6023 | 0.0758 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 73 | meta | 0.9331 | 0.5533 | 0.0552 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 73 | motor | 0.9331 | 0.5533 | 0.0552 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 73 | nesine | 0.9284 | 0.5502 | 0.0991 | — |
| KG | deneysel | Hayır | 293 | meta | 0.6685 | 0.4757 | 0.0361 | — |
| KG | deneysel | Hayır | 293 | motor | 0.6685 | 0.4756 | 0.0360 | — |
| KG | deneysel | Hayır | 293 | nesine | 0.6709 | 0.4777 | 0.0313 | — |
| KG | yetersiz_ornek | Hayır | 76 | meta | 0.6738 | 0.4809 | 0.0565 | — |
| KG | yetersiz_ornek | Hayır | 76 | motor | 0.6738 | 0.4809 | 0.0565 | — |
| KG | yetersiz_ornek | Hayır | 76 | nesine | 0.6879 | 0.4921 | 0.0710 | — |
| MS | deneysel | Hayır | 282 | meta | 0.9927 | 0.5961 | 0.0411 | — |
| MS | deneysel | Hayır | 282 | motor | 0.9924 | 0.5960 | 0.0416 | — |
| MS | deneysel | Hayır | 282 | nesine | 1.0036 | 0.6028 | 0.0847 | — |
| MS | deneysel | Evet | 92 | meta | 0.9786 | 0.5821 | 0.0980 | — |
| MS | deneysel | Evet | 92 | motor | 0.9774 | 0.5814 | 0.1215 | — |
| MS | deneysel | Evet | 92 | nesine | 0.9729 | 0.5775 | 0.1028 | — |
| MS | deneysel | Evet | 92 | pro | 0.9954 | 0.5949 | 0.0730 | — |
| MS & 2.5 | deneysel | Hayır | 168 | meta | 1.5927 | 0.7551 | 0.0693 | — |
| MS & 2.5 | deneysel | Hayır | 168 | motor | 1.5924 | 0.7550 | 0.0796 | — |
| MS & 2.5 | deneysel | Hayır | 168 | nesine | 1.5941 | 0.7539 | 0.0515 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 86 | meta | 1.6182 | 0.7795 | 0.1539 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 86 | motor | 1.6182 | 0.7795 | 0.1539 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 86 | nesine | 1.6357 | 0.7887 | 0.1382 | — |
| MS & KG | deneysel | Hayır | 240 | meta | 1.6064 | 0.7738 | 0.0382 | — |
| MS & KG | deneysel | Hayır | 240 | motor | 1.6062 | 0.7739 | 0.0406 | — |
| MS & KG | deneysel | Hayır | 240 | nesine | 1.6098 | 0.7744 | 0.0328 | — |
| MS & KG | yetersiz_ornek | Hayır | 67 | meta | 1.5759 | 0.7566 | 0.0206 | — |
| MS & KG | yetersiz_ornek | Hayır | 67 | motor | 1.5759 | 0.7566 | 0.0206 | — |
| MS & KG | yetersiz_ornek | Hayır | 67 | nesine | 1.9679 | 0.8603 | 0.0971 | — |
| İY | deneysel | Hayır | 208 | meta | 1.0220 | 0.6190 | 0.0442 | — |
| İY | deneysel | Hayır | 208 | motor | 1.0218 | 0.6190 | 0.0443 | — |
| İY | deneysel | Hayır | 208 | nesine | 1.0170 | 0.6169 | 0.0219 | — |
| İY 1.5 | deneysel | Hayır | 267 | meta | 0.6720 | 0.4791 | 0.0591 | — |
| İY 1.5 | deneysel | Hayır | 267 | motor | 0.6718 | 0.4790 | 0.0620 | — |
| İY 1.5 | deneysel | Hayır | 267 | nesine | 0.6826 | 0.4880 | 0.0638 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | meta | 0.6291 | 0.4365 | 0.1296 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | motor | 0.6291 | 0.4365 | 0.1296 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | nesine | 0.6346 | 0.4396 | 0.1799 | — |
| İY KG | deneysel | Hayır | 118 | meta | 0.5776 | 0.3872 | 0.0428 | — |
| İY KG | deneysel | Hayır | 118 | motor | 0.5774 | 0.3871 | 0.0419 | — |
| İY KG | deneysel | Hayır | 118 | nesine | 0.6405 | 0.4179 | 0.1590 | — |
| İY KG | yetersiz_ornek | Hayır | 82 | meta | 0.4815 | 0.3028 | 0.0573 | — |
| İY KG | yetersiz_ornek | Hayır | 82 | motor | 0.4815 | 0.3028 | 0.0573 | — |
| İY KG | yetersiz_ornek | Hayır | 82 | nesine | 0.4958 | 0.3066 | 0.0624 | — |
| İY/MS | deneysel | Hayır | 208 | meta | 1.9653 | 0.8264 | 0.0468 | — |
| İY/MS | deneysel | Hayır | 208 | motor | 1.9652 | 0.8261 | 0.0492 | — |
| İY/MS | deneysel | Hayır | 208 | nesine | 1.9817 | 0.8295 | 0.0613 | — |

## İlk Motor ve piyasa motoru (yalnız ortak maçlar)

| Pazar | Maç | İlk log-loss | Temel log-loss | İlk Brier | Temel Brier |
|---|---:|---:|---:|---:|---:|
| 1.5 | 106 | 0.6142 | 0.5766 | 0.4145 | 0.3890 |
| 2.5 | 206 | 0.7273 | 0.6736 | 0.5242 | 0.4791 |
| 2.5 & KG | 203 | 1.2446 | 1.1788 | 0.6743 | 0.6430 |
| 2Y | 211 | 1.0513 | 1.0415 | 0.6393 | 0.6301 |
| 2Y KG | 189 | 0.5881 | 0.5788 | 0.3989 | 0.3916 |
| 3.5 | 197 | 0.6948 | 0.6553 | 0.4955 | 0.4645 |
| 4.5 | 79 | 0.7252 | 0.6758 | 0.5095 | 0.4760 |
| KG | 207 | 0.6776 | 0.6587 | 0.4840 | 0.4661 |
| MS | 205 | 1.0159 | 0.9841 | 0.6107 | 0.5894 |
| MS & 2.5 | 189 | 1.6449 | 1.5862 | 0.7824 | 0.7577 |
| İY | 173 | 1.0449 | 1.0277 | 0.6343 | 0.6213 |
| İY 1.5 | 197 | 0.6967 | 0.6705 | 0.5008 | 0.4781 |
| İY KG | 136 | 0.5683 | 0.5567 | 0.3780 | 0.3685 |
| İY/MS | 173 | 1.9868 | 1.9540 | 0.8363 | 0.8209 |

## İlk Motor, Kapanış ve Nesine (aynı üçlü örnek)

Yalnız sonuçlanmış ve tahmin dondurulurken kaynak zamanı doğrulanmış maçlar. Kapanış, o anda kayıtlı piyasa-temelli motordur; daha sonra oluşan kapanış fiyatı değildir. Nesine, aynı satırdaki marjı çıkarılmış olasılıktır. Sıra: İlk / Kapanış / Nesine. Daha düşük kayıp ve Brier daha iyi. Bu tablo kârlılık veya kaynak bağımsızlığı kanıtı değildir.

| Pazar | Ortak/taze | İlk doğru | Kapanış doğru | Nesine doğru | Log-loss (İ/K/N) | Brier (İ/K/N) |
|---|---:|---:|---:|---:|---:|---:|
| 1.5 | 106/168 | 76/106 | 77/106 | 77/106 | 0.6142 / 0.5766 / 0.6163 | 0.4145 / 0.3890 / 0.4124 |
| 2.5 | 206/353 | 114/206 | 131/206 | 132/206 | 0.7273 / 0.6736 / 0.6824 | 0.5242 / 0.4791 / 0.4833 |
| 2.5 & KG | 203/307 | 93/203 | 103/203 | 102/203 | 1.2446 / 1.1788 / 1.1845 | 0.6743 / 0.6430 / 0.6435 |
| 2Y | 211/385 | 101/211 | 96/211 | 96/211 | 1.0513 / 1.0415 / 1.0415 | 0.6393 / 0.6301 / 0.6298 |
| 2Y KG | 189/319 | 137/189 | 136/189 | 136/189 | 0.5881 / 0.5788 / 0.5795 | 0.3989 / 0.3916 / 0.3932 |
| 3.5 | 197/302 | 118/197 | 120/197 | 120/197 | 0.6948 / 0.6553 / 0.6641 | 0.4955 / 0.4645 / 0.4732 |
| 4.5 | 79/115 | 50/79 | 52/79 | 52/79 | 0.7252 / 0.6758 / 0.7726 | 0.5095 / 0.4760 / 0.5277 |
| Dep 1.5 | 0/269 | — | — | — | — | — |
| En Çok Gol Yarı | 0/302 | — | — | — | — | — |
| Ev 1.5 | 0/310 | — | — | — | — | — |
| Gol Aralığı | 0/309 | — | — | — | — | — |
| Hnd(+1) | 0/212 | — | — | — | — | — |
| Hnd(-1) | 0/282 | — | — | — | — | — |
| KG | 207/369 | 124/207 | 131/207 | 131/207 | 0.6776 / 0.6587 / 0.6550 | 0.4840 / 0.4661 / 0.4627 |
| MS | 205/374 | 110/205 | 105/205 | 105/205 | 1.0159 / 0.9841 / 0.9825 | 0.6107 / 0.5894 / 0.5891 |
| MS & 2.5 | 189/254 | 66/189 | 65/189 | 66/189 | 1.6449 / 1.5862 / 1.5851 | 0.7824 / 0.7577 / 0.7578 |
| MS & KG | 0/307 | — | — | — | — | — |
| İY | 173/208 | 77/173 | 81/173 | 81/173 | 1.0449 / 1.0277 / 1.0228 | 0.6343 / 0.6213 / 0.6186 |
| İY 1.5 | 197/322 | 108/197 | 116/197 | 117/197 | 0.6967 / 0.6705 / 0.6785 | 0.5008 / 0.4781 / 0.4854 |
| İY KG | 136/200 | 104/136 | 104/136 | 104/136 | 0.5683 / 0.5567 / 0.6075 | 0.3780 / 0.3685 / 0.3920 |
| İY/MS | 173/208 | 48/173 | 52/173 | 52/173 | 1.9868 / 1.9540 / 1.9693 | 0.8363 / 0.8209 / 0.8221 |

### Üçünün de en olası seçimine gerçek Nesine oranı olan ortak maçlar

| Pazar | Ortak maç | İlk doğru | Kapanış doğru | Nesine doğru |
|---|---:|---:|---:|---:|
| 1.5 | 106 | 76/106 | 77/106 | 77/106 |
| 2.5 | 206 | 114/206 | 131/206 | 132/206 |
| 2.5 & KG | 203 | 93/203 | 103/203 | 102/203 |
| 2Y | 211 | 101/211 | 96/211 | 96/211 |
| 2Y KG | 189 | 137/189 | 136/189 | 136/189 |
| 3.5 | 197 | 118/197 | 120/197 | 120/197 |
| 4.5 | 79 | 50/79 | 52/79 | 52/79 |
| KG | 207 | 124/207 | 131/207 | 131/207 |
| MS | 205 | 110/205 | 105/205 | 105/205 |
| MS & 2.5 | 189 | 66/189 | 65/189 | 66/189 |
| İY | 173 | 77/173 | 81/173 | 81/173 |
| İY 1.5 | 197 | 108/197 | 116/197 | 117/197 |
| İY KG | 136 | 104/136 | 104/136 | 104/136 |
| İY/MS | 173 | 48/173 | 52/173 | 52/173 |

## Meta modelin en olası sonucuna göre oran bantları

Alt sınır dahil. Bu tablo seçim veya getiri raporu değildir.

| Pazar | Durum | Pro dahil | Oran | Maç | İsabet | ECE |
|---|---|---|---|---:|---:|---:|
| 1.5 | deneysel | Hayır | 1–1.25 | 101 | 80.2% | 0.0549 |
| 1.5 | deneysel | Hayır | 1.25–1.3 | 4 | 75.0% | 0.1075 |
| 1.5 | deneysel | Hayır | 1.3–1.5 | 5 | 0.0% | 0.6009 |
| 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 43 | 69.8% | 0.0800 |
| 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 4 | 100.0% | 0.3537 |
| 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 10 | 40.0% | 0.1994 |
| 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 1 | 100.0% | 0.4486 |
| 2.5 | deneysel | Hayır | 1–1.25 | 60 | 61.7% | 0.0903 |
| 2.5 | deneysel | Hayır | 1.25–1.3 | 20 | 70.0% | 0.0561 |
| 2.5 | deneysel | Hayır | 1.3–1.5 | 170 | 56.5% | 0.0502 |
| 2.5 | deneysel | Hayır | 1.5–1.8 | 103 | 60.2% | 0.0758 |
| 2.5 & KG | deneysel | Hayır | 1.25–1.3 | 1 | 100.0% | 0.3775 |
| 2.5 & KG | deneysel | Hayır | 1.3–1.5 | 30 | 50.0% | 0.0750 |
| 2.5 & KG | deneysel | Hayır | 1.5–1.8 | 105 | 52.4% | 0.0376 |
| 2.5 & KG | deneysel | Hayır | 1.8–2.2 | 104 | 46.2% | 0.0473 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.3–1.5 | 3 | 33.3% | 0.2070 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.5–1.8 | 39 | 41.0% | 0.0831 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.8–2.2 | 22 | 31.8% | 0.1190 |
| 2.5 & KG | yetersiz_ornek | Hayır | 2.2–3 | 3 | 33.3% | 0.0410 |
| 2Y | deneysel | Hayır | 1–1.25 | 11 | 63.6% | 0.1540 |
| 2Y | deneysel | Hayır | 1.25–1.3 | 5 | 40.0% | 0.2713 |
| 2Y | deneysel | Hayır | 1.3–1.5 | 23 | 65.2% | 0.1490 |
| 2Y | deneysel | Hayır | 1.5–1.8 | 64 | 59.4% | 0.0883 |
| 2Y | deneysel | Hayır | 1.8–2.2 | 139 | 42.4% | 0.0214 |
| 2Y | deneysel | Hayır | 2.2–3 | 72 | 33.3% | 0.0352 |
| 2Y | yetersiz_ornek | Hayır | 1–1.25 | 5 | 80.0% | 0.3393 |
| 2Y | yetersiz_ornek | Hayır | 1.3–1.5 | 9 | 66.7% | 0.2679 |
| 2Y | yetersiz_ornek | Hayır | 1.5–1.8 | 10 | 40.0% | 0.1157 |
| 2Y | yetersiz_ornek | Hayır | 1.8–2.2 | 37 | 40.5% | 0.0678 |
| 2Y | yetersiz_ornek | Hayır | 2.2–3 | 10 | 30.0% | 0.0603 |
| 2Y KG | deneysel | Hayır | 1–1.25 | 224 | 75.0% | 0.0274 |
| 2Y KG | deneysel | Hayır | 1.25–1.3 | 23 | 52.2% | 0.1366 |
| 2Y KG | deneysel | Hayır | 1.3–1.5 | 18 | 55.6% | 0.0601 |
| 2Y KG | yetersiz_ornek | Hayır | 1–1.25 | 48 | 79.2% | 0.0688 |
| 2Y KG | yetersiz_ornek | Hayır | 1.25–1.3 | 3 | 66.7% | 0.0070 |
| 2Y KG | yetersiz_ornek | Hayır | 1.3–1.5 | 2 | 50.0% | 0.0644 |
| 2Y KG | yetersiz_ornek | Hayır | 1.5–1.8 | 1 | 100.0% | 0.4537 |
| 3.5 | deneysel | Hayır | 1–1.25 | 101 | 64.4% | 0.0920 |
| 3.5 | deneysel | Hayır | 1.25–1.3 | 32 | 68.8% | 0.0246 |
| 3.5 | deneysel | Hayır | 1.3–1.5 | 62 | 43.5% | 0.1719 |
| 3.5 | deneysel | Hayır | 1.5–1.8 | 35 | 60.0% | 0.0683 |
| 3.5 | yetersiz_ornek | Hayır | 1–1.25 | 16 | 87.5% | 0.1599 |
| 3.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 7 | 85.7% | 0.2039 |
| 3.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 44 | 72.7% | 0.1363 |
| 3.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 5 | 40.0% | 0.1301 |
| 4.5 | deneysel | Hayır | 1–1.25 | 27 | 59.3% | 0.1716 |
| 4.5 | deneysel | Hayır | 1.3–1.5 | 1 | 100.0% | 0.4334 |
| 4.5 | yetersiz_ornek | Hayır | 1–1.25 | 73 | 69.9% | 0.0655 |
| 4.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 6 | 83.3% | 0.1889 |
| 4.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 8 | 62.5% | 0.1020 |
| Dep 1.5 | deneysel | Hayır | 1–1.25 | 75 | 74.7% | 0.0362 |
| Dep 1.5 | deneysel | Hayır | 1.25–1.3 | 29 | 58.6% | 0.0636 |
| Dep 1.5 | deneysel | Hayır | 1.3–1.5 | 71 | 50.7% | 0.0781 |
| Dep 1.5 | deneysel | Hayır | 1.5–1.8 | 32 | 59.4% | 0.0745 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 14 | 78.6% | 0.0656 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 11 | 90.9% | 0.2598 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 24 | 50.0% | 0.0899 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 13 | 46.2% | 0.0641 |
| En Çok Gol Yarı | deneysel | Hayır | 1.5–1.8 | 66 | 54.5% | 0.0826 |
| En Çok Gol Yarı | deneysel | Hayır | 1.8–2.2 | 170 | 47.1% | 0.0293 |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 1.5–1.8 | 22 | 45.5% | 0.0083 |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 1.8–2.2 | 44 | 43.2% | 0.0230 |
| Ev 1.5 | deneysel | Hayır | 1–1.25 | 50 | 74.0% | 0.0296 |
| Ev 1.5 | deneysel | Hayır | 1.25–1.3 | 27 | 63.0% | 0.0201 |
| Ev 1.5 | deneysel | Hayır | 1.3–1.5 | 108 | 64.8% | 0.1036 |
| Ev 1.5 | deneysel | Hayır | 1.5–1.8 | 71 | 54.9% | 0.0237 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 12 | 83.3% | 0.1650 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 7 | 85.7% | 0.2162 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 20 | 70.0% | 0.1022 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 15 | 53.3% | 0.0085 |
| Gol Aralığı | deneysel | Hayır | 1.5–1.8 | 134 | 41.0% | 0.0591 |
| Gol Aralığı | deneysel | Hayır | 1.8–2.2 | 101 | 39.6% | 0.0348 |
| Gol Aralığı | deneysel | Hayır | 2.2–3 | 6 | 16.7% | 0.1910 |
| Gol Aralığı | yetersiz_ornek | Hayır | 1.5–1.8 | 28 | 53.6% | 0.0679 |
| Gol Aralığı | yetersiz_ornek | Hayır | 1.8–2.2 | 33 | 36.4% | 0.0724 |
| Gol Aralığı | yetersiz_ornek | Hayır | 2.2–3 | 7 | 28.6% | 0.0711 |
| Hnd(+1) | deneysel | Hayır | 1–1.25 | 68 | 69.1% | 0.0790 |
| Hnd(+1) | deneysel | Hayır | 1.25–1.3 | 20 | 65.0% | 0.0759 |
| Hnd(+1) | deneysel | Hayır | 1.3–1.5 | 38 | 55.3% | 0.0215 |
| Hnd(+1) | deneysel | Hayır | 1.5–1.8 | 23 | 52.2% | 0.0530 |
| Hnd(+1) | deneysel | Hayır | 1.8–2.2 | 10 | 40.0% | 0.1763 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1–1.25 | 12 | 66.7% | 0.1814 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.25–1.3 | 3 | 100.0% | 0.3633 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.3–1.5 | 14 | 64.3% | 0.2180 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.5–1.8 | 17 | 58.8% | 0.1101 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.8–2.2 | 7 | 42.9% | 0.1310 |
| Hnd(-1) | deneysel | Hayır | 1–1.25 | 36 | 69.4% | 0.0974 |
| Hnd(-1) | deneysel | Hayır | 1.25–1.3 | 20 | 75.0% | 0.1176 |
| Hnd(-1) | deneysel | Hayır | 1.3–1.5 | 58 | 53.4% | 0.0341 |
| Hnd(-1) | deneysel | Hayır | 1.5–1.8 | 68 | 41.2% | 0.0621 |
| Hnd(-1) | deneysel | Hayır | 1.8–2.2 | 27 | 44.4% | 0.1185 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1–1.25 | 14 | 71.4% | 0.0127 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.25–1.3 | 7 | 100.0% | 0.3721 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.3–1.5 | 19 | 57.9% | 0.0956 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.5–1.8 | 20 | 40.0% | 0.1190 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.8–2.2 | 13 | 38.5% | 0.0534 |
| KG | deneysel | Hayır | 1–1.25 | 23 | 60.9% | 0.1719 |
| KG | deneysel | Hayır | 1.25–1.3 | 21 | 66.7% | 0.0313 |
| KG | deneysel | Hayır | 1.3–1.5 | 148 | 60.1% | 0.0333 |
| KG | deneysel | Hayır | 1.5–1.8 | 101 | 61.4% | 0.0869 |
| KG | yetersiz_ornek | Hayır | 1–1.25 | 8 | 62.5% | 0.0826 |
| KG | yetersiz_ornek | Hayır | 1.25–1.3 | 4 | 75.0% | 0.1326 |
| KG | yetersiz_ornek | Hayır | 1.3–1.5 | 39 | 59.0% | 0.0569 |
| KG | yetersiz_ornek | Hayır | 1.5–1.8 | 25 | 60.0% | 0.0776 |
| MS | deneysel | Hayır | 1–1.25 | 37 | 73.0% | 0.0235 |
| MS | deneysel | Hayır | 1.25–1.3 | 9 | 55.6% | 0.0897 |
| MS | deneysel | Hayır | 1.3–1.5 | 53 | 56.6% | 0.0219 |
| MS | deneysel | Hayır | 1.5–1.8 | 81 | 51.9% | 0.0711 |
| MS | deneysel | Hayır | 1.8–2.2 | 89 | 39.3% | 0.0269 |
| MS | deneysel | Hayır | 2.2–3 | 13 | 23.1% | 0.1306 |
| MS | deneysel | Evet | 1–1.25 | 10 | 80.0% | 0.2645 |
| MS | deneysel | Evet | 1.25–1.3 | 4 | 100.0% | 0.3516 |
| MS | deneysel | Evet | 1.3–1.5 | 8 | 62.5% | 0.3533 |
| MS | deneysel | Evet | 1.5–1.8 | 25 | 56.0% | 0.1166 |
| MS | deneysel | Evet | 1.8–2.2 | 39 | 43.6% | 0.0767 |
| MS | deneysel | Evet | 2.2–3 | 6 | 16.7% | 0.2099 |
| MS & 2.5 | deneysel | Hayır | 1–1.25 | 1 | 0.0% | 0.7558 |
| MS & 2.5 | deneysel | Hayır | 1.25–1.3 | 1 | 100.0% | 0.3592 |
| MS & 2.5 | deneysel | Hayır | 1.3–1.5 | 4 | 75.0% | 0.4795 |
| MS & 2.5 | deneysel | Hayır | 1.5–1.8 | 18 | 55.6% | 0.1451 |
| MS & 2.5 | deneysel | Hayır | 1.8–2.2 | 27 | 55.6% | 0.1482 |
| MS & 2.5 | deneysel | Hayır | 2.2–3 | 74 | 32.4% | 0.0938 |
| MS & 2.5 | deneysel | Hayır | 3–5 | 43 | 23.3% | 0.0112 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1–1.25 | 5 | 40.0% | 0.3094 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 1 | 100.0% | 0.3408 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 5 | 80.0% | 0.4671 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 9 | 44.4% | 0.2534 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1.8–2.2 | 13 | 23.1% | 0.1769 |
| MS & 2.5 | yetersiz_ornek | Hayır | 2.2–3 | 42 | 21.4% | 0.1055 |
| MS & 2.5 | yetersiz_ornek | Hayır | 3–5 | 11 | 18.2% | 0.0622 |
| MS & KG | deneysel | Hayır | 1–1.25 | 1 | 100.0% | 0.3212 |
| MS & KG | deneysel | Hayır | 1.3–1.5 | 2 | 50.0% | 0.5406 |
| MS & KG | deneysel | Hayır | 1.5–1.8 | 8 | 50.0% | 0.0233 |
| MS & KG | deneysel | Hayır | 1.8–2.2 | 19 | 31.6% | 0.1673 |
| MS & KG | deneysel | Hayır | 2.2–3 | 101 | 33.7% | 0.0277 |
| MS & KG | deneysel | Hayır | 3–5 | 109 | 28.4% | 0.0526 |
| MS & KG | yetersiz_ornek | Hayır | 1.3–1.5 | 3 | 33.3% | 0.2078 |
| MS & KG | yetersiz_ornek | Hayır | 1.5–1.8 | 4 | 50.0% | 0.0299 |
| MS & KG | yetersiz_ornek | Hayır | 1.8–2.2 | 4 | 50.0% | 0.3295 |
| MS & KG | yetersiz_ornek | Hayır | 2.2–3 | 11 | 27.3% | 0.0753 |
| MS & KG | yetersiz_ornek | Hayır | 3–5 | 22 | 22.7% | 0.0206 |
| MS & KG | yetersiz_ornek | Hayır | 5–10 | 11 | 18.2% | 0.1278 |
| MS & KG | yetersiz_ornek | Hayır | 10+ | 12 | 58.3% | 0.2534 |
| İY | deneysel | Hayır | 1.3–1.5 | 6 | 83.3% | 0.2549 |
| İY | deneysel | Hayır | 1.5–1.8 | 43 | 58.1% | 0.1471 |
| İY | deneysel | Hayır | 1.8–2.2 | 144 | 39.6% | 0.0192 |
| İY | deneysel | Hayır | 2.2–3 | 15 | 46.7% | 0.0949 |
| İY 1.5 | deneysel | Hayır | 1–1.25 | 63 | 65.1% | 0.0422 |
| İY 1.5 | deneysel | Hayır | 1.25–1.3 | 33 | 60.6% | 0.0490 |
| İY 1.5 | deneysel | Hayır | 1.3–1.5 | 126 | 58.7% | 0.0575 |
| İY 1.5 | deneysel | Hayır | 1.5–1.8 | 45 | 62.2% | 0.0946 |
| İY 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 11 | 45.5% | 0.2332 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 6 | 100.0% | 0.3477 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 32 | 71.9% | 0.2217 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 6 | 50.0% | 0.0304 |
| İY KG | deneysel | Hayır | 1–1.25 | 118 | 74.6% | 0.0428 |
| İY KG | yetersiz_ornek | Hayır | 1–1.25 | 80 | 82.5% | 0.0623 |
| İY KG | yetersiz_ornek | Hayır | 1.25–1.3 | 1 | 0.0% | 0.6524 |
| İY KG | yetersiz_ornek | Hayır | 1.3–1.5 | 1 | 100.0% | 0.3625 |
| İY/MS | deneysel | Hayır | 1.3–1.5 | 3 | 33.3% | 0.2386 |
| İY/MS | deneysel | Hayır | 1.5–1.8 | 22 | 59.1% | 0.1238 |
| İY/MS | deneysel | Hayır | 1.8–2.2 | 33 | 24.2% | 0.1425 |
| İY/MS | deneysel | Hayır | 2.2–3 | 89 | 31.5% | 0.0813 |
| İY/MS | deneysel | Hayır | 3–5 | 61 | 18.0% | 0.0776 |

## Gerçek Nesine oranı olan seçimler: doğru, yanlış ve kapsama

Her motorun en olası sonucu alınır; bu sonucun gerçek oranı yoksa alternatif seçilmez. İlk ve Pro karşılaştırmaları, her iki tahmin de mevcut ve her iki tercihin gerçek fiyatı varken aynı maçlarda yapılır. Kapsama, ilgili sonuçlanmış gruptaki paydır. Bu tablo onay veya getiri değildir.

| Pazar | Motor | Maç | Doğru | Yanlış | İsabet | Kapsama |
|---|---|---:|---:|---:|---:|---:|
| 1.5 | Meta | 168 | 123 | 45 | 73.2% | 100.0% |
| 1.5 | Temel motor | 168 | 123 | 45 | 73.2% | 100.0% |
| 1.5 | Nesine | 168 | 123 | 45 | 73.2% | 100.0% |
| 1.5 | İlk Motor | 106 | 76 | 30 | 71.7% | 100.0% |
| 1.5 | Temel motor (aynı maçlar) | 106 | 77 | 29 | 72.6% | 100.0% |
| 2.5 | Meta | 353 | 209 | 144 | 59.2% | 100.0% |
| 2.5 | Temel motor | 353 | 209 | 144 | 59.2% | 100.0% |
| 2.5 | Nesine | 353 | 209 | 144 | 59.2% | 100.0% |
| 2.5 | İlk Motor | 206 | 114 | 92 | 55.3% | 100.0% |
| 2.5 | Temel motor (aynı maçlar) | 206 | 131 | 75 | 63.6% | 100.0% |
| 2.5 & KG | Meta | 307 | 144 | 163 | 46.9% | 100.0% |
| 2.5 & KG | Temel motor | 307 | 144 | 163 | 46.9% | 100.0% |
| 2.5 & KG | Nesine | 307 | 142 | 165 | 46.3% | 100.0% |
| 2.5 & KG | İlk Motor | 203 | 93 | 110 | 45.8% | 100.0% |
| 2.5 & KG | Temel motor (aynı maçlar) | 203 | 103 | 100 | 50.7% | 100.0% |
| 2Y | Meta | 385 | 177 | 208 | 46.0% | 100.0% |
| 2Y | Temel motor | 385 | 177 | 208 | 46.0% | 100.0% |
| 2Y | Nesine | 385 | 178 | 207 | 46.2% | 100.0% |
| 2Y | İlk Motor | 211 | 101 | 110 | 47.9% | 100.0% |
| 2Y | Temel motor (aynı maçlar) | 211 | 96 | 115 | 45.5% | 100.0% |
| 2Y KG | Meta | 319 | 232 | 87 | 72.7% | 100.0% |
| 2Y KG | Temel motor | 319 | 232 | 87 | 72.7% | 100.0% |
| 2Y KG | Nesine | 319 | 232 | 87 | 72.7% | 100.0% |
| 2Y KG | İlk Motor | 189 | 137 | 52 | 72.5% | 100.0% |
| 2Y KG | Temel motor (aynı maçlar) | 189 | 136 | 53 | 72.0% | 100.0% |
| 3.5 | Meta | 302 | 189 | 113 | 62.6% | 100.0% |
| 3.5 | Temel motor | 302 | 189 | 113 | 62.6% | 100.0% |
| 3.5 | Nesine | 302 | 188 | 114 | 62.3% | 100.0% |
| 3.5 | İlk Motor | 197 | 118 | 79 | 59.9% | 100.0% |
| 3.5 | Temel motor (aynı maçlar) | 197 | 120 | 77 | 60.9% | 100.0% |
| 4.5 | Meta | 115 | 78 | 37 | 67.8% | 100.0% |
| 4.5 | Temel motor | 115 | 78 | 37 | 67.8% | 100.0% |
| 4.5 | Nesine | 115 | 78 | 37 | 67.8% | 100.0% |
| 4.5 | İlk Motor | 79 | 50 | 29 | 63.3% | 100.0% |
| 4.5 | Temel motor (aynı maçlar) | 79 | 52 | 27 | 65.8% | 100.0% |
| Dep 1.5 | Meta | 269 | 167 | 102 | 62.1% | 100.0% |
| Dep 1.5 | Temel motor | 269 | 167 | 102 | 62.1% | 100.0% |
| Dep 1.5 | Nesine | 269 | 162 | 107 | 60.2% | 100.0% |
| En Çok Gol Yarı | Meta | 302 | 145 | 157 | 48.0% | 100.0% |
| En Çok Gol Yarı | Temel motor | 302 | 145 | 157 | 48.0% | 100.0% |
| En Çok Gol Yarı | Nesine | 302 | 145 | 157 | 48.0% | 100.0% |
| Ev 1.5 | Meta | 310 | 201 | 109 | 64.8% | 100.0% |
| Ev 1.5 | Temel motor | 310 | 201 | 109 | 64.8% | 100.0% |
| Ev 1.5 | Nesine | 310 | 198 | 112 | 63.9% | 100.0% |
| Gol Aralığı | Meta | 309 | 125 | 184 | 40.5% | 100.0% |
| Gol Aralığı | Temel motor | 309 | 125 | 184 | 40.5% | 100.0% |
| Gol Aralığı | Nesine | 309 | 125 | 184 | 40.5% | 100.0% |
| Hnd(+1) | Meta | 212 | 130 | 82 | 61.3% | 100.0% |
| Hnd(+1) | Temel motor | 212 | 130 | 82 | 61.3% | 100.0% |
| Hnd(+1) | Nesine | 212 | 131 | 81 | 61.8% | 100.0% |
| Hnd(-1) | Meta | 282 | 152 | 130 | 53.9% | 100.0% |
| Hnd(-1) | Temel motor | 282 | 152 | 130 | 53.9% | 100.0% |
| Hnd(-1) | Nesine | 282 | 154 | 128 | 54.6% | 100.0% |
| KG | Meta | 369 | 225 | 144 | 61.0% | 100.0% |
| KG | Temel motor | 369 | 225 | 144 | 61.0% | 100.0% |
| KG | Nesine | 369 | 220 | 149 | 59.6% | 100.0% |
| KG | İlk Motor | 207 | 124 | 83 | 59.9% | 100.0% |
| KG | Temel motor (aynı maçlar) | 207 | 131 | 76 | 63.3% | 100.0% |
| MS | Meta | 374 | 191 | 183 | 51.1% | 100.0% |
| MS | Temel motor | 374 | 192 | 182 | 51.3% | 100.0% |
| MS | Nesine | 374 | 192 | 182 | 51.3% | 100.0% |
| MS | İlk Motor | 205 | 110 | 95 | 53.7% | 100.0% |
| MS | Temel motor (aynı maçlar) | 205 | 105 | 100 | 51.2% | 100.0% |
| MS | Pro | 92 | 51 | 41 | 55.4% | 100.0% |
| MS | Temel motor (Pro ile aynı maçlar) | 92 | 50 | 42 | 54.3% | 100.0% |
| MS & 2.5 | Meta | 254 | 88 | 166 | 34.6% | 100.0% |
| MS & 2.5 | Temel motor | 254 | 88 | 166 | 34.6% | 100.0% |
| MS & 2.5 | Nesine | 254 | 89 | 165 | 35.0% | 100.0% |
| MS & 2.5 | İlk Motor | 189 | 66 | 123 | 34.9% | 100.0% |
| MS & 2.5 | Temel motor (aynı maçlar) | 189 | 65 | 124 | 34.4% | 100.0% |
| MS & KG | Meta | 307 | 99 | 208 | 32.2% | 100.0% |
| MS & KG | Temel motor | 307 | 99 | 208 | 32.2% | 100.0% |
| MS & KG | Nesine | 307 | 90 | 217 | 29.3% | 100.0% |
| İY | Meta | 208 | 94 | 114 | 45.2% | 100.0% |
| İY | Temel motor | 208 | 94 | 114 | 45.2% | 100.0% |
| İY | Nesine | 208 | 95 | 113 | 45.7% | 100.0% |
| İY | İlk Motor | 173 | 77 | 96 | 44.5% | 100.0% |
| İY | Temel motor (aynı maçlar) | 173 | 81 | 92 | 46.8% | 100.0% |
| İY 1.5 | Meta | 322 | 200 | 122 | 62.1% | 100.0% |
| İY 1.5 | Temel motor | 322 | 200 | 122 | 62.1% | 100.0% |
| İY 1.5 | Nesine | 322 | 201 | 121 | 62.4% | 100.0% |
| İY 1.5 | İlk Motor | 197 | 108 | 89 | 54.8% | 100.0% |
| İY 1.5 | Temel motor (aynı maçlar) | 197 | 116 | 81 | 58.9% | 100.0% |
| İY KG | Meta | 200 | 155 | 45 | 77.5% | 100.0% |
| İY KG | Temel motor | 200 | 155 | 45 | 77.5% | 100.0% |
| İY KG | Nesine | 200 | 155 | 45 | 77.5% | 100.0% |
| İY KG | İlk Motor | 136 | 104 | 32 | 76.5% | 100.0% |
| İY KG | Temel motor (aynı maçlar) | 136 | 104 | 32 | 76.5% | 100.0% |
| İY/MS | Meta | 208 | 61 | 147 | 29.3% | 100.0% |
| İY/MS | Temel motor | 208 | 61 | 147 | 29.3% | 100.0% |
| İY/MS | Nesine | 208 | 61 | 147 | 29.3% | 100.0% |
| İY/MS | İlk Motor | 173 | 48 | 125 | 27.7% | 100.0% |
| İY/MS | Temel motor (aynı maçlar) | 173 | 52 | 121 | 30.1% | 100.0% |

## Üretim değerlendirmesi

Kalibrasyon ve olasılık kalitesine ek olarak, fiyatlı ortak örnekte isabet artmalı ve kapsama düşmemeli.

Hiçbir grup inceleme eşiğini geçmedi. Mevcut motorlar korunuyor.
