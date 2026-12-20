# Meta model · ileriye dönük denetim

meta-v1 · 22 pazar ailesi · 7071 tekil maç-pazar kaydı · 5323 sonuçlanan kayıt.

Yalnız maç öncesinde dondurulan ilk tahmin ölçülür. Araştırma çıktısıdır. Canlı seçimleri değiştirmez. Az örnekte motor aynen korunur.

## Aynı maçlarda karşılaştırma

Kayıp ve Brier için küçük değer daha iyi. ECE, en olası sonucun 10 bantlı kalibrasyon hatasıdır. Fark aralığı meta eksi referans için gün bazlı %95 bootstrap aralığıdır. 30 günden önce aralık verilmez. Çoklu karşılaştırmalar keşif amaçlıdır.

| Pazar | Durum | Pro dahil | Maç | Kaynak | Log-loss | Brier | ECE | Fark aralığı |
|---|---|---|---:|---|---:|---:|---:|---|
| 1.5 | deneysel | Hayır | 92 | meta | 0.4926 | 0.3140 | 0.0790 | — |
| 1.5 | deneysel | Hayır | 92 | motor | 0.4919 | 0.3135 | 0.0829 | — |
| 1.5 | deneysel | Hayır | 92 | nesine | 0.4816 | 0.3083 | 0.0878 | — |
| 1.5 | yetersiz_ornek | Hayır | 58 | meta | 0.6418 | 0.4456 | 0.0866 | — |
| 1.5 | yetersiz_ornek | Hayır | 58 | motor | 0.6418 | 0.4456 | 0.0866 | — |
| 1.5 | yetersiz_ornek | Hayır | 58 | nesine | 0.7044 | 0.4785 | 0.1314 | — |
| 2.5 | deneysel | Hayır | 322 | meta | 0.6922 | 0.4981 | 0.0602 | — |
| 2.5 | deneysel | Hayır | 322 | motor | 0.6922 | 0.4982 | 0.0603 | — |
| 2.5 | deneysel | Hayır | 322 | nesine | 0.7085 | 0.5101 | 0.0759 | — |
| 2.5 & KG | deneysel | Hayır | 209 | meta | 1.2156 | 0.6609 | 0.0283 | — |
| 2.5 & KG | deneysel | Hayır | 209 | motor | 1.2159 | 0.6609 | 0.0334 | — |
| 2.5 & KG | deneysel | Hayır | 209 | nesine | 1.2328 | 0.6670 | 0.0506 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 67 | meta | 1.2754 | 0.7128 | 0.0949 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 67 | motor | 1.2754 | 0.7128 | 0.0949 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 67 | nesine | 1.3053 | 0.7313 | 0.1487 | — |
| 2Y | deneysel | Hayır | 280 | meta | 1.0600 | 0.6374 | 0.0496 | — |
| 2Y | deneysel | Hayır | 280 | motor | 1.0602 | 0.6374 | 0.0492 | — |
| 2Y | deneysel | Hayır | 280 | nesine | 1.0677 | 0.6391 | 0.0470 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | meta | 1.0198 | 0.6113 | 0.0858 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | motor | 1.0198 | 0.6113 | 0.0858 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | nesine | 1.0163 | 0.6094 | 0.0500 | — |
| 2Y KG | deneysel | Hayır | 237 | meta | 0.5773 | 0.3892 | 0.0292 | — |
| 2Y KG | deneysel | Hayır | 237 | motor | 0.5773 | 0.3892 | 0.0297 | — |
| 2Y KG | deneysel | Hayır | 237 | nesine | 0.5877 | 0.3951 | 0.0649 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | meta | 0.5416 | 0.3560 | 0.0675 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | motor | 0.5416 | 0.3560 | 0.0675 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | nesine | 0.5401 | 0.3532 | 0.1114 | — |
| 3.5 | deneysel | Hayır | 201 | meta | 0.6885 | 0.4947 | 0.0751 | — |
| 3.5 | deneysel | Hayır | 201 | motor | 0.6883 | 0.4945 | 0.0747 | — |
| 3.5 | deneysel | Hayır | 201 | nesine | 0.7179 | 0.5171 | 0.1253 | — |
| 3.5 | yetersiz_ornek | Hayır | 72 | meta | 0.5744 | 0.3859 | 0.1296 | — |
| 3.5 | yetersiz_ornek | Hayır | 72 | motor | 0.5744 | 0.3859 | 0.1296 | — |
| 3.5 | yetersiz_ornek | Hayır | 72 | nesine | 0.5456 | 0.3630 | 0.1097 | — |
| 4.5 | deneysel | Hayır | 16 | meta | 0.6974 | 0.4960 | 0.1223 | — |
| 4.5 | deneysel | Hayır | 16 | motor | 0.6991 | 0.4971 | 0.1246 | — |
| 4.5 | deneysel | Hayır | 16 | nesine | 0.8093 | 0.5606 | 0.2031 | — |
| 4.5 | yetersiz_ornek | Hayır | 87 | meta | 0.6157 | 0.4228 | 0.0774 | — |
| 4.5 | yetersiz_ornek | Hayır | 87 | motor | 0.6157 | 0.4228 | 0.0774 | — |
| 4.5 | yetersiz_ornek | Hayır | 87 | nesine | 0.6744 | 0.4535 | 0.1626 | — |
| Dep 1.5 | deneysel | Hayır | 181 | meta | 0.6517 | 0.4603 | 0.0253 | — |
| Dep 1.5 | deneysel | Hayır | 181 | motor | 0.6516 | 0.4603 | 0.0319 | — |
| Dep 1.5 | deneysel | Hayır | 181 | nesine | 0.6570 | 0.4657 | 0.0761 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 62 | meta | 0.6443 | 0.4520 | 0.0563 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 62 | motor | 0.6443 | 0.4520 | 0.0563 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 62 | nesine | 0.6493 | 0.4519 | 0.0924 | — |
| En Çok Gol Yarı | deneysel | Hayır | 206 | meta | 1.0621 | 0.6404 | 0.0233 | — |
| En Çok Gol Yarı | deneysel | Hayır | 206 | motor | 1.0621 | 0.6404 | 0.0234 | — |
| En Çok Gol Yarı | deneysel | Hayır | 206 | nesine | 1.0632 | 0.6404 | 0.0007 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 66 | meta | 1.0705 | 0.6481 | 0.0181 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 66 | motor | 1.0705 | 0.6481 | 0.0181 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 66 | nesine | 1.0716 | 0.6493 | 0.0309 | — |
| Ev 1.5 | deneysel | Hayır | 228 | meta | 0.6603 | 0.4682 | 0.0666 | — |
| Ev 1.5 | deneysel | Hayır | 228 | motor | 0.6603 | 0.4682 | 0.0665 | — |
| Ev 1.5 | deneysel | Hayır | 228 | nesine | 0.6604 | 0.4685 | 0.0288 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | meta | 0.6132 | 0.4214 | 0.1049 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | motor | 0.6132 | 0.4214 | 0.1049 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | nesine | 0.6065 | 0.4111 | 0.0899 | — |
| Gol Aralığı | deneysel | Hayır | 210 | meta | 1.2238 | 0.6814 | 0.0463 | — |
| Gol Aralığı | deneysel | Hayır | 210 | motor | 1.2237 | 0.6815 | 0.0476 | — |
| Gol Aralığı | deneysel | Hayır | 210 | nesine | 1.2293 | 0.6851 | 0.0749 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 68 | meta | 1.2827 | 0.6987 | 0.0222 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 68 | motor | 1.2827 | 0.6987 | 0.0222 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 68 | nesine | 1.3015 | 0.7050 | 0.0665 | — |
| Hnd(+1) | deneysel | Hayır | 142 | meta | 0.9080 | 0.5286 | 0.0577 | — |
| Hnd(+1) | deneysel | Hayır | 142 | motor | 0.9081 | 0.5287 | 0.0585 | — |
| Hnd(+1) | deneysel | Hayır | 142 | nesine | 0.9380 | 0.5421 | 0.0887 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 53 | meta | 0.9016 | 0.5254 | 0.1307 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 53 | motor | 0.9016 | 0.5254 | 0.1307 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 53 | nesine | 0.8968 | 0.5189 | 0.0608 | — |
| Hnd(-1) | deneysel | Hayır | 184 | meta | 0.9932 | 0.5892 | 0.0524 | — |
| Hnd(-1) | deneysel | Hayır | 184 | motor | 0.9933 | 0.5892 | 0.0524 | — |
| Hnd(-1) | deneysel | Hayır | 184 | nesine | 1.0177 | 0.6001 | 0.0644 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 73 | meta | 0.9331 | 0.5533 | 0.0552 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 73 | motor | 0.9331 | 0.5533 | 0.0552 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 73 | nesine | 0.9284 | 0.5502 | 0.0991 | — |
| KG | deneysel | Hayır | 262 | meta | 0.6710 | 0.4782 | 0.0198 | — |
| KG | deneysel | Hayır | 262 | motor | 0.6710 | 0.4782 | 0.0197 | — |
| KG | deneysel | Hayır | 262 | nesine | 0.6761 | 0.4828 | 0.0377 | — |
| KG | yetersiz_ornek | Hayır | 76 | meta | 0.6738 | 0.4809 | 0.0565 | — |
| KG | yetersiz_ornek | Hayır | 76 | motor | 0.6738 | 0.4809 | 0.0565 | — |
| KG | yetersiz_ornek | Hayır | 76 | nesine | 0.6879 | 0.4921 | 0.0710 | — |
| MS | deneysel | Hayır | 265 | meta | 0.9997 | 0.6013 | 0.0317 | — |
| MS | deneysel | Hayır | 265 | motor | 0.9996 | 0.6012 | 0.0322 | — |
| MS | deneysel | Hayır | 265 | nesine | 1.0132 | 0.6094 | 0.0772 | — |
| MS | deneysel | Evet | 77 | meta | 1.0041 | 0.6002 | 0.0755 | — |
| MS | deneysel | Evet | 77 | motor | 1.0055 | 0.6015 | 0.1124 | — |
| MS | deneysel | Evet | 77 | nesine | 1.0049 | 0.5999 | 0.1016 | — |
| MS | deneysel | Evet | 77 | pro | 1.0118 | 0.6066 | 0.1017 | — |
| MS & 2.5 | deneysel | Hayır | 141 | meta | 1.6382 | 0.7714 | 0.0460 | — |
| MS & 2.5 | deneysel | Hayır | 141 | motor | 1.6382 | 0.7713 | 0.0583 | — |
| MS & 2.5 | deneysel | Hayır | 141 | nesine | 1.6434 | 0.7710 | 0.0325 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 86 | meta | 1.6182 | 0.7795 | 0.1539 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 86 | motor | 1.6182 | 0.7795 | 0.1539 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 86 | nesine | 1.6357 | 0.7887 | 0.1382 | — |
| MS & KG | deneysel | Hayır | 209 | meta | 1.6267 | 0.7845 | 0.0386 | — |
| MS & KG | deneysel | Hayır | 209 | motor | 1.6264 | 0.7845 | 0.0413 | — |
| MS & KG | deneysel | Hayır | 209 | nesine | 1.6335 | 0.7869 | 0.0387 | — |
| MS & KG | yetersiz_ornek | Hayır | 67 | meta | 1.5759 | 0.7566 | 0.0206 | — |
| MS & KG | yetersiz_ornek | Hayır | 67 | motor | 1.5759 | 0.7566 | 0.0206 | — |
| MS & KG | yetersiz_ornek | Hayır | 67 | nesine | 1.9679 | 0.8603 | 0.0971 | — |
| İY | deneysel | Hayır | 184 | meta | 1.0359 | 0.6282 | 0.0530 | — |
| İY | deneysel | Hayır | 184 | motor | 1.0358 | 0.6282 | 0.0509 | — |
| İY | deneysel | Hayır | 184 | nesine | 1.0346 | 0.6283 | 0.0244 | — |
| İY 1.5 | deneysel | Hayır | 239 | meta | 0.6785 | 0.4852 | 0.0727 | — |
| İY 1.5 | deneysel | Hayır | 239 | motor | 0.6784 | 0.4851 | 0.0760 | — |
| İY 1.5 | deneysel | Hayır | 239 | nesine | 0.6920 | 0.4962 | 0.0760 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | meta | 0.6291 | 0.4365 | 0.1296 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | motor | 0.6291 | 0.4365 | 0.1296 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | nesine | 0.6346 | 0.4396 | 0.1799 | — |
| İY KG | deneysel | Hayır | 103 | meta | 0.5993 | 0.4065 | 0.0553 | — |
| İY KG | deneysel | Hayır | 103 | motor | 0.5991 | 0.4064 | 0.0543 | — |
| İY KG | deneysel | Hayır | 103 | nesine | 0.6771 | 0.4450 | 0.1716 | — |
| İY KG | yetersiz_ornek | Hayır | 82 | meta | 0.4815 | 0.3028 | 0.0573 | — |
| İY KG | yetersiz_ornek | Hayır | 82 | motor | 0.4815 | 0.3028 | 0.0573 | — |
| İY KG | yetersiz_ornek | Hayır | 82 | nesine | 0.4958 | 0.3066 | 0.0624 | — |
| İY/MS | deneysel | Hayır | 184 | meta | 2.0189 | 0.8414 | 0.0523 | — |
| İY/MS | deneysel | Hayır | 184 | motor | 2.0195 | 0.8413 | 0.0576 | — |
| İY/MS | deneysel | Hayır | 184 | nesine | 2.0427 | 0.8465 | 0.0677 | — |

## İlk Motor ve piyasa motoru (yalnız ortak maçlar)

| Pazar | Maç | İlk log-loss | Temel log-loss | İlk Brier | Temel Brier |
|---|---:|---:|---:|---:|---:|
| 1.5 | 95 | 0.5865 | 0.5559 | 0.3911 | 0.3700 |
| 2.5 | 182 | 0.7212 | 0.6772 | 0.5205 | 0.4834 |
| 2.5 & KG | 179 | 1.2518 | 1.1941 | 0.6760 | 0.6506 |
| 2Y | 186 | 1.0689 | 1.0562 | 0.6501 | 0.6403 |
| 2Y KG | 166 | 0.5747 | 0.5698 | 0.3861 | 0.3825 |
| 3.5 | 173 | 0.6998 | 0.6662 | 0.4993 | 0.4740 |
| 4.5 | 67 | 0.6980 | 0.6612 | 0.4830 | 0.4620 |
| KG | 183 | 0.6763 | 0.6588 | 0.4829 | 0.4663 |
| MS | 182 | 1.0266 | 1.0058 | 0.6178 | 0.6048 |
| MS & 2.5 | 166 | 1.6598 | 1.6221 | 0.7865 | 0.7716 |
| İY | 151 | 1.0514 | 1.0418 | 0.6372 | 0.6302 |
| İY 1.5 | 173 | 0.6983 | 0.6804 | 0.5020 | 0.4876 |
| İY KG | 121 | 0.5833 | 0.5726 | 0.3915 | 0.3826 |
| İY/MS | 151 | 2.0340 | 2.0150 | 0.8484 | 0.8384 |

## İlk Motor, Kapanış ve Nesine (aynı üçlü örnek)

Yalnız sonuçlanmış ve tahmin dondurulurken kaynak zamanı doğrulanmış maçlar. Kapanış, o anda kayıtlı piyasa-temelli motordur; daha sonra oluşan kapanış fiyatı değildir. Nesine, aynı satırdaki marjı çıkarılmış olasılıktır. Sıra: İlk / Kapanış / Nesine. Daha düşük kayıp ve Brier daha iyi. Bu tablo kârlılık veya kaynak bağımsızlığı kanıtı değildir.

| Pazar | Ortak/taze | İlk doğru | Kapanış doğru | Nesine doğru | Log-loss (İ/K/N) | Brier (İ/K/N) |
|---|---:|---:|---:|---:|---:|---:|
| 1.5 | 95/150 | 70/95 | 71/95 | 71/95 | 0.5865 / 0.5559 / 0.5863 | 0.3911 / 0.3700 / 0.3872 |
| 2.5 | 182/322 | 101/182 | 113/182 | 114/182 | 0.7212 / 0.6772 / 0.6855 | 0.5205 / 0.4834 / 0.4888 |
| 2.5 & KG | 179/276 | 81/179 | 87/179 | 86/179 | 1.2518 / 1.1941 / 1.2044 | 0.6760 / 0.6506 / 0.6531 |
| 2Y | 186/351 | 84/186 | 79/186 | 80/186 | 1.0689 / 1.0562 / 1.0570 | 0.6501 / 0.6403 / 0.6406 |
| 2Y KG | 166/291 | 123/166 | 122/166 | 122/166 | 0.5747 / 0.5698 / 0.5687 | 0.3861 / 0.3825 / 0.3813 |
| 3.5 | 173/273 | 104/173 | 105/173 | 105/173 | 0.6998 / 0.6662 / 0.6801 | 0.4993 / 0.4740 / 0.4857 |
| 4.5 | 67/103 | 44/67 | 45/67 | 45/67 | 0.6980 / 0.6612 / 0.7601 | 0.4830 / 0.4620 / 0.5125 |
| Dep 1.5 | 0/243 | — | — | — | — | — |
| En Çok Gol Yarı | 0/272 | — | — | — | — | — |
| Ev 1.5 | 0/282 | — | — | — | — | — |
| Gol Aralığı | 0/278 | — | — | — | — | — |
| Hnd(+1) | 0/195 | — | — | — | — | — |
| Hnd(-1) | 0/257 | — | — | — | — | — |
| KG | 183/338 | 110/183 | 114/183 | 113/183 | 0.6763 / 0.6588 / 0.6567 | 0.4829 / 0.4663 / 0.4645 |
| MS | 182/342 | 96/182 | 89/182 | 89/182 | 1.0266 / 1.0058 / 1.0072 | 0.6178 / 0.6048 / 0.6064 |
| MS & 2.5 | 166/227 | 57/166 | 54/166 | 55/166 | 1.6598 / 1.6221 / 1.6230 | 0.7865 / 0.7716 / 0.7725 |
| MS & KG | 0/276 | — | — | — | — | — |
| İY | 151/184 | 67/151 | 69/151 | 69/151 | 1.0514 / 1.0418 / 1.0402 | 0.6372 / 0.6302 / 0.6293 |
| İY 1.5 | 173/294 | 95/173 | 100/173 | 101/173 | 0.6983 / 0.6804 / 0.6928 | 0.5020 / 0.4876 / 0.4984 |
| İY KG | 121/185 | 91/121 | 91/121 | 91/121 | 0.5833 / 0.5726 / 0.6346 | 0.3915 / 0.3826 / 0.4118 |
| İY/MS | 151/184 | 39/151 | 42/151 | 42/151 | 2.0340 / 2.0150 / 2.0384 | 0.8484 / 0.8384 / 0.8419 |

### Üçünün de en olası seçimine gerçek Nesine oranı olan ortak maçlar

| Pazar | Ortak maç | İlk doğru | Kapanış doğru | Nesine doğru |
|---|---:|---:|---:|---:|
| 1.5 | 95 | 70/95 | 71/95 | 71/95 |
| 2.5 | 182 | 101/182 | 113/182 | 114/182 |
| 2.5 & KG | 179 | 81/179 | 87/179 | 86/179 |
| 2Y | 186 | 84/186 | 79/186 | 80/186 |
| 2Y KG | 166 | 123/166 | 122/166 | 122/166 |
| 3.5 | 173 | 104/173 | 105/173 | 105/173 |
| 4.5 | 67 | 44/67 | 45/67 | 45/67 |
| KG | 183 | 110/183 | 114/183 | 113/183 |
| MS | 182 | 96/182 | 89/182 | 89/182 |
| MS & 2.5 | 166 | 57/166 | 54/166 | 55/166 |
| İY | 151 | 67/151 | 69/151 | 69/151 |
| İY 1.5 | 173 | 95/173 | 100/173 | 101/173 |
| İY KG | 121 | 91/121 | 91/121 | 91/121 |
| İY/MS | 151 | 39/151 | 42/151 | 42/151 |

## Meta modelin en olası sonucuna göre oran bantları

Alt sınır dahil. Bu tablo seçim veya getiri raporu değildir.

| Pazar | Durum | Pro dahil | Oran | Maç | İsabet | ECE |
|---|---|---|---|---:|---:|---:|
| 1.5 | deneysel | Hayır | 1–1.25 | 85 | 82.4% | 0.0733 |
| 1.5 | deneysel | Hayır | 1.25–1.3 | 3 | 100.0% | 0.3603 |
| 1.5 | deneysel | Hayır | 1.3–1.5 | 4 | 0.0% | 0.6034 |
| 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 43 | 69.8% | 0.0800 |
| 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 4 | 100.0% | 0.3537 |
| 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 10 | 40.0% | 0.1994 |
| 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 1 | 100.0% | 0.4486 |
| 2.5 | deneysel | Hayır | 1–1.25 | 51 | 60.8% | 0.0999 |
| 2.5 | deneysel | Hayır | 1.25–1.3 | 18 | 66.7% | 0.0246 |
| 2.5 | deneysel | Hayır | 1.3–1.5 | 158 | 53.8% | 0.0502 |
| 2.5 | deneysel | Hayır | 1.5–1.8 | 95 | 61.1% | 0.0838 |
| 2.5 & KG | deneysel | Hayır | 1.25–1.3 | 1 | 100.0% | 0.3775 |
| 2.5 & KG | deneysel | Hayır | 1.3–1.5 | 26 | 50.0% | 0.0758 |
| 2.5 & KG | deneysel | Hayır | 1.5–1.8 | 94 | 48.9% | 0.0473 |
| 2.5 & KG | deneysel | Hayır | 1.8–2.2 | 88 | 40.9% | 0.0189 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.3–1.5 | 3 | 33.3% | 0.2070 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.5–1.8 | 39 | 41.0% | 0.0831 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.8–2.2 | 22 | 31.8% | 0.1190 |
| 2.5 & KG | yetersiz_ornek | Hayır | 2.2–3 | 3 | 33.3% | 0.0410 |
| 2Y | deneysel | Hayır | 1–1.25 | 9 | 55.6% | 0.2415 |
| 2Y | deneysel | Hayır | 1.25–1.3 | 5 | 40.0% | 0.2713 |
| 2Y | deneysel | Hayır | 1.3–1.5 | 20 | 70.0% | 0.1945 |
| 2Y | deneysel | Hayır | 1.5–1.8 | 59 | 59.3% | 0.0881 |
| 2Y | deneysel | Hayır | 1.8–2.2 | 120 | 38.3% | 0.0335 |
| 2Y | deneysel | Hayır | 2.2–3 | 67 | 31.3% | 0.0547 |
| 2Y | yetersiz_ornek | Hayır | 1–1.25 | 5 | 80.0% | 0.3393 |
| 2Y | yetersiz_ornek | Hayır | 1.3–1.5 | 9 | 66.7% | 0.2679 |
| 2Y | yetersiz_ornek | Hayır | 1.5–1.8 | 10 | 40.0% | 0.1157 |
| 2Y | yetersiz_ornek | Hayır | 1.8–2.2 | 37 | 40.5% | 0.0678 |
| 2Y | yetersiz_ornek | Hayır | 2.2–3 | 10 | 30.0% | 0.0603 |
| 2Y KG | deneysel | Hayır | 1–1.25 | 201 | 76.1% | 0.0396 |
| 2Y KG | deneysel | Hayır | 1.25–1.3 | 21 | 57.1% | 0.0860 |
| 2Y KG | deneysel | Hayır | 1.3–1.5 | 15 | 53.3% | 0.0804 |
| 2Y KG | yetersiz_ornek | Hayır | 1–1.25 | 48 | 79.2% | 0.0688 |
| 2Y KG | yetersiz_ornek | Hayır | 1.25–1.3 | 3 | 66.7% | 0.0070 |
| 2Y KG | yetersiz_ornek | Hayır | 1.3–1.5 | 2 | 50.0% | 0.0644 |
| 2Y KG | yetersiz_ornek | Hayır | 1.5–1.8 | 1 | 100.0% | 0.4537 |
| 3.5 | deneysel | Hayır | 1–1.25 | 86 | 61.6% | 0.1123 |
| 3.5 | deneysel | Hayır | 1.25–1.3 | 30 | 70.0% | 0.0372 |
| 3.5 | deneysel | Hayır | 1.3–1.5 | 57 | 43.9% | 0.1696 |
| 3.5 | deneysel | Hayır | 1.5–1.8 | 28 | 64.3% | 0.1116 |
| 3.5 | yetersiz_ornek | Hayır | 1–1.25 | 16 | 87.5% | 0.1599 |
| 3.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 7 | 85.7% | 0.2039 |
| 3.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 44 | 72.7% | 0.1363 |
| 3.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 5 | 40.0% | 0.1301 |
| 4.5 | deneysel | Hayır | 1–1.25 | 16 | 62.5% | 0.1223 |
| 4.5 | yetersiz_ornek | Hayır | 1–1.25 | 73 | 69.9% | 0.0655 |
| 4.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 6 | 83.3% | 0.1889 |
| 4.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 8 | 62.5% | 0.1020 |
| Dep 1.5 | deneysel | Hayır | 1–1.25 | 60 | 76.7% | 0.0594 |
| Dep 1.5 | deneysel | Hayır | 1.25–1.3 | 27 | 59.3% | 0.0578 |
| Dep 1.5 | deneysel | Hayır | 1.3–1.5 | 64 | 50.0% | 0.0852 |
| Dep 1.5 | deneysel | Hayır | 1.5–1.8 | 30 | 63.3% | 0.1147 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 14 | 78.6% | 0.0656 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 11 | 90.9% | 0.2598 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 24 | 50.0% | 0.0899 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 13 | 46.2% | 0.0641 |
| En Çok Gol Yarı | deneysel | Hayır | 1.5–1.8 | 60 | 53.3% | 0.0710 |
| En Çok Gol Yarı | deneysel | Hayır | 1.8–2.2 | 146 | 44.5% | 0.0045 |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 1.5–1.8 | 22 | 45.5% | 0.0083 |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 1.8–2.2 | 44 | 43.2% | 0.0230 |
| Ev 1.5 | deneysel | Hayır | 1–1.25 | 43 | 72.1% | 0.0271 |
| Ev 1.5 | deneysel | Hayır | 1.25–1.3 | 22 | 54.5% | 0.1031 |
| Ev 1.5 | deneysel | Hayır | 1.3–1.5 | 98 | 65.3% | 0.1445 |
| Ev 1.5 | deneysel | Hayır | 1.5–1.8 | 65 | 50.8% | 0.0185 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 12 | 83.3% | 0.1650 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 7 | 85.7% | 0.2162 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 20 | 70.0% | 0.1022 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 15 | 53.3% | 0.0085 |
| Gol Aralığı | deneysel | Hayır | 1.5–1.8 | 117 | 40.2% | 0.0675 |
| Gol Aralığı | deneysel | Hayır | 1.8–2.2 | 88 | 42.0% | 0.0232 |
| Gol Aralığı | deneysel | Hayır | 2.2–3 | 5 | 20.0% | 0.1584 |
| Gol Aralığı | yetersiz_ornek | Hayır | 1.5–1.8 | 28 | 53.6% | 0.0679 |
| Gol Aralığı | yetersiz_ornek | Hayır | 1.8–2.2 | 33 | 36.4% | 0.0724 |
| Gol Aralığı | yetersiz_ornek | Hayır | 2.2–3 | 7 | 28.6% | 0.0711 |
| Hnd(+1) | deneysel | Hayır | 1–1.25 | 62 | 67.7% | 0.0774 |
| Hnd(+1) | deneysel | Hayır | 1.25–1.3 | 19 | 63.2% | 0.0611 |
| Hnd(+1) | deneysel | Hayır | 1.3–1.5 | 33 | 60.6% | 0.0464 |
| Hnd(+1) | deneysel | Hayır | 1.5–1.8 | 19 | 57.9% | 0.1128 |
| Hnd(+1) | deneysel | Hayır | 1.8–2.2 | 9 | 44.4% | 0.2397 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1–1.25 | 12 | 66.7% | 0.1814 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.25–1.3 | 3 | 100.0% | 0.3633 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.3–1.5 | 14 | 64.3% | 0.2180 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.5–1.8 | 17 | 58.8% | 0.1101 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.8–2.2 | 7 | 42.9% | 0.1310 |
| Hnd(-1) | deneysel | Hayır | 1–1.25 | 30 | 66.7% | 0.1614 |
| Hnd(-1) | deneysel | Hayır | 1.25–1.3 | 18 | 77.8% | 0.1439 |
| Hnd(-1) | deneysel | Hayır | 1.3–1.5 | 51 | 54.9% | 0.0206 |
| Hnd(-1) | deneysel | Hayır | 1.5–1.8 | 60 | 41.7% | 0.0665 |
| Hnd(-1) | deneysel | Hayır | 1.8–2.2 | 25 | 48.0% | 0.1603 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1–1.25 | 14 | 71.4% | 0.0127 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.25–1.3 | 7 | 100.0% | 0.3721 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.3–1.5 | 19 | 57.9% | 0.0956 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.5–1.8 | 20 | 40.0% | 0.1190 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.8–2.2 | 13 | 38.5% | 0.0534 |
| KG | deneysel | Hayır | 1–1.25 | 21 | 61.9% | 0.1416 |
| KG | deneysel | Hayır | 1.25–1.3 | 19 | 68.4% | 0.0513 |
| KG | deneysel | Hayır | 1.3–1.5 | 136 | 57.4% | 0.0432 |
| KG | deneysel | Hayır | 1.5–1.8 | 86 | 60.5% | 0.0773 |
| KG | yetersiz_ornek | Hayır | 1–1.25 | 8 | 62.5% | 0.0826 |
| KG | yetersiz_ornek | Hayır | 1.25–1.3 | 4 | 75.0% | 0.1326 |
| KG | yetersiz_ornek | Hayır | 1.3–1.5 | 39 | 59.0% | 0.0569 |
| KG | yetersiz_ornek | Hayır | 1.5–1.8 | 25 | 60.0% | 0.0776 |
| MS | deneysel | Hayır | 1–1.25 | 36 | 72.2% | 0.0311 |
| MS | deneysel | Hayır | 1.25–1.3 | 9 | 55.6% | 0.0897 |
| MS | deneysel | Hayır | 1.3–1.5 | 51 | 54.9% | 0.0387 |
| MS | deneysel | Hayır | 1.5–1.8 | 75 | 52.0% | 0.0614 |
| MS | deneysel | Hayır | 1.8–2.2 | 82 | 36.6% | 0.0523 |
| MS | deneysel | Hayır | 2.2–3 | 12 | 25.0% | 0.1116 |
| MS | deneysel | Evet | 1–1.25 | 7 | 71.4% | 0.2456 |
| MS | deneysel | Evet | 1.25–1.3 | 4 | 100.0% | 0.3516 |
| MS | deneysel | Evet | 1.3–1.5 | 6 | 66.7% | 0.2966 |
| MS | deneysel | Evet | 1.5–1.8 | 21 | 47.6% | 0.0965 |
| MS | deneysel | Evet | 1.8–2.2 | 33 | 45.5% | 0.0364 |
| MS | deneysel | Evet | 2.2–3 | 6 | 16.7% | 0.2099 |
| MS & 2.5 | deneysel | Hayır | 1.3–1.5 | 3 | 66.7% | 0.4898 |
| MS & 2.5 | deneysel | Hayır | 1.5–1.8 | 13 | 46.2% | 0.0933 |
| MS & 2.5 | deneysel | Hayır | 1.8–2.2 | 24 | 54.2% | 0.1329 |
| MS & 2.5 | deneysel | Hayır | 2.2–3 | 64 | 32.8% | 0.0773 |
| MS & 2.5 | deneysel | Hayır | 3–5 | 37 | 21.6% | 0.0258 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1–1.25 | 5 | 40.0% | 0.3094 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 1 | 100.0% | 0.3408 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 5 | 80.0% | 0.4671 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 9 | 44.4% | 0.2534 |
| MS & 2.5 | yetersiz_ornek | Hayır | 1.8–2.2 | 13 | 23.1% | 0.1769 |
| MS & 2.5 | yetersiz_ornek | Hayır | 2.2–3 | 42 | 21.4% | 0.1055 |
| MS & 2.5 | yetersiz_ornek | Hayır | 3–5 | 11 | 18.2% | 0.0622 |
| MS & KG | deneysel | Hayır | 1.3–1.5 | 2 | 50.0% | 0.5406 |
| MS & KG | deneysel | Hayır | 1.5–1.8 | 7 | 42.9% | 0.0551 |
| MS & KG | deneysel | Hayır | 1.8–2.2 | 18 | 33.3% | 0.1548 |
| MS & KG | deneysel | Hayır | 2.2–3 | 83 | 26.5% | 0.0424 |
| MS & KG | deneysel | Hayır | 3–5 | 99 | 28.3% | 0.0504 |
| MS & KG | yetersiz_ornek | Hayır | 1.3–1.5 | 3 | 33.3% | 0.2078 |
| MS & KG | yetersiz_ornek | Hayır | 1.5–1.8 | 4 | 50.0% | 0.0299 |
| MS & KG | yetersiz_ornek | Hayır | 1.8–2.2 | 4 | 50.0% | 0.3295 |
| MS & KG | yetersiz_ornek | Hayır | 2.2–3 | 11 | 27.3% | 0.0753 |
| MS & KG | yetersiz_ornek | Hayır | 3–5 | 22 | 22.7% | 0.0206 |
| MS & KG | yetersiz_ornek | Hayır | 5–10 | 11 | 18.2% | 0.1278 |
| MS & KG | yetersiz_ornek | Hayır | 10+ | 12 | 58.3% | 0.2534 |
| İY | deneysel | Hayır | 1.3–1.5 | 5 | 80.0% | 0.2177 |
| İY | deneysel | Hayır | 1.5–1.8 | 35 | 54.3% | 0.1294 |
| İY | deneysel | Hayır | 1.8–2.2 | 130 | 38.5% | 0.0294 |
| İY | deneysel | Hayır | 2.2–3 | 14 | 50.0% | 0.1283 |
| İY 1.5 | deneysel | Hayır | 1–1.25 | 51 | 62.7% | 0.0638 |
| İY 1.5 | deneysel | Hayır | 1.25–1.3 | 31 | 58.1% | 0.0746 |
| İY 1.5 | deneysel | Hayır | 1.3–1.5 | 120 | 58.3% | 0.0526 |
| İY 1.5 | deneysel | Hayır | 1.5–1.8 | 37 | 67.6% | 0.1488 |
| İY 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 11 | 45.5% | 0.2332 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 6 | 100.0% | 0.3477 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 32 | 71.9% | 0.2217 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 6 | 50.0% | 0.0304 |
| İY KG | deneysel | Hayır | 1–1.25 | 103 | 72.8% | 0.0553 |
| İY KG | yetersiz_ornek | Hayır | 1–1.25 | 80 | 82.5% | 0.0623 |
| İY KG | yetersiz_ornek | Hayır | 1.25–1.3 | 1 | 0.0% | 0.6524 |
| İY KG | yetersiz_ornek | Hayır | 1.3–1.5 | 1 | 100.0% | 0.3625 |
| İY/MS | deneysel | Hayır | 1.3–1.5 | 3 | 33.3% | 0.2386 |
| İY/MS | deneysel | Hayır | 1.5–1.8 | 18 | 50.0% | 0.1255 |
| İY/MS | deneysel | Hayır | 1.8–2.2 | 30 | 26.7% | 0.1175 |
| İY/MS | deneysel | Hayır | 2.2–3 | 78 | 29.5% | 0.0726 |
| İY/MS | deneysel | Hayır | 3–5 | 55 | 18.2% | 0.0787 |

## Gerçek Nesine oranı olan seçimler: doğru, yanlış ve kapsama

Her motorun en olası sonucu alınır; bu sonucun gerçek oranı yoksa alternatif seçilmez. İlk ve Pro karşılaştırmaları, her iki tahmin de mevcut ve her iki tercihin gerçek fiyatı varken aynı maçlarda yapılır. Kapsama, ilgili sonuçlanmış gruptaki paydır. Bu tablo onay veya getiri değildir.

| Pazar | Motor | Maç | Doğru | Yanlış | İsabet | Kapsama |
|---|---|---:|---:|---:|---:|---:|
| 1.5 | Meta | 150 | 112 | 38 | 74.7% | 100.0% |
| 1.5 | Temel motor | 150 | 112 | 38 | 74.7% | 100.0% |
| 1.5 | Nesine | 150 | 112 | 38 | 74.7% | 100.0% |
| 1.5 | İlk Motor | 95 | 70 | 25 | 73.7% | 100.0% |
| 1.5 | Temel motor (aynı maçlar) | 95 | 71 | 24 | 74.7% | 100.0% |
| 2.5 | Meta | 322 | 186 | 136 | 57.8% | 100.0% |
| 2.5 | Temel motor | 322 | 186 | 136 | 57.8% | 100.0% |
| 2.5 | Nesine | 322 | 186 | 136 | 57.8% | 100.0% |
| 2.5 | İlk Motor | 182 | 101 | 81 | 55.5% | 100.0% |
| 2.5 | Temel motor (aynı maçlar) | 182 | 113 | 69 | 62.1% | 100.0% |
| 2.5 & KG | Meta | 276 | 121 | 155 | 43.8% | 100.0% |
| 2.5 & KG | Temel motor | 276 | 121 | 155 | 43.8% | 100.0% |
| 2.5 & KG | Nesine | 276 | 120 | 156 | 43.5% | 100.0% |
| 2.5 & KG | İlk Motor | 179 | 81 | 98 | 45.3% | 100.0% |
| 2.5 & KG | Temel motor (aynı maçlar) | 179 | 87 | 92 | 48.6% | 100.0% |
| 2Y | Meta | 351 | 155 | 196 | 44.2% | 100.0% |
| 2Y | Temel motor | 351 | 155 | 196 | 44.2% | 100.0% |
| 2Y | Nesine | 351 | 158 | 193 | 45.0% | 100.0% |
| 2Y | İlk Motor | 186 | 84 | 102 | 45.2% | 100.0% |
| 2Y | Temel motor (aynı maçlar) | 186 | 79 | 107 | 42.5% | 100.0% |
| 2Y KG | Meta | 291 | 215 | 76 | 73.9% | 100.0% |
| 2Y KG | Temel motor | 291 | 215 | 76 | 73.9% | 100.0% |
| 2Y KG | Nesine | 291 | 215 | 76 | 73.9% | 100.0% |
| 2Y KG | İlk Motor | 166 | 123 | 43 | 74.1% | 100.0% |
| 2Y KG | Temel motor (aynı maçlar) | 166 | 122 | 44 | 73.5% | 100.0% |
| 3.5 | Meta | 273 | 171 | 102 | 62.6% | 100.0% |
| 3.5 | Temel motor | 273 | 171 | 102 | 62.6% | 100.0% |
| 3.5 | Nesine | 273 | 170 | 103 | 62.3% | 100.0% |
| 3.5 | İlk Motor | 173 | 104 | 69 | 60.1% | 100.0% |
| 3.5 | Temel motor (aynı maçlar) | 173 | 105 | 68 | 60.7% | 100.0% |
| 4.5 | Meta | 103 | 71 | 32 | 68.9% | 100.0% |
| 4.5 | Temel motor | 103 | 71 | 32 | 68.9% | 100.0% |
| 4.5 | Nesine | 103 | 71 | 32 | 68.9% | 100.0% |
| 4.5 | İlk Motor | 67 | 44 | 23 | 65.7% | 100.0% |
| 4.5 | Temel motor (aynı maçlar) | 67 | 45 | 22 | 67.2% | 100.0% |
| Dep 1.5 | Meta | 243 | 152 | 91 | 62.6% | 100.0% |
| Dep 1.5 | Temel motor | 243 | 152 | 91 | 62.6% | 100.0% |
| Dep 1.5 | Nesine | 243 | 147 | 96 | 60.5% | 100.0% |
| En Çok Gol Yarı | Meta | 272 | 126 | 146 | 46.3% | 100.0% |
| En Çok Gol Yarı | Temel motor | 272 | 126 | 146 | 46.3% | 100.0% |
| En Çok Gol Yarı | Nesine | 272 | 126 | 146 | 46.3% | 100.0% |
| Ev 1.5 | Meta | 282 | 178 | 104 | 63.1% | 100.0% |
| Ev 1.5 | Temel motor | 282 | 178 | 104 | 63.1% | 100.0% |
| Ev 1.5 | Nesine | 282 | 176 | 106 | 62.4% | 100.0% |
| Gol Aralığı | Meta | 278 | 114 | 164 | 41.0% | 100.0% |
| Gol Aralığı | Temel motor | 278 | 114 | 164 | 41.0% | 100.0% |
| Gol Aralığı | Nesine | 278 | 114 | 164 | 41.0% | 100.0% |
| Hnd(+1) | Meta | 195 | 122 | 73 | 62.6% | 100.0% |
| Hnd(+1) | Temel motor | 195 | 122 | 73 | 62.6% | 100.0% |
| Hnd(+1) | Nesine | 195 | 123 | 72 | 63.1% | 100.0% |
| Hnd(-1) | Meta | 257 | 140 | 117 | 54.5% | 100.0% |
| Hnd(-1) | Temel motor | 257 | 140 | 117 | 54.5% | 100.0% |
| Hnd(-1) | Nesine | 257 | 142 | 115 | 55.3% | 100.0% |
| KG | Meta | 338 | 202 | 136 | 59.8% | 100.0% |
| KG | Temel motor | 338 | 202 | 136 | 59.8% | 100.0% |
| KG | Nesine | 338 | 196 | 142 | 58.0% | 100.0% |
| KG | İlk Motor | 183 | 110 | 73 | 60.1% | 100.0% |
| KG | Temel motor (aynı maçlar) | 183 | 114 | 69 | 62.3% | 100.0% |
| MS | Meta | 342 | 170 | 172 | 49.7% | 100.0% |
| MS | Temel motor | 342 | 171 | 171 | 50.0% | 100.0% |
| MS | Nesine | 342 | 171 | 171 | 50.0% | 100.0% |
| MS | İlk Motor | 182 | 96 | 86 | 52.7% | 100.0% |
| MS | Temel motor (aynı maçlar) | 182 | 89 | 93 | 48.9% | 100.0% |
| MS | Pro | 77 | 42 | 35 | 54.5% | 100.0% |
| MS | Temel motor (Pro ile aynı maçlar) | 77 | 40 | 37 | 51.9% | 100.0% |
| MS & 2.5 | Meta | 227 | 75 | 152 | 33.0% | 100.0% |
| MS & 2.5 | Temel motor | 227 | 75 | 152 | 33.0% | 100.0% |
| MS & 2.5 | Nesine | 227 | 76 | 151 | 33.5% | 100.0% |
| MS & 2.5 | İlk Motor | 166 | 57 | 109 | 34.3% | 100.0% |
| MS & 2.5 | Temel motor (aynı maçlar) | 166 | 54 | 112 | 32.5% | 100.0% |
| MS & KG | Meta | 276 | 82 | 194 | 29.7% | 100.0% |
| MS & KG | Temel motor | 276 | 82 | 194 | 29.7% | 100.0% |
| MS & KG | Nesine | 276 | 74 | 202 | 26.8% | 100.0% |
| İY | Meta | 184 | 80 | 104 | 43.5% | 100.0% |
| İY | Temel motor | 184 | 80 | 104 | 43.5% | 100.0% |
| İY | Nesine | 184 | 81 | 103 | 44.0% | 100.0% |
| İY | İlk Motor | 151 | 67 | 84 | 44.4% | 100.0% |
| İY | Temel motor (aynı maçlar) | 151 | 69 | 82 | 45.7% | 100.0% |
| İY 1.5 | Meta | 294 | 182 | 112 | 61.9% | 100.0% |
| İY 1.5 | Temel motor | 294 | 182 | 112 | 61.9% | 100.0% |
| İY 1.5 | Nesine | 294 | 183 | 111 | 62.2% | 100.0% |
| İY 1.5 | İlk Motor | 173 | 95 | 78 | 54.9% | 100.0% |
| İY 1.5 | Temel motor (aynı maçlar) | 173 | 100 | 73 | 57.8% | 100.0% |
| İY KG | Meta | 185 | 142 | 43 | 76.8% | 100.0% |
| İY KG | Temel motor | 185 | 142 | 43 | 76.8% | 100.0% |
| İY KG | Nesine | 185 | 142 | 43 | 76.8% | 100.0% |
| İY KG | İlk Motor | 121 | 91 | 30 | 75.2% | 100.0% |
| İY KG | Temel motor (aynı maçlar) | 121 | 91 | 30 | 75.2% | 100.0% |
| İY/MS | Meta | 184 | 51 | 133 | 27.7% | 100.0% |
| İY/MS | Temel motor | 184 | 51 | 133 | 27.7% | 100.0% |
| İY/MS | Nesine | 184 | 51 | 133 | 27.7% | 100.0% |
| İY/MS | İlk Motor | 151 | 39 | 112 | 25.8% | 100.0% |
| İY/MS | Temel motor (aynı maçlar) | 151 | 42 | 109 | 27.8% | 100.0% |

## Üretim değerlendirmesi

Kalibrasyon ve olasılık kalitesine ek olarak, fiyatlı ortak örnekte isabet artmalı ve kapsama düşmemeli.

Hiçbir grup inceleme eşiğini geçmedi. Mevcut motorlar korunuyor.
