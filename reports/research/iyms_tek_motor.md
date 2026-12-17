# İY/MS tek motor: eski yollarla kıyas (Aralık 2026)

`python scripts/iyms_motor_kiyasi.py` → `reports/research/iyms_tek_motor.json`

## Ne ölçüldü

Aynı 41.989 fiyatlı maç (2020/21–2025/26, Pinnacle 1X2 + 2,5 skor tabloları), ileri yürüyen (her sezon yalnız önceki
sezonlarla kurulan Yarı Motoru parametreleri). Her eski yol, birleştirmeden önceki koduyla (`77a41e9`) aynı skor
tablosundan hesaplandı:

- **predictor_eski**: İlk Motor; `yuksek_oran_modeli` tohumu + IPF ile İY ve MS marjlarına oturtma.
- **omni_eski**: pazar ağacı / CLI; COM-Poisson yarılar + elle konmuş oyun durumu çarpanları.
- **halves_btts_eski**: değer taramasının yarı KG modeli.
- **kapanis_site_eski**: panel köprüsü; skor faktörü uygulanmamış tablodan 3,5/4,5/5,5.

Ölçü log-loss (düşük iyi). Fark = Yarı Motoru − eski yol, köşeli parantez maç düzeyinde bootstrap %95 aralığı.

## Sonuç

| Pazar | Yarı Motoru | Eski | Fark [%95] |
|---|---:|---:|---|
| İY/MS (9 hücre) | 1,88272 | omni 1,88333 | −0,00061 [−0,00098, −0,00026] |
| İY/MS | 1,88272 | predictor 1,88247 | +0,00025 [−0,00009, +0,00059] |
| İY 1X2 | 1,04100 | omni 1,04120 | −0,00020 [−0,00044, +0,00004] |
| İY 1X2 | 1,04100 | predictor 1,04097 | +0,00003 [−0,00015, +0,00021] |
| İY skoru | 1,89733 | omni 1,89756 | −0,00023 [−0,00066, +0,00019] |
| İY 0,5 Üst | 0,60331 | omni 0,60362 | −0,00031 [−0,00055, −0,00009] |
| İY 0,5 Üst | 0,60331 | predictor 0,60344 | −0,00013 [−0,00035, +0,00007] |
| İki yarıda KG | 0,19876 | omni 0,19869 / halves_btts 0,19872 | +0,00007 / +0,00005 (ikisi de aralık 0'ı içeriyor) |
| 3,5 Üst | 0,57815 | kapanış köprüsü 0,57812 | +0,00003 [−0,00019, +0,00023] |
| 4,5 Üst | 0,38433 | kapanış köprüsü 0,38419 | +0,00013 [−0,00016, +0,00042] |
| 5,5 Üst | 0,20460 | kapanış köprüsü 0,20484 | −0,00024 [−0,00053, +0,00002] |

İY/MS hücre kalibrasyonu (ortalama tahmin / gerçek oran):

| Hücre | Gerçek | Yarı Motoru | predictor_eski | omni_eski |
|---|---:|---:|---:|---:|
| X/1 | 0,1454 | 0,1482 | 0,1463 | 0,1467 |
| 1/X | 0,0541 | 0,0514 | 0,0503 | 0,0484 |
| 2/1 | 0,0266 | 0,0257 | 0,0284 | 0,0251 |
| 1/2 | 0,0232 | 0,0225 | 0,0229 | 0,0208 |
| 2/X | 0,0521 | 0,0485 | 0,0490 | 0,0467 |
| X/X | 0,1555 | 0,1576 | 0,1582 | 0,1624 |
| Dokuz hücrede toplam mutlak sapma | | **0,0161** | 0,0174 | 0,0323 |

Aynı maçta eski yolların 2/1 ve 1/2 olasılığı Yarı Motoru'ndan ortalama şu kadar ayrışıyordu: İlk Motor 2/1 %11,7,
1/2 %5,1; pazar ağacı 2/1 %3,8, 1/2 %7,0. Birleştirmeden sonra panel, rapor, İlk Motor, pazar ağacı ve değer taraması
aynı maç için aynı İY/MS'i verir.

## Yorum

- Pazar ağacına (omni) göre İY/MS ve İY 0,5 Üst anlamlı biçimde iyi; hiçbir pazarda anlamlı kötüleşme yok.
- İlk Motor'un eski IPF yolu log-loss'ta eşit (fark aralığı 0'ı içeriyor), ama 2/1'i %7 fazla, 2/X'i %6 eksik veriyordu;
  Yarı Motoru dokuz hücrenin toplamında daha iyi kalibre.
- Denenip kazanç vermeyen inceltmeler: maça göre log-lineer eğimler ve kovalanmış skor faktörleri. Koşullu
  P(İY | MS) tablosu bilgi sınırında; kalan hata maç sonu skor tablosundan geliyor.
- `scripts/pazar_karnesi.py` Yarı Motoru'nu ölçer; bu değişiklik motoru değiştirmediği (yalnız yardımcı işlev eklendi)
  için karnedeki sayılar aynıdır.
