# Meta model · ileriye dönük denetim

meta-v1 · 22 pazar ailesi · 5343 tekil maç-pazar kaydı · 2343 sonuçlanan kayıt.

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
| 2.5 | deneysel | Hayır | 152 | meta | 0.7019 | 0.5080 | 0.0591 | — |
| 2.5 | deneysel | Hayır | 152 | motor | 0.7019 | 0.5080 | 0.0590 | — |
| 2.5 | deneysel | Hayır | 152 | nesine | 0.7189 | 0.5211 | 0.1048 | — |
| 2.5 & KG | deneysel | Hayır | 47 | meta | 1.2444 | 0.6819 | 0.0767 | — |
| 2.5 & KG | deneysel | Hayır | 47 | motor | 1.2444 | 0.6819 | 0.0772 | — |
| 2.5 & KG | deneysel | Hayır | 47 | nesine | 1.2697 | 0.6926 | 0.1363 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 67 | meta | 1.2754 | 0.7128 | 0.0949 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 67 | motor | 1.2754 | 0.7128 | 0.0949 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 67 | nesine | 1.3053 | 0.7313 | 0.1487 | — |
| 2Y | deneysel | Hayır | 95 | meta | 1.0533 | 0.6363 | 0.1112 | — |
| 2Y | deneysel | Hayır | 95 | motor | 1.0536 | 0.6365 | 0.0986 | — |
| 2Y | deneysel | Hayır | 95 | nesine | 1.0660 | 0.6394 | 0.0922 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | meta | 1.0198 | 0.6113 | 0.0858 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | motor | 1.0198 | 0.6113 | 0.0858 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | nesine | 1.0163 | 0.6094 | 0.0500 | — |
| 2Y KG | deneysel | Hayır | 80 | meta | 0.5546 | 0.3677 | 0.0535 | — |
| 2Y KG | deneysel | Hayır | 80 | motor | 0.5547 | 0.3678 | 0.0540 | — |
| 2Y KG | deneysel | Hayır | 80 | nesine | 0.5567 | 0.3664 | 0.0616 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | meta | 0.5416 | 0.3560 | 0.0675 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | motor | 0.5416 | 0.3560 | 0.0675 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | nesine | 0.5401 | 0.3532 | 0.1114 | — |
| 3.5 | deneysel | Hayır | 46 | meta | 0.6659 | 0.4731 | 0.0610 | — |
| 3.5 | deneysel | Hayır | 46 | motor | 0.6658 | 0.4730 | 0.0606 | — |
| 3.5 | deneysel | Hayır | 46 | nesine | 0.6787 | 0.4819 | 0.1062 | — |
| 3.5 | yetersiz_ornek | Hayır | 72 | meta | 0.5744 | 0.3859 | 0.1296 | — |
| 3.5 | yetersiz_ornek | Hayır | 72 | motor | 0.5744 | 0.3859 | 0.1296 | — |
| 3.5 | yetersiz_ornek | Hayır | 72 | nesine | 0.5456 | 0.3630 | 0.1097 | — |
| 4.5 | yetersiz_ornek | Hayır | 52 | meta | 0.6161 | 0.4245 | 0.1237 | — |
| 4.5 | yetersiz_ornek | Hayır | 52 | motor | 0.6161 | 0.4245 | 0.1237 | — |
| 4.5 | yetersiz_ornek | Hayır | 52 | nesine | 0.6660 | 0.4518 | 0.1727 | — |
| Dep 1.5 | deneysel | Hayır | 43 | meta | 0.6172 | 0.4273 | 0.0783 | — |
| Dep 1.5 | deneysel | Hayır | 43 | motor | 0.6170 | 0.4272 | 0.0780 | — |
| Dep 1.5 | deneysel | Hayır | 43 | nesine | 0.6046 | 0.4180 | 0.0525 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 62 | meta | 0.6443 | 0.4520 | 0.0563 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 62 | motor | 0.6443 | 0.4520 | 0.0563 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 62 | nesine | 0.6493 | 0.4519 | 0.0924 | — |
| En Çok Gol Yarı | deneysel | Hayır | 45 | meta | 1.0813 | 0.6532 | 0.0324 | — |
| En Çok Gol Yarı | deneysel | Hayır | 45 | motor | 1.0813 | 0.6532 | 0.0322 | — |
| En Çok Gol Yarı | deneysel | Hayır | 45 | nesine | 1.0882 | 0.6567 | 0.0249 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 66 | meta | 1.0705 | 0.6481 | 0.0181 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 66 | motor | 1.0705 | 0.6481 | 0.0181 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 66 | nesine | 1.0716 | 0.6493 | 0.0309 | — |
| Ev 1.5 | deneysel | Hayır | 76 | meta | 0.6358 | 0.4462 | 0.1741 | — |
| Ev 1.5 | deneysel | Hayır | 76 | motor | 0.6357 | 0.4462 | 0.1741 | — |
| Ev 1.5 | deneysel | Hayır | 76 | nesine | 0.6232 | 0.4376 | 0.0983 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | meta | 0.6132 | 0.4214 | 0.1049 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | motor | 0.6132 | 0.4214 | 0.1049 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | nesine | 0.6065 | 0.4111 | 0.0899 | — |
| Gol Aralığı | deneysel | Hayır | 47 | meta | 1.2823 | 0.6933 | 0.0362 | — |
| Gol Aralığı | deneysel | Hayır | 47 | motor | 1.2837 | 0.6935 | 0.0374 | — |
| Gol Aralığı | deneysel | Hayır | 47 | nesine | 1.2947 | 0.6949 | 0.0936 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 68 | meta | 1.2827 | 0.6987 | 0.0222 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 68 | motor | 1.2827 | 0.6987 | 0.0222 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 68 | nesine | 1.3015 | 0.7050 | 0.0665 | — |
| Hnd(+1) | deneysel | Hayır | 32 | meta | 0.8126 | 0.4603 | 0.1721 | — |
| Hnd(+1) | deneysel | Hayır | 32 | motor | 0.8135 | 0.4609 | 0.1727 | — |
| Hnd(+1) | deneysel | Hayır | 32 | nesine | 0.7940 | 0.4470 | 0.2221 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 53 | meta | 0.9016 | 0.5254 | 0.1307 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 53 | motor | 0.9016 | 0.5254 | 0.1307 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 53 | nesine | 0.8968 | 0.5189 | 0.0608 | — |
| Hnd(-1) | deneysel | Hayır | 43 | meta | 1.0887 | 0.6647 | 0.1412 | — |
| Hnd(-1) | deneysel | Hayır | 43 | motor | 1.0887 | 0.6647 | 0.1413 | — |
| Hnd(-1) | deneysel | Hayır | 43 | nesine | 1.1409 | 0.6972 | 0.2032 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 73 | meta | 0.9331 | 0.5533 | 0.0552 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 73 | motor | 0.9331 | 0.5533 | 0.0552 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 73 | nesine | 0.9284 | 0.5502 | 0.0991 | — |
| KG | deneysel | Hayır | 92 | meta | 0.6875 | 0.4944 | 0.0644 | — |
| KG | deneysel | Hayır | 92 | motor | 0.6876 | 0.4945 | 0.0709 | — |
| KG | deneysel | Hayır | 92 | nesine | 0.7011 | 0.5068 | 0.0707 | — |
| KG | yetersiz_ornek | Hayır | 76 | meta | 0.6738 | 0.4809 | 0.0565 | — |
| KG | yetersiz_ornek | Hayır | 76 | motor | 0.6738 | 0.4809 | 0.0565 | — |
| KG | yetersiz_ornek | Hayır | 76 | nesine | 0.6879 | 0.4921 | 0.0710 | — |
| MS | deneysel | Hayır | 150 | meta | 1.0127 | 0.6138 | 0.0631 | — |
| MS | deneysel | Hayır | 150 | motor | 1.0125 | 0.6137 | 0.0635 | — |
| MS | deneysel | Hayır | 150 | nesine | 1.0327 | 0.6265 | 0.1253 | — |
| MS | deneysel | Evet | 12 | meta | 0.9157 | 0.5394 | 0.1782 | — |
| MS | deneysel | Evet | 12 | motor | 0.9129 | 0.5398 | 0.2180 | — |
| MS | deneysel | Evet | 12 | nesine | 0.9054 | 0.5356 | 0.2208 | — |
| MS | deneysel | Evet | 12 | pro | 0.9360 | 0.5521 | 0.1914 | — |
| MS & 2.5 | deneysel | Hayır | 3 | meta | 1.2423 | 0.6613 | 0.6329 | — |
| MS & 2.5 | deneysel | Hayır | 3 | motor | 1.2384 | 0.6605 | 0.6334 | — |
| MS & 2.5 | deneysel | Hayır | 3 | nesine | 1.2110 | 0.6575 | 0.6325 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 86 | meta | 1.6182 | 0.7795 | 0.1539 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 86 | motor | 1.6182 | 0.7795 | 0.1539 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 86 | nesine | 1.6357 | 0.7887 | 0.1382 | — |
| MS & KG | deneysel | Hayır | 47 | meta | 1.6051 | 0.7781 | 0.0813 | — |
| MS & KG | deneysel | Hayır | 47 | motor | 1.6044 | 0.7780 | 0.0937 | — |
| MS & KG | deneysel | Hayır | 47 | nesine | 1.6090 | 0.7804 | 0.0556 | — |
| MS & KG | yetersiz_ornek | Hayır | 67 | meta | 1.5759 | 0.7566 | 0.0206 | — |
| MS & KG | yetersiz_ornek | Hayır | 67 | motor | 1.5759 | 0.7566 | 0.0206 | — |
| MS & KG | yetersiz_ornek | Hayır | 67 | nesine | 1.9679 | 0.8603 | 0.0971 | — |
| İY | deneysel | Hayır | 65 | meta | 1.0153 | 0.6166 | 0.0540 | — |
| İY | deneysel | Hayır | 65 | motor | 1.0150 | 0.6165 | 0.0540 | — |
| İY | deneysel | Hayır | 65 | nesine | 1.0137 | 0.6186 | 0.0974 | — |
| İY 1.5 | deneysel | Hayır | 81 | meta | 0.6522 | 0.4601 | 0.0378 | — |
| İY 1.5 | deneysel | Hayır | 81 | motor | 0.6522 | 0.4601 | 0.0476 | — |
| İY 1.5 | deneysel | Hayır | 81 | nesine | 0.6522 | 0.4603 | 0.0489 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | meta | 0.6291 | 0.4365 | 0.1296 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | motor | 0.6291 | 0.4365 | 0.1296 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | nesine | 0.6346 | 0.4396 | 0.1799 | — |
| İY KG | deneysel | Hayır | 4 | meta | 0.8874 | 0.6613 | 0.2694 | — |
| İY KG | deneysel | Hayır | 4 | motor | 0.8854 | 0.6599 | 0.2681 | — |
| İY KG | deneysel | Hayır | 4 | nesine | 1.2293 | 0.8305 | 0.3838 | — |
| İY KG | yetersiz_ornek | Hayır | 82 | meta | 0.4815 | 0.3028 | 0.0573 | — |
| İY KG | yetersiz_ornek | Hayır | 82 | motor | 0.4815 | 0.3028 | 0.0573 | — |
| İY KG | yetersiz_ornek | Hayır | 82 | nesine | 0.4958 | 0.3066 | 0.0624 | — |
| İY/MS | deneysel | Hayır | 65 | meta | 1.9151 | 0.8107 | 0.0689 | — |
| İY/MS | deneysel | Hayır | 65 | motor | 1.9149 | 0.8106 | 0.0686 | — |
| İY/MS | deneysel | Hayır | 65 | nesine | 1.9182 | 0.8131 | 0.0483 | — |

## İlk Motor ve piyasa motoru (yalnız ortak maçlar)

| Pazar | Maç | İlk log-loss | Temel log-loss | İlk Brier | Temel Brier |
|---|---:|---:|---:|---:|---:|
| 1.5 | 29 | 0.7279 | 0.7073 | 0.5001 | 0.5037 |
| 2.5 | 61 | 0.7130 | 0.6820 | 0.5136 | 0.4877 |
| 2.5 & KG | 59 | 1.1974 | 1.1511 | 0.6569 | 0.6392 |
| 2Y | 61 | 1.0462 | 1.0380 | 0.6426 | 0.6343 |
| 2Y KG | 49 | 0.6037 | 0.5852 | 0.4085 | 0.3958 |
| 3.5 | 55 | 0.6745 | 0.6467 | 0.4774 | 0.4555 |
| 4.5 | 27 | 0.6737 | 0.6555 | 0.4586 | 0.4593 |
| KG | 62 | 0.6747 | 0.6676 | 0.4813 | 0.4749 |
| MS | 58 | 1.0125 | 0.9898 | 0.6126 | 0.5999 |
| MS & 2.5 | 51 | 1.5815 | 1.5658 | 0.7635 | 0.7653 |
| İY | 44 | 0.9651 | 1.0235 | 0.5824 | 0.6190 |
| İY 1.5 | 55 | 0.6402 | 0.6393 | 0.4478 | 0.4482 |
| İY KG | 39 | 0.4670 | 0.4722 | 0.2889 | 0.2911 |
| İY/MS | 44 | 1.7932 | 1.8250 | 0.7668 | 0.7852 |

## İlk Motor, Kapanış ve Nesine (aynı üçlü örnek)

Yalnız sonuçlanmış ve tahmin dondurulurken kaynak zamanı doğrulanmış maçlar. Kapanış, o anda kayıtlı piyasa-temelli motordur; daha sonra oluşan kapanış fiyatı değildir. Nesine, aynı satırdaki marjı çıkarılmış olasılıktır. Sıra: İlk / Kapanış / Nesine. Daha düşük kayıp ve Brier daha iyi. Bu tablo kârlılık veya kaynak bağımsızlığı kanıtı değildir.

| Pazar | Ortak/taze | İlk doğru | Kapanış doğru | Nesine doğru | Log-loss (İ/K/N) | Brier (İ/K/N) |
|---|---:|---:|---:|---:|---:|---:|
| 1.5 | 29/60 | 19/29 | 18/29 | 18/29 | 0.7279 / 0.7073 / 0.8087 | 0.5001 / 0.5037 / 0.5606 |
| 2.5 | 61/152 | 35/61 | 37/61 | 37/61 | 0.7130 / 0.6820 / 0.6889 | 0.5136 / 0.4877 / 0.4911 |
| 2.5 & KG | 59/114 | 28/59 | 30/59 | 29/59 | 1.1974 / 1.1511 / 1.1498 | 0.6569 / 0.6392 / 0.6374 |
| 2Y | 61/166 | 28/61 | 26/61 | 26/61 | 1.0462 / 1.0380 / 1.0359 | 0.6426 / 0.6343 / 0.6343 |
| 2Y KG | 49/134 | 36/49 | 36/49 | 36/49 | 0.6037 / 0.5852 / 0.5899 | 0.4085 / 0.3958 / 0.3974 |
| 3.5 | 55/118 | 34/55 | 34/55 | 34/55 | 0.6745 / 0.6467 / 0.6456 | 0.4774 / 0.4555 / 0.4558 |
| 4.5 | 27/52 | 19/27 | 18/27 | 18/27 | 0.6737 / 0.6555 / 0.7471 | 0.4586 / 0.4593 / 0.5076 |
| Dep 1.5 | 0/105 | — | — | — | — | — |
| En Çok Gol Yarı | 0/111 | — | — | — | — | — |
| Ev 1.5 | 0/130 | — | — | — | — | — |
| Gol Aralığı | 0/115 | — | — | — | — | — |
| Hnd(+1) | 0/85 | — | — | — | — | — |
| Hnd(-1) | 0/116 | — | — | — | — | — |
| KG | 62/168 | 34/62 | 38/62 | 39/62 | 0.6747 / 0.6676 / 0.6646 | 0.4813 / 0.4749 / 0.4723 |
| MS | 58/162 | 33/58 | 29/58 | 29/58 | 1.0125 / 0.9898 / 0.9938 | 0.6126 / 0.5999 / 0.6057 |
| MS & 2.5 | 51/89 | 18/51 | 15/51 | 15/51 | 1.5815 / 1.5658 / 1.5670 | 0.7635 / 0.7653 / 0.7700 |
| MS & KG | 0/114 | — | — | — | — | — |
| İY | 44/65 | 23/44 | 24/44 | 22/44 | 0.9651 / 1.0235 / 1.0246 | 0.5824 / 0.6190 / 0.6217 |
| İY 1.5 | 55/136 | 34/55 | 34/55 | 35/55 | 0.6402 / 0.6393 / 0.6343 | 0.4478 / 0.4482 / 0.4445 |
| İY KG | 39/86 | 33/39 | 33/39 | 33/39 | 0.4670 / 0.4722 / 0.4863 | 0.2889 / 0.2911 / 0.2875 |
| İY/MS | 44/65 | 16/44 | 16/44 | 16/44 | 1.7932 / 1.8250 / 1.8197 | 0.7668 / 0.7852 / 0.7834 |

### Üçünün de en olası seçimine gerçek Nesine oranı olan ortak maçlar

| Pazar | Ortak maç | İlk doğru | Kapanış doğru | Nesine doğru |
|---|---:|---:|---:|---:|
| 1.5 | 29 | 19/29 | 18/29 | 18/29 |
| 2.5 | 61 | 35/61 | 37/61 | 37/61 |
| 2.5 & KG | 59 | 28/59 | 30/59 | 29/59 |
| 2Y | 61 | 28/61 | 26/61 | 26/61 |
| 2Y KG | 49 | 36/49 | 36/49 | 36/49 |
| 3.5 | 55 | 34/55 | 34/55 | 34/55 |
| 4.5 | 27 | 19/27 | 18/27 | 18/27 |
| KG | 62 | 34/62 | 38/62 | 39/62 |
| MS | 58 | 33/58 | 29/58 | 29/58 |
| MS & 2.5 | 51 | 18/51 | 15/51 | 15/51 |
| İY | 44 | 23/44 | 24/44 | 22/44 |
| İY 1.5 | 55 | 34/55 | 34/55 | 35/55 |
| İY KG | 39 | 33/39 | 33/39 | 33/39 |
| İY/MS | 44 | 16/44 | 16/44 | 16/44 |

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
| 2.5 | deneysel | Hayır | 1.3–1.5 | 83 | 51.8% | 0.0777 |
| 2.5 | deneysel | Hayır | 1.5–1.8 | 36 | 50.0% | 0.0241 |
| 2.5 & KG | deneysel | Hayır | 1.25–1.3 | 1 | 100.0% | 0.3775 |
| 2.5 & KG | deneysel | Hayır | 1.3–1.5 | 10 | 40.0% | 0.1842 |
| 2.5 & KG | deneysel | Hayır | 1.5–1.8 | 19 | 47.4% | 0.0071 |
| 2.5 & KG | deneysel | Hayır | 1.8–2.2 | 17 | 29.4% | 0.1179 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.3–1.5 | 3 | 33.3% | 0.2070 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.5–1.8 | 39 | 41.0% | 0.0831 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.8–2.2 | 22 | 31.8% | 0.1190 |
| 2.5 & KG | yetersiz_ornek | Hayır | 2.2–3 | 3 | 33.3% | 0.0410 |
| 2Y | deneysel | Hayır | 1–1.25 | 6 | 50.0% | 0.2441 |
| 2Y | deneysel | Hayır | 1.25–1.3 | 2 | 50.0% | 0.1643 |
| 2Y | deneysel | Hayır | 1.3–1.5 | 13 | 76.9% | 0.2034 |
| 2Y | deneysel | Hayır | 1.5–1.8 | 18 | 50.0% | 0.2009 |
| 2Y | deneysel | Hayır | 1.8–2.2 | 42 | 31.0% | 0.1061 |
| 2Y | deneysel | Hayır | 2.2–3 | 14 | 21.4% | 0.1540 |
| 2Y | yetersiz_ornek | Hayır | 1–1.25 | 5 | 80.0% | 0.3393 |
| 2Y | yetersiz_ornek | Hayır | 1.3–1.5 | 9 | 66.7% | 0.2679 |
| 2Y | yetersiz_ornek | Hayır | 1.5–1.8 | 10 | 40.0% | 0.1157 |
| 2Y | yetersiz_ornek | Hayır | 1.8–2.2 | 37 | 40.5% | 0.0678 |
| 2Y | yetersiz_ornek | Hayır | 2.2–3 | 10 | 30.0% | 0.0603 |
| 2Y KG | deneysel | Hayır | 1–1.25 | 67 | 77.6% | 0.0523 |
| 2Y KG | deneysel | Hayır | 1.25–1.3 | 6 | 66.7% | 0.0101 |
| 2Y KG | deneysel | Hayır | 1.3–1.5 | 7 | 71.4% | 0.1022 |
| 2Y KG | yetersiz_ornek | Hayır | 1–1.25 | 48 | 79.2% | 0.0688 |
| 2Y KG | yetersiz_ornek | Hayır | 1.25–1.3 | 3 | 66.7% | 0.0070 |
| 2Y KG | yetersiz_ornek | Hayır | 1.3–1.5 | 2 | 50.0% | 0.0644 |
| 2Y KG | yetersiz_ornek | Hayır | 1.5–1.8 | 1 | 100.0% | 0.4537 |
| 3.5 | deneysel | Hayır | 1–1.25 | 20 | 65.0% | 0.0760 |
| 3.5 | deneysel | Hayır | 1.25–1.3 | 8 | 87.5% | 0.2190 |
| 3.5 | deneysel | Hayır | 1.3–1.5 | 9 | 33.3% | 0.2572 |
| 3.5 | deneysel | Hayır | 1.5–1.8 | 9 | 44.4% | 0.0803 |
| 3.5 | yetersiz_ornek | Hayır | 1–1.25 | 16 | 87.5% | 0.1599 |
| 3.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 7 | 85.7% | 0.2039 |
| 3.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 44 | 72.7% | 0.1363 |
| 3.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 5 | 40.0% | 0.1301 |
| 4.5 | yetersiz_ornek | Hayır | 1–1.25 | 40 | 70.0% | 0.1303 |
| 4.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 5 | 80.0% | 0.1579 |
| 4.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 7 | 57.1% | 0.0617 |
| Dep 1.5 | deneysel | Hayır | 1–1.25 | 12 | 91.7% | 0.2094 |
| Dep 1.5 | deneysel | Hayır | 1.25–1.3 | 9 | 44.4% | 0.2042 |
| Dep 1.5 | deneysel | Hayır | 1.3–1.5 | 14 | 71.4% | 0.1317 |
| Dep 1.5 | deneysel | Hayır | 1.5–1.8 | 8 | 62.5% | 0.1059 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 14 | 78.6% | 0.0656 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 11 | 90.9% | 0.2598 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 24 | 50.0% | 0.0899 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 13 | 46.2% | 0.0641 |
| En Çok Gol Yarı | deneysel | Hayır | 1.5–1.8 | 15 | 46.7% | 0.0020 |
| En Çok Gol Yarı | deneysel | Hayır | 1.8–2.2 | 30 | 43.3% | 0.0496 |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 1.5–1.8 | 22 | 45.5% | 0.0083 |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 1.8–2.2 | 44 | 43.2% | 0.0230 |
| Ev 1.5 | deneysel | Hayır | 1–1.25 | 15 | 86.7% | 0.1536 |
| Ev 1.5 | deneysel | Hayır | 1.25–1.3 | 10 | 60.0% | 0.0450 |
| Ev 1.5 | deneysel | Hayır | 1.3–1.5 | 27 | 59.3% | 0.2652 |
| Ev 1.5 | deneysel | Hayır | 1.5–1.8 | 24 | 66.7% | 0.1382 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 12 | 83.3% | 0.1650 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 7 | 85.7% | 0.2162 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 20 | 70.0% | 0.1022 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 15 | 53.3% | 0.0085 |
| Gol Aralığı | deneysel | Hayır | 1.5–1.8 | 27 | 40.7% | 0.0604 |
| Gol Aralığı | deneysel | Hayır | 1.8–2.2 | 19 | 47.4% | 0.0493 |
| Gol Aralığı | deneysel | Hayır | 2.2–3 | 1 | 0.0% | 0.3499 |
| Gol Aralığı | yetersiz_ornek | Hayır | 1.5–1.8 | 28 | 53.6% | 0.0679 |
| Gol Aralığı | yetersiz_ornek | Hayır | 1.8–2.2 | 33 | 36.4% | 0.0724 |
| Gol Aralığı | yetersiz_ornek | Hayır | 2.2–3 | 7 | 28.6% | 0.0711 |
| Hnd(+1) | deneysel | Hayır | 1–1.25 | 12 | 75.0% | 0.2395 |
| Hnd(+1) | deneysel | Hayır | 1.25–1.3 | 3 | 100.0% | 0.3685 |
| Hnd(+1) | deneysel | Hayır | 1.3–1.5 | 9 | 66.7% | 0.1062 |
| Hnd(+1) | deneysel | Hayır | 1.5–1.8 | 6 | 66.7% | 0.2018 |
| Hnd(+1) | deneysel | Hayır | 1.8–2.2 | 2 | 0.0% | 0.4259 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1–1.25 | 12 | 66.7% | 0.1814 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.25–1.3 | 3 | 100.0% | 0.3633 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.3–1.5 | 14 | 64.3% | 0.2180 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.5–1.8 | 17 | 58.8% | 0.1101 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.8–2.2 | 7 | 42.9% | 0.1310 |
| Hnd(-1) | deneysel | Hayır | 1–1.25 | 6 | 50.0% | 0.2114 |
| Hnd(-1) | deneysel | Hayır | 1.25–1.3 | 5 | 60.0% | 0.0298 |
| Hnd(-1) | deneysel | Hayır | 1.3–1.5 | 13 | 23.1% | 0.3300 |
| Hnd(-1) | deneysel | Hayır | 1.5–1.8 | 14 | 57.1% | 0.1132 |
| Hnd(-1) | deneysel | Hayır | 1.8–2.2 | 5 | 80.0% | 0.3899 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1–1.25 | 14 | 71.4% | 0.0127 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.25–1.3 | 7 | 100.0% | 0.3721 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.3–1.5 | 19 | 57.9% | 0.0956 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.5–1.8 | 20 | 40.0% | 0.1190 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.8–2.2 | 13 | 38.5% | 0.0534 |
| KG | deneysel | Hayır | 1–1.25 | 11 | 63.6% | 0.1470 |
| KG | deneysel | Hayır | 1.25–1.3 | 5 | 40.0% | 0.2272 |
| KG | deneysel | Hayır | 1.3–1.5 | 46 | 52.2% | 0.0642 |
| KG | deneysel | Hayır | 1.5–1.8 | 30 | 70.0% | 0.1705 |
| KG | yetersiz_ornek | Hayır | 1–1.25 | 8 | 62.5% | 0.0826 |
| KG | yetersiz_ornek | Hayır | 1.25–1.3 | 4 | 75.0% | 0.1326 |
| KG | yetersiz_ornek | Hayır | 1.3–1.5 | 39 | 59.0% | 0.0569 |
| KG | yetersiz_ornek | Hayır | 1.5–1.8 | 25 | 60.0% | 0.0776 |
| MS | deneysel | Hayır | 1–1.25 | 25 | 72.0% | 0.0259 |
| MS | deneysel | Hayır | 1.25–1.3 | 6 | 33.3% | 0.3091 |
| MS | deneysel | Hayır | 1.3–1.5 | 25 | 52.0% | 0.0673 |
| MS | deneysel | Hayır | 1.5–1.8 | 41 | 43.9% | 0.1095 |
| MS | deneysel | Hayır | 1.8–2.2 | 45 | 40.0% | 0.0170 |
| MS | deneysel | Hayır | 2.2–3 | 8 | 25.0% | 0.1140 |
| MS | deneysel | Evet | 1–1.25 | 2 | 50.0% | 0.4475 |
| MS | deneysel | Evet | 1.25–1.3 | 1 | 100.0% | 0.3595 |
| MS | deneysel | Evet | 1.5–1.8 | 3 | 100.0% | 0.4800 |
| MS | deneysel | Evet | 1.8–2.2 | 6 | 33.3% | 0.1029 |
| MS & 2.5 | deneysel | Hayır | 1.5–1.8 | 1 | 0.0% | 0.4748 |
| MS & 2.5 | deneysel | Hayır | 2.2–3 | 2 | 100.0% | 0.7120 |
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
| MS & KG | deneysel | Hayır | 3–5 | 20 | 25.0% | 0.0209 |
| MS & KG | yetersiz_ornek | Hayır | 1.3–1.5 | 3 | 33.3% | 0.2078 |
| MS & KG | yetersiz_ornek | Hayır | 1.5–1.8 | 4 | 50.0% | 0.0299 |
| MS & KG | yetersiz_ornek | Hayır | 1.8–2.2 | 4 | 50.0% | 0.3295 |
| MS & KG | yetersiz_ornek | Hayır | 2.2–3 | 11 | 27.3% | 0.0753 |
| MS & KG | yetersiz_ornek | Hayır | 3–5 | 22 | 22.7% | 0.0206 |
| MS & KG | yetersiz_ornek | Hayır | 5–10 | 11 | 18.2% | 0.1278 |
| MS & KG | yetersiz_ornek | Hayır | 10+ | 12 | 58.3% | 0.2534 |
| İY | deneysel | Hayır | 1.3–1.5 | 3 | 66.7% | 0.1036 |
| İY | deneysel | Hayır | 1.5–1.8 | 15 | 53.3% | 0.1346 |
| İY | deneysel | Hayır | 1.8–2.2 | 42 | 42.9% | 0.0202 |
| İY | deneysel | Hayır | 2.2–3 | 5 | 60.0% | 0.2264 |
| İY 1.5 | deneysel | Hayır | 1–1.25 | 13 | 61.5% | 0.1982 |
| İY 1.5 | deneysel | Hayır | 1.25–1.3 | 11 | 63.6% | 0.0185 |
| İY 1.5 | deneysel | Hayır | 1.3–1.5 | 42 | 66.7% | 0.0653 |
| İY 1.5 | deneysel | Hayır | 1.5–1.8 | 15 | 53.3% | 0.0117 |
| İY 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 11 | 45.5% | 0.2332 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 6 | 100.0% | 0.3477 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 32 | 71.9% | 0.2217 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 6 | 50.0% | 0.0304 |
| İY KG | deneysel | Hayır | 1–1.25 | 4 | 50.0% | 0.2694 |
| İY KG | yetersiz_ornek | Hayır | 1–1.25 | 80 | 82.5% | 0.0623 |
| İY KG | yetersiz_ornek | Hayır | 1.25–1.3 | 1 | 0.0% | 0.6524 |
| İY KG | yetersiz_ornek | Hayır | 1.3–1.5 | 1 | 100.0% | 0.3625 |
| İY/MS | deneysel | Hayır | 1.3–1.5 | 1 | 0.0% | 0.5601 |
| İY/MS | deneysel | Hayır | 1.5–1.8 | 11 | 45.5% | 0.2826 |
| İY/MS | deneysel | Hayır | 1.8–2.2 | 9 | 44.4% | 0.0577 |
| İY/MS | deneysel | Hayır | 2.2–3 | 31 | 29.0% | 0.0474 |
| İY/MS | deneysel | Hayır | 3–5 | 13 | 30.8% | 0.0753 |

## Gerçek Nesine oranı olan seçimler: doğru, yanlış ve kapsama

Her motorun en olası sonucu alınır; bu sonucun gerçek oranı yoksa alternatif seçilmez. İlk ve Pro karşılaştırmaları, her iki tahmin de mevcut ve her iki tercihin gerçek fiyatı varken aynı maçlarda yapılır. Kapsama, ilgili sonuçlanmış gruptaki paydır. Bu tablo onay veya getiri değildir.

| Pazar | Motor | Maç | Doğru | Yanlış | İsabet | Kapsama |
|---|---|---:|---:|---:|---:|---:|
| 1.5 | Meta | 60 | 40 | 20 | 66.7% | 100.0% |
| 1.5 | Temel motor | 60 | 40 | 20 | 66.7% | 100.0% |
| 1.5 | Nesine | 60 | 40 | 20 | 66.7% | 100.0% |
| 1.5 | İlk Motor | 29 | 19 | 10 | 65.5% | 100.0% |
| 1.5 | Temel motor (aynı maçlar) | 29 | 18 | 11 | 62.1% | 100.0% |
| 2.5 | Meta | 152 | 82 | 70 | 53.9% | 100.0% |
| 2.5 | Temel motor | 152 | 82 | 70 | 53.9% | 100.0% |
| 2.5 | Nesine | 152 | 81 | 71 | 53.3% | 100.0% |
| 2.5 | İlk Motor | 61 | 35 | 26 | 57.4% | 100.0% |
| 2.5 | Temel motor (aynı maçlar) | 61 | 37 | 24 | 60.7% | 100.0% |
| 2.5 & KG | Meta | 114 | 44 | 70 | 38.6% | 100.0% |
| 2.5 & KG | Temel motor | 114 | 44 | 70 | 38.6% | 100.0% |
| 2.5 & KG | Nesine | 114 | 43 | 71 | 37.7% | 100.0% |
| 2.5 & KG | İlk Motor | 59 | 28 | 31 | 47.5% | 100.0% |
| 2.5 & KG | Temel motor (aynı maçlar) | 59 | 30 | 29 | 50.8% | 100.0% |
| 2Y | Meta | 166 | 71 | 95 | 42.8% | 100.0% |
| 2Y | Temel motor | 166 | 71 | 95 | 42.8% | 100.0% |
| 2Y | Nesine | 166 | 73 | 93 | 44.0% | 100.0% |
| 2Y | İlk Motor | 61 | 28 | 33 | 45.9% | 100.0% |
| 2Y | Temel motor (aynı maçlar) | 61 | 26 | 35 | 42.6% | 100.0% |
| 2Y KG | Meta | 134 | 103 | 31 | 76.9% | 100.0% |
| 2Y KG | Temel motor | 134 | 103 | 31 | 76.9% | 100.0% |
| 2Y KG | Nesine | 134 | 103 | 31 | 76.9% | 100.0% |
| 2Y KG | İlk Motor | 49 | 36 | 13 | 73.5% | 100.0% |
| 2Y KG | Temel motor (aynı maçlar) | 49 | 36 | 13 | 73.5% | 100.0% |
| 3.5 | Meta | 118 | 81 | 37 | 68.6% | 100.0% |
| 3.5 | Temel motor | 118 | 81 | 37 | 68.6% | 100.0% |
| 3.5 | Nesine | 118 | 81 | 37 | 68.6% | 100.0% |
| 3.5 | İlk Motor | 55 | 34 | 21 | 61.8% | 100.0% |
| 3.5 | Temel motor (aynı maçlar) | 55 | 34 | 21 | 61.8% | 100.0% |
| 4.5 | Meta | 52 | 36 | 16 | 69.2% | 100.0% |
| 4.5 | Temel motor | 52 | 36 | 16 | 69.2% | 100.0% |
| 4.5 | Nesine | 52 | 36 | 16 | 69.2% | 100.0% |
| 4.5 | İlk Motor | 27 | 19 | 8 | 70.4% | 100.0% |
| 4.5 | Temel motor (aynı maçlar) | 27 | 18 | 9 | 66.7% | 100.0% |
| Dep 1.5 | Meta | 105 | 69 | 36 | 65.7% | 100.0% |
| Dep 1.5 | Temel motor | 105 | 69 | 36 | 65.7% | 100.0% |
| Dep 1.5 | Nesine | 105 | 67 | 38 | 63.8% | 100.0% |
| En Çok Gol Yarı | Meta | 111 | 49 | 62 | 44.1% | 100.0% |
| En Çok Gol Yarı | Temel motor | 111 | 49 | 62 | 44.1% | 100.0% |
| En Çok Gol Yarı | Nesine | 111 | 49 | 62 | 44.1% | 100.0% |
| Ev 1.5 | Meta | 130 | 89 | 41 | 68.5% | 100.0% |
| Ev 1.5 | Temel motor | 130 | 89 | 41 | 68.5% | 100.0% |
| Ev 1.5 | Nesine | 130 | 88 | 42 | 67.7% | 100.0% |
| Gol Aralığı | Meta | 115 | 49 | 66 | 42.6% | 100.0% |
| Gol Aralığı | Temel motor | 115 | 49 | 66 | 42.6% | 100.0% |
| Gol Aralığı | Nesine | 115 | 49 | 66 | 42.6% | 100.0% |
| Hnd(+1) | Meta | 85 | 55 | 30 | 64.7% | 100.0% |
| Hnd(+1) | Temel motor | 85 | 55 | 30 | 64.7% | 100.0% |
| Hnd(+1) | Nesine | 85 | 56 | 29 | 65.9% | 100.0% |
| Hnd(-1) | Meta | 116 | 62 | 54 | 53.4% | 100.0% |
| Hnd(-1) | Temel motor | 116 | 62 | 54 | 53.4% | 100.0% |
| Hnd(-1) | Nesine | 116 | 63 | 53 | 54.3% | 100.0% |
| KG | Meta | 168 | 100 | 68 | 59.5% | 100.0% |
| KG | Temel motor | 168 | 100 | 68 | 59.5% | 100.0% |
| KG | Nesine | 168 | 96 | 72 | 57.1% | 100.0% |
| KG | İlk Motor | 62 | 34 | 28 | 54.8% | 100.0% |
| KG | Temel motor (aynı maçlar) | 62 | 38 | 24 | 61.3% | 100.0% |
| MS | Meta | 162 | 78 | 84 | 48.1% | 100.0% |
| MS | Temel motor | 162 | 78 | 84 | 48.1% | 100.0% |
| MS | Nesine | 162 | 78 | 84 | 48.1% | 100.0% |
| MS | İlk Motor | 58 | 33 | 25 | 56.9% | 100.0% |
| MS | Temel motor (aynı maçlar) | 58 | 29 | 29 | 50.0% | 100.0% |
| MS | Pro | 12 | 8 | 4 | 66.7% | 100.0% |
| MS | Temel motor (Pro ile aynı maçlar) | 12 | 7 | 5 | 58.3% | 100.0% |
| MS & 2.5 | Meta | 89 | 27 | 62 | 30.3% | 100.0% |
| MS & 2.5 | Temel motor | 89 | 27 | 62 | 30.3% | 100.0% |
| MS & 2.5 | Nesine | 89 | 27 | 62 | 30.3% | 100.0% |
| MS & 2.5 | İlk Motor | 51 | 18 | 33 | 35.3% | 100.0% |
| MS & 2.5 | Temel motor (aynı maçlar) | 51 | 15 | 36 | 29.4% | 100.0% |
| MS & KG | Meta | 114 | 36 | 78 | 31.6% | 100.0% |
| MS & KG | Temel motor | 114 | 36 | 78 | 31.6% | 100.0% |
| MS & KG | Nesine | 114 | 30 | 84 | 26.3% | 100.0% |
| İY | Meta | 65 | 31 | 34 | 47.7% | 100.0% |
| İY | Temel motor | 65 | 31 | 34 | 47.7% | 100.0% |
| İY | Nesine | 65 | 30 | 35 | 46.2% | 100.0% |
| İY | İlk Motor | 44 | 23 | 21 | 52.3% | 100.0% |
| İY | Temel motor (aynı maçlar) | 44 | 24 | 20 | 54.5% | 100.0% |
| İY 1.5 | Meta | 136 | 88 | 48 | 64.7% | 100.0% |
| İY 1.5 | Temel motor | 136 | 88 | 48 | 64.7% | 100.0% |
| İY 1.5 | Nesine | 136 | 89 | 47 | 65.4% | 100.0% |
| İY 1.5 | İlk Motor | 55 | 34 | 21 | 61.8% | 100.0% |
| İY 1.5 | Temel motor (aynı maçlar) | 55 | 34 | 21 | 61.8% | 100.0% |
| İY KG | Meta | 86 | 69 | 17 | 80.2% | 100.0% |
| İY KG | Temel motor | 86 | 69 | 17 | 80.2% | 100.0% |
| İY KG | Nesine | 86 | 69 | 17 | 80.2% | 100.0% |
| İY KG | İlk Motor | 39 | 33 | 6 | 84.6% | 100.0% |
| İY KG | Temel motor (aynı maçlar) | 39 | 33 | 6 | 84.6% | 100.0% |
| İY/MS | Meta | 65 | 22 | 43 | 33.8% | 100.0% |
| İY/MS | Temel motor | 65 | 22 | 43 | 33.8% | 100.0% |
| İY/MS | Nesine | 65 | 22 | 43 | 33.8% | 100.0% |
| İY/MS | İlk Motor | 44 | 16 | 28 | 36.4% | 100.0% |
| İY/MS | Temel motor (aynı maçlar) | 44 | 16 | 28 | 36.4% | 100.0% |

## Üretim değerlendirmesi

Kalibrasyon ve olasılık kalitesine ek olarak, fiyatlı ortak örnekte isabet artmalı ve kapsama düşmemeli.

Hiçbir grup inceleme eşiğini geçmedi. Mevcut motorlar korunuyor.
