# Meta model · ileriye dönük denetim

meta-v1 · 22 pazar ailesi · 7802 tekil maç-pazar kaydı · 6283 sonuçlanan kayıt.

Yalnız maç öncesinde dondurulan ilk tahmin ölçülür. Araştırma çıktısıdır. Canlı seçimleri değiştirmez. Az örnekte motor aynen korunur.

## Aynı maçlarda karşılaştırma

Kayıp ve Brier için küçük değer daha iyi. ECE, en olası sonucun 10 bantlı kalibrasyon hatasıdır. Fark aralığı meta eksi referans için gün bazlı %95 bootstrap aralığıdır. 30 günden önce aralık verilmez. Çoklu karşılaştırmalar keşif amaçlıdır.

| Pazar | Durum | Pro dahil | Maç | Kaynak | Log-loss | Brier | ECE | Fark aralığı |
|---|---|---|---:|---|---:|---:|---:|---|
| 1.5 | deneysel | Hayır | 118 | meta | 0.5436 | 0.3598 | 0.0482 | — |
| 1.5 | deneysel | Hayır | 118 | motor | 0.5431 | 0.3595 | 0.0523 | — |
| 1.5 | deneysel | Hayır | 118 | nesine | 0.5623 | 0.3710 | 0.0840 | — |
| 1.5 | yetersiz_ornek | Hayır | 58 | meta | 0.6418 | 0.4456 | 0.0866 | — |
| 1.5 | yetersiz_ornek | Hayır | 58 | motor | 0.6418 | 0.4456 | 0.0866 | — |
| 1.5 | yetersiz_ornek | Hayır | 58 | nesine | 0.7044 | 0.4785 | 0.1314 | — |
| 2.5 | deneysel | Hayır | 381 | meta | 0.6831 | 0.4891 | 0.0610 | — |
| 2.5 | deneysel | Hayır | 381 | motor | 0.6831 | 0.4890 | 0.0611 | — |
| 2.5 | deneysel | Hayır | 381 | nesine | 0.6956 | 0.4971 | 0.0679 | — |
| 2.5 & KG | deneysel | Hayır | 257 | meta | 1.1813 | 0.6454 | 0.0390 | — |
| 2.5 & KG | deneysel | Hayır | 257 | motor | 1.1811 | 0.6452 | 0.0391 | — |
| 2.5 & KG | deneysel | Hayır | 257 | nesine | 1.1884 | 0.6473 | 0.0170 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 67 | meta | 1.2754 | 0.7128 | 0.0949 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 67 | motor | 1.2754 | 0.7128 | 0.0949 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 67 | nesine | 1.3053 | 0.7313 | 0.1487 | — |
| 2Y | deneysel | Hayır | 344 | meta | 1.0487 | 0.6293 | 0.0270 | — |
| 2Y | deneysel | Hayır | 344 | motor | 1.0489 | 0.6293 | 0.0266 | — |
| 2Y | deneysel | Hayır | 344 | nesine | 1.0544 | 0.6302 | 0.0191 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | meta | 1.0198 | 0.6113 | 0.0858 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | motor | 1.0198 | 0.6113 | 0.0858 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | nesine | 1.0163 | 0.6094 | 0.0500 | — |
| 2Y KG | deneysel | Hayır | 291 | meta | 0.5857 | 0.3974 | 0.0186 | — |
| 2Y KG | deneysel | Hayır | 291 | motor | 0.5857 | 0.3974 | 0.0187 | — |
| 2Y KG | deneysel | Hayır | 291 | nesine | 0.6026 | 0.4080 | 0.0761 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | meta | 0.5416 | 0.3560 | 0.0675 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | motor | 0.5416 | 0.3560 | 0.0675 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | nesine | 0.5401 | 0.3532 | 0.1114 | — |
| 3.5 | deneysel | Hayır | 253 | meta | 0.6737 | 0.4813 | 0.0677 | — |
| 3.5 | deneysel | Hayır | 253 | motor | 0.6734 | 0.4811 | 0.0676 | — |
| 3.5 | deneysel | Hayır | 253 | nesine | 0.6959 | 0.4993 | 0.1162 | — |
| 3.5 | yetersiz_ornek | Hayır | 72 | meta | 0.5744 | 0.3859 | 0.1296 | — |
| 3.5 | yetersiz_ornek | Hayır | 72 | motor | 0.5744 | 0.3859 | 0.1296 | — |
| 3.5 | yetersiz_ornek | Hayır | 72 | nesine | 0.5456 | 0.3630 | 0.1097 | — |
| 4.5 | deneysel | Hayır | 36 | meta | 0.6823 | 0.4843 | 0.1360 | — |
| 4.5 | deneysel | Hayır | 36 | motor | 0.6836 | 0.4853 | 0.1376 | — |
| 4.5 | deneysel | Hayır | 36 | nesine | 0.7672 | 0.5353 | 0.2434 | — |
| 4.5 | yetersiz_ornek | Hayır | 87 | meta | 0.6157 | 0.4228 | 0.0774 | — |
| 4.5 | yetersiz_ornek | Hayır | 87 | motor | 0.6157 | 0.4228 | 0.0774 | — |
| 4.5 | yetersiz_ornek | Hayır | 87 | nesine | 0.6744 | 0.4535 | 0.1626 | — |
| Dep 1.5 | deneysel | Hayır | 227 | meta | 0.6444 | 0.4534 | 0.0167 | — |
| Dep 1.5 | deneysel | Hayır | 227 | motor | 0.6443 | 0.4533 | 0.0167 | — |
| Dep 1.5 | deneysel | Hayır | 227 | nesine | 0.6496 | 0.4579 | 0.0705 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 62 | meta | 0.6443 | 0.4520 | 0.0563 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 62 | motor | 0.6443 | 0.4520 | 0.0563 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 62 | nesine | 0.6493 | 0.4519 | 0.0924 | — |
| En Çok Gol Yarı | deneysel | Hayır | 253 | meta | 1.0512 | 0.6334 | 0.0383 | — |
| En Çok Gol Yarı | deneysel | Hayır | 253 | motor | 1.0512 | 0.6334 | 0.0384 | — |
| En Çok Gol Yarı | deneysel | Hayır | 253 | nesine | 1.0502 | 0.6323 | 0.0163 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 66 | meta | 1.0705 | 0.6481 | 0.0181 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 66 | motor | 1.0705 | 0.6481 | 0.0181 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 66 | nesine | 1.0716 | 0.6493 | 0.0309 | — |
| Ev 1.5 | deneysel | Hayır | 280 | meta | 0.6547 | 0.4630 | 0.0688 | — |
| Ev 1.5 | deneysel | Hayır | 280 | motor | 0.6546 | 0.4629 | 0.0688 | — |
| Ev 1.5 | deneysel | Hayır | 280 | nesine | 0.6512 | 0.4603 | 0.0290 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | meta | 0.6132 | 0.4214 | 0.1049 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | motor | 0.6132 | 0.4214 | 0.1049 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | nesine | 0.6065 | 0.4111 | 0.0899 | — |
| Gol Aralığı | deneysel | Hayır | 258 | meta | 1.2447 | 0.6901 | 0.0585 | — |
| Gol Aralığı | deneysel | Hayır | 258 | motor | 1.2448 | 0.6902 | 0.0599 | — |
| Gol Aralığı | deneysel | Hayır | 258 | nesine | 1.2511 | 0.6940 | 0.0853 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 68 | meta | 1.2827 | 0.6987 | 0.0222 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 68 | motor | 1.2827 | 0.6987 | 0.0222 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 68 | nesine | 1.3015 | 0.7050 | 0.0665 | — |
| Hnd(+1) | deneysel | Hayır | 169 | meta | 0.9181 | 0.5343 | 0.0611 | — |
| Hnd(+1) | deneysel | Hayır | 169 | motor | 0.9183 | 0.5344 | 0.0681 | — |
| Hnd(+1) | deneysel | Hayır | 169 | nesine | 0.9481 | 0.5479 | 0.0903 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 53 | meta | 0.9016 | 0.5254 | 0.1307 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 53 | motor | 0.9016 | 0.5254 | 0.1307 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 53 | nesine | 0.8968 | 0.5189 | 0.0608 | — |
| Hnd(-1) | deneysel | Hayır | 233 | meta | 0.9892 | 0.5864 | 0.0523 | — |
| Hnd(-1) | deneysel | Hayır | 233 | motor | 0.9892 | 0.5864 | 0.0523 | — |
| Hnd(-1) | deneysel | Hayır | 233 | nesine | 1.0109 | 0.5965 | 0.0736 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 73 | meta | 0.9331 | 0.5533 | 0.0552 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 73 | motor | 0.9331 | 0.5533 | 0.0552 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 73 | nesine | 0.9284 | 0.5502 | 0.0991 | — |
| KG | deneysel | Hayır | 326 | meta | 0.6670 | 0.4742 | 0.0367 | — |
| KG | deneysel | Hayır | 326 | motor | 0.6670 | 0.4742 | 0.0365 | — |
| KG | deneysel | Hayır | 326 | nesine | 0.6683 | 0.4753 | 0.0393 | — |
| KG | yetersiz_ornek | Hayır | 76 | meta | 0.6738 | 0.4809 | 0.0565 | — |
| KG | yetersiz_ornek | Hayır | 76 | motor | 0.6738 | 0.4809 | 0.0565 | — |
| KG | yetersiz_ornek | Hayır | 76 | nesine | 0.6879 | 0.4921 | 0.0710 | — |
| MS | deneysel | Hayır | 307 | meta | 0.9918 | 0.5955 | 0.0465 | — |
| MS | deneysel | Hayır | 307 | motor | 0.9916 | 0.5953 | 0.0485 | — |
| MS | deneysel | Hayır | 307 | nesine | 1.0008 | 0.6014 | 0.0759 | — |
| MS | deneysel | Evet | 100 | meta | 0.9819 | 0.5836 | 0.1007 | — |
| MS | deneysel | Evet | 100 | motor | 0.9818 | 0.5835 | 0.1097 | — |
| MS | deneysel | Evet | 100 | nesine | 0.9779 | 0.5800 | 0.0900 | — |
| MS | deneysel | Evet | 100 | pro | 0.9949 | 0.5942 | 0.0580 | — |
| MS & 2.5 | deneysel | Hayır | 185 | meta | 1.5736 | 0.7457 | 0.0701 | — |
| MS & 2.5 | deneysel | Hayır | 185 | motor | 1.5732 | 0.7455 | 0.0793 | — |
| MS & 2.5 | deneysel | Hayır | 185 | nesine | 1.5721 | 0.7435 | 0.0560 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 86 | meta | 1.6182 | 0.7795 | 0.1539 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 86 | motor | 1.6182 | 0.7795 | 0.1539 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 86 | nesine | 1.6357 | 0.7887 | 0.1382 | — |
| MS & KG | deneysel | Hayır | 257 | meta | 1.5930 | 0.7680 | 0.0395 | — |
| MS & KG | deneysel | Hayır | 257 | motor | 1.5927 | 0.7680 | 0.0417 | — |
| MS & KG | deneysel | Hayır | 257 | nesine | 1.5946 | 0.7680 | 0.0278 | — |
| MS & KG | yetersiz_ornek | Hayır | 67 | meta | 1.5759 | 0.7566 | 0.0206 | — |
| MS & KG | yetersiz_ornek | Hayır | 67 | motor | 1.5759 | 0.7566 | 0.0206 | — |
| MS & KG | yetersiz_ornek | Hayır | 67 | nesine | 1.9679 | 0.8603 | 0.0971 | — |
| İY | deneysel | Hayır | 217 | meta | 1.0237 | 0.6204 | 0.0420 | — |
| İY | deneysel | Hayır | 217 | motor | 1.0235 | 0.6203 | 0.0421 | — |
| İY | deneysel | Hayır | 217 | nesine | 1.0189 | 0.6185 | 0.0242 | — |
| İY 1.5 | deneysel | Hayır | 293 | meta | 0.6727 | 0.4798 | 0.0535 | — |
| İY 1.5 | deneysel | Hayır | 293 | motor | 0.6725 | 0.4797 | 0.0562 | — |
| İY 1.5 | deneysel | Hayır | 293 | nesine | 0.6826 | 0.4882 | 0.0618 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | meta | 0.6291 | 0.4365 | 0.1296 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | motor | 0.6291 | 0.4365 | 0.1296 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | nesine | 0.6346 | 0.4396 | 0.1799 | — |
| İY KG | deneysel | Hayır | 130 | meta | 0.6046 | 0.4113 | 0.0664 | — |
| İY KG | deneysel | Hayır | 130 | motor | 0.6045 | 0.4112 | 0.0657 | — |
| İY KG | deneysel | Hayır | 130 | nesine | 0.6857 | 0.4514 | 0.1661 | — |
| İY KG | yetersiz_ornek | Hayır | 82 | meta | 0.4815 | 0.3028 | 0.0573 | — |
| İY KG | yetersiz_ornek | Hayır | 82 | motor | 0.4815 | 0.3028 | 0.0573 | — |
| İY KG | yetersiz_ornek | Hayır | 82 | nesine | 0.4958 | 0.3066 | 0.0624 | — |
| İY/MS | deneysel | Hayır | 217 | meta | 1.9642 | 0.8258 | 0.0429 | — |
| İY/MS | deneysel | Hayır | 217 | motor | 1.9642 | 0.8256 | 0.0477 | — |
| İY/MS | deneysel | Hayır | 217 | nesine | 1.9805 | 0.8288 | 0.0596 | — |

## İlk Motor ve piyasa motoru (yalnız ortak maçlar)

| Pazar | Maç | İlk log-loss | Temel log-loss | İlk Brier | Temel Brier |
|---|---:|---:|---:|---:|---:|
| 1.5 | 113 | 0.6252 | 0.6013 | 0.4261 | 0.4106 |
| 2.5 | 221 | 0.7138 | 0.6685 | 0.5119 | 0.4745 |
| 2.5 & KG | 217 | 1.2271 | 1.1686 | 0.6660 | 0.6391 |
| 2Y | 226 | 1.0537 | 1.0424 | 0.6389 | 0.6292 |
| 2Y KG | 202 | 0.5922 | 0.5831 | 0.4026 | 0.3953 |
| 3.5 | 211 | 0.6865 | 0.6540 | 0.4887 | 0.4632 |
| 4.5 | 86 | 0.7168 | 0.6680 | 0.5030 | 0.4692 |
| KG | 222 | 0.6772 | 0.6585 | 0.4833 | 0.4660 |
| MS | 217 | 1.0225 | 0.9890 | 0.6154 | 0.5928 |
| MS & 2.5 | 203 | 1.6344 | 1.5761 | 0.7747 | 0.7517 |
| İY | 181 | 1.0408 | 1.0309 | 0.6319 | 0.6238 |
| İY 1.5 | 212 | 0.6865 | 0.6688 | 0.4914 | 0.4766 |
| İY KG | 144 | 0.5874 | 0.5729 | 0.3949 | 0.3832 |
| İY/MS | 181 | 1.9907 | 1.9589 | 0.8360 | 0.8226 |

## İlk Motor, Kapanış ve Nesine (aynı üçlü örnek)

Yalnız sonuçlanmış ve tahmin dondurulurken kaynak zamanı doğrulanmış maçlar. Kapanış, o anda kayıtlı piyasa-temelli motordur; daha sonra oluşan kapanış fiyatı değildir. Nesine, aynı satırdaki marjı çıkarılmış olasılıktır. Sıra: İlk / Kapanış / Nesine. Daha düşük kayıp ve Brier daha iyi. Bu tablo kârlılık veya kaynak bağımsızlığı kanıtı değildir.

| Pazar | Ortak/taze | İlk doğru | Kapanış doğru | Nesine doğru | Log-loss (İ/K/N) | Brier (İ/K/N) |
|---|---:|---:|---:|---:|---:|---:|
| 1.5 | 113/176 | 79/113 | 80/113 | 80/113 | 0.6252 / 0.6013 / 0.6594 | 0.4261 / 0.4106 / 0.4437 |
| 2.5 | 221/381 | 128/221 | 141/221 | 142/221 | 0.7138 / 0.6685 / 0.6748 | 0.5119 / 0.4745 / 0.4769 |
| 2.5 & KG | 217/324 | 103/217 | 109/217 | 109/217 | 1.2271 / 1.1686 / 1.1718 | 0.6660 / 0.6391 / 0.6386 |
| 2Y | 226/415 | 107/226 | 104/226 | 104/226 | 1.0537 / 1.0424 / 1.0425 | 0.6389 / 0.6292 / 0.6288 |
| 2Y KG | 202/345 | 146/202 | 145/202 | 145/202 | 0.5922 / 0.5831 / 0.5896 | 0.4026 / 0.3953 / 0.3998 |
| 3.5 | 211/325 | 127/211 | 128/211 | 128/211 | 0.6865 / 0.6540 / 0.6616 | 0.4887 / 0.4632 / 0.4709 |
| 4.5 | 86/123 | 54/86 | 57/86 | 57/86 | 0.7168 / 0.6680 / 0.7610 | 0.5030 / 0.4692 / 0.5186 |
| Dep 1.5 | 0/289 | — | — | — | — | — |
| En Çok Gol Yarı | 0/319 | — | — | — | — | — |
| Ev 1.5 | 0/334 | — | — | — | — | — |
| Gol Aralığı | 0/326 | — | — | — | — | — |
| Hnd(+1) | 0/222 | — | — | — | — | — |
| Hnd(-1) | 0/306 | — | — | — | — | — |
| KG | 222/402 | 134/222 | 139/222 | 138/222 | 0.6772 / 0.6585 / 0.6548 | 0.4833 / 0.4660 / 0.4627 |
| MS | 217/407 | 114/217 | 109/217 | 109/217 | 1.0225 / 0.9890 / 0.9884 | 0.6154 / 0.5928 / 0.5932 |
| MS & 2.5 | 203/271 | 72/203 | 72/203 | 73/203 | 1.6344 / 1.5761 / 1.5733 | 0.7747 / 0.7517 / 0.7511 |
| MS & KG | 0/324 | — | — | — | — | — |
| İY | 181/217 | 81/181 | 83/181 | 83/181 | 1.0408 / 1.0309 / 1.0262 | 0.6319 / 0.6238 / 0.6213 |
| İY 1.5 | 212/348 | 119/212 | 125/212 | 125/212 | 0.6865 / 0.6688 / 0.6757 | 0.4914 / 0.4766 / 0.4830 |
| İY KG | 144/212 | 108/144 | 108/144 | 108/144 | 0.5874 / 0.5729 / 0.6342 | 0.3949 / 0.3832 / 0.4123 |
| İY/MS | 181/217 | 50/181 | 53/181 | 54/181 | 1.9907 / 1.9589 / 1.9746 | 0.8360 / 0.8226 / 0.8240 |

### Üçünün de en olası seçimine gerçek Nesine oranı olan ortak maçlar

| Pazar | Ortak maç | İlk doğru | Kapanış doğru | Nesine doğru |
|---|---:|---:|---:|---:|
| 1.5 | 113 | 79/113 | 80/113 | 80/113 |
| 2.5 | 221 | 128/221 | 141/221 | 142/221 |
| 2.5 & KG | 217 | 103/217 | 109/217 | 109/217 |
| 2Y | 226 | 107/226 | 104/226 | 104/226 |
| 2Y KG | 202 | 146/202 | 145/202 | 145/202 |
| 3.5 | 211 | 127/211 | 128/211 | 128/211 |
| 4.5 | 86 | 54/86 | 57/86 | 57/86 |
| KG | 222 | 134/222 | 139/222 | 138/222 |
| MS | 217 | 114/217 | 109/217 | 109/217 |
| MS & 2.5 | 203 | 72/203 | 72/203 | 73/203 |
| İY | 181 | 81/181 | 83/181 | 83/181 |
| İY 1.5 | 212 | 119/212 | 125/212 | 125/212 |
| İY KG | 144 | 108/144 | 108/144 | 108/144 |
| İY/MS | 181 | 50/181 | 53/181 | 54/181 |

## Meta modelin en olası sonucuna göre oran bantları

Alt sınır dahil. Bu tablo seçim veya getiri raporu değildir.

| Pazar | Durum | Pro dahil | Oran | Maç | İsabet | ECE |
|---|---|---|---|---:|---:|---:|
| 1.5 | deneysel | Hayır | 1–1.25 | 109 | 78.0% | 0.0315 |
| 1.5 | deneysel | Hayır | 1.25–1.3 | 4 | 75.0% | 0.1075 |
| 1.5 | deneysel | Hayır | 1.3–1.5 | 5 | 0.0% | 0.6009 |
| 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 43 | 69.8% | 0.0800 |
| 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 4 | 100.0% | 0.3537 |
| 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 10 | 40.0% | 0.1994 |
| 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 1 | 100.0% | 0.4486 |
| 2.5 | deneysel | Hayır | 1–1.25 | 64 | 64.1% | 0.0725 |
| 2.5 | deneysel | Hayır | 1.25–1.3 | 21 | 71.4% | 0.0716 |
| 2.5 | deneysel | Hayır | 1.3–1.5 | 183 | 56.8% | 0.0592 |
| 2.5 | deneysel | Hayır | 1.5–1.8 | 113 | 61.1% | 0.0851 |
| 2.5 & KG | deneysel | Hayır | 1.25–1.3 | 1 | 100.0% | 0.3775 |
| 2.5 & KG | deneysel | Hayır | 1.3–1.5 | 32 | 53.1% | 0.0636 |
| 2.5 & KG | deneysel | Hayır | 1.5–1.8 | 109 | 51.4% | 0.0269 |
| 2.5 & KG | deneysel | Hayır | 1.8–2.2 | 114 | 45.6% | 0.0444 |
| 2.5 & KG | deneysel | Hayır | 2.2–3 | 1 | 0.0% | 0.3663 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.3–1.5 | 3 | 33.3% | 0.2070 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.5–1.8 | 39 | 41.0% | 0.0831 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.8–2.2 | 22 | 31.8% | 0.1190 |
| 2.5 & KG | yetersiz_ornek | Hayır | 2.2–3 | 3 | 33.3% | 0.0410 |
| 2Y | deneysel | Hayır | 1–1.25 | 13 | 69.2% | 0.0912 |
| 2Y | deneysel | Hayır | 1.25–1.3 | 6 | 50.0% | 0.1731 |
| 2Y | deneysel | Hayır | 1.3–1.5 | 27 | 66.7% | 0.1909 |
| 2Y | deneysel | Hayır | 1.5–1.8 | 72 | 55.6% | 0.0477 |
| 2Y | deneysel | Hayır | 1.8–2.2 | 150 | 42.7% | 0.0145 |
| 2Y | deneysel | Hayır | 2.2–3 | 76 | 34.2% | 0.0256 |
| 2Y | yetersiz_ornek | Hayır | 1–1.25 | 5 | 80.0% | 0.3393 |
| 2Y | yetersiz_ornek | Hayır | 1.3–1.5 | 9 | 66.7% | 0.2679 |
| 2Y | yetersiz_ornek | Hayır | 1.5–1.8 | 10 | 40.0% | 0.1157 |
| 2Y | yetersiz_ornek | Hayır | 1.8–2.2 | 37 | 40.5% | 0.0678 |
| 2Y | yetersiz_ornek | Hayır | 2.2–3 | 10 | 30.0% | 0.0603 |
| 2Y KG | deneysel | Hayır | 1–1.25 | 248 | 74.6% | 0.0227 |
| 2Y KG | deneysel | Hayır | 1.25–1.3 | 24 | 54.2% | 0.1167 |
| 2Y KG | deneysel | Hayır | 1.3–1.5 | 19 | 57.9% | 0.0660 |
| 2Y KG | yetersiz_ornek | Hayır | 1–1.25 | 48 | 79.2% | 0.0688 |
| 2Y KG | yetersiz_ornek | Hayır | 1.25–1.3 | 3 | 66.7% | 0.0070 |
| 2Y KG | yetersiz_ornek | Hayır | 1.3–1.5 | 2 | 50.0% | 0.0644 |
| 2Y KG | yetersiz_ornek | Hayır | 1.5–1.8 | 1 | 100.0% | 0.4537 |
| 3.5 | deneysel | Hayır | 1–1.25 | 108 | 63.9% | 0.0950 |
| 3.5 | deneysel | Hayır | 1.25–1.3 | 34 | 70.6% | 0.0427 |
| 3.5 | deneysel | Hayır | 1.3–1.5 | 72 | 47.2% | 0.1333 |
| 3.5 | deneysel | Hayır | 1.5–1.8 | 39 | 56.4% | 0.0327 |
| 3.5 | yetersiz_ornek | Hayır | 1–1.25 | 16 | 87.5% | 0.1599 |
| 3.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 7 | 85.7% | 0.2039 |
| 3.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 44 | 72.7% | 0.1363 |
| 3.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 5 | 40.0% | 0.1301 |
| 4.5 | deneysel | Hayır | 1–1.25 | 34 | 64.7% | 0.1503 |
| 4.5 | deneysel | Hayır | 1.3–1.5 | 2 | 50.0% | 0.5404 |
| 4.5 | yetersiz_ornek | Hayır | 1–1.25 | 73 | 69.9% | 0.0655 |
| 4.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 6 | 83.3% | 0.1889 |
| 4.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 8 | 62.5% | 0.1020 |
| Dep 1.5 | deneysel | Hayır | 1–1.25 | 82 | 76.8% | 0.0566 |
| Dep 1.5 | deneysel | Hayır | 1.25–1.3 | 32 | 62.5% | 0.0250 |
| Dep 1.5 | deneysel | Hayır | 1.3–1.5 | 80 | 50.0% | 0.0870 |
| Dep 1.5 | deneysel | Hayır | 1.5–1.8 | 33 | 60.6% | 0.0870 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 14 | 78.6% | 0.0656 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 11 | 90.9% | 0.2598 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 24 | 50.0% | 0.0899 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 13 | 46.2% | 0.0641 |
| En Çok Gol Yarı | deneysel | Hayır | 1.5–1.8 | 68 | 52.9% | 0.0663 |
| En Çok Gol Yarı | deneysel | Hayır | 1.8–2.2 | 185 | 47.0% | 0.0280 |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 1.5–1.8 | 22 | 45.5% | 0.0083 |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 1.8–2.2 | 44 | 43.2% | 0.0230 |
| Ev 1.5 | deneysel | Hayır | 1–1.25 | 50 | 74.0% | 0.0296 |
| Ev 1.5 | deneysel | Hayır | 1.25–1.3 | 28 | 64.3% | 0.0062 |
| Ev 1.5 | deneysel | Hayır | 1.3–1.5 | 122 | 62.3% | 0.1206 |
| Ev 1.5 | deneysel | Hayır | 1.5–1.8 | 80 | 56.2% | 0.0363 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 12 | 83.3% | 0.1650 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 7 | 85.7% | 0.2162 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 20 | 70.0% | 0.1022 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 15 | 53.3% | 0.0085 |
| Gol Aralığı | deneysel | Hayır | 1.5–1.8 | 141 | 40.4% | 0.0653 |
| Gol Aralığı | deneysel | Hayır | 1.8–2.2 | 110 | 39.1% | 0.0398 |
| Gol Aralığı | deneysel | Hayır | 2.2–3 | 7 | 14.3% | 0.2152 |
| Gol Aralığı | yetersiz_ornek | Hayır | 1.5–1.8 | 28 | 53.6% | 0.0679 |
| Gol Aralığı | yetersiz_ornek | Hayır | 1.8–2.2 | 33 | 36.4% | 0.0724 |
| Gol Aralığı | yetersiz_ornek | Hayır | 2.2–3 | 7 | 28.6% | 0.0711 |
| Hnd(+1) | deneysel | Hayır | 1–1.25 | 72 | 69.4% | 0.0906 |
| Hnd(+1) | deneysel | Hayır | 1.25–1.3 | 23 | 65.2% | 0.0698 |
| Hnd(+1) | deneysel | Hayır | 1.3–1.5 | 39 | 56.4% | 0.0175 |
| Hnd(+1) | deneysel | Hayır | 1.5–1.8 | 24 | 50.0% | 0.0444 |
| Hnd(+1) | deneysel | Hayır | 1.8–2.2 | 11 | 36.4% | 0.2002 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1–1.25 | 12 | 66.7% | 0.1814 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.25–1.3 | 3 | 100.0% | 0.3633 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.3–1.5 | 14 | 64.3% | 0.2180 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.5–1.8 | 17 | 58.8% | 0.1101 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.8–2.2 | 7 | 42.9% | 0.1310 |
| Hnd(-1) | deneysel | Hayır | 1–1.25 | 36 | 69.4% | 0.0974 |
| Hnd(-1) | deneysel | Hayır | 1.25–1.3 | 22 | 77.3% | 0.1400 |
| Hnd(-1) | deneysel | Hayır | 1.3–1.5 | 67 | 56.7% | 0.0132 |
| Hnd(-1) | deneysel | Hayır | 1.5–1.8 | 74 | 41.9% | 0.0538 |
| Hnd(-1) | deneysel | Hayır | 1.8–2.2 | 34 | 38.2% | 0.1076 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1–1.25 | 14 | 71.4% | 0.0127 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.25–1.3 | 7 | 100.0% | 0.3721 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.3–1.5 | 19 | 57.9% | 0.0956 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.5–1.8 | 20 | 40.0% | 0.1190 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.8–2.2 | 13 | 38.5% | 0.0534 |
| KG | deneysel | Hayır | 1–1.25 | 25 | 64.0% | 0.1320 |
| KG | deneysel | Hayır | 1.25–1.3 | 23 | 69.6% | 0.0599 |
| KG | deneysel | Hayır | 1.3–1.5 | 161 | 60.9% | 0.0255 |
| KG | deneysel | Hayır | 1.5–1.8 | 117 | 59.0% | 0.0636 |
| KG | yetersiz_ornek | Hayır | 1–1.25 | 8 | 62.5% | 0.0826 |
| KG | yetersiz_ornek | Hayır | 1.25–1.3 | 4 | 75.0% | 0.1326 |
| KG | yetersiz_ornek | Hayır | 1.3–1.5 | 39 | 59.0% | 0.0569 |
| KG | yetersiz_ornek | Hayır | 1.5–1.8 | 25 | 60.0% | 0.0776 |
| MS | deneysel | Hayır | 1–1.25 | 42 | 76.2% | 0.0365 |
| MS | deneysel | Hayır | 1.25–1.3 | 11 | 45.5% | 0.1930 |
| MS | deneysel | Hayır | 1.3–1.5 | 58 | 56.9% | 0.0185 |
| MS | deneysel | Hayır | 1.5–1.8 | 87 | 50.6% | 0.0791 |
| MS | deneysel | Hayır | 1.8–2.2 | 94 | 38.3% | 0.0366 |
| MS | deneysel | Hayır | 2.2–3 | 15 | 20.0% | 0.1610 |
| MS | deneysel | Evet | 1–1.25 | 12 | 83.3% | 0.2732 |
| MS | deneysel | Evet | 1.25–1.3 | 4 | 100.0% | 0.3516 |
| MS | deneysel | Evet | 1.3–1.5 | 9 | 55.6% | 0.3830 |
| MS | deneysel | Evet | 1.5–1.8 | 26 | 57.7% | 0.1310 |
| MS | deneysel | Evet | 1.8–2.2 | 41 | 41.5% | 0.0749 |
| MS | deneysel | Evet | 2.2–3 | 8 | 12.5% | 0.2506 |
| MS & 2.5 | deneysel | Hayır | 1–1.25 | 3 | 66.7% | 0.2569 |
| MS & 2.5 | deneysel | Hayır | 1.25–1.3 | 2 | 100.0% | 0.3612 |
| MS & 2.5 | deneysel | Hayır | 1.3–1.5 | 4 | 75.0% | 0.4795 |
| MS & 2.5 | deneysel | Hayır | 1.5–1.8 | 20 | 55.0% | 0.1268 |
| MS & 2.5 | deneysel | Hayır | 1.8–2.2 | 32 | 53.1% | 0.1188 |
| MS & 2.5 | deneysel | Hayır | 2.2–3 | 79 | 31.6% | 0.0884 |
| MS & 2.5 | deneysel | Hayır | 3–5 | 45 | 26.7% | 0.0238 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1–1.25 | 5 | 40.0% | 0.3094 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 1 | 100.0% | 0.3408 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 5 | 80.0% | 0.4671 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 9 | 44.4% | 0.2534 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1.8–2.2 | 13 | 23.1% | 0.1769 |
| MS & 2.5 | yetersiz_ornek | Hayır | 2.2–3 | 42 | 21.4% | 0.1055 |
| MS & 2.5 | yetersiz_ornek | Hayır | 3–5 | 11 | 18.2% | 0.0622 |
| MS & KG | deneysel | Hayır | 1–1.25 | 1 | 100.0% | 0.3212 |
| MS & KG | deneysel | Hayır | 1.3–1.5 | 3 | 66.7% | 0.2177 |
| MS & KG | deneysel | Hayır | 1.5–1.8 | 11 | 54.5% | 0.0662 |
| MS & KG | deneysel | Hayır | 1.8–2.2 | 23 | 34.8% | 0.1348 |
| MS & KG | deneysel | Hayır | 2.2–3 | 104 | 32.7% | 0.0175 |
| MS & KG | deneysel | Hayır | 3–5 | 115 | 28.7% | 0.0546 |
| MS & KG | yetersiz_ornek | Hayır | 1.3–1.5 | 3 | 33.3% | 0.2078 |
| MS & KG | yetersiz_ornek | Hayır | 1.5–1.8 | 4 | 50.0% | 0.0299 |
| MS & KG | yetersiz_ornek | Hayır | 1.8–2.2 | 4 | 50.0% | 0.3295 |
| MS & KG | yetersiz_ornek | Hayır | 2.2–3 | 11 | 27.3% | 0.0753 |
| MS & KG | yetersiz_ornek | Hayır | 3–5 | 22 | 22.7% | 0.0206 |
| MS & KG | yetersiz_ornek | Hayır | 5–10 | 11 | 18.2% | 0.1278 |
| MS & KG | yetersiz_ornek | Hayır | 10+ | 12 | 58.3% | 0.2534 |
| İY | deneysel | Hayır | 1.3–1.5 | 6 | 83.3% | 0.2549 |
| İY | deneysel | Hayır | 1.5–1.8 | 46 | 56.5% | 0.1259 |
| İY | deneysel | Hayır | 1.8–2.2 | 148 | 39.9% | 0.0168 |
| İY | deneysel | Hayır | 2.2–3 | 17 | 41.2% | 0.0405 |
| İY 1.5 | deneysel | Hayır | 1–1.25 | 67 | 67.2% | 0.0204 |
| İY 1.5 | deneysel | Hayır | 1.25–1.3 | 39 | 59.0% | 0.0646 |
| İY 1.5 | deneysel | Hayır | 1.3–1.5 | 138 | 58.0% | 0.0553 |
| İY 1.5 | deneysel | Hayır | 1.5–1.8 | 49 | 61.2% | 0.0850 |
| İY 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 11 | 45.5% | 0.2332 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 6 | 100.0% | 0.3477 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 32 | 71.9% | 0.2217 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 6 | 50.0% | 0.0304 |
| İY KG | deneysel | Hayır | 1–1.25 | 130 | 72.3% | 0.0664 |
| İY KG | yetersiz_ornek | Hayır | 1–1.25 | 80 | 82.5% | 0.0623 |
| İY KG | yetersiz_ornek | Hayır | 1.25–1.3 | 1 | 0.0% | 0.6524 |
| İY KG | yetersiz_ornek | Hayır | 1.3–1.5 | 1 | 100.0% | 0.3625 |
| İY/MS | deneysel | Hayır | 1.3–1.5 | 3 | 33.3% | 0.2386 |
| İY/MS | deneysel | Hayır | 1.5–1.8 | 24 | 58.3% | 0.1180 |
| İY/MS | deneysel | Hayır | 1.8–2.2 | 35 | 25.7% | 0.1288 |
| İY/MS | deneysel | Hayır | 2.2–3 | 91 | 30.8% | 0.0797 |
| İY/MS | deneysel | Hayır | 3–5 | 64 | 17.2% | 0.0841 |

## Gerçek Nesine oranı olan seçimler: doğru, yanlış ve kapsama

Her motorun en olası sonucu alınır; bu sonucun gerçek oranı yoksa alternatif seçilmez. İlk ve Pro karşılaştırmaları, her iki tahmin de mevcut ve her iki tercihin gerçek fiyatı varken aynı maçlarda yapılır. Kapsama, ilgili sonuçlanmış gruptaki paydır. Bu tablo onay veya getiri değildir.

| Pazar | Motor | Maç | Doğru | Yanlış | İsabet | Kapsama |
|---|---|---:|---:|---:|---:|---:|
| 1.5 | Meta | 176 | 127 | 49 | 72.2% | 100.0% |
| 1.5 | Temel motor | 176 | 127 | 49 | 72.2% | 100.0% |
| 1.5 | Nesine | 176 | 127 | 49 | 72.2% | 100.0% |
| 1.5 | İlk Motor | 113 | 79 | 34 | 69.9% | 100.0% |
| 1.5 | Temel motor (aynı maçlar) | 113 | 80 | 33 | 70.8% | 100.0% |
| 2.5 | Meta | 381 | 229 | 152 | 60.1% | 100.0% |
| 2.5 | Temel motor | 381 | 229 | 152 | 60.1% | 100.0% |
| 2.5 | Nesine | 381 | 229 | 152 | 60.1% | 100.0% |
| 2.5 | İlk Motor | 221 | 128 | 93 | 57.9% | 100.0% |
| 2.5 | Temel motor (aynı maçlar) | 221 | 141 | 80 | 63.8% | 100.0% |
| 2.5 & KG | Meta | 324 | 151 | 173 | 46.6% | 100.0% |
| 2.5 & KG | Temel motor | 324 | 151 | 173 | 46.6% | 100.0% |
| 2.5 & KG | Nesine | 324 | 150 | 174 | 46.3% | 100.0% |
| 2.5 & KG | İlk Motor | 217 | 103 | 114 | 47.5% | 100.0% |
| 2.5 & KG | Temel motor (aynı maçlar) | 217 | 109 | 108 | 50.2% | 100.0% |
| 2Y | Meta | 415 | 192 | 223 | 46.3% | 100.0% |
| 2Y | Temel motor | 415 | 192 | 223 | 46.3% | 100.0% |
| 2Y | Nesine | 415 | 193 | 222 | 46.5% | 100.0% |
| 2Y | İlk Motor | 226 | 107 | 119 | 47.3% | 100.0% |
| 2Y | Temel motor (aynı maçlar) | 226 | 104 | 122 | 46.0% | 100.0% |
| 2Y KG | Meta | 345 | 251 | 94 | 72.8% | 100.0% |
| 2Y KG | Temel motor | 345 | 251 | 94 | 72.8% | 100.0% |
| 2Y KG | Nesine | 345 | 251 | 94 | 72.8% | 100.0% |
| 2Y KG | İlk Motor | 202 | 146 | 56 | 72.3% | 100.0% |
| 2Y KG | Temel motor (aynı maçlar) | 202 | 145 | 57 | 71.8% | 100.0% |
| 3.5 | Meta | 325 | 203 | 122 | 62.5% | 100.0% |
| 3.5 | Temel motor | 325 | 203 | 122 | 62.5% | 100.0% |
| 3.5 | Nesine | 325 | 202 | 123 | 62.2% | 100.0% |
| 3.5 | İlk Motor | 211 | 127 | 84 | 60.2% | 100.0% |
| 3.5 | Temel motor (aynı maçlar) | 211 | 128 | 83 | 60.7% | 100.0% |
| 4.5 | Meta | 123 | 84 | 39 | 68.3% | 100.0% |
| 4.5 | Temel motor | 123 | 84 | 39 | 68.3% | 100.0% |
| 4.5 | Nesine | 123 | 84 | 39 | 68.3% | 100.0% |
| 4.5 | İlk Motor | 86 | 54 | 32 | 62.8% | 100.0% |
| 4.5 | Temel motor (aynı maçlar) | 86 | 57 | 29 | 66.3% | 100.0% |
| Dep 1.5 | Meta | 289 | 182 | 107 | 63.0% | 100.0% |
| Dep 1.5 | Temel motor | 289 | 182 | 107 | 63.0% | 100.0% |
| Dep 1.5 | Nesine | 289 | 177 | 112 | 61.2% | 100.0% |
| En Çok Gol Yarı | Meta | 319 | 152 | 167 | 47.6% | 100.0% |
| En Çok Gol Yarı | Temel motor | 319 | 152 | 167 | 47.6% | 100.0% |
| En Çok Gol Yarı | Nesine | 319 | 152 | 167 | 47.6% | 100.0% |
| Ev 1.5 | Meta | 334 | 214 | 120 | 64.1% | 100.0% |
| Ev 1.5 | Temel motor | 334 | 214 | 120 | 64.1% | 100.0% |
| Ev 1.5 | Nesine | 334 | 211 | 123 | 63.2% | 100.0% |
| Gol Aralığı | Meta | 326 | 130 | 196 | 39.9% | 100.0% |
| Gol Aralığı | Temel motor | 326 | 130 | 196 | 39.9% | 100.0% |
| Gol Aralığı | Nesine | 326 | 130 | 196 | 39.9% | 100.0% |
| Hnd(+1) | Meta | 222 | 136 | 86 | 61.3% | 100.0% |
| Hnd(+1) | Temel motor | 222 | 136 | 86 | 61.3% | 100.0% |
| Hnd(+1) | Nesine | 222 | 137 | 85 | 61.7% | 100.0% |
| Hnd(-1) | Meta | 306 | 165 | 141 | 53.9% | 100.0% |
| Hnd(-1) | Temel motor | 306 | 165 | 141 | 53.9% | 100.0% |
| Hnd(-1) | Nesine | 306 | 167 | 139 | 54.6% | 100.0% |
| KG | Meta | 402 | 245 | 157 | 60.9% | 100.0% |
| KG | Temel motor | 402 | 245 | 157 | 60.9% | 100.0% |
| KG | Nesine | 402 | 237 | 165 | 59.0% | 100.0% |
| KG | İlk Motor | 222 | 134 | 88 | 60.4% | 100.0% |
| KG | Temel motor (aynı maçlar) | 222 | 139 | 83 | 62.6% | 100.0% |
| MS | Meta | 407 | 205 | 202 | 50.4% | 100.0% |
| MS | Temel motor | 407 | 206 | 201 | 50.6% | 100.0% |
| MS | Nesine | 407 | 208 | 199 | 51.1% | 100.0% |
| MS | İlk Motor | 217 | 114 | 103 | 52.5% | 100.0% |
| MS | Temel motor (aynı maçlar) | 217 | 109 | 108 | 50.2% | 100.0% |
| MS | Pro | 100 | 54 | 46 | 54.0% | 100.0% |
| MS | Temel motor (Pro ile aynı maçlar) | 100 | 53 | 47 | 53.0% | 100.0% |
| MS & 2.5 | Meta | 271 | 97 | 174 | 35.8% | 100.0% |
| MS & 2.5 | Temel motor | 271 | 97 | 174 | 35.8% | 100.0% |
| MS & 2.5 | Nesine | 271 | 98 | 173 | 36.2% | 100.0% |
| MS & 2.5 | İlk Motor | 203 | 72 | 131 | 35.5% | 100.0% |
| MS & 2.5 | Temel motor (aynı maçlar) | 203 | 72 | 131 | 35.5% | 100.0% |
| MS & KG | Meta | 324 | 106 | 218 | 32.7% | 100.0% |
| MS & KG | Temel motor | 324 | 106 | 218 | 32.7% | 100.0% |
| MS & KG | Nesine | 324 | 96 | 228 | 29.6% | 100.0% |
| İY | Meta | 217 | 97 | 120 | 44.7% | 100.0% |
| İY | Temel motor | 217 | 97 | 120 | 44.7% | 100.0% |
| İY | Nesine | 217 | 98 | 119 | 45.2% | 100.0% |
| İY | İlk Motor | 181 | 81 | 100 | 44.8% | 100.0% |
| İY | Temel motor (aynı maçlar) | 181 | 83 | 98 | 45.9% | 100.0% |
| İY 1.5 | Meta | 348 | 215 | 133 | 61.8% | 100.0% |
| İY 1.5 | Temel motor | 348 | 215 | 133 | 61.8% | 100.0% |
| İY 1.5 | Nesine | 348 | 215 | 133 | 61.8% | 100.0% |
| İY 1.5 | İlk Motor | 212 | 119 | 93 | 56.1% | 100.0% |
| İY 1.5 | Temel motor (aynı maçlar) | 212 | 125 | 87 | 59.0% | 100.0% |
| İY KG | Meta | 212 | 161 | 51 | 75.9% | 100.0% |
| İY KG | Temel motor | 212 | 161 | 51 | 75.9% | 100.0% |
| İY KG | Nesine | 212 | 161 | 51 | 75.9% | 100.0% |
| İY KG | İlk Motor | 144 | 108 | 36 | 75.0% | 100.0% |
| İY KG | Temel motor (aynı maçlar) | 144 | 108 | 36 | 75.0% | 100.0% |
| İY/MS | Meta | 217 | 63 | 154 | 29.0% | 100.0% |
| İY/MS | Temel motor | 217 | 63 | 154 | 29.0% | 100.0% |
| İY/MS | Nesine | 217 | 64 | 153 | 29.5% | 100.0% |
| İY/MS | İlk Motor | 181 | 50 | 131 | 27.6% | 100.0% |
| İY/MS | Temel motor (aynı maçlar) | 181 | 53 | 128 | 29.3% | 100.0% |

## Üretim değerlendirmesi

Kalibrasyon ve olasılık kalitesine ek olarak, fiyatlı ortak örnekte isabet artmalı ve kapsama düşmemeli.

Hiçbir grup inceleme eşiğini geçmedi. Mevcut motorlar korunuyor.
