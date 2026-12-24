# Global en iyi oranla isabet ve kâr

Üretim: `python scripts/global_fiyat_karnesi.py`. Nesine dışarıda. Adil olasılık Pinnacle'ın maç öncesi fiyatından, oynanan oran aynı anda piyasadaki en yüksek oran (football-data). Kapanışa göre fiyat farkı artıysa alınan fiyat maç başlamadan önceki son adil fiyattan iyiydi. Oran ≥ 1,30. Eğitim 2020-01-01 – 2023-07-01, sonrası test (2026-01-15'e kadar). Pinnacle fiyatı olmayan maçlar dışarıda. ± değerleri %95 aralık; aynı günün seçimleri tek küme sayılır.

## Sonuç

- En iyi denge: olasılığı en az %55 olan ve en yüksek oranın Pinnacle'ın adil fiyatının üstünde olduğu seçimler. Testte 3444 seçim, isabet %63,7, ortalama oran 1,63, getiri +2,7% (± 2,7); eğitimde +2,1%.
- Aralık sıfırı içeriyor: kazanç kanıtlı değil, yalnız olası. Aynı kural Nesine'de işlemez: Nesine her seçimde adil fiyatın yaklaşık %80'ini ödüyor (`guvenli_kupon.md`).
- Bu fiyatlar onlarca bürodaki en yüksek oran; tek bir büroda her zaman bulunmaz ve kazanan hesaplar sınırlanabilir.

## Bütün seçimler (en yüksek oranla, kural yok)

- Eğitim: 129396 seçim, isabet %39,7, ortalama oran 3,02, getiri -2,0% (± 0,4), kapanışa göre fiyat farkı -1,7%
- Test: 90725 seçim, isabet %39,6, ortalama oran 3,00, getiri -3,1% (± 0,4), kapanışa göre fiyat farkı -2,8%

## En yüksek oran adil fiyatın üstündeyse

- Fark > %0, eğitim: 32508 seçim, isabet %43,8, ortalama oran 2,78, getiri +0,8% (± 1,4), kapanışa göre fiyat farkı +1,4%
- Fark > %0, test: 12602 seçim, isabet %43,3, ortalama oran 2,92, getiri +1,5% (± 2,3), kapanışa göre fiyat farkı +1,1%
- Fark > %1, eğitim: 18474 seçim, isabet %42,3, ortalama oran 3,00, getiri +1,6% (± 2,0), kapanışa göre fiyat farkı +2,1%
- Fark > %1, test: 6511 seçim, isabet %40,0, ortalama oran 3,31, getiri +2,2% (± 3,7), kapanışa göre fiyat farkı +1,9%
- Fark > %2, eğitim: 9941 seçim, isabet %39,7, ortalama oran 3,35, getiri +3,0% (± 3,0), kapanışa göre fiyat farkı +2,8%
- Fark > %2, test: 3376 seçim, isabet %35,1, ortalama oran 3,81, getiri -0,4% (± 5,4), kapanışa göre fiyat farkı +2,3%
- Fark > %3, eğitim: 5332 seçim, isabet %36,5, ortalama oran 3,81, getiri +3,7% (± 4,4), kapanışa göre fiyat farkı +3,4%
- Fark > %3, test: 1866 seçim, isabet %32,0, ortalama oran 4,34, getiri -0,6% (± 7,7), kapanışa göre fiyat farkı +3,0%

## Aynı kural, olasılık ≥ %55 (isabetli seçimler)

- Fark > %0, eğitim: 8994 seçim, isabet %62,5, ortalama oran 1,65, getiri +2,1% (± 1,7), kapanışa göre fiyat farkı +1,5%
- Fark > %0, test: 3444 seçim, isabet %63,7, ortalama oran 1,63, getiri +2,7% (± 2,7), kapanışa göre fiyat farkı +1,1%
- Fark > %1, eğitim: 4672 seçim, isabet %62,9, ortalama oran 1,66, getiri +3,4% (± 2,2), kapanışa göre fiyat farkı +2,3%
- Fark > %1, test: 1420 seçim, isabet %62,6, ortalama oran 1,64, getiri +1,4% (± 4,1), kapanışa göre fiyat farkı +1,9%
- Fark > %2, eğitim: 2086 seçim, isabet %62,1, ortalama oran 1,68, getiri +3,4% (± 3,4), kapanışa göre fiyat farkı +3,1%
- Fark > %2, test: 496 seçim, isabet %61,3, ortalama oran 1,66, getiri +0,9% (± 7,0), kapanışa göre fiyat farkı +2,6%
- Fark > %3, eğitim: 818 seçim, isabet %63,0, ortalama oran 1,70, getiri +6,4% (± 5,5), kapanışa göre fiyat farkı +4,1%
- Fark > %3, test: 200 seçim, isabet %61,5, ortalama oran 1,69, getiri +3,3% (± 11,5), kapanışa göre fiyat farkı +3,7%

## Test, fark > 0, olasılık dilimleri

- %0–%30: 3586 seçim, isabet %23,7, ortalama oran 4,90, getiri -0,8% (± 6,0), kapanışa göre fiyat farkı +1,2%
- %30–%45: 2699 seçim, isabet %35,8, ortalama oran 2,92, getiri +3,1% (± 5,2), kapanışa göre fiyat farkı +1,3%
- %45–%55: 2873 seçim, isabet %50,4, ortalama oran 2,02, getiri +1,4% (± 3,5), kapanışa göre fiyat farkı +0,8%
- %55–%65: 2352 seçim, isabet %59,8, ortalama oran 1,72, getiri +2,6% (± 3,6), kapanışa göre fiyat farkı +1,0%
- %65–%80: 1089 seçim, isabet %72,1, ortalama oran 1,43, getiri +3,0% (± 3,9), kapanışa göre fiyat farkı +1,2%

## Test, günün en olası ilk 5 seçimi

- Fark > %0: 2603 seçim, isabet %57,8, ortalama oran 1,97, getiri +0,7% (± 3,5), kapanışa göre fiyat farkı +1,0%
- Fark > %1: 2203 seçim, isabet %50,7, ortalama oran 2,36, getiri +0,5% (± 4,8), kapanışa göre fiyat farkı +1,7%
- Fark > %2: 1749 seçim, isabet %42,9, ortalama oran 2,94, getiri +0,1% (± 6,2), kapanışa göre fiyat farkı +2,1%
- Fark > %3: 1349 seçim, isabet %36,5, ortalama oran 3,72, getiri +2,1% (± 8,5), kapanışa göre fiyat farkı +2,8%

## Test, olasılık ≥ %55 ve fark > 0, yıllara göre

- 2023: 889 seçim, isabet %65,0, ortalama oran 1,63, getiri +5,0% (± 6,2), kapanışa göre fiyat farkı +1,3%
- 2024: 1607 seçim, isabet %63,5, ortalama oran 1,63, getiri +2,6% (± 3,7), kapanışa göre fiyat farkı +1,1%
- 2025: 929 seçim, isabet %62,9, ortalama oran 1,62, getiri +0,9% (± 5,1), kapanışa göre fiyat farkı +0,9%
- 2026: 19 seçim, isabet %57,9, ortalama oran 1,61, getiri -7,3% (± 44,0), kapanışa göre fiyat farkı -0,5%

## Test, olasılık ≥ %55 ve fark > 0, liglere göre (en az 100 seçim; örnek küçük, kural yazılmadı)

- B1: 124 seçim, isabet %64,5, ortalama oran 1,61, getiri +2,7% (± 14,0), kapanışa göre fiyat farkı +1,0%
- D1: 230 seçim, isabet %64,8, ortalama oran 1,59, getiri +2,4% (± 10,9), kapanışa göre fiyat farkı +0,4%
- E0: 305 seçim, isabet %64,3, ortalama oran 1,57, getiri -0,1% (± 9,3), kapanışa göre fiyat farkı +0,4%
- E1: 175 seçim, isabet %58,9, ortalama oran 1,66, getiri -3,2% (± 12,9), kapanışa göre fiyat farkı +1,0%
- E2: 135 seçim, isabet %55,6, ortalama oran 1,72, getiri -5,1% (± 13,3), kapanışa göre fiyat farkı +0,5%
- E3: 116 seçim, isabet %65,5, ortalama oran 1,71, getiri +11,1% (± 14,3), kapanışa göre fiyat farkı +0,7%
- EC: 114 seçim, isabet %58,8, ortalama oran 1,69, getiri -2,0% (± 14,2), kapanışa göre fiyat farkı +1,5%
- F1: 265 seçim, isabet %60,0, ortalama oran 1,63, getiri -3,7% (± 9,6), kapanışa göre fiyat farkı +1,5%
- G1: 125 seçim, isabet %57,6, ortalama oran 1,59, getiri -9,9% (± 14,1), kapanışa göre fiyat farkı +0,2%
- I1: 443 seçim, isabet %63,7, ortalama oran 1,64, getiri +3,7% (± 7,4), kapanışa göre fiyat farkı +1,1%
- N1: 120 seçim, isabet %62,5, ortalama oran 1,56, getiri -2,3% (± 13,8), kapanışa göre fiyat farkı +1,6%
- P1: 154 seçim, isabet %69,5, ortalama oran 1,58, getiri +10,0% (± 11,0), kapanışa göre fiyat farkı +0,8%
- SP1: 396 seçim, isabet %69,4, ortalama oran 1,62, getiri +11,4% (± 7,9), kapanışa göre fiyat farkı +1,9%
- SP2: 136 seçim, isabet %67,7, ortalama oran 1,67, getiri +12,6% (± 13,0), kapanışa göre fiyat farkı -0,1%
- T1: 191 seçim, isabet %71,7, ortalama oran 1,59, getiri +12,5% (± 10,5), kapanışa göre fiyat farkı +0,8%
