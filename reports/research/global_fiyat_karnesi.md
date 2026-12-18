# Global en iyi oranla isabet ve kâr

Üretim: `python scripts/global_fiyat_karnesi.py`. Nesine dışarıda. Adil olasılık Pinnacle'ın maç öncesi fiyatından, oynanan oran aynı anda piyasadaki en yüksek oran (football-data). Kapanışa göre fiyat farkı artıysa alınan fiyat maç başlamadan önceki son adil fiyattan iyiydi. Oran ≥ 1,30. Eğitim 2020-01-01 – 2023-07-01, sonrası test. ± değerleri %95 aralık.

## Sonuç

- En iyi denge: olasılığı en az %55 olan ve en yüksek oranın Pinnacle'ın adil fiyatının üstünde olduğu seçimler. Testte 4414 seçim, isabet %64,1, ortalama oran 1,62, getiri +3,1% (± 2,3); eğitimde +2,1%.
- Kazanç küçük ve ancak çok sayıda oyunda görünür. Aynı kural Nesine'de işlemez: Nesine her seçimde adil fiyatın yaklaşık %80'ini ödüyor (`guvenli_kupon.md`).
- Bu fiyatlar onlarca bürodaki en yüksek oran; tek bir büroda her zaman bulunmaz ve kazanan hesaplar sınırlanabilir.

## Bütün seçimler (en yüksek oranla, kural yok)

- Eğitim: 130033 seçim, isabet %39,7, ortalama oran 3,03, getiri -2,0% (± 0,8), kapanışa göre fiyat farkı -1,7%
- Test: 130673 seçim, isabet %39,6, ortalama oran 2,99, getiri -3,6% (± 0,8), kapanışa göre fiyat farkı -2,8%

## En yüksek oran adil fiyatın üstündeyse

- Fark > %0, eğitim: 32622 seçim, isabet %43,8, ortalama oran 2,79, getiri +0,8% (± 1,4), kapanışa göre fiyat farkı +1,4%
- Fark > %0, test: 15500 seçim, isabet %43,9, ortalama oran 2,89, getiri +1,6% (± 2,1), kapanışa göre fiyat farkı +1,1%
- Fark > %1, eğitim: 18539 seçim, isabet %42,3, ortalama oran 3,00, getiri +1,6% (± 2,0), kapanışa göre fiyat farkı +2,1%
- Fark > %1, test: 8190 seçim, isabet %41,0, ortalama oran 3,23, getiri +2,6% (± 3,2), kapanışa göre fiyat farkı +1,8%
- Fark > %2, eğitim: 9977 seçim, isabet %39,7, ortalama oran 3,35, getiri +3,2% (± 3,0), kapanışa göre fiyat farkı +2,8%
- Fark > %2, test: 4362 seçim, isabet %37,1, ortalama oran 3,67, getiri +1,6% (± 4,8), kapanışa göre fiyat farkı +2,3%
- Fark > %3, eğitim: 5355 seçim, isabet %36,5, ortalama oran 3,82, getiri +4,0% (± 4,5), kapanışa göre fiyat farkı +3,4%
- Fark > %3, test: 2436 seçim, isabet %33,8, ortalama oran 4,17, getiri +1,6% (± 7,1), kapanışa göre fiyat farkı +2,9%

## Aynı kural, olasılık ≥ %55 (isabetli seçimler)

- Fark > %0, eğitim: 9031 seçim, isabet %62,5, ortalama oran 1,65, getiri +2,1% (± 1,7), kapanışa göre fiyat farkı +1,5%
- Fark > %0, test: 4414 seçim, isabet %64,1, ortalama oran 1,62, getiri +3,1% (± 2,3), kapanışa göre fiyat farkı +1,1%
- Fark > %1, eğitim: 4690 seçim, isabet %62,9, ortalama oran 1,66, getiri +3,5% (± 2,3), kapanışa göre fiyat farkı +2,3%
- Fark > %1, test: 1908 seçim, isabet %63,4, ortalama oran 1,64, getiri +2,7% (± 3,6), kapanışa göre fiyat farkı +1,9%
- Fark > %2, eğitim: 2093 seçim, isabet %62,1, ortalama oran 1,68, getiri +3,4% (± 3,5), kapanışa göre fiyat farkı +3,1%
- Fark > %2, test: 758 seçim, isabet %62,5, ortalama oran 1,67, getiri +3,4% (± 5,8), kapanışa göre fiyat farkı +2,6%
- Fark > %3, eğitim: 820 seçim, isabet %63,0, ortalama oran 1,70, getiri +6,6% (± 5,7), kapanışa göre fiyat farkı +4,1%
- Fark > %3, test: 327 seçim, isabet %61,8, ortalama oran 1,71, getiri +4,6% (± 9,1), kapanışa göre fiyat farkı +3,7%

## Test, fark > 0, olasılık dilimleri

- %0–%30: 4128 seçim, isabet %23,3, ortalama oran 4,99, getiri -0,8% (± 6,0), kapanışa göre fiyat farkı +1,2%
- %30–%45: 3405 seçim, isabet %36,7, ortalama oran 2,88, getiri +3,9% (± 4,7), kapanışa göre fiyat farkı +1,3%
- %45–%55: 3553 seçim, isabet %49,9, ortalama oran 2,02, getiri +0,4% (± 3,3), kapanışa göre fiyat farkı +0,8%
- %55–%65: 2923 seçim, isabet %60,1, ortalama oran 1,72, getiri +3,2% (± 3,1), kapanışa göre fiyat farkı +1,0%
- %65–%80: 1487 seçim, isabet %72,0, ortalama oran 1,43, getiri +2,9% (± 3,3), kapanışa göre fiyat farkı +1,2%

## Test, günün en olası ilk 5 seçimi

- Fark > %0: 3433 seçim, isabet %58,3, ortalama oran 1,97, getiri +1,6% (± 3,3), kapanışa göre fiyat farkı +1,0%
- Fark > %1: 2883 seçim, isabet %52,0, ortalama oran 2,35, getiri +3,0% (± 4,5), kapanışa göre fiyat farkı +1,7%
- Fark > %2: 2290 seçim, isabet %45,3, ortalama oran 2,84, getiri +3,8% (± 5,7), kapanışa göre fiyat farkı +2,1%
- Fark > %3: 1754 seçim, isabet %38,0, ortalama oran 3,57, getiri +2,8% (± 7,5), kapanışa göre fiyat farkı +2,7%

## Test, olasılık ≥ %55 ve fark > 0, yıllara göre

- 2023: 893 seçim, isabet %65,2, ortalama oran 1,63, getiri +5,1% (± 5,1), kapanışa göre fiyat farkı +1,3%
- 2024: 1616 seçim, isabet %63,5, ortalama oran 1,63, getiri +2,5% (± 3,8), kapanışa göre fiyat farkı +1,1%
- 2025: 1068 seçim, isabet %63,4, ortalama oran 1,63, getiri +2,1% (± 4,7), kapanışa göre fiyat farkı +0,9%
- 2026: 837 seçim, isabet %65,0, ortalama oran 1,61, getiri +3,3% (± 5,2), kapanışa göre fiyat farkı -0,5%

## Test, olasılık ≥ %55 ve fark > 0, liglere göre (en az 100 seçim; örnek küçük, kural yazılmadı)

- B1: 143 seçim, isabet %67,1, ortalama oran 1,60, getiri +6,6% (± 12,5), kapanışa göre fiyat farkı +1,0%
- D1: 265 seçim, isabet %65,7, ortalama oran 1,57, getiri +2,7% (± 9,1), kapanışa göre fiyat farkı +0,5%
- E0: 346 seçim, isabet %64,2, ortalama oran 1,58, getiri +0,7% (± 8,1), kapanışa göre fiyat farkı +0,4%
- E1: 272 seçim, isabet %58,5, ortalama oran 1,65, getiri -4,6% (± 9,7), kapanışa göre fiyat farkı +0,9%
- E2: 226 seçim, isabet %59,7, ortalama oran 1,69, getiri +0,3% (± 10,9), kapanışa göre fiyat farkı +0,5%
- E3: 221 seçim, isabet %64,2, ortalama oran 1,70, getiri +9,2% (± 10,8), kapanışa göre fiyat farkı +0,6%
- EC: 155 seçim, isabet %60,0, ortalama oran 1,68, getiri -0,7% (± 13,0), kapanışa göre fiyat farkı +1,5%
- F1: 291 seçim, isabet %59,5, ortalama oran 1,62, getiri -4,9% (± 9,1), kapanışa göre fiyat farkı +1,5%
- F2: 107 seçim, isabet %56,1, ortalama oran 1,68, getiri -7,1% (± 15,8), kapanışa göre fiyat farkı +1,9%
- G1: 177 seçim, isabet %58,2, ortalama oran 1,59, getiri -8,6% (± 11,6), kapanışa göre fiyat farkı +0,2%
- I1: 473 seçim, isabet %63,4, ortalama oran 1,63, getiri +2,7% (± 7,1), kapanışa göre fiyat farkı +1,1%
- I2: 136 seçim, isabet %61,0, ortalama oran 1,68, getiri +1,9% (± 13,9), kapanışa göre fiyat farkı +2,9%
- N1: 159 seçim, isabet %64,8, ortalama oran 1,54, getiri +0,1% (± 11,7), kapanışa göre fiyat farkı +1,6%
- P1: 200 seçim, isabet %69,5, ortalama oran 1,57, getiri +8,5% (± 10,2), kapanışa göre fiyat farkı +0,8%
- SC0: 120 seçim, isabet %65,8, ortalama oran 1,57, getiri +2,5% (± 13,5), kapanışa göre fiyat farkı +0,8%
- SP1: 437 seçim, isabet %70,7, ortalama oran 1,61, getiri +12,6% (± 6,9), kapanışa göre fiyat farkı +1,9%
- SP2: 193 seçim, isabet %68,9, ortalama oran 1,67, getiri +14,3% (± 11,0), kapanışa göre fiyat farkı -0,1%
- T1: 240 seçim, isabet %71,7, ortalama oran 1,59, getiri +12,4% (± 9,1), kapanışa göre fiyat farkı +0,8%
