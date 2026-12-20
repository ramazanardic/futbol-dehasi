# Meta model · ileriye dönük denetim

meta-v1 · 22 pazar ailesi · 7086 tekil maç-pazar kaydı · 5801 sonuçlanan kayıt.

Yalnız maç öncesinde dondurulan ilk tahmin ölçülür. Araştırma çıktısıdır. Canlı seçimleri değiştirmez. Az örnekte motor aynen korunur.

## Aynı maçlarda karşılaştırma

Kayıp ve Brier için küçük değer daha iyi. ECE, en olası sonucun 10 bantlı kalibrasyon hatasıdır. Fark aralığı meta eksi referans için gün bazlı %95 bootstrap aralığıdır. 30 günden önce aralık verilmez. Çoklu karşılaştırmalar keşif amaçlıdır.

| Pazar | Durum | Pro dahil | Maç | Kaynak | Log-loss | Brier | ECE | Fark aralığı |
|---|---|---|---:|---|---:|---:|---:|---|
| 1.5 | deneysel | Hayır | 108 | meta | 0.5237 | 0.3424 | 0.0681 | — |
| 1.5 | deneysel | Hayır | 108 | motor | 0.5231 | 0.3420 | 0.0726 | — |
| 1.5 | deneysel | Hayır | 108 | nesine | 0.5256 | 0.3450 | 0.0772 | — |
| 1.5 | yetersiz_ornek | Hayır | 58 | meta | 0.6418 | 0.4456 | 0.0866 | — |
| 1.5 | yetersiz_ornek | Hayır | 58 | motor | 0.6418 | 0.4456 | 0.0866 | — |
| 1.5 | yetersiz_ornek | Hayır | 58 | nesine | 0.7044 | 0.4785 | 0.1314 | — |
| 2.5 | deneysel | Hayır | 349 | meta | 0.6853 | 0.4915 | 0.0553 | — |
| 2.5 | deneysel | Hayır | 349 | motor | 0.6853 | 0.4915 | 0.0554 | — |
| 2.5 | deneysel | Hayır | 349 | nesine | 0.6991 | 0.5013 | 0.0665 | — |
| 2.5 & KG | deneysel | Hayır | 236 | meta | 1.1872 | 0.6468 | 0.0403 | — |
| 2.5 & KG | deneysel | Hayır | 236 | motor | 1.1871 | 0.6466 | 0.0437 | — |
| 2.5 & KG | deneysel | Hayır | 236 | nesine | 1.1968 | 0.6495 | 0.0304 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 67 | meta | 1.2754 | 0.7128 | 0.0949 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 67 | motor | 1.2754 | 0.7128 | 0.0949 | — |
| 2.5 & KG | yetersiz_ornek | Hayır | 67 | nesine | 1.3053 | 0.7313 | 0.1487 | — |
| 2Y | deneysel | Hayır | 309 | meta | 1.0516 | 0.6323 | 0.0423 | — |
| 2Y | deneysel | Hayır | 309 | motor | 1.0518 | 0.6323 | 0.0418 | — |
| 2Y | deneysel | Hayır | 309 | nesine | 1.0587 | 0.6339 | 0.0409 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | meta | 1.0198 | 0.6113 | 0.0858 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | motor | 1.0198 | 0.6113 | 0.0858 | — |
| 2Y | yetersiz_ornek | Hayır | 71 | nesine | 1.0163 | 0.6094 | 0.0500 | — |
| 2Y KG | deneysel | Hayır | 261 | meta | 0.5834 | 0.3953 | 0.0180 | — |
| 2Y KG | deneysel | Hayır | 261 | motor | 0.5834 | 0.3953 | 0.0186 | — |
| 2Y KG | deneysel | Hayır | 261 | nesine | 0.5956 | 0.4034 | 0.0761 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | meta | 0.5416 | 0.3560 | 0.0675 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | motor | 0.5416 | 0.3560 | 0.0675 | — |
| 2Y KG | yetersiz_ornek | Hayır | 54 | nesine | 0.5401 | 0.3532 | 0.1114 | — |
| 3.5 | deneysel | Hayır | 226 | meta | 0.6763 | 0.4838 | 0.0714 | — |
| 3.5 | deneysel | Hayır | 226 | motor | 0.6761 | 0.4836 | 0.0712 | — |
| 3.5 | deneysel | Hayır | 226 | nesine | 0.7000 | 0.5028 | 0.1212 | — |
| 3.5 | yetersiz_ornek | Hayır | 72 | meta | 0.5744 | 0.3859 | 0.1296 | — |
| 3.5 | yetersiz_ornek | Hayır | 72 | motor | 0.5744 | 0.3859 | 0.1296 | — |
| 3.5 | yetersiz_ornek | Hayır | 72 | nesine | 0.5456 | 0.3630 | 0.1097 | — |
| 4.5 | deneysel | Hayır | 26 | meta | 0.7473 | 0.5429 | 0.1860 | — |
| 4.5 | deneysel | Hayır | 26 | motor | 0.7493 | 0.5444 | 0.1877 | — |
| 4.5 | deneysel | Hayır | 26 | nesine | 0.8633 | 0.6147 | 0.2974 | — |
| 4.5 | yetersiz_ornek | Hayır | 87 | meta | 0.6157 | 0.4228 | 0.0774 | — |
| 4.5 | yetersiz_ornek | Hayır | 87 | motor | 0.6157 | 0.4228 | 0.0774 | — |
| 4.5 | yetersiz_ornek | Hayır | 87 | nesine | 0.6744 | 0.4535 | 0.1626 | — |
| Dep 1.5 | deneysel | Hayır | 204 | meta | 0.6557 | 0.4639 | 0.0236 | — |
| Dep 1.5 | deneysel | Hayır | 204 | motor | 0.6557 | 0.4639 | 0.0285 | — |
| Dep 1.5 | deneysel | Hayır | 204 | nesine | 0.6669 | 0.4729 | 0.0820 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 62 | meta | 0.6443 | 0.4520 | 0.0563 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 62 | motor | 0.6443 | 0.4520 | 0.0563 | — |
| Dep 1.5 | yetersiz_ornek | Hayır | 62 | nesine | 0.6493 | 0.4519 | 0.0924 | — |
| En Çok Gol Yarı | deneysel | Hayır | 232 | meta | 1.0547 | 0.6352 | 0.0398 | — |
| En Çok Gol Yarı | deneysel | Hayır | 232 | motor | 1.0547 | 0.6352 | 0.0399 | — |
| En Çok Gol Yarı | deneysel | Hayır | 232 | nesine | 1.0546 | 0.6345 | 0.0174 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 66 | meta | 1.0705 | 0.6481 | 0.0181 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 66 | motor | 1.0705 | 0.6481 | 0.0181 | — |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 66 | nesine | 1.0716 | 0.6493 | 0.0309 | — |
| Ev 1.5 | deneysel | Hayır | 253 | meta | 0.6470 | 0.4556 | 0.0575 | — |
| Ev 1.5 | deneysel | Hayır | 253 | motor | 0.6470 | 0.4556 | 0.0575 | — |
| Ev 1.5 | deneysel | Hayır | 253 | nesine | 0.6431 | 0.4527 | 0.0164 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | meta | 0.6132 | 0.4214 | 0.1049 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | motor | 0.6132 | 0.4214 | 0.1049 | — |
| Ev 1.5 | yetersiz_ornek | Hayır | 54 | nesine | 0.6065 | 0.4111 | 0.0899 | — |
| Gol Aralığı | deneysel | Hayır | 237 | meta | 1.2257 | 0.6832 | 0.0542 | — |
| Gol Aralığı | deneysel | Hayır | 237 | motor | 1.2256 | 0.6833 | 0.0556 | — |
| Gol Aralığı | deneysel | Hayır | 237 | nesine | 1.2300 | 0.6867 | 0.0824 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 68 | meta | 1.2827 | 0.6987 | 0.0222 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 68 | motor | 1.2827 | 0.6987 | 0.0222 | — |
| Gol Aralığı | yetersiz_ornek | Hayır | 68 | nesine | 1.3015 | 0.7050 | 0.0665 | — |
| Hnd(+1) | deneysel | Hayır | 156 | meta | 0.9270 | 0.5413 | 0.0518 | — |
| Hnd(+1) | deneysel | Hayır | 156 | motor | 0.9271 | 0.5414 | 0.0593 | — |
| Hnd(+1) | deneysel | Hayır | 156 | nesine | 0.9609 | 0.5574 | 0.0961 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 53 | meta | 0.9016 | 0.5254 | 0.1307 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 53 | motor | 0.9016 | 0.5254 | 0.1307 | — |
| Hnd(+1) | yetersiz_ornek | Hayır | 53 | nesine | 0.8968 | 0.5189 | 0.0608 | — |
| Hnd(-1) | deneysel | Hayır | 206 | meta | 0.9891 | 0.5863 | 0.0522 | — |
| Hnd(-1) | deneysel | Hayır | 206 | motor | 0.9891 | 0.5863 | 0.0522 | — |
| Hnd(-1) | deneysel | Hayır | 206 | nesine | 1.0130 | 0.5977 | 0.0760 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 73 | meta | 0.9331 | 0.5533 | 0.0552 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 73 | motor | 0.9331 | 0.5533 | 0.0552 | — |
| Hnd(-1) | yetersiz_ornek | Hayır | 73 | nesine | 0.9284 | 0.5502 | 0.0991 | — |
| KG | deneysel | Hayır | 289 | meta | 0.6698 | 0.4770 | 0.0341 | — |
| KG | deneysel | Hayır | 289 | motor | 0.6698 | 0.4770 | 0.0340 | — |
| KG | deneysel | Hayır | 289 | nesine | 0.6728 | 0.4795 | 0.0326 | — |
| KG | yetersiz_ornek | Hayır | 76 | meta | 0.6738 | 0.4809 | 0.0565 | — |
| KG | yetersiz_ornek | Hayır | 76 | motor | 0.6738 | 0.4809 | 0.0565 | — |
| KG | yetersiz_ornek | Hayır | 76 | nesine | 0.6879 | 0.4921 | 0.0710 | — |
| MS | deneysel | Hayır | 281 | meta | 0.9920 | 0.5955 | 0.0393 | — |
| MS | deneysel | Hayır | 281 | motor | 0.9918 | 0.5953 | 0.0398 | — |
| MS | deneysel | Hayır | 281 | nesine | 1.0026 | 0.6018 | 0.0830 | — |
| MS | deneysel | Evet | 89 | meta | 0.9742 | 0.5787 | 0.0978 | — |
| MS | deneysel | Evet | 89 | motor | 0.9734 | 0.5784 | 0.1222 | — |
| MS | deneysel | Evet | 89 | nesine | 0.9686 | 0.5741 | 0.1023 | — |
| MS | deneysel | Evet | 89 | pro | 0.9896 | 0.5907 | 0.0796 | — |
| MS & 2.5 | deneysel | Hayır | 164 | meta | 1.5926 | 0.7522 | 0.0654 | — |
| MS & 2.5 | deneysel | Hayır | 164 | motor | 1.5922 | 0.7520 | 0.0758 | — |
| MS & 2.5 | deneysel | Hayır | 164 | nesine | 1.5924 | 0.7497 | 0.0552 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 86 | meta | 1.6182 | 0.7795 | 0.1539 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 86 | motor | 1.6182 | 0.7795 | 0.1539 | — |
| MS & 2.5 | yetersiz_ornek | Hayır | 86 | nesine | 1.6357 | 0.7887 | 0.1382 | — |
| MS & KG | deneysel | Hayır | 236 | meta | 1.6101 | 0.7751 | 0.0353 | — |
| MS & KG | deneysel | Hayır | 236 | motor | 1.6099 | 0.7751 | 0.0377 | — |
| MS & KG | deneysel | Hayır | 236 | nesine | 1.6141 | 0.7758 | 0.0324 | — |
| MS & KG | yetersiz_ornek | Hayır | 67 | meta | 1.5759 | 0.7566 | 0.0206 | — |
| MS & KG | yetersiz_ornek | Hayır | 67 | motor | 1.5759 | 0.7566 | 0.0206 | — |
| MS & KG | yetersiz_ornek | Hayır | 67 | nesine | 1.9679 | 0.8603 | 0.0971 | — |
| İY | deneysel | Hayır | 205 | meta | 1.0182 | 0.6167 | 0.0457 | — |
| İY | deneysel | Hayır | 205 | motor | 1.0181 | 0.6166 | 0.0438 | — |
| İY | deneysel | Hayır | 205 | nesine | 1.0123 | 0.6140 | 0.0260 | — |
| İY 1.5 | deneysel | Hayır | 263 | meta | 0.6716 | 0.4788 | 0.0596 | — |
| İY 1.5 | deneysel | Hayır | 263 | motor | 0.6715 | 0.4786 | 0.0626 | — |
| İY 1.5 | deneysel | Hayır | 263 | nesine | 0.6825 | 0.4878 | 0.0624 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | meta | 0.6291 | 0.4365 | 0.1296 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | motor | 0.6291 | 0.4365 | 0.1296 | — |
| İY 1.5 | yetersiz_ornek | Hayır | 55 | nesine | 0.6346 | 0.4396 | 0.1799 | — |
| İY KG | deneysel | Hayır | 115 | meta | 0.5856 | 0.3944 | 0.0501 | — |
| İY KG | deneysel | Hayır | 115 | motor | 0.5854 | 0.3943 | 0.0492 | — |
| İY KG | deneysel | Hayır | 115 | nesine | 0.6534 | 0.4278 | 0.1667 | — |
| İY KG | yetersiz_ornek | Hayır | 82 | meta | 0.4815 | 0.3028 | 0.0573 | — |
| İY KG | yetersiz_ornek | Hayır | 82 | motor | 0.4815 | 0.3028 | 0.0573 | — |
| İY KG | yetersiz_ornek | Hayır | 82 | nesine | 0.4958 | 0.3066 | 0.0624 | — |
| İY/MS | deneysel | Hayır | 205 | meta | 1.9651 | 0.8264 | 0.0463 | — |
| İY/MS | deneysel | Hayır | 205 | motor | 1.9650 | 0.8261 | 0.0487 | — |
| İY/MS | deneysel | Hayır | 205 | nesine | 1.9811 | 0.8294 | 0.0631 | — |

## İlk Motor ve piyasa motoru (yalnız ortak maçlar)

| Pazar | Maç | İlk log-loss | Temel log-loss | İlk Brier | Temel Brier |
|---|---:|---:|---:|---:|---:|
| 1.5 | 104 | 0.6231 | 0.5827 | 0.4217 | 0.3944 |
| 2.5 | 202 | 0.7193 | 0.6699 | 0.5184 | 0.4762 |
| 2.5 & KG | 199 | 1.2376 | 1.1760 | 0.6714 | 0.6417 |
| 2Y | 206 | 1.0603 | 1.0465 | 0.6455 | 0.6334 |
| 2Y KG | 185 | 0.5838 | 0.5755 | 0.3949 | 0.3884 |
| 3.5 | 193 | 0.6925 | 0.6542 | 0.4935 | 0.4634 |
| 4.5 | 77 | 0.7300 | 0.6831 | 0.5126 | 0.4825 |
| KG | 203 | 0.6805 | 0.6604 | 0.4868 | 0.4678 |
| MS | 201 | 1.0086 | 0.9814 | 0.6052 | 0.5872 |
| MS & 2.5 | 185 | 1.6357 | 1.5859 | 0.7754 | 0.7551 |
| İY | 170 | 1.0368 | 1.0233 | 0.6295 | 0.6186 |
| İY 1.5 | 193 | 0.6954 | 0.6699 | 0.4996 | 0.4776 |
| İY KG | 133 | 0.5755 | 0.5631 | 0.3843 | 0.3743 |
| İY/MS | 170 | 1.9813 | 1.9535 | 0.8341 | 0.8207 |

## İlk Motor, Kapanış ve Nesine (aynı üçlü örnek)

Yalnız sonuçlanmış ve tahmin dondurulurken kaynak zamanı doğrulanmış maçlar. Kapanış, o anda kayıtlı piyasa-temelli motordur; daha sonra oluşan kapanış fiyatı değildir. Nesine, aynı satırdaki marjı çıkarılmış olasılıktır. Sıra: İlk / Kapanış / Nesine. Daha düşük kayıp ve Brier daha iyi. Bu tablo kârlılık veya kaynak bağımsızlığı kanıtı değildir.

| Pazar | Ortak/taze | İlk doğru | Kapanış doğru | Nesine doğru | Log-loss (İ/K/N) | Brier (İ/K/N) |
|---|---:|---:|---:|---:|---:|---:|
| 1.5 | 104/166 | 74/104 | 75/104 | 75/104 | 0.6231 / 0.5827 / 0.6254 | 0.4217 / 0.3944 / 0.4196 |
| 2.5 | 202/349 | 113/202 | 128/202 | 129/202 | 0.7193 / 0.6699 / 0.6756 | 0.5184 / 0.4762 / 0.4794 |
| 2.5 & KG | 199/303 | 91/199 | 101/199 | 100/199 | 1.2376 / 1.1760 / 1.1815 | 0.6714 / 0.6417 / 0.6421 |
| 2Y | 206/380 | 96/206 | 92/206 | 92/206 | 1.0603 / 1.0465 / 1.0471 | 0.6455 / 0.6334 / 0.6335 |
| 2Y KG | 185/315 | 135/185 | 134/185 | 134/185 | 0.5838 / 0.5755 / 0.5755 | 0.3949 / 0.3884 / 0.3893 |
| 3.5 | 193/298 | 116/193 | 118/193 | 118/193 | 0.6925 / 0.6542 / 0.6628 | 0.4935 / 0.4634 / 0.4719 |
| 4.5 | 77/113 | 49/77 | 50/77 | 50/77 | 0.7300 / 0.6831 / 0.7847 | 0.5126 / 0.4825 / 0.5371 |
| Dep 1.5 | 0/266 | — | — | — | — | — |
| En Çok Gol Yarı | 0/298 | — | — | — | — | — |
| Ev 1.5 | 0/307 | — | — | — | — | — |
| Gol Aralığı | 0/305 | — | — | — | — | — |
| Hnd(+1) | 0/209 | — | — | — | — | — |
| Hnd(-1) | 0/279 | — | — | — | — | — |
| KG | 203/365 | 120/203 | 128/203 | 127/203 | 0.6805 / 0.6604 / 0.6573 | 0.4868 / 0.4678 / 0.4650 |
| MS | 201/370 | 110/201 | 104/201 | 104/201 | 1.0086 / 0.9814 / 0.9792 | 0.6052 / 0.5872 / 0.5864 |
| MS & 2.5 | 185/250 | 66/185 | 64/185 | 65/185 | 1.6357 / 1.5859 / 1.5834 | 0.7754 / 0.7551 / 0.7542 |
| MS & KG | 0/303 | — | — | — | — | — |
| İY | 170/205 | 77/170 | 81/170 | 81/170 | 1.0368 / 1.0233 / 1.0172 | 0.6295 / 0.6186 / 0.6151 |
| İY 1.5 | 193/318 | 106/193 | 114/193 | 115/193 | 0.6954 / 0.6699 / 0.6782 | 0.4996 / 0.4776 / 0.4851 |
| İY KG | 133/197 | 101/133 | 101/133 | 101/133 | 0.5755 / 0.5631 / 0.6179 | 0.3843 / 0.3743 / 0.3999 |
| İY/MS | 170/205 | 48/170 | 51/170 | 51/170 | 1.9813 / 1.9535 / 1.9684 | 0.8341 / 0.8207 / 0.8219 |

### Üçünün de en olası seçimine gerçek Nesine oranı olan ortak maçlar

| Pazar | Ortak maç | İlk doğru | Kapanış doğru | Nesine doğru |
|---|---:|---:|---:|---:|
| 1.5 | 104 | 74/104 | 75/104 | 75/104 |
| 2.5 | 202 | 113/202 | 128/202 | 129/202 |
| 2.5 & KG | 199 | 91/199 | 101/199 | 100/199 |
| 2Y | 206 | 96/206 | 92/206 | 92/206 |
| 2Y KG | 185 | 135/185 | 134/185 | 134/185 |
| 3.5 | 193 | 116/193 | 118/193 | 118/193 |
| 4.5 | 77 | 49/77 | 50/77 | 50/77 |
| KG | 203 | 120/203 | 128/203 | 127/203 |
| MS | 201 | 110/201 | 104/201 | 104/201 |
| MS & 2.5 | 185 | 66/185 | 64/185 | 65/185 |
| İY | 170 | 77/170 | 81/170 | 81/170 |
| İY 1.5 | 193 | 106/193 | 114/193 | 115/193 |
| İY KG | 133 | 101/133 | 101/133 | 101/133 |
| İY/MS | 170 | 48/170 | 51/170 | 51/170 |

## Meta modelin en olası sonucuna göre oran bantları

Alt sınır dahil. Bu tablo seçim veya getiri raporu değildir.

| Pazar | Durum | Pro dahil | Oran | Maç | İsabet | ECE |
|---|---|---|---|---:|---:|---:|
| 1.5 | deneysel | Hayır | 1–1.25 | 99 | 79.8% | 0.0514 |
| 1.5 | deneysel | Hayır | 1.25–1.3 | 4 | 75.0% | 0.1075 |
| 1.5 | deneysel | Hayır | 1.3–1.5 | 5 | 0.0% | 0.6009 |
| 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 43 | 69.8% | 0.0800 |
| 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 4 | 100.0% | 0.3537 |
| 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 10 | 40.0% | 0.1994 |
| 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 1 | 100.0% | 0.4486 |
| 2.5 | deneysel | Hayır | 1–1.25 | 59 | 62.7% | 0.0780 |
| 2.5 | deneysel | Hayır | 1.25–1.3 | 20 | 70.0% | 0.0561 |
| 2.5 | deneysel | Hayır | 1.3–1.5 | 168 | 56.0% | 0.0506 |
| 2.5 | deneysel | Hayır | 1.5–1.8 | 102 | 59.8% | 0.0717 |
| 2.5 & KG | deneysel | Hayır | 1.25–1.3 | 1 | 100.0% | 0.3775 |
| 2.5 & KG | deneysel | Hayır | 1.3–1.5 | 30 | 50.0% | 0.0750 |
| 2.5 & KG | deneysel | Hayır | 1.5–1.8 | 102 | 52.0% | 0.0335 |
| 2.5 & KG | deneysel | Hayır | 1.8–2.2 | 103 | 46.6% | 0.0517 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.3–1.5 | 3 | 33.3% | 0.2070 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.5–1.8 | 39 | 41.0% | 0.0831 |
| 2.5 & KG | yetersiz_ornek | Hayır | 1.8–2.2 | 22 | 31.8% | 0.1190 |
| 2.5 & KG | yetersiz_ornek | Hayır | 2.2–3 | 3 | 33.3% | 0.0410 |
| 2Y | deneysel | Hayır | 1–1.25 | 10 | 60.0% | 0.1935 |
| 2Y | deneysel | Hayır | 1.25–1.3 | 5 | 40.0% | 0.2713 |
| 2Y | deneysel | Hayır | 1.3–1.5 | 23 | 65.2% | 0.1490 |
| 2Y | deneysel | Hayır | 1.5–1.8 | 64 | 59.4% | 0.0883 |
| 2Y | deneysel | Hayır | 1.8–2.2 | 137 | 41.6% | 0.0220 |
| 2Y | deneysel | Hayır | 2.2–3 | 70 | 32.9% | 0.0400 |
| 2Y | yetersiz_ornek | Hayır | 1–1.25 | 5 | 80.0% | 0.3393 |
| 2Y | yetersiz_ornek | Hayır | 1.3–1.5 | 9 | 66.7% | 0.2679 |
| 2Y | yetersiz_ornek | Hayır | 1.5–1.8 | 10 | 40.0% | 0.1157 |
| 2Y | yetersiz_ornek | Hayır | 1.8–2.2 | 37 | 40.5% | 0.0678 |
| 2Y | yetersiz_ornek | Hayır | 2.2–3 | 10 | 30.0% | 0.0603 |
| 2Y KG | deneysel | Hayır | 1–1.25 | 221 | 75.1% | 0.0285 |
| 2Y KG | deneysel | Hayır | 1.25–1.3 | 22 | 54.5% | 0.1122 |
| 2Y KG | deneysel | Hayır | 1.3–1.5 | 18 | 55.6% | 0.0601 |
| 2Y KG | yetersiz_ornek | Hayır | 1–1.25 | 48 | 79.2% | 0.0688 |
| 2Y KG | yetersiz_ornek | Hayır | 1.25–1.3 | 3 | 66.7% | 0.0070 |
| 2Y KG | yetersiz_ornek | Hayır | 1.3–1.5 | 2 | 50.0% | 0.0644 |
| 2Y KG | yetersiz_ornek | Hayır | 1.5–1.8 | 1 | 100.0% | 0.4537 |
| 3.5 | deneysel | Hayır | 1–1.25 | 100 | 64.0% | 0.0957 |
| 3.5 | deneysel | Hayır | 1.25–1.3 | 31 | 71.0% | 0.0467 |
| 3.5 | deneysel | Hayır | 1.3–1.5 | 60 | 43.3% | 0.1735 |
| 3.5 | deneysel | Hayır | 1.5–1.8 | 35 | 60.0% | 0.0683 |
| 3.5 | yetersiz_ornek | Hayır | 1–1.25 | 16 | 87.5% | 0.1599 |
| 3.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 7 | 85.7% | 0.2039 |
| 3.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 44 | 72.7% | 0.1363 |
| 3.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 5 | 40.0% | 0.1301 |
| 4.5 | deneysel | Hayır | 1–1.25 | 26 | 57.7% | 0.1860 |
| 4.5 | yetersiz_ornek | Hayır | 1–1.25 | 73 | 69.9% | 0.0655 |
| 4.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 6 | 83.3% | 0.1889 |
| 4.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 8 | 62.5% | 0.1020 |
| Dep 1.5 | deneysel | Hayır | 1–1.25 | 74 | 74.3% | 0.0325 |
| Dep 1.5 | deneysel | Hayır | 1.25–1.3 | 29 | 58.6% | 0.0636 |
| Dep 1.5 | deneysel | Hayır | 1.3–1.5 | 70 | 50.0% | 0.0853 |
| Dep 1.5 | deneysel | Hayır | 1.5–1.8 | 31 | 61.3% | 0.0938 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 14 | 78.6% | 0.0656 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 11 | 90.9% | 0.2598 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 24 | 50.0% | 0.0899 |
| Dep 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 13 | 46.2% | 0.0641 |
| En Çok Gol Yarı | deneysel | Hayır | 1.5–1.8 | 65 | 53.8% | 0.0758 |
| En Çok Gol Yarı | deneysel | Hayır | 1.8–2.2 | 167 | 46.7% | 0.0258 |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 1.5–1.8 | 22 | 45.5% | 0.0083 |
| En Çok Gol Yarı | yetersiz_ornek | Hayır | 1.8–2.2 | 44 | 43.2% | 0.0230 |
| Ev 1.5 | deneysel | Hayır | 1–1.25 | 50 | 74.0% | 0.0296 |
| Ev 1.5 | deneysel | Hayır | 1.25–1.3 | 27 | 63.0% | 0.0201 |
| Ev 1.5 | deneysel | Hayır | 1.3–1.5 | 107 | 65.4% | 0.1101 |
| Ev 1.5 | deneysel | Hayır | 1.5–1.8 | 69 | 53.6% | 0.0106 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 12 | 83.3% | 0.1650 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 7 | 85.7% | 0.2162 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 20 | 70.0% | 0.1022 |
| Ev 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 15 | 53.3% | 0.0085 |
| Gol Aralığı | deneysel | Hayır | 1.5–1.8 | 133 | 40.6% | 0.0635 |
| Gol Aralığı | deneysel | Hayır | 1.8–2.2 | 99 | 39.4% | 0.0365 |
| Gol Aralığı | deneysel | Hayır | 2.2–3 | 5 | 20.0% | 0.1584 |
| Gol Aralığı | yetersiz_ornek | Hayır | 1.5–1.8 | 28 | 53.6% | 0.0679 |
| Gol Aralığı | yetersiz_ornek | Hayır | 1.8–2.2 | 33 | 36.4% | 0.0724 |
| Gol Aralığı | yetersiz_ornek | Hayır | 2.2–3 | 7 | 28.6% | 0.0711 |
| Hnd(+1) | deneysel | Hayır | 1–1.25 | 66 | 68.2% | 0.0806 |
| Hnd(+1) | deneysel | Hayır | 1.25–1.3 | 20 | 65.0% | 0.0759 |
| Hnd(+1) | deneysel | Hayır | 1.3–1.5 | 37 | 54.1% | 0.0332 |
| Hnd(+1) | deneysel | Hayır | 1.5–1.8 | 23 | 52.2% | 0.0530 |
| Hnd(+1) | deneysel | Hayır | 1.8–2.2 | 10 | 40.0% | 0.1763 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1–1.25 | 12 | 66.7% | 0.1814 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.25–1.3 | 3 | 100.0% | 0.3633 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.3–1.5 | 14 | 64.3% | 0.2180 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.5–1.8 | 17 | 58.8% | 0.1101 |
| Hnd(+1) | yetersiz_ornek | Hayır | 1.8–2.2 | 7 | 42.9% | 0.1310 |
| Hnd(-1) | deneysel | Hayır | 1–1.25 | 35 | 71.4% | 0.1197 |
| Hnd(-1) | deneysel | Hayır | 1.25–1.3 | 20 | 75.0% | 0.1176 |
| Hnd(-1) | deneysel | Hayır | 1.3–1.5 | 56 | 53.6% | 0.0333 |
| Hnd(-1) | deneysel | Hayır | 1.5–1.8 | 68 | 41.2% | 0.0621 |
| Hnd(-1) | deneysel | Hayır | 1.8–2.2 | 27 | 44.4% | 0.1185 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1–1.25 | 14 | 71.4% | 0.0127 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.25–1.3 | 7 | 100.0% | 0.3721 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.3–1.5 | 19 | 57.9% | 0.0956 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.5–1.8 | 20 | 40.0% | 0.1190 |
| Hnd(-1) | yetersiz_ornek | Hayır | 1.8–2.2 | 13 | 38.5% | 0.0534 |
| KG | deneysel | Hayır | 1–1.25 | 23 | 60.9% | 0.1719 |
| KG | deneysel | Hayır | 1.25–1.3 | 21 | 66.7% | 0.0313 |
| KG | deneysel | Hayır | 1.3–1.5 | 146 | 59.6% | 0.0285 |
| KG | deneysel | Hayır | 1.5–1.8 | 99 | 61.6% | 0.0892 |
| KG | yetersiz_ornek | Hayır | 1–1.25 | 8 | 62.5% | 0.0826 |
| KG | yetersiz_ornek | Hayır | 1.25–1.3 | 4 | 75.0% | 0.1326 |
| KG | yetersiz_ornek | Hayır | 1.3–1.5 | 39 | 59.0% | 0.0569 |
| KG | yetersiz_ornek | Hayır | 1.5–1.8 | 25 | 60.0% | 0.0776 |
| MS | deneysel | Hayır | 1–1.25 | 37 | 73.0% | 0.0235 |
| MS | deneysel | Hayır | 1.25–1.3 | 9 | 55.6% | 0.0897 |
| MS | deneysel | Hayır | 1.3–1.5 | 53 | 56.6% | 0.0219 |
| MS | deneysel | Hayır | 1.5–1.8 | 80 | 52.5% | 0.0654 |
| MS | deneysel | Hayır | 1.8–2.2 | 89 | 39.3% | 0.0269 |
| MS | deneysel | Hayır | 2.2–3 | 13 | 23.1% | 0.1306 |
| MS | deneysel | Evet | 1–1.25 | 10 | 80.0% | 0.2645 |
| MS | deneysel | Evet | 1.25–1.3 | 4 | 100.0% | 0.3516 |
| MS | deneysel | Evet | 1.3–1.5 | 8 | 62.5% | 0.3533 |
| MS | deneysel | Evet | 1.5–1.8 | 25 | 56.0% | 0.1166 |
| MS | deneysel | Evet | 1.8–2.2 | 36 | 44.4% | 0.0744 |
| MS | deneysel | Evet | 2.2–3 | 6 | 16.7% | 0.2099 |
| MS & 2.5 | deneysel | Hayır | 1.25–1.3 | 1 | 100.0% | 0.3592 |
| MS & 2.5 | deneysel | Hayır | 1.3–1.5 | 4 | 75.0% | 0.4795 |
| MS & 2.5 | deneysel | Hayır | 1.5–1.8 | 18 | 55.6% | 0.1451 |
| MS & 2.5 | deneysel | Hayır | 1.8–2.2 | 27 | 55.6% | 0.1482 |
| MS & 2.5 | deneysel | Hayır | 2.2–3 | 72 | 31.9% | 0.0903 |
| MS & 2.5 | deneysel | Hayır | 3–5 | 42 | 23.8% | 0.0050 |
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
| MS & KG | deneysel | Hayır | 1.8–2.2 | 19 | 31.6% | 0.1673 |
| MS & KG | deneysel | Hayır | 2.2–3 | 101 | 33.7% | 0.0277 |
| MS & KG | deneysel | Hayır | 3–5 | 106 | 28.3% | 0.0512 |
| MS & KG | yetersiz_ornek | Hayır | 1.3–1.5 | 3 | 33.3% | 0.2078 |
| MS & KG | yetersiz_ornek | Hayır | 1.5–1.8 | 4 | 50.0% | 0.0299 |
| MS & KG | yetersiz_ornek | Hayır | 1.8–2.2 | 4 | 50.0% | 0.3295 |
| MS & KG | yetersiz_ornek | Hayır | 2.2–3 | 11 | 27.3% | 0.0753 |
| MS & KG | yetersiz_ornek | Hayır | 3–5 | 22 | 22.7% | 0.0206 |
| MS & KG | yetersiz_ornek | Hayır | 5–10 | 11 | 18.2% | 0.1278 |
| MS & KG | yetersiz_ornek | Hayır | 10+ | 12 | 58.3% | 0.2534 |
| İY | deneysel | Hayır | 1.3–1.5 | 6 | 83.3% | 0.2549 |
| İY | deneysel | Hayır | 1.5–1.8 | 43 | 58.1% | 0.1471 |
| İY | deneysel | Hayır | 1.8–2.2 | 141 | 40.4% | 0.0111 |
| İY | deneysel | Hayır | 2.2–3 | 15 | 46.7% | 0.0949 |
| İY 1.5 | deneysel | Hayır | 1–1.25 | 62 | 64.5% | 0.0482 |
| İY 1.5 | deneysel | Hayır | 1.25–1.3 | 33 | 60.6% | 0.0490 |
| İY 1.5 | deneysel | Hayır | 1.3–1.5 | 123 | 59.3% | 0.0554 |
| İY 1.5 | deneysel | Hayır | 1.5–1.8 | 45 | 62.2% | 0.0946 |
| İY 1.5 | yetersiz_ornek | Hayır | 1–1.25 | 11 | 45.5% | 0.2332 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.25–1.3 | 6 | 100.0% | 0.3477 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.3–1.5 | 32 | 71.9% | 0.2217 |
| İY 1.5 | yetersiz_ornek | Hayır | 1.5–1.8 | 6 | 50.0% | 0.0304 |
| İY KG | deneysel | Hayır | 1–1.25 | 115 | 73.9% | 0.0501 |
| İY KG | yetersiz_ornek | Hayır | 1–1.25 | 80 | 82.5% | 0.0623 |
| İY KG | yetersiz_ornek | Hayır | 1.25–1.3 | 1 | 0.0% | 0.6524 |
| İY KG | yetersiz_ornek | Hayır | 1.3–1.5 | 1 | 100.0% | 0.3625 |
| İY/MS | deneysel | Hayır | 1.3–1.5 | 3 | 33.3% | 0.2386 |
| İY/MS | deneysel | Hayır | 1.5–1.8 | 22 | 59.1% | 0.1238 |
| İY/MS | deneysel | Hayır | 1.8–2.2 | 33 | 24.2% | 0.1425 |
| İY/MS | deneysel | Hayır | 2.2–3 | 88 | 31.8% | 0.0853 |
| İY/MS | deneysel | Hayır | 3–5 | 59 | 16.9% | 0.0889 |

## Gerçek Nesine oranı olan seçimler: doğru, yanlış ve kapsama

Her motorun en olası sonucu alınır; bu sonucun gerçek oranı yoksa alternatif seçilmez. İlk ve Pro karşılaştırmaları, her iki tahmin de mevcut ve her iki tercihin gerçek fiyatı varken aynı maçlarda yapılır. Kapsama, ilgili sonuçlanmış gruptaki paydır. Bu tablo onay veya getiri değildir.

| Pazar | Motor | Maç | Doğru | Yanlış | İsabet | Kapsama |
|---|---|---:|---:|---:|---:|---:|
| 1.5 | Meta | 166 | 121 | 45 | 72.9% | 100.0% |
| 1.5 | Temel motor | 166 | 121 | 45 | 72.9% | 100.0% |
| 1.5 | Nesine | 166 | 121 | 45 | 72.9% | 100.0% |
| 1.5 | İlk Motor | 104 | 74 | 30 | 71.2% | 100.0% |
| 1.5 | Temel motor (aynı maçlar) | 104 | 75 | 29 | 72.1% | 100.0% |
| 2.5 | Meta | 349 | 206 | 143 | 59.0% | 100.0% |
| 2.5 | Temel motor | 349 | 206 | 143 | 59.0% | 100.0% |
| 2.5 | Nesine | 349 | 206 | 143 | 59.0% | 100.0% |
| 2.5 | İlk Motor | 202 | 113 | 89 | 55.9% | 100.0% |
| 2.5 | Temel motor (aynı maçlar) | 202 | 128 | 74 | 63.4% | 100.0% |
| 2.5 & KG | Meta | 303 | 142 | 161 | 46.9% | 100.0% |
| 2.5 & KG | Temel motor | 303 | 142 | 161 | 46.9% | 100.0% |
| 2.5 & KG | Nesine | 303 | 140 | 163 | 46.2% | 100.0% |
| 2.5 & KG | İlk Motor | 199 | 91 | 108 | 45.7% | 100.0% |
| 2.5 & KG | Temel motor (aynı maçlar) | 199 | 101 | 98 | 50.8% | 100.0% |
| 2Y | Meta | 380 | 173 | 207 | 45.5% | 100.0% |
| 2Y | Temel motor | 380 | 173 | 207 | 45.5% | 100.0% |
| 2Y | Nesine | 380 | 174 | 206 | 45.8% | 100.0% |
| 2Y | İlk Motor | 206 | 96 | 110 | 46.6% | 100.0% |
| 2Y | Temel motor (aynı maçlar) | 206 | 92 | 114 | 44.7% | 100.0% |
| 2Y KG | Meta | 315 | 230 | 85 | 73.0% | 100.0% |
| 2Y KG | Temel motor | 315 | 230 | 85 | 73.0% | 100.0% |
| 2Y KG | Nesine | 315 | 230 | 85 | 73.0% | 100.0% |
| 2Y KG | İlk Motor | 185 | 135 | 50 | 73.0% | 100.0% |
| 2Y KG | Temel motor (aynı maçlar) | 185 | 134 | 51 | 72.4% | 100.0% |
| 3.5 | Meta | 298 | 187 | 111 | 62.8% | 100.0% |
| 3.5 | Temel motor | 298 | 187 | 111 | 62.8% | 100.0% |
| 3.5 | Nesine | 298 | 186 | 112 | 62.4% | 100.0% |
| 3.5 | İlk Motor | 193 | 116 | 77 | 60.1% | 100.0% |
| 3.5 | Temel motor (aynı maçlar) | 193 | 118 | 75 | 61.1% | 100.0% |
| 4.5 | Meta | 113 | 76 | 37 | 67.3% | 100.0% |
| 4.5 | Temel motor | 113 | 76 | 37 | 67.3% | 100.0% |
| 4.5 | Nesine | 113 | 76 | 37 | 67.3% | 100.0% |
| 4.5 | İlk Motor | 77 | 49 | 28 | 63.6% | 100.0% |
| 4.5 | Temel motor (aynı maçlar) | 77 | 50 | 27 | 64.9% | 100.0% |
| Dep 1.5 | Meta | 266 | 165 | 101 | 62.0% | 100.0% |
| Dep 1.5 | Temel motor | 266 | 165 | 101 | 62.0% | 100.0% |
| Dep 1.5 | Nesine | 266 | 160 | 106 | 60.2% | 100.0% |
| En Çok Gol Yarı | Meta | 298 | 142 | 156 | 47.7% | 100.0% |
| En Çok Gol Yarı | Temel motor | 298 | 142 | 156 | 47.7% | 100.0% |
| En Çok Gol Yarı | Nesine | 298 | 142 | 156 | 47.7% | 100.0% |
| Ev 1.5 | Meta | 307 | 199 | 108 | 64.8% | 100.0% |
| Ev 1.5 | Temel motor | 307 | 199 | 108 | 64.8% | 100.0% |
| Ev 1.5 | Nesine | 307 | 197 | 110 | 64.2% | 100.0% |
| Gol Aralığı | Meta | 305 | 123 | 182 | 40.3% | 100.0% |
| Gol Aralığı | Temel motor | 305 | 123 | 182 | 40.3% | 100.0% |
| Gol Aralığı | Nesine | 305 | 123 | 182 | 40.3% | 100.0% |
| Hnd(+1) | Meta | 209 | 127 | 82 | 60.8% | 100.0% |
| Hnd(+1) | Temel motor | 209 | 127 | 82 | 60.8% | 100.0% |
| Hnd(+1) | Nesine | 209 | 128 | 81 | 61.2% | 100.0% |
| Hnd(-1) | Meta | 279 | 151 | 128 | 54.1% | 100.0% |
| Hnd(-1) | Temel motor | 279 | 151 | 128 | 54.1% | 100.0% |
| Hnd(-1) | Nesine | 279 | 153 | 126 | 54.8% | 100.0% |
| KG | Meta | 365 | 222 | 143 | 60.8% | 100.0% |
| KG | Temel motor | 365 | 222 | 143 | 60.8% | 100.0% |
| KG | Nesine | 365 | 216 | 149 | 59.2% | 100.0% |
| KG | İlk Motor | 203 | 120 | 83 | 59.1% | 100.0% |
| KG | Temel motor (aynı maçlar) | 203 | 128 | 75 | 63.1% | 100.0% |
| MS | Meta | 370 | 190 | 180 | 51.4% | 100.0% |
| MS | Temel motor | 370 | 191 | 179 | 51.6% | 100.0% |
| MS | Nesine | 370 | 191 | 179 | 51.6% | 100.0% |
| MS | İlk Motor | 201 | 110 | 91 | 54.7% | 100.0% |
| MS | Temel motor (aynı maçlar) | 201 | 104 | 97 | 51.7% | 100.0% |
| MS | Pro | 89 | 50 | 39 | 56.2% | 100.0% |
| MS | Temel motor (Pro ile aynı maçlar) | 89 | 49 | 40 | 55.1% | 100.0% |
| MS & 2.5 | Meta | 250 | 87 | 163 | 34.8% | 100.0% |
| MS & 2.5 | Temel motor | 250 | 87 | 163 | 34.8% | 100.0% |
| MS & 2.5 | Nesine | 250 | 88 | 162 | 35.2% | 100.0% |
| MS & 2.5 | İlk Motor | 185 | 66 | 119 | 35.7% | 100.0% |
| MS & 2.5 | Temel motor (aynı maçlar) | 185 | 64 | 121 | 34.6% | 100.0% |
| MS & KG | Meta | 303 | 97 | 206 | 32.0% | 100.0% |
| MS & KG | Temel motor | 303 | 97 | 206 | 32.0% | 100.0% |
| MS & KG | Nesine | 303 | 88 | 215 | 29.0% | 100.0% |
| İY | Meta | 205 | 94 | 111 | 45.9% | 100.0% |
| İY | Temel motor | 205 | 94 | 111 | 45.9% | 100.0% |
| İY | Nesine | 205 | 95 | 110 | 46.3% | 100.0% |
| İY | İlk Motor | 170 | 77 | 93 | 45.3% | 100.0% |
| İY | Temel motor (aynı maçlar) | 170 | 81 | 89 | 47.6% | 100.0% |
| İY 1.5 | Meta | 318 | 198 | 120 | 62.3% | 100.0% |
| İY 1.5 | Temel motor | 318 | 198 | 120 | 62.3% | 100.0% |
| İY 1.5 | Nesine | 318 | 199 | 119 | 62.6% | 100.0% |
| İY 1.5 | İlk Motor | 193 | 106 | 87 | 54.9% | 100.0% |
| İY 1.5 | Temel motor (aynı maçlar) | 193 | 114 | 79 | 59.1% | 100.0% |
| İY KG | Meta | 197 | 152 | 45 | 77.2% | 100.0% |
| İY KG | Temel motor | 197 | 152 | 45 | 77.2% | 100.0% |
| İY KG | Nesine | 197 | 152 | 45 | 77.2% | 100.0% |
| İY KG | İlk Motor | 133 | 101 | 32 | 75.9% | 100.0% |
| İY KG | Temel motor (aynı maçlar) | 133 | 101 | 32 | 75.9% | 100.0% |
| İY/MS | Meta | 205 | 60 | 145 | 29.3% | 100.0% |
| İY/MS | Temel motor | 205 | 60 | 145 | 29.3% | 100.0% |
| İY/MS | Nesine | 205 | 60 | 145 | 29.3% | 100.0% |
| İY/MS | İlk Motor | 170 | 48 | 122 | 28.2% | 100.0% |
| İY/MS | Temel motor (aynı maçlar) | 170 | 51 | 119 | 30.0% | 100.0% |

## Üretim değerlendirmesi

Kalibrasyon ve olasılık kalitesine ek olarak, fiyatlı ortak örnekte isabet artmalı ve kapsama düşmemeli.

Hiçbir grup inceleme eşiğini geçmedi. Mevcut motorlar korunuyor.
