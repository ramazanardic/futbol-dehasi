# xG formu: Pinnacle fiyatına ek bilgi mi? (Aralık 2026)

Karar: **canlı motora bağlanmadı.** Kural "testler geçer ve pazar karnesinde kötüleşen pazar yok" idi; karne 49 pazarda
küçük ama net bir kötüleşme gösterdi, MS (1X2) log-loss'u ise değişmedi.

## Özellik

`src/quantfoot/markets/xg_formu.py`: her takımın maç günü öncesi xG farkının üstel ortalaması (yarı ömür 8 maç,
en az 4 maçlık ağırlık, son xG maçı 120 günden eskiyse yok). Ev − deplasman farkı 1X2'yi log ölçekte kaydırır
(`log p1 += k·f`, `log p2 −= k·f`). Kaynaklar: `data/xg/understat_maclar.csv.gz` (6 lig, 2019/20 – Eylül 2025) ve
`data/xg/fd_xg_maclar.csv.gz` (football-data, yalnız 2026/27, 18 lig). 2025/26'nın büyük kısmında xG yok.

## Ölçüm 1: yalnız xG'si olan maçlar (`scripts/xg_formu_olcum.py`)

Her test sezonunun katsayısı yalnız önceki sezonlardan öğrenildi; taban Pinnacle fiyatı (marjsız).

- Açılış fiyatı, 2022/23 – 2025/26, 5.932 maç: log-loss −0,00037 [−0,00081, +0,00007], RPS −0,0001 (anlamsız).
- Kapanış fiyatı: log-loss −0,00019 [−0,0004, +0,00002] (anlamsız).
- Sezon sezon (açılış): 2022/23 +0,00025, 2023/24 −0,0003, 2024/25 −0,00093, 2025/26 −0,00075.
- Lig lig (açılış): SP1 −0,00086, I1 −0,00061, E0 −0,00043, F1 +0,00004, D1 +0,0002.
- Sinyal kararsız: 2020–2023 verisinde katsayı sıfıra yakın (hatta eksi), 2024/25 ve 2025/26'da belirgin.

## Ölçüm 2: pazar karnesi (`scripts/pazar_karnesi.py --xg-formu`)

Arşiv tabloları sızıntısız kaydırılmış 1X2'ye oturtuldu (KG düzeltmesi de kaydırılmış 1X2'yi korur). 50.193 maç,
2020/21 – 2026/27; kaydırma yalnız formu olan ~10 bin maça dokunur. Sezon katsayıları: 2021/22 0,063, 2022/23 0,033,
2023/24 0,017, 2024/25 0,037, 2025/26 0,047, 2026/27 0,049.

- MS log-loss 0,99916 → 0,99916 (değişmedi).
- Kötüleşen 49 pazar, iyileşen 17, değişmeyen 44. En büyükleri: MS skoru +0,00007, MS 1 + KG Yok +0,00007,
  İY skoru +0,00006, Dep 0.5 Üst +0,00006, KG Var +0,00004.

## Ne zaman tekrar bakılmalı

2026/27 football-data xG'si biriktikçe (18 lig) iki ölçüm de yeniden çalıştırılabilir. Sinyal son iki sezonda
güçlendiği için birkaç yüz maçlık yeni veri sonucu değiştirebilir. Canlı katsayı `xg_formu_olcum.py --fit`
ile alınır (şu an 0,046).

## 2025/26 xG boşluğu

Ücretsiz ve kullanım izni açık bir kaynak bulunamadı. football-data'nın 2025/26 dosyalarında xG sütunu yok.
CC BY 4.0 diyen tek aday (xgmind-football-xg-dataset) xG'yi "ikinci bağımsız bir sağlayıcıdan" aldığını yazıyor;
kaynağın kendisi açık lisanslı olmadığı için kullanılmadı.
