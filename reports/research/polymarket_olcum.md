# Polymarket maç önü fiyatlarının ölçümü

Polymarket kapanmış maç: 25070. Fiyatlar başlama saatinden önce; sonuç Polymarket çözümü.

## 1. Polymarket tek başına (1X2)

| Zaman | Maç | Log-loss | Brier |
|---|---:|---:|---:|
| 24 saat önce | 9665 | 0.9709 | 0.5782 |
| 6 saat önce | 9880 | 0.9635 | 0.5733 |
| 1 saat önce | 8076 | 0.9553 | 0.5678 |
| 5 dk önce | 7836 | 0.9543 | 0.5672 |

## 1b. Hacme göre (5 dk önce, 1X2)

| Hacim (USD) | Maç | Log-loss | Brier |
|---|---:|---:|---:|
| 0-10,000 | 2699 | 0.9533 | 0.5655 |
| 10,000-50,000 | 2338 | 0.9593 | 0.5706 |
| 50,000-250,000 | 1846 | 0.9543 | 0.5685 |
| 250,000-inf | 953 | 0.9451 | 0.5615 |

Arşiv eşleşmesi: Pinnacle (matches.csv) 9955, Betfair borsası 9370 maç.

### 1X2: Pinnacle kapanış vs Polymarket 5 dk önce: yetersiz örnek (0)

### 1X2: Pinnacle kapanış vs Polymarket 1 saat önce: yetersiz örnek (0)

### 1X2: Pinnacle erken (PS) vs Polymarket 6 saat önce

| Kaynak | Maç | Log-loss | Brier |
|---|---:|---:|---:|
| PS | 45 | 0.9622 | 0.5742 |
| Polymarket (-360 dk) | 45 | 0.9741 | 0.5809 |
| Eşit karışım | 45 | 0.9676 | 0.5773 |

Zaman ayrımlı sınama: ilk yarıda seçilen Polymarket ağırlığı 0.00; ikinci yarıda (23 maç) referans 0.9238 → karışım 0.9238 (fark -0.0000). Sonucu arşivle çelişen 0 maç dışarıda.

### 1X2: Betfair borsa kapanış vs Polymarket 5 dk önce

| Kaynak | Maç | Log-loss | Brier |
|---|---:|---:|---:|
| bfech | 2677 | 0.9875 | 0.5885 |
| Polymarket (-5 dk) | 2677 | 0.9879 | 0.5887 |
| Eşit karışım | 2677 | 0.9876 | 0.5886 |

Zaman ayrımlı sınama: ilk yarıda seçilen Polymarket ağırlığı 0.00; ikinci yarıda (1339 maç) referans 0.9809 → karışım 0.9809 (fark +0.0000). Sonucu arşivle çelişen 1 maç dışarıda.

### Ü/A 2,5: Pinnacle kapanış vs Polymarket 5 dk önce: yetersiz örnek (0)

### Ü/A 2,5: Betfair kapanış vs Polymarket 5 dk önce

| Kaynak | Maç | Log-loss | Brier |
|---|---:|---:|---:|
| bfec_o25 | 1751 | 0.6694 | 0.4764 |
| Polymarket (-5 dk) | 1751 | 0.6686 | 0.4759 |
| Eşit karışım | 1751 | 0.6687 | 0.4761 |

Zaman ayrımlı sınama: ilk yarıda seçilen Polymarket ağırlığı 1.00; ikinci yarıda (876 maç) referans 0.6623 → karışım 0.6629 (fark +0.0006). Sonucu arşivle çelişen 0 maç dışarıda.

## 3. Erken sinyal (kapanışa uzaklık, düşük iyi)

432 maç: Pinnacle erken fiyatı 0.0441, Polymarket 6-24 s önce 0.0417; Polymarket daha yakın olan maç oranı %49.1.

Polymarket Pinnacle erkenden ≥2 puan ayrıştığında kapanış aynı yöne gitti: %75.0 (136 taraf); korelasyon 0.398.

### 1X2: Betfair borsa kapanış vs Polymarket -60 dk

| Kaynak | Maç | Log-loss | Brier |
|---|---:|---:|---:|
| bfech | 2767 | 0.9870 | 0.5882 |
| Polymarket (-60 dk) | 2767 | 0.9884 | 0.5890 |
| Eşit karışım | 2767 | 0.9874 | 0.5884 |

Zaman ayrımlı sınama: ilk yarıda seçilen Polymarket ağırlığı 0.00; ikinci yarıda (1384 maç) referans 0.9794 → karışım 0.9794 (fark +0.0000). Sonucu arşivle çelişen 1 maç dışarıda.

Ayrışma ≥5 puan: 80 maç; referans 1.0585, Polymarket 1.0831.

### 1X2: Betfair borsa kapanış vs Polymarket -360 dk

| Kaynak | Maç | Log-loss | Brier |
|---|---:|---:|---:|
| bfech | 3310 | 0.9923 | 0.5922 |
| Polymarket (-360 dk) | 3310 | 0.9955 | 0.5942 |
| Eşit karışım | 3310 | 0.9934 | 0.5929 |

Zaman ayrımlı sınama: ilk yarıda seçilen Polymarket ağırlığı 0.00; ikinci yarıda (1655 maç) referans 0.9766 → karışım 0.9766 (fark +0.0000). Sonucu arşivle çelişen 1 maç dışarıda.

Ayrışma ≥5 puan: 227 maç; referans 1.0648, Polymarket 1.0791.

### 1X2: Betfair borsa kapanış vs Polymarket -1440 dk

| Kaynak | Maç | Log-loss | Brier |
|---|---:|---:|---:|
| bfech | 3478 | 0.9967 | 0.5952 |
| Polymarket (-1440 dk) | 3478 | 1.0008 | 0.5977 |
| Eşit karışım | 3478 | 0.9980 | 0.5959 |

Zaman ayrımlı sınama: ilk yarıda seçilen Polymarket ağırlığı 0.00; ikinci yarıda (1739 maç) referans 0.9765 → karışım 0.9765 (fark +0.0000). Sonucu arşivle çelişen 1 maç dışarıda.

Ayrışma ≥5 puan: 483 maç; referans 0.9978, Polymarket 1.0211.

### 1X2: Betfair borsa erken vs Polymarket 6 saat önce

| Kaynak | Maç | Log-loss | Brier |
|---|---:|---:|---:|
| bfeh | 2055 | 0.9948 | 0.5939 |
| Polymarket (-360 dk) | 2055 | 0.9942 | 0.5933 |
| Eşit karışım | 2055 | 0.9942 | 0.5934 |

Zaman ayrımlı sınama: ilk yarıda seçilen Polymarket ağırlığı 0.65; ikinci yarıda (1028 maç) referans 0.9889 → karışım 0.9880 (fark -0.0009). Sonucu arşivle çelişen 0 maç dışarıda.

Ayrışma ≥5 puan: 71 maç; referans 1.0372, Polymarket 1.0121.

## 4. Polymarket 5 dk önce, Betfair kapanışına göre (eşli)

| Hacim (USD) | Maç | Betfair LL | Polymarket LL | Fark |
|---|---:|---:|---:|---:|
| 0-10,000 | 430 | 0.9795 | 0.9780 | -0.0014 |
| 10,000-50,000 | 750 | 0.9936 | 0.9947 | +0.0010 |
| 50,000-250,000 | 958 | 0.9807 | 0.9810 | +0.0003 |
| 250,000-inf | 540 | 0.9977 | 0.9989 | +0.0012 |

Beraberlik ortalaması: Betfair 0.247, Polymarket 0.245, gerçek 0.240.
Favori ortalaması: Betfair 0.513, Polymarket 0.515, gerçek 0.525.

Kalibrasyon (Polymarket olasılık dilimi, tüm taraflar):

| Dilim | Taraf | Polymarket ort. | Betfair ort. | Gerçek |
|---|---:|---:|---:|---:|
| 0.0-0.1 | 175 | 0.074 | 0.076 | 0.069 |
| 0.1-0.2 | 1029 | 0.161 | 0.162 | 0.155 |
| 0.2-0.3 | 3224 | 0.253 | 0.254 | 0.248 |
| 0.3-0.4 | 1361 | 0.343 | 0.343 | 0.342 |
| 0.4-0.5 | 1010 | 0.449 | 0.447 | 0.466 |
| 0.5-0.6 | 637 | 0.547 | 0.544 | 0.548 |
| 0.6-0.7 | 374 | 0.645 | 0.643 | 0.674 |
| 0.7-0.8 | 162 | 0.742 | 0.738 | 0.735 |
| 0.8-1.0 | 62 | 0.845 | 0.843 | 0.839 |

Ayrışma ≥3 puan: 32 maç, Betfair 0.9259, Polymarket 0.9227, ortalama 0.9229.

## 5. Erken sinyal (Betfair erken → kapanış)

Polymarket -1440 dk, 3174 maç: kapanışa uzaklık Betfair erken 0.0567, Polymarket 0.0563; korelasyon 0.243; ≥2 puan ayrışınca aynı yön %69.5 (574 taraf); ≥4 puan ayrışınca aynı yön %79.6 (98 taraf).
Polymarket -360 dk, 3539 maç: kapanışa uzaklık Betfair erken 0.0550, Polymarket 0.0431; korelasyon 0.609; ≥2 puan ayrışınca aynı yön %91.9 (1611 taraf); ≥4 puan ayrışınca aynı yön %96.5 (343 taraf).
Polymarket -60 dk, 1817 maç: kapanışa uzaklık Betfair erken 0.0543, Polymarket 0.0338; korelasyon 0.767; ≥2 puan ayrışınca aynı yön %94.7 (1442 taraf); ≥4 puan ayrışınca aynı yön %98.1 (368 taraf).

## 6. Kalshi

Polymarket kaydıyla eşleşen Kalshi maçı: 784 (fiyatlar saatlik, en çok 60 dk eski).

| Zaman | Maç | Log-loss | Brier |
|---|---:|---:|---:|
| 24 saat önce | 729 | 0.9694 | 0.5739 |
| 6 saat önce | 782 | 0.9692 | 0.5743 |
| 1 saat önce | 783 | 0.9665 | 0.5729 |
| son saat | 783 | 0.9645 | 0.5717 |

### Kalshi son saat vs Polymarket 1 saat önce

| Kaynak | Maç | Log-loss | Brier |
|---|---:|---:|---:|
| Kalshi (0 dk) | 780 | 0.9616 | 0.5699 |
| Polymarket (-60 dk) | 780 | 0.9622 | 0.5702 |

Eşli fark (Polymarket − Kalshi log-loss): +0.0005 ± 0.0012 (1 SH).
Polymarket'e Kalshi karışımı: ilk yarıda seçilen ağırlık 1.00; ikinci yarıda (390 maç) 0.9866 → 0.9876 (fark +0.0010).

### Kalshi 6 saat önce vs Polymarket 6 saat önce

| Kaynak | Maç | Log-loss | Brier |
|---|---:|---:|---:|
| Kalshi (-360 dk) | 782 | 0.9692 | 0.5743 |
| Polymarket (-360 dk) | 782 | 0.9690 | 0.5741 |

Eşli fark (Polymarket − Kalshi log-loss): -0.0002 ± 0.0006 (1 SH).
Polymarket'e Kalshi karışımı: ilk yarıda seçilen ağırlık 1.00; ikinci yarıda (391 maç) 0.9976 → 0.9982 (fark +0.0006).

### Kalshi son saat, Polymarket 5 dk önce ve Betfair kapanış

| Kaynak | Maç | Log-loss | Brier |
|---|---:|---:|---:|
| Betfair kapanış | 617 | 0.9693 | 0.5753 |
| Kalshi (0 dk) | 617 | 0.9687 | 0.5750 |
| Polymarket (-5 dk) | 617 | 0.9694 | 0.5754 |

Eşli fark (Polymarket − Kalshi log-loss): +0.0007 ± 0.0011 (1 SH).
Betfair kapanışına Kalshi karışımı: ilk yarıda seçilen ağırlık 1.00; ikinci yarıda (309 maç) 1.0051 → 1.0059 (fark +0.0008).

### Kalshi 6 saat önce, Polymarket 6 saat önce ve Betfair kapanış

| Kaynak | Maç | Log-loss | Brier |
|---|---:|---:|---:|
| Betfair kapanış | 620 | 0.9706 | 0.5763 |
| Kalshi (-360 dk) | 620 | 0.9733 | 0.5779 |
| Polymarket (-360 dk) | 620 | 0.9733 | 0.5778 |

Eşli fark (Polymarket − Kalshi log-loss): -0.0001 ± 0.0006 (1 SH).
Betfair kapanışına Kalshi karışımı: ilk yarıda seçilen ağırlık 0.10; ikinci yarıda (310 maç) 1.0071 → 1.0073 (fark +0.0003).

