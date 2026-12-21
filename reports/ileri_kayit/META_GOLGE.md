# Meta model · ileriye dönük denetim

meta-v1 · 22 pazar ailesi · 7456 tekil maç-pazar kaydı · 6070 sonuçlanan kayıt.

Yalnız maç öncesinde dondurulan ilk tahmin ölçülür. Araştırma çıktısıdır. Canlı seçimleri değiştirmez. Az örnekte motor aynen korunur.

## Aynı maçlarda karşılaştırma

Kayıp ve Brier için küçük değer daha iyi. ECE, en olası sonucun 10 bantlı kalibrasyon hatasıdır. Fark aralığı meta eksi referans için gün bazlı %95 bootstrap aralığıdır. 30 günden önce aralık verilmez. Çoklu karşılaştırmalar keşif amaçlıdır.

| Pazar | Durum | Pro dahil | Maç | Kaynak | Log-loss | Brier | ECE | Fark aralığı |
|---|---|---|---:|---|---:|---:|---:|---|
| 1.5 | deneysel | Hayır | 114 | meta | 0.5435 | 0.3597 | 0.0505 | — |
| 1.5 | deneysel | Hayır | 114 | motor | 0.5430 | 0.3593 | 0.0547 | — |
| 1.5 | deneysel | Hayır | 114 | nesine | 0.5611 | 0.3702 | 0.0829 | — |
| 1.5 | yetersiz_ornek | Hayır | 58 | meta | 0.6418 | 0.4456 | 0.0866 | — |
| 1.5 | yetersiz_ornek | Hayır | 58 | motor | 0.6418 | 0.4456 | 0.0866 | — |
| 1.5 | yetersiz_ornek | Hayır | 58 | nesine | 0.7044 | 0.4785 | 0.1314 | — |
| 2.5 | deneysel | Hayır | 367 | meta | 0.6848 | 0.4906 | 0.0577 | — |
| 2.5 | deneysel | Hayır | 367 | motor | 0.6848 | 0.4906 | 0.0578 | — |
| 2.5 | deneysel | Hayır | 367 | nesine | 0.6985 | 0.4996 | 0.0668 | — |
| 2.5 & KG | deneysel | Hayır | 249 | meta | 1.1864 | 0.6473 | 0.0343 | — |
| 2.5 & KG | deneysel | Hayır | 249 | motor | 1.1863 | 0.6471 | 0.0374 | — |
| 2.5 & KG | deneysel | Hayır | 249 | nesine | 1.1948 | 0.6494 | 0.0188 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 67 | meta | 1.2754 | 0.7128 | 0.0949 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 67 | motor | 1.2754 | 0.7128 | 0.0949 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 67 | nesine | 1.3053 | 0.7313 | 0.1487 | — |
| 2Y | deneysel | Hayır | 328 | meta | 1.0505 | 0.6312 | 0.0241 | — |
| 2Y | deneysel | Hayır | 328 | motor | 1.0507 | 0.6313 | 0.0236 | — |
| 2Y | deneysel | Hayır | 328 | nesine | 1.0569 | 0.6326 | 0.0218 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | meta | 1.0198 | 0.6113 | 0.0858 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | motor | 1.0198 | 0.6113 | 0.0858 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | nesine | 1.0163 | 0.6094 | 0.0500 | — |
| 2Y KG | deneysel | Hayır | 277 | meta | 0.5809 | 0.3931 | 0.0257 | — |
| 2Y KG | deneysel | Hayır | 277 | motor | 0.5809 | 0.3931 | 0.0259 | — |
| 2Y KG | deneysel | Hayır | 277 | nesine | 0.5918 | 0.4005 | 0.0754 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | meta | 0.5416 | 0.3560 | 0.0675 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | motor | 0.5416 | 0.3560 | 0.0675 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | nesine | 0.5401 | 0.3532 | 0.1114 | — |
| 3.5 | deneysel | Hayır | 239 | meta | 0.6728 | 0.4806 | 0.0725 | — |
| 3.5 | deneysel | Hayır | 239 | motor | 0.6725 | 0.4804 | 0.0724 | — |
| 3.5 | deneysel | Hayır | 239 | nesine | 0.6939 | 0.4977 | 0.1217 | — |
| 3.5 | yetersiz_ornek | Hayır | 72 | meta | 0.5744 | 0.3859 | 0.1296 | — |
| 3.5 | yetersiz_ornek | Hayır | 72 | motor | 0.5744 | 0.3859 | 0.1296 | — |
| 3.5 | yetersiz_ornek | Hayır | 72 | nesine | 0.5456 | 0.3630 | 0.1097 | — |
| 4.5 | deneysel | Hayır | 33 | meta | 0.6986 | 0.4977 | 0.1805 | — |
| 4.5 | deneysel | Hayır | 33 | motor | 0.7002 | 0.4988 | 0.1821 | — |
| 4.5 | deneysel | Hayır | 33 | nesine | 0.7949 | 0.5537 | 0.2749 | — |
| 4.5 | yetersiz_ornek | Hayır | 87 | meta | 0.6157 | 0.4228 | 0.0774 | — |
| 4.5 | yetersiz_ornek | Hayır | 87 | motor | 0.6157 | 0.4228 | 0.0774 | — |
| 4.5 | yetersiz_ornek | Hayır | 87 | nesine | 0.6744 | 0.4535 | 0.1626 | — |
| Dep 1.5 | deneysel | Hayır | 217 | meta | 0.6461 | 0.4551 | 0.0212 | — |
| Dep 1.5 | deneysel | Hayır | 217 | motor | 0.6460 | 0.4550 | 0.0240 | — |
| Dep 1.5 | deneysel | Hayır | 217 | nesine | 0.6531 | 0.4612 | 0.0753 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 62 | meta | 0.6443 | 0.4520 | 0.0563 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 62 | motor | 0.6443 | 0.4520 | 0.0563 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 62 | nesine | 0.6493 | 0.4519 | 0.0924 | — |
| En Çok Gol Yarı | deneysel | Hayır | 245 | meta | 1.0508 | 0.6329 | 0.0421 | — |
| En Çok Gol Yarı | deneysel | Hayır | 245 | motor | 1.0508 | 0.6329 | 0.0422 | — |
| En Çok Gol Yarı | deneysel | Hayır | 245 | nesine | 1.0498 | 0.6317 | 0.0199 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 66 | meta | 1.0705 | 0.6481 | 0.0181 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 66 | motor | 1.0705 | 0.6481 | 0.0181 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 66 | nesine | 1.0716 | 0.6493 | 0.0309 | — |
| Ev 1.5 | deneysel | Hayır | 268 | meta | 0.6533 | 0.4617 | 0.0719 | — |
| Ev 1.5 | deneysel | Hayır | 268 | motor | 0.6533 | 0.4617 | 0.0719 | — |
| Ev 1.5 | deneysel | Hayır | 268 | nesine | 0.6508 | 0.4600 | 0.0287 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | meta | 0.6132 | 0.4214 | 0.1049 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | motor | 0.6132 | 0.4214 | 0.1049 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | nesine | 0.6065 | 0.4111 | 0.0899 | — |
| Gol Aralığı | deneysel | Hayır | 250 | meta | 1.2350 | 0.6870 | 0.0580 | — |
| Gol Aralığı | deneysel | Hayır | 250 | motor | 1.2349 | 0.6870 | 0.0594 | — |
| Gol Aralığı | deneysel | Hayır | 250 | nesine | 1.2397 | 0.6906 | 0.0878 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 68 | meta | 1.2827 | 0.6987 | 0.0222 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 68 | motor | 1.2827 | 0.6987 | 0.0222 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 68 | nesine | 1.3015 | 0.7050 | 0.0665 | — |
| Hnd(+1) | deneysel | Hayır | 163 | meta | 0.9056 | 0.5260 | 0.0562 | — |
| Hnd(+1) | deneysel | Hayır | 163 | motor | 0.9057 | 0.5261 | 0.0634 | — |
| Hnd(+1) | deneysel | Hayır | 163 | nesine | 0.9330 | 0.5382 | 0.0806 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 53 | meta | 0.9016 | 0.5254 | 0.1307 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 53 | motor | 0.9016 | 0.5254 | 0.1307 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 53 | nesine | 0.8968 | 0.5189 | 0.0608 | — |
| Hnd(-1) | deneysel | Hayır | 221 | meta | 0.9909 | 0.5876 | 0.0566 | — |
| Hnd(-1) | deneysel | Hayır | 221 | motor | 0.9909 | 0.5876 | 0.0567 | — |
| Hnd(-1) | deneysel | Hayır | 221 | nesine | 1.0138 | 0.5984 | 0.0770 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 73 | meta | 0.9331 | 0.5533 | 0.0552 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 73 | motor | 0.9331 | 0.5533 | 0.0552 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 73 | nesine | 0.9284 | 0.5502 | 0.0991 | — |
| KG | deneysel | Hayır | 307 | meta | 0.6675 | 0.4748 | 0.0380 | — |
| KG | deneysel | Hayır | 307 | motor | 0.6675 | 0.4748 | 0.0379 | — |
| KG | deneysel | Hayır | 307 | nesine | 0.6690 | 0.4759 | 0.0335 | — |
| KG | yetersiz_ornek | Hayır | 76 | meta | 0.6738 | 0.4809 | 0.0565 | — |
| KG | yetersiz_ornek | Hayır | 76 | motor | 0.6738 | 0.4809 | 0.0565 | — |
| KG | yetersiz_ornek | Hayır | 76 | nesine | 0.6879 | 0.4921 | 0.0710 | — |
| MS | deneysel | Hayır | 290 | meta | 0.9957 | 0.5984 | 0.0414 | — |
| MS | deneysel | Hayır | 290 | motor | 0.9955 | 0.5983 | 0.0432 | — |
| MS | deneysel | Hayır | 290 | nesine | 1.0066 | 0.6052 | 0.0813 | — |
| MS | deneysel | Evet | 96 | meta | 0.9880 | 0.5878 | 0.0879 | — |
| MS | deneysel | Evet | 96 | motor | 0.9880 | 0.5878 | 0.1049 | — |
| MS | deneysel | Evet | 96 | nesine | 0.9860 | 0.5853 | 0.0854 | — |
| MS | deneysel | Evet | 96 | pro | 1.0008 | 0.5983 | 0.0611 | — |
| MS & 2.5 | deneysel | Hayır | 177 | meta | 1.5915 | 0.7543 | 0.0614 | — |
| MS & 2.5 | deneysel | Hayır | 177 | motor | 1.5911 | 0.7542 | 0.0709 | — |
| MS & 2.5 | deneysel | Hayır | 177 | nesine | 1.5929 | 0.7534 | 0.0488 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 86 | meta | 1.6182 | 0.7795 | 0.1539 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 86 | motor | 1.6182 | 0.7795 | 0.1539 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 86 | nesine | 1.6357 | 0.7887 | 0.1382 | — |
| MS & KG | deneysel | Hayır | 249 | meta | 1.5956 | 0.7689 | 0.0409 | — |
| MS & KG | deneysel | Hayır | 249 | motor | 1.5953 | 0.7689 | 0.0432 | — |
| MS & KG | deneysel | Hayır | 249 | nesine | 1.5975 | 0.7686 | 0.0277 | — |
| MS & KG | yetersiz_ornek | Hayır | 67 | meta | 1.5759 | 0.7566 | 0.0206 | — |
| MS & KG | yetersiz_ornek | Hayır | 67 | motor | 1.5759 | 0.7566 | 0.0206 | — |
| MS & KG | yetersiz_ornek | Hayır | 67 | nesine | 1.9679 | 0.8603 | 0.0971 | — |
| İY | deneysel | Hayır | 213 | meta | 1.0203 | 0.6183 | 0.0396 | — |
| İY | deneysel | Hayır | 213 | motor | 1.0202 | 0.6183 | 0.0397 | — |
| İY | deneysel | Hayır | 213 | nesine | 1.0152 | 0.6163 | 0.0221 | — |
| İY 1.5 | deneysel | Hayır | 279 | meta | 0.6714 | 0.4786 | 0.0526 | — |
| İY 1.5 | deneysel | Hayır | 279 | motor | 0.6712 | 0.4785 | 0.0554 | — |
| İY 1.5 | deneysel | Hayır | 279 | nesine | 0.6811 | 0.4867 | 0.0589 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | meta | 0.6291 | 0.4365 | 0.1296 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | motor | 0.6291 | 0.4365 | 0.1296 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | nesine | 0.6346 | 0.4396 | 0.1799 | — |
| İY KG | deneysel | Hayır | 124 | meta | 0.5896 | 0.3983 | 0.0566 | — |
| İY KG | deneysel | Hayır | 124 | motor | 0.5894 | 0.3982 | 0.0558 | — |
| İY KG | deneysel | Hayır | 124 | nesine | 0.6587 | 0.4328 | 0.1562 | — |
| İY KG | yetersiz_ornek | Hayır | 82 | meta | 0.4815 | 0.3028 | 0.0573 | — |
| İY KG | yetersiz_ornek | Hayır | 82 | motor | 0.4815 | 0.3028 | 0.0573 | — |
| İY KG | yetersiz_ornek | Hayır | 82 | nesine | 0.4958 | 0.3066 | 0.0624 | — |
| İY/MS | deneysel | Hayır | 213 | meta | 1.9656 | 0.8269 | 0.0426 | — |
| İY/MS | deneysel | Hayır | 213 | motor | 1.9655 | 0.8267 | 0.0475 | — |
| İY/MS | deneysel | Hayır | 213 | nesine | 1.9823 | 0.8304 | 0.0592 | — |

## İlk Motor ve piyasa motoru (yalnız ortak maçlar)

| Pazar | Maç | İlk log-loss | Temel log-loss | İlk Brier | Temel Brier |
|---|---:|---:|---:|---:|---:|
| 1.5 | 110 | 0.6274 | 0.6001 | 0.4273 | 0.4095 |
| 2.5 | 215 | 0.7158 | 0.6695 | 0.5138 | 0.4753 |
| 2.5 & KG | 211 | 1.2336 | 1.1749 | 0.6684 | 0.6416 |
| 2Y | 220 | 1.0479 | 1.0408 | 0.6360 | 0.6288 |
| 2Y KG | 196 | 0.5884 | 0.5792 | 0.3991 | 0.3919 |
| 3.5 | 205 | 0.6870 | 0.6519 | 0.4890 | 0.4614 |
| 4.5 | 83 | 0.7251 | 0.6740 | 0.5099 | 0.4740 |
| KG | 216 | 0.6746 | 0.6566 | 0.4811 | 0.4642 |
| MS | 212 | 1.0227 | 0.9902 | 0.6150 | 0.5936 |
| MS & 2.5 | 197 | 1.6409 | 1.5841 | 0.7783 | 0.7559 |
| İY | 177 | 1.0422 | 1.0270 | 0.6330 | 0.6214 |
| İY 1.5 | 206 | 0.6883 | 0.6662 | 0.4931 | 0.4741 |
| İY KG | 140 | 0.5760 | 0.5628 | 0.3852 | 0.3744 |
| İY/MS | 177 | 1.9930 | 1.9604 | 0.8388 | 0.8238 |

## İlk Motor, Kapanış ve Nesine (aynı üçlü örnek)

Yalnız sonuçlanmış ve tahmin dondurulurken kaynak zamanı doğrulanmış maçlar. Kapanış, o anda kayıtlı piyasa-temelli motordur; daha sonra oluşan kapanış fiyatı değildir. Nesine, aynı satırdaki marjı çıkarılmış olasılıktır. Sıra: İlk / Kapanış / Nesine. Daha düşük kayıp ve Brier daha iyi. Bu tablo kârlılık veya kaynak bağımsızlığı kanıtı değildir.

| Pazar | Ortak/taze | İlk doğru | Kapanış doğru | Nesine doğru | Log-loss (İ/K/N) | Brier (İ/K/N) |
|---|---:|---:|---:|---:|---:|---:|
| 1.5 | 110/172 | 77/110 | 78/110 | 78/110 | 0.6274 / 0.6001 / 0.6567 | 0.4273 / 0.4095 / 0.4416 |
| 2.5 | 215/367 | 123/215 | 137/215 | 138/215 | 0.7158 / 0.6695 / 0.6764 | 0.5138 / 0.4753 / 0.4781 |
| 2.5 & KG | 211/316 | 99/211 | 106/211 | 106/211 | 1.2336 / 1.1749 / 1.1792 | 0.6684 / 0.6416 / 0.6413 |
| 2Y | 220/399 | 106/220 | 102/220 | 102/220 | 1.0479 / 1.0408 / 1.0410 | 0.6360 / 0.6288 / 0.6286 |
| 2Y KG | 196/331 | 142/196 | 141/196 | 141/196 | 0.5884 / 0.5792 / 0.5812 | 0.3991 / 0.3919 / 0.3943 |
| 3.5 | 205/311 | 124/205 | 124/205 | 124/205 | 0.6870 / 0.6519 / 0.6588 | 0.4890 / 0.4614 / 0.4686 |
| 4.5 | 83/120 | 52/83 | 55/83 | 55/83 | 0.7251 / 0.6740 / 0.7717 | 0.5099 / 0.4740 / 0.5253 |
| Dep 1.5 | 0/279 | — | — | — | — | — |
| En Çok Gol Yarı | 0/311 | — | — | — | — | — |
| Ev 1.5 | 0/322 | — | — | — | — | — |
| Gol Aralığı | 0/318 | — | — | — | — | — |
| Hnd(+1) | 0/216 | — | — | — | — | — |
| Hnd(-1) | 0/294 | — | — | — | — | — |
| KG | 216/383 | 131/216 | 137/216 | 136/216 | 0.6746 / 0.6566 / 0.6519 | 0.4811 / 0.4642 / 0.4599 |
| MS | 212/386 | 112/212 | 107/212 | 107/212 | 1.0227 / 0.9902 / 0.9902 | 0.6150 / 0.5936 / 0.5943 |
| MS & 2.5 | 197/263 | 70/197 | 68/197 | 69/197 | 1.6409 / 1.5841 / 1.5829 | 0.7783 / 0.7559 / 0.7561 |
| MS & KG | 0/316 | — | — | — | — | — |
| İY | 177/213 | 79/177 | 82/177 | 82/177 | 1.0422 / 1.0270 / 1.0219 | 0.6330 / 0.6214 / 0.6187 |
| İY 1.5 | 206/334 | 115/206 | 122/206 | 122/206 | 0.6883 / 0.6662 / 0.6725 | 0.4931 / 0.4741 / 0.4799 |
| İY KG | 140/206 | 106/140 | 106/140 | 106/140 | 0.5760 / 0.5628 / 0.6154 | 0.3852 / 0.3744 / 0.3998 |
| İY/MS | 177/213 | 48/177 | 52/177 | 52/177 | 1.9930 / 1.9604 / 1.9765 | 0.8388 / 0.8238 / 0.8258 |

### Üçünün de en olası seçimine gerçek Nesine oranı olan ortak maçlar

| Pazar | Ortak maç | İlk doğru | Kapanış doğru | Nesine doğru |
|---|---:|---:|---:|---:|
| 1.5 | 110 | 77/110 | 78/110 | 78/110 |
| 2.5 | 215 | 123/215 | 137/215 | 138/215 |
| 2.5 & KG | 211 | 99/211 | 106/211 | 106/211 |
| 2Y | 220 | 106/220 | 102/220 | 102/220 |
| 2Y KG | 196 | 142/196 | 141/196 | 141/196 |
| 3.5 | 205 | 124/205 | 124/205 | 124/205 |
| 4.5 | 83 | 52/83 | 55/83 | 55/83 |
| KG | 216 | 131/216 | 137/216 | 136/216 |
| MS | 212 | 112/212 | 107/212 | 107/212 |
| MS & 2.5 | 197 | 70/197 | 68/197 | 69/197 |
| İY | 177 | 79/177 | 82/177 | 82/177 |
| İY 1.5 | 206 | 115/206 | 122/206 | 122/206 |
| İY KG | 140 | 106/140 | 106/140 | 106/140 |
| İY/MS | 177 | 48/177 | 52/177 | 52/177 |

## Meta modelin en olası sonucuna göre oran bantları

Alt sınır dahil. Bu tablo seçim veya getiri raporu değildir.

| Pazar | Durum | Pro dahil | Oran | Maç | İsabet | ECE |
|---|---|---|---|---:|---:|---:|
| 1.5 | deneysel | Hayır | 1–1.25 | 105 | 78.1% | 0.0333 |
| 1.5 | deneysel | Hayır | 1.25–1.3 | 4 | 75.0% | 0.1075 |
| 1.5 | deneysel | Hayır | 1.3–1.5 | 5 | 0.0% | 0.6009 |
| 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 43 | 69.8% | 0.0800 |
| 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 4 | 100.0% | 0.3537 |
| 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 10 | 40.0% | 0.1994 |
| 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 1 | 100.0% | 0.4486 |
| 2.5 | deneysel | Hayır | 1–1.25 | 63 | 63.5% | 0.0774 |
| 2.5 | deneysel | Hayır | 1.25–1.3 | 20 | 70.0% | 0.0561 |
| 2.5 | deneysel | Hayır | 1.3–1.5 | 177 | 56.5% | 0.0510 |
| 2.5 | deneysel | Hayır | 1.5–1.8 | 107 | 60.7% | 0.0816 |
| 2.5 & KG | deneysel | Hayır | 1.25–1.3 | 1 | 100.0% | 0.3775 |
| 2.5 & KG | deneysel | Hayır | 1.3–1.5 | 32 | 53.1% | 0.0636 |
| 2.5 & KG | deneysel | Hayır | 1.5–1.8 | 107 | 51.4% | 0.0341 |
| 2.5 & KG | deneysel | Hayır | 1.8–2.2 | 108 | 45.4% | 0.0397 |
| 2.5 & KG | deneysel | Hayır | 2.2–3 | 1 | 0.0% | 0.3663 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.3–1.5 | 3 | 33.3% | 0.2070 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.5–1.8 | 39 | 41.0% | 0.0831 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.8–2.2 | 22 | 31.8% | 0.1190 |
| 2.5 & KG | yetersiz_ornek | Hayır | 2.2–3 | 3 | 33.3% | 0.0410 |
| 2Y | deneysel | Hayır | 1–1.25 | 12 | 66.7% | 0.1210 |
| 2Y | deneysel | Hayır | 1.25–1.3 | 6 | 50.0% | 0.1731 |
| 2Y | deneysel | Hayır | 1.3–1.5 | 24 | 62.5% | 0.1672 |
| 2Y | deneysel | Hayır | 1.5–1.8 | 68 | 57.4% | 0.0668 |
| 2Y | deneysel | Hayır | 1.8–2.2 | 144 | 43.1% | 0.0149 |
| 2Y | deneysel | Hayır | 2.2–3 | 74 | 33.8% | 0.0301 |
| 2Y | yetersiz_ornek | Hayır | 1–1.25 | 5 | 80.0% | 0.3393 |
| 2Y | yetersiz_ornek | Hayır | 1.3–1.5 | 9 | 66.7% | 0.2679 |
| 2Y | yetersiz_ornek | Hayır | 1.5–1.8 | 10 | 40.0% | 0.1157 |
| 2Y | yetersiz_ornek | Hayır | 1.8–2.2 | 37 | 40.5% | 0.0678 |
| 2Y | yetersiz_ornek | Hayır | 2.2–3 | 10 | 30.0% | 0.0603 |
| 2Y KG | deneysel | Hayır | 1–1.25 | 235 | 75.3% | 0.0302 |
| 2Y KG | deneysel | Hayır | 1.25–1.3 | 23 | 52.2% | 0.1366 |
| 2Y KG | deneysel | Hayır | 1.3–1.5 | 19 | 57.9% | 0.0660 |
| 2Y KG | yetersiz_ornek | Hayır | 1–1.25 | 48 | 79.2% | 0.0688 |
| 2Y KG | yetersiz_ornek | Hayır | 1.25–1.3 | 3 | 66.7% | 0.0070 |
| 2Y KG | yetersiz_ornek | Hayır | 1.3–1.5 | 2 | 50.0% | 0.0644 |
| 2Y KG | yetersiz_ornek | Hayır | 1.5–1.8 | 1 | 100.0% | 0.4537 |
| 3.5 | deneysel | Hayır | 1–1.25 | 103 | 65.0% | 0.0852 |
| 3.5 | deneysel | Hayır | 1.25–1.3 | 34 | 70.6% | 0.0427 |
| 3.5 | deneysel | Hayır | 1.3–1.5 | 64 | 43.8% | 0.1693 |
| 3.5 | deneysel | Hayır | 1.5–1.8 | 38 | 55.3% | 0.0217 |
| 3.5 | yetersiz_ornek | Hayır | 1–1.25 | 16 | 87.5% | 0.1599 |
| 3.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 7 | 85.7% | 0.2039 |
| 3.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 44 | 72.7% | 0.1363 |
| 3.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 5 | 40.0% | 0.1301 |
| 4.5 | deneysel | Hayır | 1–1.25 | 32 | 62.5% | 0.1726 |
| 4.5 | deneysel | Hayır | 1.3–1.5 | 1 | 100.0% | 0.4334 |
| 4.5 | yetersiz_ornek | Hayır | 1–1.25 | 73 | 69.9% | 0.0655 |
| 4.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 6 | 83.3% | 0.1889 |
| 4.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 8 | 62.5% | 0.1020 |
| Dep 1.5 | deneysel | Hayır | 1–1.25 | 80 | 76.2% | 0.0497 |
| Dep 1.5 | deneysel | Hayır | 1.25–1.3 | 31 | 61.3% | 0.0378 |
| Dep 1.5 | deneysel | Hayır | 1.3–1.5 | 73 | 49.3% | 0.0923 |
| Dep 1.5 | deneysel | Hayır | 1.5–1.8 | 33 | 60.6% | 0.0870 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 14 | 78.6% | 0.0656 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 11 | 90.9% | 0.2598 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 24 | 50.0% | 0.0899 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 13 | 46.2% | 0.0641 |
| En Çok Gol Yarı | deneysel | Hayır | 1.5–1.8 | 68 | 52.9% | 0.0663 |
| En Çok Gol Yarı | deneysel | Hayır | 1.8–2.2 | 177 | 47.5% | 0.0328 |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 1.5–1.8 | 22 | 45.5% | 0.0083 |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 1.8–2.2 | 44 | 43.2% | 0.0230 |
| Ev 1.5 | deneysel | Hayır | 1–1.25 | 50 | 74.0% | 0.0296 |
| Ev 1.5 | deneysel | Hayır | 1.25–1.3 | 28 | 64.3% | 0.0062 |
| Ev 1.5 | deneysel | Hayır | 1.3–1.5 | 116 | 62.1% | 0.1254 |
| Ev 1.5 | deneysel | Hayır | 1.5–1.8 | 74 | 56.8% | 0.0415 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 12 | 83.3% | 0.1650 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 7 | 85.7% | 0.2162 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 20 | 70.0% | 0.1022 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 15 | 53.3% | 0.0085 |
| Gol Aralığı | deneysel | Hayır | 1.5–1.8 | 136 | 41.2% | 0.0579 |
| Gol Aralığı | deneysel | Hayır | 1.8–2.2 | 108 | 38.0% | 0.0508 |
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
| Hnd(-1) | deneysel | Hayır | 1.3–1.5 | 63 | 55.6% | 0.0266 |
| Hnd(-1) | deneysel | Hayır | 1.5–1.8 | 70 | 41.4% | 0.0589 |
| Hnd(-1) | deneysel | Hayır | 1.8–2.2 | 31 | 38.7% | 0.1017 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1–1.25 | 14 | 71.4% | 0.0127 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.25–1.3 | 7 | 100.0% | 0.3721 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.3–1.5 | 19 | 57.9% | 0.0956 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.5–1.8 | 20 | 40.0% | 0.1190 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.8–2.2 | 13 | 38.5% | 0.0534 |
| KG | deneysel | Hayır | 1–1.25 | 24 | 62.5% | 0.1513 |
| KG | deneysel | Hayır | 1.25–1.3 | 22 | 68.2% | 0.0464 |
| KG | deneysel | Hayır | 1.3–1.5 | 153 | 60.1% | 0.0290 |
| KG | deneysel | Hayır | 1.5–1.8 | 108 | 61.1% | 0.0845 |
| KG | yetersiz_ornek | Hayır | 1–1.25 | 8 | 62.5% | 0.0826 |
| KG | yetersiz_ornek | Hayır | 1.25–1.3 | 4 | 75.0% | 0.1326 |
| KG | yetersiz_ornek | Hayır | 1.3–1.5 | 39 | 59.0% | 0.0569 |
| KG | yetersiz_ornek | Hayır | 1.5–1.8 | 25 | 60.0% | 0.0776 |
| MS | deneysel | Hayır | 1–1.25 | 38 | 73.7% | 0.0160 |
| MS | deneysel | Hayır | 1.25–1.3 | 10 | 50.0% | 0.1487 |
| MS | deneysel | Hayır | 1.3–1.5 | 55 | 56.4% | 0.0240 |
| MS | deneysel | Hayır | 1.5–1.8 | 81 | 51.9% | 0.0711 |
| MS | deneysel | Hayır | 1.8–2.2 | 92 | 38.0% | 0.0389 |
| MS | deneysel | Hayır | 2.2–3 | 14 | 21.4% | 0.1479 |
| MS | deneysel | Evet | 1–1.25 | 11 | 81.8% | 0.2700 |
| MS | deneysel | Evet | 1.25–1.3 | 4 | 100.0% | 0.3516 |
| MS | deneysel | Evet | 1.3–1.5 | 9 | 55.6% | 0.3830 |
| MS | deneysel | Evet | 1.5–1.8 | 25 | 56.0% | 0.1166 |
| MS | deneysel | Evet | 1.8–2.2 | 40 | 42.5% | 0.0652 |
| MS | deneysel | Evet | 2.2–3 | 7 | 14.3% | 0.2342 |
| MS & 2.5 | deneysel | Hayır | 1–1.25 | 2 | 50.0% | 0.5352 |
| MS & 2.5 | deneysel | Hayır | 1.25–1.3 | 2 | 100.0% | 0.3612 |
| MS & 2.5 | deneysel | Hayır | 1.3–1.5 | 4 | 75.0% | 0.4795 |
| MS & 2.5 | deneysel | Hayır | 1.5–1.8 | 19 | 52.6% | 0.1608 |
| MS & 2.5 | deneysel | Hayır | 1.8–2.2 | 30 | 50.0% | 0.0895 |
| MS & 2.5 | deneysel | Hayır | 2.2–3 | 76 | 31.6% | 0.0919 |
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
| MS & KG | deneysel | Hayır | 2.2–3 | 103 | 33.0% | 0.0205 |
| MS & KG | deneysel | Hayır | 3–5 | 112 | 28.6% | 0.0537 |
| MS & KG | yetersiz_ornek | Hayır | 1.3–1.5 | 3 | 33.3% | 0.2078 |
| MS & KG | yetersiz_ornek | Hayır | 1.5–1.8 | 4 | 50.0% | 0.0299 |
| MS & KG | yetersiz_ornek | Hayır | 1.8–2.2 | 4 | 50.0% | 0.3295 |
| MS & KG | yetersiz_ornek | Hayır | 2.2–3 | 11 | 27.3% | 0.0753 |
| MS & KG | yetersiz_ornek | Hayır | 3–5 | 22 | 22.7% | 0.0206 |
| MS & KG | yetersiz_ornek | Hayır | 5–10 | 11 | 18.2% | 0.1278 |
| MS & KG | yetersiz_ornek | Hayır | 10+ | 12 | 58.3% | 0.2534 |
| İY | deneysel | Hayır | 1.3–1.5 | 6 | 83.3% | 0.2549 |
| İY | deneysel | Hayır | 1.5–1.8 | 45 | 55.6% | 0.1400 |
| İY | deneysel | Hayır | 1.8–2.2 | 146 | 40.4% | 0.0115 |
| İY | deneysel | Hayır | 2.2–3 | 16 | 43.8% | 0.0665 |
| İY 1.5 | deneysel | Hayır | 1–1.25 | 65 | 66.2% | 0.0312 |
| İY 1.5 | deneysel | Hayır | 1.25–1.3 | 36 | 58.3% | 0.0718 |
| İY 1.5 | deneysel | Hayır | 1.3–1.5 | 130 | 59.2% | 0.0489 |
| İY 1.5 | deneysel | Hayır | 1.5–1.8 | 48 | 60.4% | 0.0769 |
| İY 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 11 | 45.5% | 0.2332 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 6 | 100.0% | 0.3477 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 32 | 71.9% | 0.2217 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 6 | 50.0% | 0.0304 |
| İY KG | deneysel | Hayır | 1–1.25 | 124 | 73.4% | 0.0566 |
| İY KG | yetersiz_ornek | Hayır | 1–1.25 | 80 | 82.5% | 0.0623 |
| İY KG | yetersiz_ornek | Hayır | 1.25–1.3 | 1 | 0.0% | 0.6524 |
| İY KG | yetersiz_ornek | Hayır | 1.3–1.5 | 1 | 100.0% | 0.3625 |
| İY/MS | deneysel | Hayır | 1.3–1.5 | 3 | 33.3% | 0.2386 |
| İY/MS | deneysel | Hayır | 1.5–1.8 | 23 | 56.5% | 0.0990 |
| İY/MS | deneysel | Hayır | 1.8–2.2 | 35 | 25.7% | 0.1288 |
| İY/MS | deneysel | Hayır | 2.2–3 | 89 | 31.5% | 0.0813 |
| İY/MS | deneysel | Hayır | 3–5 | 63 | 17.5% | 0.0822 |

## Gerçek Nesine oranı olan seçimler: doğru, yanlış ve kapsama

Her motorun en olası sonucu alınır; bu sonucun gerçek oranı yoksa alternatif seçilmez. İlk ve Pro karşılaştırmaları, her iki tahmin de mevcut ve her iki tercihin gerçek fiyatı varken aynı maçlarda yapılır. Kapsama, ilgili sonuçlanmış gruptaki paydır. Bu tablo onay veya getiri değildir.

| Pazar | Motor | Maç | Doğru | Yanlış | İsabet | Kapsama |
|---|---|---:|---:|---:|---:|---:|
| 1.5 | Meta | 172 | 124 | 48 | 72.1% | 100.0% |
| 1.5 | Temel motor | 172 | 124 | 48 | 72.1% | 100.0% |
| 1.5 | Nesine | 172 | 124 | 48 | 72.1% | 100.0% |
| 1.5 | İlk Motor | 110 | 77 | 33 | 70.0% | 100.0% |
| 1.5 | Temel motor (aynı maçlar) | 110 | 78 | 32 | 70.9% | 100.0% |
| 2.5 | Meta | 367 | 219 | 148 | 59.7% | 100.0% |
| 2.5 | Temel motor | 367 | 219 | 148 | 59.7% | 100.0% |
| 2.5 | Nesine | 367 | 219 | 148 | 59.7% | 100.0% |
| 2.5 | İlk Motor | 215 | 123 | 92 | 57.2% | 100.0% |
| 2.5 | Temel motor (aynı maçlar) | 215 | 137 | 78 | 63.7% | 100.0% |
| 2.5 & KG | Meta | 316 | 147 | 169 | 46.5% | 100.0% |
| 2.5 & KG | Temel motor | 316 | 147 | 169 | 46.5% | 100.0% |
| 2.5 & KG | Nesine | 316 | 146 | 170 | 46.2% | 100.0% |
| 2.5 & KG | İlk Motor | 211 | 99 | 112 | 46.9% | 100.0% |
| 2.5 & KG | Temel motor (aynı maçlar) | 211 | 106 | 105 | 50.2% | 100.0% |
| 2Y | Meta | 399 | 184 | 215 | 46.1% | 100.0% |
| 2Y | Temel motor | 399 | 184 | 215 | 46.1% | 100.0% |
| 2Y | Nesine | 399 | 185 | 214 | 46.4% | 100.0% |
| 2Y | İlk Motor | 220 | 106 | 114 | 48.2% | 100.0% |
| 2Y | Temel motor (aynı maçlar) | 220 | 102 | 118 | 46.4% | 100.0% |
| 2Y KG | Meta | 331 | 242 | 89 | 73.1% | 100.0% |
| 2Y KG | Temel motor | 331 | 242 | 89 | 73.1% | 100.0% |
| 2Y KG | Nesine | 331 | 242 | 89 | 73.1% | 100.0% |
| 2Y KG | İlk Motor | 196 | 142 | 54 | 72.4% | 100.0% |
| 2Y KG | Temel motor (aynı maçlar) | 196 | 141 | 55 | 71.9% | 100.0% |
| 3.5 | Meta | 311 | 194 | 117 | 62.4% | 100.0% |
| 3.5 | Temel motor | 311 | 194 | 117 | 62.4% | 100.0% |
| 3.5 | Nesine | 311 | 193 | 118 | 62.1% | 100.0% |
| 3.5 | İlk Motor | 205 | 124 | 81 | 60.5% | 100.0% |
| 3.5 | Temel motor (aynı maçlar) | 205 | 124 | 81 | 60.5% | 100.0% |
| 4.5 | Meta | 120 | 82 | 38 | 68.3% | 100.0% |
| 4.5 | Temel motor | 120 | 82 | 38 | 68.3% | 100.0% |
| 4.5 | Nesine | 120 | 82 | 38 | 68.3% | 100.0% |
| 4.5 | İlk Motor | 83 | 52 | 31 | 62.7% | 100.0% |
| 4.5 | Temel motor (aynı maçlar) | 83 | 55 | 28 | 66.3% | 100.0% |
| Dep 1.5 | Meta | 279 | 175 | 104 | 62.7% | 100.0% |
| Dep 1.5 | Temel motor | 279 | 175 | 104 | 62.7% | 100.0% |
| Dep 1.5 | Nesine | 279 | 170 | 109 | 60.9% | 100.0% |
| En Çok Gol Yarı | Meta | 311 | 149 | 162 | 47.9% | 100.0% |
| En Çok Gol Yarı | Temel motor | 311 | 149 | 162 | 47.9% | 100.0% |
| En Çok Gol Yarı | Nesine | 311 | 149 | 162 | 47.9% | 100.0% |
| Ev 1.5 | Meta | 322 | 207 | 115 | 64.3% | 100.0% |
| Ev 1.5 | Temel motor | 322 | 207 | 115 | 64.3% | 100.0% |
| Ev 1.5 | Nesine | 322 | 204 | 118 | 63.4% | 100.0% |
| Gol Aralığı | Meta | 318 | 127 | 191 | 39.9% | 100.0% |
| Gol Aralığı | Temel motor | 318 | 127 | 191 | 39.9% | 100.0% |
| Gol Aralığı | Nesine | 318 | 127 | 191 | 39.9% | 100.0% |
| Hnd(+1) | Meta | 216 | 134 | 82 | 62.0% | 100.0% |
| Hnd(+1) | Temel motor | 216 | 134 | 82 | 62.0% | 100.0% |
| Hnd(+1) | Nesine | 216 | 135 | 81 | 62.5% | 100.0% |
| Hnd(-1) | Meta | 294 | 158 | 136 | 53.7% | 100.0% |
| Hnd(-1) | Temel motor | 294 | 158 | 136 | 53.7% | 100.0% |
| Hnd(-1) | Nesine | 294 | 160 | 134 | 54.4% | 100.0% |
| KG | Meta | 383 | 234 | 149 | 61.1% | 100.0% |
| KG | Temel motor | 383 | 234 | 149 | 61.1% | 100.0% |
| KG | Nesine | 383 | 228 | 155 | 59.5% | 100.0% |
| KG | İlk Motor | 216 | 131 | 85 | 60.6% | 100.0% |
| KG | Temel motor (aynı maçlar) | 216 | 137 | 79 | 63.4% | 100.0% |
| MS | Meta | 386 | 194 | 192 | 50.3% | 100.0% |
| MS | Temel motor | 386 | 195 | 191 | 50.5% | 100.0% |
| MS | Nesine | 386 | 196 | 190 | 50.8% | 100.0% |
| MS | İlk Motor | 212 | 112 | 100 | 52.8% | 100.0% |
| MS | Temel motor (aynı maçlar) | 212 | 107 | 105 | 50.5% | 100.0% |
| MS | Pro | 96 | 52 | 44 | 54.2% | 100.0% |
| MS | Temel motor (Pro ile aynı maçlar) | 96 | 51 | 45 | 53.1% | 100.0% |
| MS & 2.5 | Meta | 263 | 91 | 172 | 34.6% | 100.0% |
| MS & 2.5 | Temel motor | 263 | 91 | 172 | 34.6% | 100.0% |
| MS & 2.5 | Nesine | 263 | 92 | 171 | 35.0% | 100.0% |
| MS & 2.5 | İlk Motor | 197 | 70 | 127 | 35.5% | 100.0% |
| MS & 2.5 | Temel motor (aynı maçlar) | 197 | 68 | 129 | 34.5% | 100.0% |
| MS & KG | Meta | 316 | 104 | 212 | 32.9% | 100.0% |
| MS & KG | Temel motor | 316 | 104 | 212 | 32.9% | 100.0% |
| MS & KG | Nesine | 316 | 94 | 222 | 29.7% | 100.0% |
| İY | Meta | 213 | 96 | 117 | 45.1% | 100.0% |
| İY | Temel motor | 213 | 96 | 117 | 45.1% | 100.0% |
| İY | Nesine | 213 | 97 | 116 | 45.5% | 100.0% |
| İY | İlk Motor | 177 | 79 | 98 | 44.6% | 100.0% |
| İY | Temel motor (aynı maçlar) | 177 | 82 | 95 | 46.3% | 100.0% |
| İY 1.5 | Meta | 334 | 207 | 127 | 62.0% | 100.0% |
| İY 1.5 | Temel motor | 334 | 207 | 127 | 62.0% | 100.0% |
| İY 1.5 | Nesine | 334 | 207 | 127 | 62.0% | 100.0% |
| İY 1.5 | İlk Motor | 206 | 115 | 91 | 55.8% | 100.0% |
| İY 1.5 | Temel motor (aynı maçlar) | 206 | 122 | 84 | 59.2% | 100.0% |
| İY KG | Meta | 206 | 158 | 48 | 76.7% | 100.0% |
| İY KG | Temel motor | 206 | 158 | 48 | 76.7% | 100.0% |
| İY KG | Nesine | 206 | 158 | 48 | 76.7% | 100.0% |
| İY KG | İlk Motor | 140 | 106 | 34 | 75.7% | 100.0% |
| İY KG | Temel motor (aynı maçlar) | 140 | 106 | 34 | 75.7% | 100.0% |
| İY/MS | Meta | 213 | 62 | 151 | 29.1% | 100.0% |
| İY/MS | Temel motor | 213 | 62 | 151 | 29.1% | 100.0% |
| İY/MS | Nesine | 213 | 62 | 151 | 29.1% | 100.0% |
| İY/MS | İlk Motor | 177 | 48 | 129 | 27.1% | 100.0% |
| İY/MS | Temel motor (aynı maçlar) | 177 | 52 | 125 | 29.4% | 100.0% |

## Üretim değerlendirmesi

Kalibrasyon ve olasılık kalitesine ek olarak, fiyatlı ortak örnekte isabet artmalı ve kapsama düşmemeli.

Hiçbir grup inceleme eşiğini geçmedi. Mevcut motorlar korunuyor.
