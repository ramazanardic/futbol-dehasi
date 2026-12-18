# Piyasa verimsizliği: motor keskin kapanıştan daha iyi olduğu bir segment var mı?

Üreten: `scripts/piyasa_verimsizligi.py`. Ölçüt: maç başına marjsız log-loss farkı motor − keskin kapanış (negatif = motor iyi). Aralıklar %95, maç kümeli bootstrap. Kadın futbolu filtrelenir.

## Kapsam

`data/matches.csv`, 2020-07-01 – 2026-12-16: 38 lig, 81042 maç (kadın filtresi ve yinelenen kayıt ayıklamasından önce 81042).

- Motor girdi fiyatı: Pinnacle açılış 41999, Ort. kapanış 30547, Yedek açılış 8204, Yok 204, Kapanış = Pinnacle (aynı) 88.
- MS referansı: Pinnacle kapanış 67934, Betfair kapanış 11792, Zayıf: ort. kapanış 676, Yok 640.
- 2.5 referansı: Pinnacle kapanış 42155, Yok 31359, Betfair kapanış 7528.
- Başarı ölçümüne giren (keskin referanslı) maç: MS 79612, 2.5 49662.
- Betfair borsa dosyası (2025-07-01 – 2026-12-16): 16792 satırın 16790'i lig/tarih/ev/deplasmanla arşive eşlendi (%99.99; skoru tutmayan 0). Arşivde bu dönemdeki 17842 maçın 16790'i Betfair satırı aldı (%94.1; RUS dosyada yok).

Motor: `pazar_karnesi.py` A kurulumunun skor tablosu. Tabloya sonradan uygulanan sızıntısız adımlar (önceki sezonlardan KG kalibrasyonu ve skor çarpanları) tabloyu 1X2 ve 2.5 Üst'e geri oturttuğu için motorun MS ve 2.5 olasılığı girdi fiyatının marjsız hâlidir: bu koşuda tablo ile girdi arasındaki en büyük fark MS 4.4e-16, 2.5 3.9e-16.
`pazar_karnesi.py --tahmin-kaydet` çıktısıyla maç maç (ortak 50193 maç): Pinnacle açılış n=41989, MS en büyük fark 4.1e-11, 2.5 4.9e-11; Yedek açılış n=8204, MS en büyük fark 1.5e-11, 2.5 1.6e-11.

**Motor girdisi ile referansın zamanı aynı olan durumlar.** Ana liglerde motor girdisi football-data'nın toplandığı anın fiyatıdır (Pinnacle `PS*`, yoksa Bet365/piyasa ortalaması), referans kapanış; yani fark açılış ile kapanış arasındaki bilgidir, motorun kendi bilgisi değil. 16 ek ligde (ARG, AUT, BRA, CHN, DEN, FIN, IRL, JAP, MEX, NOR, POL, ROM, RUS, SUI, SWE, USA) arşivde açılış oranı yok; motor girdisi piyasa ortalamasının kapanışıdır (`AvgC`), referans Pinnacle ya da Betfair kapanışı. Bu liglerdeki fark iki kapanış fiyatının farkıdır; bir segment geçse bile bu motorun bilgisi sayılmaz. 2.5 fiyatı bu liglerde hiç yok, 2.5 ölçümü yalnız 22 ana lig. Ortalama kapanışı eksik olup arşive Pinnacle kapanışı yazılmış 88 maç (motor = referans) ölçüme alınmadı.

**Zayıf referans.** Keskin kapanışı olmayan maçlarda geriye yalnız piyasa ortalaması kapanışı kalır; bu ek liglerde motor girdisinin kendisidir (fark tanım gereği +0.0000 [-0.0000, +0.0000], n=676), ana liglerde arşivde kapanış ortalaması yok. Başarı ölçütünde kullanılmadı.

**Referans tutarlılığı.** Aynı maçta iki keskin kapanış varsa (2025 yazı–Ekim 2025) LL(Betfair) − LL(Pinnacle): MS -0.0007 [-0.0027, +0.0018] (n=4814), 2.5 +0.0008 [-0.0009, +0.0027] (n=2948). Ek liglerde ortalama kapanış ile Pinnacle kapanışı arasındaki ortalama en büyük olasılık farkı 0.0079 (2025-07-01 öncesi, n=23732), 0.0181 (sonrası, n=1872): arşivdeki Pinnacle kapanışı Pinnacle verisinin bittiği son aylarda belirgin biçimde ayrışıyor; bu dönemin Pinnacle referansı şüphelidir (veri kalitesi, doğrulanmadı).

| Lig | maç | motor girdisi | MS referansı | 2.5 referansı | ölçülen MS / 2.5 |
|---|---:|---|---|---|---|
| ARG | 3397 | Ort. kapanış 3396, Yok 1 | Pinnacle kapanış 2838, Betfair kapanış 509, Zayıf: ort. kapanış 50 | Yok 3397 | 3346 / 0 |
| AUT | 1274 | Ort. kapanış 1274 | Pinnacle kapanış 1051, Betfair kapanış 199, Zayıf: ort. kapanış 24 | Yok 1274 | 1250 / 0 |
| B1 | 1979 | Pinnacle açılış 1633, Yedek açılış 346 | Pinnacle kapanış 1638, Betfair kapanış 320, Yok 21 | Pinnacle kapanış 1638, Betfair kapanış 320, Yok 21 | 1958 / 1958 |
| BRA | 2660 | Ort. kapanış 2660 | Pinnacle kapanış 2236, Betfair kapanış 394, Zayıf: ort. kapanış 30 | Yok 2660 | 2630 / 0 |
| CHN | 1608 | Ort. kapanış 1602, Yok 6 | Pinnacle kapanış 1342, Betfair kapanış 223, Zayıf: ort. kapanış 37, Yok 6 | Yok 1608 | 1565 / 0 |
| D1 | 1953 | Pinnacle açılış 1624, Yedek açılış 329 | Pinnacle kapanış 1679, Betfair kapanış 256, Yok 18 | Pinnacle kapanış 1628, Betfair kapanış 263, Yok 62 | 1935 / 1891 |
| D2 | 1971 | Pinnacle açılış 1611, Yedek açılış 360 | Pinnacle kapanış 1617, Betfair kapanış 330, Yok 24 | Pinnacle kapanış 1617, Betfair kapanış 330, Yok 24 | 1947 / 1947 |
| DEN | 1291 | Ort. kapanış 1291 | Pinnacle kapanış 1073, Betfair kapanış 192, Zayıf: ort. kapanış 26 | Yok 1291 | 1265 / 0 |
| E0 | 2495 | Pinnacle açılış 2163, Yedek açılış 332 | Pinnacle kapanış 2175, Betfair kapanış 298, Yok 22 | Pinnacle kapanış 2164, Betfair kapanış 298, Yok 33 | 2473 / 2462 |
| E1 | 3640 | Pinnacle açılış 3093, Yedek açılış 547 | Pinnacle kapanış 3105, Betfair kapanış 497, Yok 38 | Pinnacle kapanış 3105, Betfair kapanış 497, Yok 38 | 3602 / 3602 |
| E2 | 3530 | Pinnacle açılış 2923, Yedek açılış 607 | Pinnacle kapanış 2919, Betfair kapanış 573, Yok 38 | Pinnacle kapanış 2919, Betfair kapanış 573, Yok 38 | 3492 / 3492 |
| E3 | 3538 | Pinnacle açılış 2924, Yedek açılış 613, Yok 1 | Pinnacle kapanış 2926, Betfair kapanış 585, Yok 27 | Pinnacle kapanış 2926, Betfair kapanış 585, Yok 27 | 3511 / 3511 |
| EC | 3446 | Pinnacle açılış 2808, Yedek açılış 624, Yok 14 | Pinnacle kapanış 2827, Betfair kapanış 605, Yok 14 | Pinnacle kapanış 2827, Betfair kapanış 602, Yok 17 | 3418 / 3415 |
| F1 | 2184 | Pinnacle açılış 1895, Yedek açılış 289 | Pinnacle kapanış 1905, Betfair kapanış 258, Yok 21 | Pinnacle kapanış 1899, Betfair kapanış 259, Yok 26 | 2163 / 2158 |
| F2 | 2265 | Pinnacle açılış 1917, Yedek açılış 348 | Pinnacle kapanış 1924, Betfair kapanış 322, Yok 19 | Pinnacle kapanış 1924, Betfair kapanış 322, Yok 19 | 2246 / 2246 |
| FIN | 1159 | Ort. kapanış 1159 | Pinnacle kapanış 971, Betfair kapanış 169, Zayıf: ort. kapanış 19 | Yok 1159 | 1140 / 0 |
| G1 | 1555 | Pinnacle açılış 1250, Yedek açılış 304, Yok 1 | Pinnacle kapanış 1278, Betfair kapanış 264, Yok 13 | Pinnacle kapanış 1278, Betfair kapanış 264, Yok 13 | 1541 / 1541 |
| I1 | 2527 | Pinnacle açılış 2194, Yedek açılış 331, Yok 2 | Pinnacle kapanış 2196, Betfair kapanış 310, Yok 21 | Pinnacle kapanış 2196, Betfair kapanış 310, Yok 21 | 2504 / 2504 |
| I2 | 2520 | Pinnacle açılış 2041, Yedek açılış 470, Yok 9 | Pinnacle kapanış 2053, Betfair kapanış 440, Yok 27 | Pinnacle kapanış 2053, Betfair kapanış 439, Yok 28 | 2490 / 2489 |
| IRL | 1162 | Ort. kapanış 1162 | Pinnacle kapanış 970, Betfair kapanış 167, Zayıf: ort. kapanış 25 | Yok 1162 | 1137 / 0 |
| JAP | 2241 | Ort. kapanış 2240, Yok 1 | Pinnacle kapanış 2041, Betfair kapanış 197, Zayıf: ort. kapanış 2, Yok 1 | Yok 2241 | 2238 / 0 |
| MEX | 2209 | Ort. kapanış 2206, Yok 3 | Pinnacle kapanış 1752, Betfair kapanış 336, Zayıf: ort. kapanış 118, Yok 3 | Yok 2209 | 2088 / 0 |
| N1 | 1978 | Pinnacle açılış 1672, Yedek açılış 305, Yok 1 | Pinnacle kapanış 1672, Betfair kapanış 287, Yok 19 | Pinnacle kapanış 1671, Betfair kapanış 287, Yok 20 | 1958 / 1957 |
| NOR | 1655 | Ort. kapanış 1655 | Pinnacle kapanış 1381, Betfair kapanış 248, Zayıf: ort. kapanış 26 | Yok 1655 | 1629 / 0 |
| P1 | 2008 | Pinnacle açılış 1727, Yedek açılış 281 | Pinnacle kapanış 1728, Betfair kapanış 256, Yok 24 | Pinnacle kapanış 1728, Betfair kapanış 257, Yok 23 | 1984 / 1985 |
| POL | 1962 | Ort. kapanış 1962 | Pinnacle kapanış 1608, Betfair kapanış 329, Zayıf: ort. kapanış 25 | Yok 1962 | 1937 / 0 |
| ROM | 2113 | Ort. kapanış 2110, Yok 3 | Pinnacle kapanış 1744, Betfair kapanış 330, Zayıf: ort. kapanış 36, Yok 3 | Yok 2113 | 2074 / 0 |
| RUS | 1633 | Ort. kapanış 1416, Yok 129, Kapanış = Pinnacle (aynı) 88 | Pinnacle kapanış 1351, Zayıf: ort. kapanış 154, Yok 128 | Yok 1633 | 1262 / 0 |
| SC0 | 1473 | Pinnacle açılış 1185, Yedek açılış 288 | Pinnacle kapanış 1194, Betfair kapanış 263, Yok 16 | Pinnacle kapanış 1194, Betfair kapanış 263, Yok 16 | 1457 / 1457 |
| SC1 | 1122 | Pinnacle açılış 911, Yedek açılış 211 | Pinnacle kapanış 913, Betfair kapanış 198, Yok 11 | Pinnacle kapanış 913, Betfair kapanış 198, Yok 11 | 1111 / 1111 |
| SC2 | 1100 | Pinnacle açılış 848, Yedek açılış 252 | Pinnacle kapanış 881, Betfair kapanış 209, Yok 10 | Pinnacle kapanış 868, Betfair kapanış 209, Yok 23 | 1090 / 1077 |
| SC3 | 1094 | Pinnacle açılış 872, Yedek açılış 222 | Pinnacle kapanış 880, Betfair kapanış 204, Yok 10 | Pinnacle kapanış 880, Betfair kapanış 204, Yok 10 | 1084 / 1084 |
| SP1 | 2499 | Pinnacle açılış 2138, Yedek açılış 361 | Pinnacle kapanış 2145, Betfair kapanış 323, Yok 31 | Pinnacle kapanış 2142, Betfair kapanış 323, Yok 34 | 2468 / 2465 |
| SP2 | 3033 | Pinnacle açılış 2564, Yedek açılış 469 | Pinnacle kapanış 2571, Betfair kapanış 437, Yok 25 | Pinnacle kapanış 2571, Betfair kapanış 438, Yok 24 | 3008 / 3009 |
| SUI | 1384 | Ort. kapanış 1381, Yok 3 | Pinnacle kapanış 1111, Betfair kapanış 257, Zayıf: ort. kapanış 15, Yok 1 | Yok 1384 | 1366 / 0 |
| SWE | 1656 | Ort. kapanış 1656 | Pinnacle kapanış 1400, Betfair kapanış 224, Zayıf: ort. kapanış 32 | Yok 1656 | 1624 / 0 |
| T1 | 2350 | Pinnacle açılış 2006, Yedek açılış 315, Yok 29 | Pinnacle kapanış 2014, Betfair kapanış 287, Yok 49 | Pinnacle kapanış 2014, Betfair kapanış 287, Yok 49 | 2301 / 2301 |
| USA | 3378 | Ort. kapanış 3377, Yok 1 | Pinnacle kapanış 2825, Betfair kapanış 496, Zayıf: ort. kapanış 57 | Yok 3378 | 3320 / 0 |

## Sonuç

- MS: keşifte seçilen 8 segment, doğrulamada başarı ölçütünü geçen: lig NOR (motor girdisi: Ort. kapanış 1655).
- 2.5: keşifte seçilen 4 segment, doğrulamada başarı ölçütünü geçen: yok.
- Ek liglerde motor girdisi ortalama kapanıştır; orada geçen bir segment motorun Pinnacle/Betfair kapanışını önceden bildiğini değil, iki kapanış fiyatının o ligde ayrıştığını gösterir. Duyarlılık satırları ilgili pazar bölümünde.

## Yöntem

Keşif sezonları [2020, 2021, 2022], doğrulama sezonları [2023, 2024, 2025, 2026] (sezon = başlangıç yılı; takvim-yılı liglerinde ARG, BRA, CHN, FIN, IRL, JAP, NOR, SWE, USA takvim yılı, Brezilya ve Arjantin'in Ocak–Şubat 2021'e taşan maçları 2020 sezonu, Japonya'nın Ağustos 2026 sonrası 2026). Keşif Avrupa liglerinde Haziran 2023'te, takvim-yılı liglerinde Aralık 2022'de biter. Keşifte ortalaması sıfırın altında kalan segment seçilir; doğrulamada tek yönlü sınama ve seçilenler arasında Holm. Başarı: Holm p < 0,05 ve %95 aralık sıfırın altında. Tüm dönem, tüm segmentler: BH. Marj dilimleri yalnız Pinnacle kapanışı referanslı maçlarda (Betfair marjı farklı ölçekte), sınırlar keşiften.

## MS (1X2)

Genel: tüm dönem +0.0023 [+0.0019, +0.0028] (n=79612), keşif +0.0024 [+0.0017, +0.0032] (n=36730), doğrulama +0.0022 [+0.0016, +0.0029] (n=42882).

Keşifte seçilen segment: 8; doğrulamada geçen: lig NOR.

Duyarlılık, lig NOR (doğrulama): sezon sezon 2023 -0.0025 [-0.0051, +0.0002] (n=242); 2024 +0.0007 [-0.0013, +0.0027] (n=242); 2025 -0.0077 [-0.0123, -0.0030] (n=240); 2026 +0.0007 [-0.0019, +0.0033] (n=214). Referansa göre: Pinnacle kapanış -0.0033 [-0.0053, -0.0014] (n=690); Betfair kapanış +0.0006 [-0.0020, +0.0030] (n=248). 2025-07-01 sonrası Pinnacle referanslı maçlar çıkarılınca -0.0005 [-0.0019, +0.0007] (n=826, p tek y. 0.212).

Kaynağa göre:

| Motor girdisi | Referans | keşif n | keşif fark %95 | doğrulama n | doğrulama fark %95 |
|---|---|---:|---|---:|---|
| Ort. kapanış | Betfair kapanış | 0 | n=0 | 4267 | +0.0009 [+0.0001, +0.0017] |
| Ort. kapanış | Pinnacle kapanış | 12934 | +0.0002 [-0.0003, +0.0007] | 12670 | -0.0000 [-0.0005, +0.0005] |
| Pinnacle açılış | Betfair kapanış | 0 | n=0 | 4 | n=4 |
| Pinnacle açılış | Pinnacle kapanış | 23683 | +0.0036 [+0.0025, +0.0047] | 18304 | +0.0032 [+0.0021, +0.0044] |
| Yedek açılış | Betfair kapanış | 0 | n=0 | 7517 | +0.0046 [+0.0026, +0.0066] |
| Yedek açılış | Pinnacle kapanış | 113 | +0.0115 [-0.0165, +0.0368] | 120 | -0.0025 [-0.0250, +0.0194] |

| Segment | keşif n | keşif fark %95 | doğrulama n | doğrulama fark %95 | p (tek y.) | Holm p | tüm dönem fark %95 | BH q |
|---|---:|---|---:|---|---:|---:|---|---:|
| lig ARG | 1212 | +0.0002 [-0.0014, +0.0017] | 2134 | +0.0006 [-0.0005, +0.0019] | 0.848 | seçilmedi | +0.0005 [-0.0005, +0.0014] | 1.000 |
| lig AUT | 599 | -0.0007 [-0.0033, +0.0020] | 651 | +0.0002 [-0.0024, +0.0029] | 0.569 | 1.000 | -0.0002 [-0.0020, +0.0016] | 1.000 |
| lig B1 | 918 | +0.0111 [+0.0050, +0.0175] | 1040 | +0.0058 [+0.0002, +0.0111] | 0.982 | seçilmedi | +0.0083 [+0.0040, +0.0123] | 1.000 |
| lig BRA | 1140 | +0.0005 [-0.0006, +0.0017] | 1490 | -0.0002 [-0.0016, +0.0011] | 0.374 | seçilmedi | +0.0001 [-0.0007, +0.0010] | 1.000 |
| lig CHN | 638 | -0.0002 [-0.0031, +0.0031] | 927 | +0.0012 [-0.0016, +0.0042] | 0.793 | 1.000 | +0.0006 [-0.0014, +0.0026] | 1.000 |
| lig D1 | 918 | +0.0044 [-0.0007, +0.0094] | 1017 | +0.0019 [-0.0024, +0.0063] | 0.802 | seçilmedi | +0.0031 [-0.0003, +0.0064] | 1.000 |
| lig D2 | 918 | +0.0035 [-0.0018, +0.0086] | 1029 | -0.0005 [-0.0051, +0.0043] | 0.416 | seçilmedi | +0.0014 [-0.0021, +0.0047] | 1.000 |
| lig DEN | 610 | +0.0008 [-0.0007, +0.0022] | 655 | +0.0004 [-0.0014, +0.0022] | 0.669 | seçilmedi | +0.0006 [-0.0005, +0.0017] | 1.000 |
| lig E0 | 1205 | +0.0035 [-0.0008, +0.0077] | 1268 | +0.0057 [+0.0019, +0.0096] | 0.998 | seçilmedi | +0.0046 [+0.0016, +0.0073] | 1.000 |
| lig E1 | 1731 | -0.0016 [-0.0049, +0.0017] | 1871 | +0.0033 [+0.0000, +0.0063] | 0.982 | 1.000 | +0.0009 [-0.0013, +0.0031] | 1.000 |
| lig E2 | 1650 | +0.0043 [+0.0004, +0.0080] | 1842 | +0.0016 [-0.0018, +0.0049] | 0.815 | seçilmedi | +0.0028 [+0.0003, +0.0054] | 1.000 |
| lig E3 | 1655 | +0.0042 [+0.0002, +0.0081] | 1856 | +0.0035 [+0.0006, +0.0064] | 0.990 | seçilmedi | +0.0038 [+0.0015, +0.0061] | 1.000 |
| lig EC | 1533 | +0.0012 [-0.0038, +0.0063] | 1885 | +0.0023 [-0.0020, +0.0065] | 0.855 | seçilmedi | +0.0018 [-0.0015, +0.0048] | 1.000 |
| lig F1 | 1140 | +0.0015 [-0.0031, +0.0061] | 1023 | +0.0008 [-0.0041, +0.0056] | 0.630 | seçilmedi | +0.0012 [-0.0022, +0.0045] | 1.000 |
| lig F2 | 1140 | +0.0075 [+0.0022, +0.0129] | 1106 | +0.0059 [+0.0012, +0.0101] | 0.995 | seçilmedi | +0.0067 [+0.0032, +0.0101] | 1.000 |
| lig FIN | 467 | -0.0012 [-0.0027, +0.0003] | 673 | +0.0011 [-0.0007, +0.0029] | 0.881 | 1.000 | +0.0001 [-0.0010, +0.0014] | 1.000 |
| lig G1 | 749 | +0.0036 [-0.0051, +0.0117] | 792 | +0.0132 [+0.0055, +0.0212] | 0.999 | seçilmedi | +0.0085 [+0.0025, +0.0140] | 1.000 |
| lig I1 | 1236 | +0.0033 [-0.0011, +0.0080] | 1268 | +0.0006 [-0.0033, +0.0043] | 0.621 | seçilmedi | +0.0019 [-0.0011, +0.0051] | 1.000 |
| lig I2 | 1201 | +0.0044 [-0.0003, +0.0092] | 1289 | +0.0068 [+0.0016, +0.0121] | 0.994 | seçilmedi | +0.0057 [+0.0020, +0.0093] | 1.000 |
| lig IRL | 434 | +0.0000 [-0.0047, +0.0036] | 703 | +0.0004 [-0.0014, +0.0024] | 0.681 | seçilmedi | +0.0003 [-0.0018, +0.0022] | 1.000 |
| lig JAP | 985 | +0.0007 [-0.0005, +0.0018] | 1253 | -0.0009 [-0.0025, +0.0007] | 0.120 | seçilmedi | -0.0002 [-0.0012, +0.0007] | 1.000 |
| lig MEX | 969 | +0.0022 [-0.0003, +0.0062] | 1119 | +0.0006 [-0.0010, +0.0022] | 0.774 | seçilmedi | +0.0014 [-0.0002, +0.0032] | 1.000 |
| lig N1 | 918 | +0.0063 [+0.0009, +0.0118] | 1040 | +0.0059 [+0.0006, +0.0108] | 0.990 | seçilmedi | +0.0061 [+0.0023, +0.0100] | 1.000 |
| lig NOR | 691 | -0.0009 [-0.0022, +0.0004] | 938 | -0.0023 [-0.0039, -0.0006] | 0.003 | 0.023 | -0.0017 [-0.0028, -0.0006] | 0.059 |
| lig P1 | 963 | +0.0039 [-0.0013, +0.0089] | 1021 | +0.0086 [+0.0037, +0.0136] | 1.000 | seçilmedi | +0.0063 [+0.0027, +0.0101] | 1.000 |
| lig POL | 884 | -0.0005 [-0.0020, +0.0009] | 1053 | +0.0009 [-0.0007, +0.0026] | 0.857 | 1.000 | +0.0003 [-0.0008, +0.0013] | 1.000 |
| lig ROM | 997 | +0.0005 [-0.0012, +0.0022] | 1077 | +0.0011 [-0.0013, +0.0034] | 0.821 | seçilmedi | +0.0008 [-0.0006, +0.0023] | 1.000 |
| lig RUS | 763 | -0.0006 [-0.0023, +0.0009] | 499 | +0.0010 [-0.0013, +0.0032] | 0.813 | 1.000 | +0.0000 [-0.0014, +0.0013] | 1.000 |
| lig SC0 | 683 | +0.0046 [-0.0020, +0.0111] | 774 | -0.0014 [-0.0071, +0.0043] | 0.317 | seçilmedi | +0.0014 [-0.0028, +0.0058] | 1.000 |
| lig SC1 | 494 | +0.0106 [+0.0025, +0.0188] | 617 | +0.0084 [+0.0022, +0.0143] | 0.996 | seçilmedi | +0.0093 [+0.0047, +0.0144] | 1.000 |
| lig SC2 | 470 | +0.0003 [-0.0088, +0.0092] | 620 | +0.0010 [-0.0073, +0.0091] | 0.596 | seçilmedi | +0.0007 [-0.0056, +0.0070] | 1.000 |
| lig SC3 | 470 | +0.0048 [-0.0035, +0.0137] | 614 | +0.0012 [-0.0063, +0.0091] | 0.615 | seçilmedi | +0.0027 [-0.0031, +0.0085] | 1.000 |
| lig SP1 | 1197 | +0.0008 [-0.0037, +0.0055] | 1271 | +0.0021 [-0.0020, +0.0059] | 0.856 | seçilmedi | +0.0015 [-0.0016, +0.0044] | 1.000 |
| lig SP2 | 1450 | +0.0020 [-0.0032, +0.0071] | 1558 | +0.0011 [-0.0030, +0.0054] | 0.692 | seçilmedi | +0.0015 [-0.0019, +0.0048] | 1.000 |
| lig SUI | 594 | +0.0000 [-0.0017, +0.0018] | 772 | -0.0003 [-0.0023, +0.0016] | 0.370 | seçilmedi | -0.0002 [-0.0015, +0.0012] | 1.000 |
| lig SWE | 694 | +0.0011 [-0.0003, +0.0025] | 930 | +0.0001 [-0.0017, +0.0019] | 0.543 | seçilmedi | +0.0005 [-0.0006, +0.0017] | 1.000 |
| lig T1 | 1157 | +0.0056 [-0.0001, +0.0112] | 1144 | +0.0057 [+0.0001, +0.0113] | 0.978 | seçilmedi | +0.0056 [+0.0016, +0.0097] | 1.000 |
| lig USA | 1257 | -0.0004 [-0.0018, +0.0008] | 2063 | +0.0000 [-0.0011, +0.0012] | 0.528 | 1.000 | -0.0001 [-0.0010, +0.0007] | 1.000 |
| grup Büyük beş | 5696 | +0.0026 [+0.0005, +0.0047] | 5847 | +0.0023 [+0.0004, +0.0041] | 0.992 | seçilmedi | +0.0025 [+0.0011, +0.0039] | 1.000 |
| grup Diğer 1. ligler | 12121 | +0.0026 [+0.0014, +0.0036] | 13762 | +0.0028 [+0.0018, +0.0039] | 1.000 | seçilmedi | +0.0027 [+0.0019, +0.0035] | 1.000 |
| grup 2. ligler | 6934 | +0.0032 [+0.0012, +0.0051] | 7470 | +0.0037 [+0.0019, +0.0055] | 1.000 | seçilmedi | +0.0035 [+0.0021, +0.0048] | 1.000 |
| grup Alt ligler | 5778 | +0.0032 [+0.0008, +0.0054] | 6817 | +0.0022 [+0.0002, +0.0041] | 0.985 | seçilmedi | +0.0026 [+0.0011, +0.0042] | 1.000 |
| grup Avrupa dışı ligler | 6201 | +0.0005 [-0.0003, +0.0013] | 8986 | +0.0002 [-0.0005, +0.0008] | 0.732 | seçilmedi | +0.0003 [-0.0002, +0.0008] | 1.000 |
| grup Takvim-yılı ligleri | 7518 | +0.0001 [-0.0006, +0.0006] | 11111 | +0.0000 [-0.0005, +0.0005] | 0.507 | seçilmedi | +0.0000 [-0.0004, +0.0004] | 1.000 |
| Pinnacle marj dilimi 1/5 | 7348 | +0.0018 [+0.0001, +0.0035] | 1724 | +0.0023 [-0.0008, +0.0053] | 0.924 | seçilmedi | +0.0019 [+0.0004, +0.0033] | 1.000 |
| Pinnacle marj dilimi 2/5 | 7345 | +0.0020 [+0.0004, +0.0036] | 3624 | +0.0030 [+0.0009, +0.0051] | 0.998 | seçilmedi | +0.0023 [+0.0011, +0.0035] | 1.000 |
| Pinnacle marj dilimi 3/5 | 7347 | +0.0025 [+0.0009, +0.0041] | 5486 | +0.0025 [+0.0010, +0.0041] | 0.999 | seçilmedi | +0.0025 [+0.0014, +0.0036] | 1.000 |
| Pinnacle marj dilimi 4/5 | 7346 | +0.0034 [+0.0018, +0.0050] | 9424 | +0.0010 [-0.0003, +0.0022] | 0.942 | seçilmedi | +0.0020 [+0.0011, +0.0030] | 1.000 |
| Pinnacle marj dilimi 5/5 | 7344 | +0.0026 [+0.0007, +0.0045] | 10836 | +0.0018 [+0.0005, +0.0032] | 0.996 | seçilmedi | +0.0022 [+0.0011, +0.0033] | 1.000 |

## 2.5 Alt/Üst

Genel: tüm dönem +0.0022 [+0.0017, +0.0028] (n=49662), keşif +0.0022 [+0.0014, +0.0030] (n=23770), doğrulama +0.0023 [+0.0015, +0.0030] (n=25892).

Keşifte seçilen segment: 4; doğrulamada geçen: yok.

Kaynağa göre:

| Motor girdisi | Referans | keşif n | keşif fark %95 | doğrulama n | doğrulama fark %95 |
|---|---|---:|---|---:|---|
| Pinnacle açılış | Betfair kapanış | 0 | n=0 | 3 | n=3 |
| Pinnacle açılış | Pinnacle kapanış | 23682 | +0.0023 [+0.0014, +0.0031] | 18305 | +0.0025 [+0.0016, +0.0034] |
| Yedek açılış | Betfair kapanış | 0 | n=0 | 7524 | +0.0017 [+0.0002, +0.0030] |
| Yedek açılış | Pinnacle kapanış | 88 | -0.0143 [-0.0398, +0.0099] | 60 | +0.0092 [-0.0049, +0.0252] |

| Segment | keşif n | keşif fark %95 | doğrulama n | doğrulama fark %95 | p (tek y.) | Holm p | tüm dönem fark %95 | BH q |
|---|---:|---|---:|---|---:|---:|---|---:|
| lig B1 | 918 | +0.0032 [-0.0014, +0.0082] | 1040 | +0.0024 [-0.0015, +0.0063] | 0.886 | seçilmedi | +0.0028 [-0.0001, +0.0060] | 1.000 |
| lig D1 | 897 | +0.0035 [-0.0010, +0.0079] | 994 | +0.0046 [+0.0008, +0.0087] | 0.991 | seçilmedi | +0.0041 [+0.0013, +0.0070] | 1.000 |
| lig D2 | 918 | +0.0029 [-0.0009, +0.0066] | 1029 | +0.0015 [-0.0020, +0.0049] | 0.788 | seçilmedi | +0.0022 [-0.0005, +0.0048] | 1.000 |
| lig E0 | 1204 | -0.0006 [-0.0041, +0.0028] | 1258 | +0.0029 [-0.0005, +0.0062] | 0.958 | 1.000 | +0.0012 [-0.0014, +0.0036] | 1.000 |
| lig E1 | 1731 | +0.0010 [-0.0015, +0.0036] | 1871 | +0.0022 [-0.0003, +0.0047] | 0.966 | seçilmedi | +0.0016 [-0.0001, +0.0034] | 1.000 |
| lig E2 | 1650 | +0.0004 [-0.0024, +0.0034] | 1842 | +0.0016 [-0.0009, +0.0040] | 0.894 | seçilmedi | +0.0010 [-0.0008, +0.0029] | 1.000 |
| lig E3 | 1655 | +0.0040 [+0.0011, +0.0068] | 1856 | -0.0003 [-0.0024, +0.0019] | 0.409 | seçilmedi | +0.0017 [-0.0001, +0.0035] | 1.000 |
| lig EC | 1533 | +0.0030 [-0.0004, +0.0065] | 1882 | +0.0010 [-0.0011, +0.0032] | 0.813 | seçilmedi | +0.0019 [-0.0000, +0.0038] | 1.000 |
| lig F1 | 1138 | +0.0040 [+0.0001, +0.0081] | 1020 | +0.0064 [+0.0022, +0.0103] | 0.999 | seçilmedi | +0.0052 [+0.0022, +0.0080] | 1.000 |
| lig F2 | 1140 | +0.0053 [+0.0015, +0.0092] | 1106 | +0.0014 [-0.0018, +0.0046] | 0.794 | seçilmedi | +0.0034 [+0.0008, +0.0058] | 1.000 |
| lig G1 | 749 | +0.0013 [-0.0049, +0.0073] | 792 | +0.0053 [+0.0002, +0.0105] | 0.980 | seçilmedi | +0.0034 [-0.0008, +0.0072] | 1.000 |
| lig I1 | 1236 | +0.0018 [-0.0020, +0.0054] | 1268 | +0.0021 [-0.0013, +0.0054] | 0.888 | seçilmedi | +0.0020 [-0.0007, +0.0045] | 1.000 |
| lig I2 | 1201 | +0.0029 [-0.0004, +0.0061] | 1288 | -0.0005 [-0.0036, +0.0026] | 0.372 | seçilmedi | +0.0011 [-0.0012, +0.0034] | 1.000 |
| lig N1 | 917 | +0.0036 [-0.0006, +0.0080] | 1040 | +0.0026 [-0.0012, +0.0064] | 0.904 | seçilmedi | +0.0031 [+0.0002, +0.0060] | 1.000 |
| lig P1 | 963 | +0.0020 [-0.0021, +0.0061] | 1022 | +0.0053 [+0.0017, +0.0089] | 0.998 | seçilmedi | +0.0037 [+0.0010, +0.0064] | 1.000 |
| lig SC0 | 683 | +0.0027 [-0.0024, +0.0081] | 774 | -0.0007 [-0.0048, +0.0035] | 0.378 | seçilmedi | +0.0009 [-0.0025, +0.0044] | 1.000 |
| lig SC1 | 494 | +0.0069 [+0.0011, +0.0123] | 617 | +0.0028 [-0.0016, +0.0073] | 0.885 | seçilmedi | +0.0046 [+0.0011, +0.0081] | 1.000 |
| lig SC2 | 470 | -0.0025 [-0.0082, +0.0031] | 607 | +0.0014 [-0.0038, +0.0064] | 0.705 | 1.000 | -0.0003 [-0.0039, +0.0033] | 1.000 |
| lig SC3 | 470 | -0.0044 [-0.0099, +0.0009] | 614 | +0.0014 [-0.0039, +0.0068] | 0.693 | 1.000 | -0.0011 [-0.0048, +0.0026] | 1.000 |
| lig SP1 | 1196 | +0.0015 [-0.0026, +0.0056] | 1269 | +0.0023 [-0.0014, +0.0057] | 0.899 | seçilmedi | +0.0019 [-0.0007, +0.0045] | 1.000 |
| lig SP2 | 1450 | +0.0021 [-0.0012, +0.0053] | 1559 | +0.0008 [-0.0022, +0.0037] | 0.693 | seçilmedi | +0.0014 [-0.0009, +0.0036] | 1.000 |
| lig T1 | 1157 | +0.0010 [-0.0031, +0.0052] | 1144 | +0.0074 [+0.0021, +0.0123] | 0.997 | seçilmedi | +0.0042 [+0.0007, +0.0074] | 1.000 |
| grup Büyük beş | 5671 | +0.0020 [+0.0002, +0.0038] | 5809 | +0.0035 [+0.0019, +0.0051] | 1.000 | seçilmedi | +0.0027 [+0.0016, +0.0039] | 1.000 |
| grup Diğer 1. ligler | 5387 | +0.0023 [+0.0003, +0.0042] | 5812 | +0.0039 [+0.0021, +0.0056] | 1.000 | seçilmedi | +0.0031 [+0.0019, +0.0044] | 1.000 |
| grup 2. ligler | 6934 | +0.0029 [+0.0016, +0.0044] | 7470 | +0.0013 [+0.0000, +0.0025] | 0.973 | seçilmedi | +0.0021 [+0.0011, +0.0031] | 1.000 |
| grup Alt ligler | 5778 | +0.0015 [-0.0001, +0.0031] | 6801 | +0.0009 [-0.0004, +0.0021] | 0.914 | seçilmedi | +0.0012 [+0.0001, +0.0021] | 1.000 |
| Pinnacle marj dilimi 1/5 | 6341 | +0.0017 [+0.0002, +0.0033] | 1324 | +0.0029 [-0.0005, +0.0062] | 0.947 | seçilmedi | +0.0019 [+0.0004, +0.0033] | 1.000 |
| Pinnacle marj dilimi 2/5 | 4319 | -0.0001 [-0.0019, +0.0017] | 2591 | +0.0029 [+0.0008, +0.0052] | 0.995 | 1.000 | +0.0010 [-0.0003, +0.0024] | 1.000 |
| Pinnacle marj dilimi 3/5 | 4184 | +0.0039 [+0.0019, +0.0059] | 3234 | +0.0034 [+0.0014, +0.0055] | 1.000 | seçilmedi | +0.0037 [+0.0023, +0.0051] | 1.000 |
| Pinnacle marj dilimi 4/5 | 4388 | +0.0037 [+0.0019, +0.0056] | 4641 | +0.0021 [+0.0005, +0.0038] | 0.993 | seçilmedi | +0.0029 [+0.0016, +0.0041] | 1.000 |
| Pinnacle marj dilimi 5/5 | 4538 | +0.0019 [-0.0002, +0.0040] | 6583 | +0.0021 [+0.0006, +0.0037] | 0.998 | seçilmedi | +0.0020 [+0.0009, +0.0033] | 1.000 |

## Avrupa dışı ligler (motor = ortalama kapanış)

| Lig | Pinnacle kapanışına fark %95 (n) | Betfair kapanışına fark %95 (n) |
|---|---|---|
| ARG | +0.0006 [-0.0003, +0.0016] (2838) | -0.0004 [-0.0025, +0.0017] (508) |
| BRA | +0.0001 [-0.0009, +0.0010] (2236) | +0.0001 [-0.0023, +0.0026] (394) |
| CHN | +0.0006 [-0.0019, +0.0030] (1342) | +0.0008 [-0.0034, +0.0052] (223) |
| JAP | -0.0002 [-0.0012, +0.0009] (2041) | -0.0008 [-0.0036, +0.0019] (197) |
| MEX | +0.0010 [-0.0007, +0.0031] (1752) | +0.0034 [+0.0007, +0.0063] (336) |
| USA | -0.0005 [-0.0015, +0.0005] (2824) | +0.0019 [-0.0006, +0.0042] (496) |
| toplam | +0.0002 [-0.0003, +0.0007] (13033) | +0.0009 [-0.0003, +0.0020] (2154) |

MS. 2.5 fiyatı bu liglerde yok.

## Betfair borsa kapanışı referanslı maçlar (2025/26–2026/27)

Pinnacle kapanışı Ekim 2025'te bittiği için bu dönemin keskin referansı. Hepsi doğrulama döneminde.

| Kırılım | MS fark %95 | MS n | 2.5 fark %95 | 2.5 n |
|---|---|---:|---|---:|
| tum | +0.0033 [+0.0021, +0.0045] | 11788 | +0.0017 [+0.0002, +0.0030] | 7527 |
| motor Ort. kapanış | +0.0009 [+0.0001, +0.0017] | 4267 | n=0 | 0 |
| motor Pinnacle açılış | n=4 | 4 | n=3 | 3 |
| motor Yedek açılış | +0.0046 [+0.0026, +0.0066] | 7517 | +0.0017 [+0.0002, +0.0030] | 7524 |
| motor Yok | n=0 | 0 | n=0 | 0 |
| grup Büyük beş | +0.0038 [+0.0001, +0.0076] | 1445 | +0.0037 [+0.0004, +0.0073] | 1453 |
| grup Diğer 1. ligler | +0.0039 [+0.0017, +0.0060] | 3789 | +0.0037 [-0.0003, +0.0072] | 1677 |
| grup 2. ligler | +0.0053 [+0.0019, +0.0089] | 2224 | +0.0007 [-0.0016, +0.0029] | 2224 |
| grup Alt ligler | +0.0021 [-0.0012, +0.0056] | 2176 | -0.0002 [-0.0026, +0.0020] | 2173 |
| grup Avrupa dışı ligler | +0.0009 [-0.0003, +0.0020] | 2154 | n=0 | 0 |
| grup Takvim-yılı ligleri | +0.0005 [-0.0004, +0.0015] | 2626 | n=0 | 0 |

## Bağımsız sinyal: ClubElo farkı (fiyat dışı girdi)

Yalnız motor girdisi açılış fiyatı olan ana lig maçları (keskin kapanışlı). Elo farkından ev sahibi olasılığı yalnız keşif sezonlarında uyduruldu (katsayılar -0.325, +2.114); doğrulamada x = Elo olasılığı − açılış, y = kapanış − açılış (MS 1), n = 20881.

- Korelasyon -0.007 [-0.021, +0.007], eğim -0.0026 [-0.0080, +0.0025].
- abs(x) ≥ 0,05 olan 10124 maçta yön isabeti 0.491, Elo yönünde ortalama kapanış hareketi +0.0000.
