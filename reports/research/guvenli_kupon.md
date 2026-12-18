# Güvenli kupon: en güvenilir 5 seçim ne kadar tutuyor

Üretim: `python scripts/guvenli_kupon.py --tahmin <karne.npz>`. Kural: her maçtan motorun en yüksek olasılık verdiği tek seçim (Nesine'nin oynattığı tek pazarlar: MS, ÇŞ, İY, 2Y, alt/üst, KG, ev/dep gol, gol aralığı, MS + KG, MS + alt/üst, İY/MS), sonra günün maçları bu olasılığa göre sıralanır.

## Özet

- Nesine 1,05'in altında oran vermiyor; motor olasılığı yaklaşık %82-84'ü geçen seçim Nesine'de yok (ileri kayıtta listelenen en yüksek olasılık %82,0).
- Nesine'nin listelediği seçimlerde günün en güvenilir 5'i: tek tek %83,7 tuttu, 5'i birden 1393 günün %40,8'inde tuttu. Tahmini kupon oranı 1,29, tahmini kupon getirisi -47,2%.
- Nesine'nin oynatmadığı seçimler de serbest olsaydı (ör. 4.5 Alt, Dep 2.5 Alt %95'lik): tek tek %95,2, 5'i birden %79,9. %100'e yakın seçimler var ama Nesine bunları oynatmıyor.
- Motor bu dilimlerde iyi ayarlı: tahmin ile gerçek arasındaki fark 1 puanın altında. Yüksek güvenli seçimlerin tutmaması tekrarlayan bir hatadan değil, olasılığın kendisinden geliyor (B bölümü).

## A. Arşiv (sızıntısız, Nesine oranı tahmini)

50193 maç, 1754 gün (2020-07-01 – 2026-12-15), 22 lig. Nesine oranı ileri kayıttan öğrenilen eğriyle tahmin edildi: logit(1/oran) = 0,485 + 1,492 × logit(p) (3698 gözlem). Eğriye göre motor %70'e Nesine yaklaşık 1,17, %80'e 1,08 veriyor.

### Nesine oranı ≥ 1,05

- Günün ilk 1 seçimi: 1754 seçim, tek tek isabet %82,8 [%81,0, %84,5] (motor %84,0); ortalama Nesine oranı 1,05, tekli getiri -12,8%. Kupon: 1453/1754 gün hepsi tuttu (%82,8, motorun beklediği %84,0); kupon oranı medyan 1,05, kupon getirisi -12,8% ± 1
- Günün ilk 3 seçimi: 4869 seçim, tek tek isabet %83,1 [%82,0, %84,1] (motor %83,8); ortalama Nesine oranı 1,05, tekli getiri -12,5%. Kupon: 877/1515 gün hepsi tuttu (%57,9, motorun beklediği %59,1); kupon oranı medyan 1,16, kupon getirisi -32,5% ± 1
- Günün ilk 5 seçimi: 7717 seçim, tek tek isabet %83,7 [%82,8, %84,5] (motor %83,7); ortalama Nesine oranı 1,05, tekli getiri -11,9%. Kupon: 569/1393 gün hepsi tuttu (%40,8, motorun beklediği %41,5); kupon oranı medyan 1,29, kupon getirisi -47,2% ± 2
- En sık seçilen pazarlar: İY KG Yok 14909, Ev 2.5 Alt 5235, 4.5 Alt 4522, Ev 0.5 Üst 3960, 3.5 Alt 3714, Dep 2.5 Alt 3296

### Nesine oranı ≥ 1,10

- Günün ilk 1 seçimi: 1754 seçim, tek tek isabet %77,6 [%75,6, %79,5] (motor %76,9); ortalama Nesine oranı 1,10, tekli getiri -14,4%. Kupon: 1362/1754 gün hepsi tuttu (%77,6, motorun beklediği %76,9); kupon oranı medyan 1,10, kupon getirisi -14,4% ± 1
- Günün ilk 3 seçimi: 4869 seçim, tek tek isabet %77,8 [%76,6, %78,9] (motor %76,8); ortalama Nesine oranı 1,10, tekli getiri -14,2%. Kupon: 714/1515 gün hepsi tuttu (%47,1, motorun beklediği %45,4); kupon oranı medyan 1,34, kupon getirisi -36,8% ± 2
- Günün ilk 5 seçimi: 7717 seçim, tek tek isabet %77,8 [%76,8, %78,7] (motor %76,7); ortalama Nesine oranı 1,10, tekli getiri -14,1%. Kupon: 379/1393 gün hepsi tuttu (%27,2, motorun beklediği %26,8); kupon oranı medyan 1,62, kupon getirisi -55,5% ± 2
- En sık seçilen pazarlar: 2Y KG Yok 6730, ÇŞ 12 4617, 1.5 Üst 4539, 3.5 Alt 4318, İY ÇŞ 1X 4019, Ev 0.5 Üst 3523

### Nesine oranı ≥ 1,20

- Günün ilk 1 seçimi: 1754 seçim, tek tek isabet %67,5 [%65,3, %69,7] (motor %67,7); ortalama Nesine oranı 1,20, tekli getiri -18,7%. Kupon: 1184/1754 gün hepsi tuttu (%67,5, motorun beklediği %67,7); kupon oranı medyan 1,20, kupon getirisi -18,7% ± 1
- Günün ilk 3 seçimi: 4869 seçim, tek tek isabet %68,2 [%66,9, %69,5] (motor %67,6); ortalama Nesine oranı 1,21, tekli getiri -17,8%. Kupon: 483/1515 gün hepsi tuttu (%31,9, motorun beklediği %31,0); kupon oranı medyan 1,74, kupon getirisi -44,3% ± 2
- Günün ilk 5 seçimi: 7717 seçim, tek tek isabet %68,2 [%67,1, %69,2] (motor %67,5); ortalama Nesine oranı 1,21, tekli getiri -17,8%. Kupon: 211/1393 gün hepsi tuttu (%15,2, motorun beklediği %14,1); kupon oranı medyan 2,52, kupon getirisi -61,5% ± 2
- En sık seçilen pazarlar: İY 1.5 Alt 7601, İY 0.5 Üst 6745, İY ÇŞ X2 3652, Dep 0.5 Üst 3641, 3.5 Alt 3594, 1.5 Üst 2995

### Nesine oranı ≥ 1,30

- Günün ilk 1 seçimi: 1754 seçim, tek tek isabet %59,9 [%57,6, %62,2] (motor %61,5); ortalama Nesine oranı 1,31, tekli getiri -21,7%. Kupon: 1051/1754 gün hepsi tuttu (%59,9, motorun beklediği %61,5); kupon oranı medyan 1,30, kupon getirisi -21,7% ± 2
- Günün ilk 3 seçimi: 4869 seçim, tek tek isabet %61,7 [%60,3, %63,0] (motor %61,3); ortalama Nesine oranı 1,31, tekli getiri -19,3%. Kupon: 364/1515 gün hepsi tuttu (%24,0, motorun beklediği %23,2); kupon oranı medyan 2,22, kupon getirisi -46,3% ± 2
- Günün ilk 5 seçimi: 7717 seçim, tek tek isabet %61,1 [%60,0, %62,2] (motor %61,2); ortalama Nesine oranı 1,31, tekli getiri -19,8%. Kupon: 129/1393 gün hepsi tuttu (%9,3, motorun beklediği %8,7); kupon oranı medyan 3,79, kupon getirisi -64,4% ± 3
- En sık seçilen pazarlar: İY ÇŞ 12 13502, Ev 1.5 Alt 4355, 2.5 Alt 3875, ÇŞ X2 2839, Dep 0.5 Üst 2765, İY ÇŞ X2 2606

### Nesine oranı ≥ 1,50

- Günün ilk 1 seçimi: 1754 seçim, tek tek isabet %50,9 [%48,6, %53,2] (motor %53,1); ortalama Nesine oranı 1,51, tekli getiri -23,1%. Kupon: 893/1754 gün hepsi tuttu (%50,9, motorun beklediği %53,1); kupon oranı medyan 1,50, kupon getirisi -23,1% ± 2
- Günün ilk 3 seçimi: 4869 seçim, tek tek isabet %52,2 [%50,8, %53,6] (motor %53,0); ortalama Nesine oranı 1,52, tekli getiri -20,9%. Kupon: 232/1515 gün hepsi tuttu (%15,3, motorun beklediği %15,0); kupon oranı medyan 3,42, kupon getirisi -47,0% ± 3
- Günün ilk 5 seçimi: 7717 seçim, tek tek isabet %52,4 [%51,3, %53,5] (motor %52,8); ortalama Nesine oranı 1,52, tekli getiri -20,4%. Kupon: 62/1393 gün hepsi tuttu (%4,5, motorun beklediği %4,2); kupon oranı medyan 7,82, kupon getirisi -64,5% ± 4
- En sık seçilen pazarlar: KG Var 7285, KG Yok 5612, 2.5 Üst 4721, 2.5 Alt 4562, İY ÇŞ 12 3574, Ev 1.5 Alt 2307

### Olasılık dilimleri (Nesine'nin listelediği tüm seçimler)

- %50–%55: 121076 seçim, motor %52,5, gerçek %52,4 [%52,1, %52,7]
- %55–%60: 122635 seçim, motor %57,5, gerçek %57,6 [%57,4, %57,9]
- %60–%65: 116823 seçim, motor %62,5, gerçek %62,7 [%62,4, %62,9]
- %65–%70: 144420 seçim, motor %67,6, gerçek %67,8 [%67,6, %68,1]
- %70–%75: 181726 seçim, motor %72,5, gerçek %72,5 [%72,3, %72,7]
- %75–%80: 154752 seçim, motor %77,4, gerçek %77,6 [%77,4, %77,8]
- %80–%85: 107677 seçim, motor %82,1, gerçek %82,0 [%81,8, %82,2]

## B. Tutmayan yüksek güvenli seçimler

Nesine ≥ 1,05 kuralıyla seçilen 50193 seçim. Her sezon yalnız önceki sezonlarla kurulan lojistik model motor olasılığına ek özellikler ekliyor; log-loss farkı eksi ise özellik isabeti daha iyi açıklıyor. Hata payı gün gruplu.

- pazar türü: log-loss farkı 0,00026 ± 0,00016; günlük ilk 5 isabeti %83,7 -> %83,3, 5'i birden %41,9 -> %41,1
- lig: log-loss farkı 0,00079 ± 0,00017; günlük ilk 5 isabeti %83,7 -> %83,1, 5'i birden %41,9 -> %40,5
- oran hareketi ve Bet365 farkı: log-loss farkı -0,00016 ± 0,00015; günlük ilk 5 isabeti %83,7 -> %83,9, 5'i birden %41,9 -> %42,9
- favori gücü: log-loss farkı 0,00006 ± 0,00003; günlük ilk 5 isabeti %83,7 -> %83,6, 5'i birden %41,9 -> %41,1
- hepsi: log-loss farkı 0,00100 ± 0,00026; günlük ilk 5 isabeti %83,7 -> %83,2, 5'i birden %41,9 -> %40,6

Pazar dağılımı, tutmayanlar: İY KG Yok %30,4, L Alt %16,6, Ev L Alt %10,3, Dep L Alt %8,7, Ev L Üst %8,2, İY L Alt %4,9
Pazar dağılımı, tümü: İY KG Yok %29,7, L Alt %16,4, Ev L Alt %10,9, Dep L Alt %8,4, Ev L Üst %8,1, İY L Alt %5,1

Sonuç: lig ve pazar türü eklemek tahmini kötüleştiriyor (ezberleme). Pinnacle kapanış hareketi küçük ve anlamsız bir iyileşme veriyor; canlı motor zaten maç önüne en yakın fiyatı kullanıyor. Tutmayanların dağılımı seçilen pazarların dağılımıyla aynı: belirli bir pazarda ya da ligde tekrar eden hata yok.

## C. İleri kayıt (gerçek Nesine oranı)

Sonuçlu maç: 569. Örnek küçük; yön için.

Nesine'nin her seçimdeki beklenen değeri (motor olasılığı × Nesine oranı − 1): 13551 seçimde ortalama -24,6%; artı olan seçim payı %0,0, -%10'dan iyi olan payı %0,2. Olasılığa göre:

- %0–%5: 2135 seçim, oran medyan 30,00, isabet %2,1, beklenen -41,1%, gerçek getiri -43,9%
- %5–%10: 1468 seçim, oran medyan 10,40, isabet %6,5, beklenen -28,0%, gerçek getiri -33,7%
- %10–%20: 2215 seçim, oran medyan 5,05, isabet %16,2, beklenen -24,5%, gerçek getiri -17,7%
- %20–%30: 2389 seçim, oran medyan 3,17, isabet %24,9, beklenen -21,1%, gerçek getiri -20,6%
- %30–%40: 1646 seçim, oran medyan 2,28, isabet %33,7, beklenen -20,2%, gerçek getiri -22,6%
- %40–%50: 1515 seçim, oran medyan 1,82, isabet %43,8, beklenen -18,9%, gerçek getiri -20,6%
- %50–%60: 1050 seçim, oran medyan 1,49, isabet %54,9, beklenen -18,2%, gerçek getiri -18,0%
- %60–%70: 636 seçim, oran medyan 1,29, isabet %66,5, beklenen -17,2%, gerçek getiri -14,7%
- %70–%80: 490 seçim, oran medyan 1,11, isabet %75,5, beklenen -16,8%, gerçek getiri -15,7%

Nesine her pazarda adil fiyatın yaklaşık %80'ini ödüyor; favorilerde kayıp biraz daha az (-%17), uzun oranlarda çok daha fazla. Seçim kuralı ne olursa olsun tek seçimin beklenen getirisi eksi, n maçlık kuponda yaklaşık 1 − 0,82^n kadar kayıp birikir.

- Nesine ≥ 1,05, günün ilk 5'i: 35 seçim, tek tek isabet %74,3 [%57,9, %85,8] (motor %78,8); ortalama Nesine oranı 1,07, tekli getiri -20,7%. Kupon: 1/7 gün hepsi tuttu (%14,3, motorun beklediği %30,5); kupon oranı medyan 1,38, kupon getirisi -81,2% ± 19
- Nesine ≥ 1,10, günün ilk 5'i: 35 seçim, tek tek isabet %77,1 [%61,0, %87,9] (motor %76,3); ortalama Nesine oranı 1,11, tekli getiri -13,9%. Kupon: 2/7 gün hepsi tuttu (%28,6, motorun beklediği %25,9); kupon oranı medyan 1,68, kupon getirisi -52,7% ± 31
- Nesine ≥ 1,20, günün ilk 5'i: 35 seçim, tek tek isabet %71,4 [%54,9, %83,7] (motor %70,0); ortalama Nesine oranı 1,21, tekli getiri -13,4%. Kupon: 0/7 gün hepsi tuttu (%0,0, motorun beklediği %16,8); kupon oranı medyan 2,64, kupon getirisi -100,0% ± 0
- Nesine ≥ 1,30, günün ilk 5'i: 35 seçim, tek tek isabet %68,6 [%52,0, %81,5] (motor %64,5); ortalama Nesine oranı 1,32, tekli getiri -9,4%. Kupon: 1/7 gün hepsi tuttu (%14,3, motorun beklediği %11,2); kupon oranı medyan 4,07, kupon getirisi -45,3% ± 55
- Nesine ≥ 1,50, günün ilk 5'i: 35 seçim, tek tek isabet %57,1 [%40,9, %72,0] (motor %56,2); ortalama Nesine oranı 1,53, tekli getiri -12,3%. Kupon: 1/7 gün hepsi tuttu (%14,3, motorun beklediği %5,6); kupon oranı medyan 8,38, kupon getirisi +31,1% ± 131

Gün gün (Nesine ≥ 1,05):

- 2026-12-11: 3/5 tuttu, kupon oranı 1,63, kupon yattı (MS 1 1,05 ✓; MS 1 1,07 ✗; 2.5 Üst 1,11 ✓; MS 2 1,14 ✗; 2.5 Üst 1,15 ✓)
- 2026-12-12: 4/5 tuttu, kupon oranı 1,47, kupon yattı (MS 1 1,06 ✓; 2.5 Üst 1,08 ✓; MS 1 1,08 ✓; MS 1 1,07 ✓; 2.5 Üst 1,11 ✗)
- 2026-12-13: 3/5 tuttu, kupon oranı 1,34, kupon yattı (2.5 Üst 1,05 ✓; 2.5 Üst 1,07 ✗; 2.5 Üst 1,07 ✓; MS 1 1,05 ✗; 2.5 Üst 1,06 ✓)
- 2026-12-14: 4/5 tuttu, kupon oranı 1,38, kupon yattı (1.5 Üst 1,05 ✓; Ev 0.5 Üst 1,06 ✓; Hnd(+1) 1 1,05 ✓; Dep 2.5 Alt 1,09 ✓; Dep 0.5 Üst 1,08 ✗)
- 2026-12-15: 3/5 tuttu, kupon oranı 1,31, kupon yattı (Ev 0.5 Üst 1,05 ✗; İY 0.5 Üst 1,08 ✓; 3.5 Alt 1,05 ✓; 4.5 Alt 1,05 ✓; Dep 0.5 Üst 1,05 ✗)
- 2026-12-16: 4/5 tuttu, kupon oranı 1,38, kupon yattı (2.5 Üst 1,05 ✓; İY KG Yok 1,07 ✓; Ev 0.5 Üst 1,07 ✓; 2.5 Üst 1,08 ✗; İY KG Yok 1,06 ✓)
- 2026-12-17: 5/5 tuttu, kupon oranı 1,31, kupon tuttu (İY 0.5 Üst 1,05 ✓; 1.5 Üst 1,05 ✓; İY KG Yok 1,07 ✓; 4.5 Alt 1,06 ✓; İY KG Yok 1,05 ✓)
