# Güvenli kupon: en güvenilir 5 seçim ne kadar tutuyor

Üretim: `python scripts/guvenli_kupon.py --tahmin <karne.npz>`. Kural: her maçtan motorun en yüksek olasılık verdiği tek seçim (Nesine'nin oynattığı tek pazarlar: MS, ÇŞ, İY, 2Y, alt/üst, KG, ev/dep gol, gol aralığı, MS + KG, MS + alt/üst, İY/MS), sonra günün maçları bu olasılığa göre sıralanır.

## Özet

- Nesine 1,05'in altında oran vermiyor; motor olasılığı yaklaşık %82-84'ü geçen seçim Nesine'de yok (ileri kayıtta listelenen en yüksek olasılık %82,0).
- Nesine'nin listelediği seçimlerde günün en güvenilir 5'i: tek tek %83,9 tuttu, 5'i birden 1397 günün %40,8'inde tuttu. Tahmini kupon oranı 1,29, tahmini kupon getirisi -47,3%.
- Nesine'nin oynatmadığı seçimler de serbest olsaydı (ör. 4.5 Alt, Dep 2.5 Alt %95'lik): tek tek %95,2, 5'i birden %79,9. %100'e yakın seçimler var ama Nesine bunları oynatmıyor.
- Motor bu dilimlerde iyi ayarlı: tahmin ile gerçek arasındaki fark 1 puanın altında. Yüksek güvenli seçimlerin tutmaması tekrarlayan bir hatadan değil, olasılığın kendisinden geliyor (B bölümü).

## A. Arşiv (sızıntısız, Nesine oranı tahmini)

50373 maç, 1760 gün (2020-07-01 – 2026-12-21), 22 lig. Nesine oranı ileri kayıttan öğrenilen eğriyle tahmin edildi: logit(1/oran) = 0,485 + 1,511 × logit(p) (11827 gözlem). Eğriye göre motor %70'e Nesine yaklaşık 1,17, %80'e 1,08 veriyor.

### Nesine oranı ≥ 1,05

- Günün ilk 1 seçimi: 1760 seçim, tek tek isabet %83,3 [%81,5, %85,0] (motor %83,7); ortalama Nesine oranı 1,05, tekli getiri -12,4%. Kupon: 1466/1760 gün hepsi tuttu (%83,3, motorun beklediği %83,7); kupon oranı medyan 1,05, kupon getirisi -12,4% ± 2
- Günün ilk 3 seçimi: 4883 seçim, tek tek isabet %84,0 [%82,9, %85,0] (motor %83,6); ortalama Nesine oranı 1,05, tekli getiri -11,6%. Kupon: 912/1519 gün hepsi tuttu (%60,0, motorun beklediği %58,6); kupon oranı medyan 1,16, kupon getirisi -30,1% ± 3
- Günün ilk 5 seçimi: 7739 seçim, tek tek isabet %83,9 [%83,1, %84,7] (motor %83,5); ortalama Nesine oranı 1,05, tekli getiri -11,6%. Kupon: 570/1397 gün hepsi tuttu (%40,8, motorun beklediği %40,9); kupon oranı medyan 1,29, kupon getirisi -47,3% ± 3
- En sık seçilen pazarlar: İY KG Yok 14757, Ev 2.5 Alt 4946, 4.5 Alt 4254, 3.5 Alt 4176, Ev 0.5 Üst 3897, Dep 2.5 Alt 3148

### Nesine oranı ≥ 1,10

- Günün ilk 1 seçimi: 1760 seçim, tek tek isabet %78,0 [%76,0, %79,9] (motor %76,7); ortalama Nesine oranı 1,10, tekli getiri -14,0%. Kupon: 1373/1760 gün hepsi tuttu (%78,0, motorun beklediği %76,7); kupon oranı medyan 1,10, kupon getirisi -14,0% ± 2
- Günün ilk 3 seçimi: 4883 seçim, tek tek isabet %77,7 [%76,5, %78,8] (motor %76,6); ortalama Nesine oranı 1,10, tekli getiri -14,3%. Kupon: 695/1519 gün hepsi tuttu (%45,8, motorun beklediği %45,0); kupon oranı medyan 1,34, kupon getirisi -38,7% ± 3
- Günün ilk 5 seçimi: 7739 seçim, tek tek isabet %77,1 [%76,2, %78,0] (motor %76,5); ortalama Nesine oranı 1,10, tekli getiri -14,8%. Kupon: 385/1397 gün hepsi tuttu (%27,6, motorun beklediği %26,3); kupon oranı medyan 1,62, kupon getirisi -55,0% ± 4
- En sık seçilen pazarlar: 2Y KG Yok 6705, ÇŞ 12 4918, 1.5 Üst 4389, İY ÇŞ 1X 4129, 3.5 Alt 4076, İY 0.5 Üst 3497

### Nesine oranı ≥ 1,20

- Günün ilk 1 seçimi: 1760 seçim, tek tek isabet %68,5 [%66,3, %70,6] (motor %67,5); ortalama Nesine oranı 1,20, tekli getiri -17,5%. Kupon: 1205/1760 gün hepsi tuttu (%68,5, motorun beklediği %67,5); kupon oranı medyan 1,20, kupon getirisi -17,5% ± 3
- Günün ilk 3 seçimi: 4883 seçim, tek tek isabet %67,3 [%66,0, %68,6] (motor %67,4); ortalama Nesine oranı 1,21, tekli getiri -18,9%. Kupon: 463/1519 gün hepsi tuttu (%30,5, motorun beklediği %30,8); kupon oranı medyan 1,74, kupon getirisi -46,8% ± 4
- Günün ilk 5 seçimi: 7739 seçim, tek tek isabet %67,2 [%66,1, %68,2] (motor %67,3); ortalama Nesine oranı 1,21, tekli getiri -18,9%. Kupon: 184/1397 gün hepsi tuttu (%13,2, motorun beklediği %13,9); kupon oranı medyan 2,52, kupon getirisi -66,5% ± 5
- En sık seçilen pazarlar: İY 1.5 Alt 7528, İY 0.5 Üst 6617, Dep 0.5 Üst 3858, İY ÇŞ X2 3769, 3.5 Alt 3514, 1.5 Üst 2838

### Nesine oranı ≥ 1,30

- Günün ilk 1 seçimi: 1760 seçim, tek tek isabet %58,9 [%56,6, %61,2] (motor %61,3); ortalama Nesine oranı 1,31, tekli getiri -23,0%. Kupon: 1037/1760 gün hepsi tuttu (%58,9, motorun beklediği %61,3); kupon oranı medyan 1,30, kupon getirisi -23,0% ± 3
- Günün ilk 3 seçimi: 4883 seçim, tek tek isabet %61,4 [%60,0, %62,8] (motor %61,2); ortalama Nesine oranı 1,31, tekli getiri -19,6%. Kupon: 366/1519 gün hepsi tuttu (%24,1, motorun beklediği %23,0); kupon oranı medyan 2,22, kupon getirisi -46,1% ± 5
- Günün ilk 5 seçimi: 7739 seçim, tek tek isabet %61,6 [%60,5, %62,7] (motor %61,1); ortalama Nesine oranı 1,31, tekli getiri -19,1%. Kupon: 136/1397 gün hepsi tuttu (%9,7, motorun beklediği %8,6); kupon oranı medyan 3,80, kupon getirisi -62,5% ± 6
- En sık seçilen pazarlar: İY ÇŞ 12 13777, Ev 1.5 Alt 4315, 2.5 Alt 3992, ÇŞ X2 2830, Dep 0.5 Üst 2696, İY ÇŞ X2 2517

### Nesine oranı ≥ 1,50

- Günün ilk 1 seçimi: 1760 seçim, tek tek isabet %52,6 [%50,2, %54,9] (motor %53,1); ortalama Nesine oranı 1,51, tekli getiri -20,6%. Kupon: 925/1760 gün hepsi tuttu (%52,6, motorun beklediği %53,1); kupon oranı medyan 1,50, kupon getirisi -20,6% ± 4
- Günün ilk 3 seçimi: 4883 seçim, tek tek isabet %52,8 [%51,3, %54,1] (motor %53,0); ortalama Nesine oranı 1,52, tekli getiri -20,1%. Kupon: 245/1519 gün hepsi tuttu (%16,1, motorun beklediği %14,9); kupon oranı medyan 3,42, kupon getirisi -44,2% ± 6
- Günün ilk 5 seçimi: 7739 seçim, tek tek isabet %52,3 [%51,1, %53,4] (motor %52,8); ortalama Nesine oranı 1,52, tekli getiri -20,6%. Kupon: 67/1397 gün hepsi tuttu (%4,8, motorun beklediği %4,2); kupon oranı medyan 7,82, kupon getirisi -61,9% ± 9
- En sık seçilen pazarlar: KG Var 7306, KG Yok 5646, 2.5 Üst 4742, 2.5 Alt 4566, İY ÇŞ 12 3526, Ev 1.5 Alt 2304

### Olasılık dilimleri (Nesine'nin listelediği tüm seçimler)

- %50–%55: 121484 seçim, motor %52,5, gerçek %52,4 [%52,1, %52,7]
- %55–%60: 123077 seçim, motor %57,5, gerçek %57,7 [%57,4, %57,9]
- %60–%65: 117345 seçim, motor %62,5, gerçek %62,6 [%62,4, %62,9]
- %65–%70: 144939 seçim, motor %67,6, gerçek %67,8 [%67,6, %68,1]
- %70–%75: 182369 seçim, motor %72,5, gerçek %72,5 [%72,3, %72,7]
- %75–%80: 155372 seçim, motor %77,4, gerçek %77,6 [%77,4, %77,8]
- %80–%85: 102287 seçim, motor %82,0, gerçek %82,0 [%81,7, %82,2]

## B. Tutmayan yüksek güvenli seçimler

Nesine ≥ 1,05 kuralıyla seçilen 50373 seçim. Her sezon yalnız önceki sezonlarla kurulan lojistik model motor olasılığına ek özellikler ekliyor; log-loss farkı eksi ise özellik isabeti daha iyi açıklıyor. Hata payı gün gruplu.

- pazar türü: log-loss farkı 0,00042 ± 0,00035; günlük ilk 5 isabeti %83,9 -> %83,6, 5'i birden %40,8 -> %40,8
- lig: log-loss farkı 0,00083 ± 0,00035; günlük ilk 5 isabeti %83,9 -> %83,0, 5'i birden %40,8 -> %39,1
- oran hareketi ve Bet365 farkı: log-loss farkı -0,00020 ± 0,00035; günlük ilk 5 isabeti %83,9 -> %83,8, 5'i birden %40,8 -> %41,4
- favori gücü: log-loss farkı 0,00005 ± 0,00006; günlük ilk 5 isabeti %83,9 -> %83,5, 5'i birden %40,8 -> %40,4
- hepsi: log-loss farkı 0,00102 ± 0,00057; günlük ilk 5 isabeti %83,9 -> %83,2, 5'i birden %40,8 -> %40,2

Pazar dağılımı, tutmayanlar: İY KG Yok %29,9, L Alt %16,9, Ev L Alt %9,7, Dep L Alt %8,6, Ev L Üst %8,1, İY ÇŞ 1X %4,6
Pazar dağılımı, tümü: İY KG Yok %29,3, L Alt %16,7, Ev L Alt %10,3, Dep L Alt %8,1, Ev L Üst %7,9, İY L Alt %4,7

Sonuç: lig ve pazar türü eklemek tahmini kötüleştiriyor (ezberleme). Pinnacle kapanış hareketi küçük ve anlamsız bir iyileşme veriyor; canlı motor zaten maç önüne en yakın fiyatı kullanıyor. Tutmayanların dağılımı seçilen pazarların dağılımıyla aynı: belirli bir pazarda ya da ligde tekrar eden hata yok.

## C. İleri kayıt (gerçek Nesine oranı)

Sonuçlu maç: 1049. Örnek küçük; yön için.

Nesine'nin her seçimdeki beklenen değeri (motor olasılığı × Nesine oranı − 1): 47399 seçimde ortalama -25,7%; artı olan seçim payı %0,0, -%10'dan iyi olan payı %0,1. Olasılığa göre:

- %0–%5: 8389 seçim, oran medyan 34,00, isabet %2,0, beklenen -43,6%, gerçek getiri -49,9%
- %5–%10: 5517 seçim, oran medyan 9,86, isabet %7,2, beklenen -28,5%, gerçek getiri -29,0%
- %10–%20: 7700 seçim, oran medyan 5,08, isabet %15,4, beklenen -24,4%, gerçek getiri -21,6%
- %20–%30: 8482 seçim, oran medyan 3,17, isabet %24,9, beklenen -21,3%, gerçek getiri -20,8%
- %30–%40: 5484 seçim, oran medyan 2,31, isabet %34,2, beklenen -20,2%, gerçek getiri -21,4%
- %40–%50: 4595 seçim, oran medyan 1,81, isabet %44,5, beklenen -18,9%, gerçek getiri -19,6%
- %50–%60: 2911 seçim, oran medyan 1,49, isabet %54,3, beklenen -18,4%, gerçek getiri -19,0%
- %60–%70: 2287 seçim, oran medyan 1,28, isabet %65,0, beklenen -17,3%, gerçek getiri -17,1%
- %70–%80: 1984 seçim, oran medyan 1,11, isabet %75,7, beklenen -16,7%, gerçek getiri -15,5%
- %80–%90: 50 seçim, oran medyan 1,05, isabet %76,0, beklenen -14,9%, gerçek getiri -19,8%

Nesine her pazarda adil fiyatın yaklaşık %80'ini ödüyor; favorilerde kayıp biraz daha az (-%17), uzun oranlarda çok daha fazla. Seçim kuralı ne olursa olsun tek seçimin beklenen getirisi eksi, n maçlık kuponda yaklaşık 1 − 0,82^n kadar kayıp birikir.

- Nesine ≥ 1,05, günün ilk 5'i: 66 seçim, tek tek isabet %66,7 [%54,7, %76,8] (motor %79,1); ortalama Nesine oranı 1,07, tekli getiri -29,1%. Kupon: 1/13 gün hepsi tuttu (%7,7, motorun beklediği %31,5); kupon oranı medyan 1,34, kupon getirisi -89,9% ± 20
- Nesine ≥ 1,10, günün ilk 5'i: 66 seçim, tek tek isabet %77,3 [%65,8, %85,7] (motor %76,5); ortalama Nesine oranı 1,11, tekli getiri -14,1%. Kupon: 4/13 gün hepsi tuttu (%30,8, motorun beklediği %26,6); kupon oranı medyan 1,65, kupon getirisi -49,3% ± 43
- Nesine ≥ 1,20, günün ilk 5'i: 66 seçim, tek tek isabet %69,7 [%57,8, %79,5] (motor %70,1); ortalama Nesine oranı 1,21, tekli getiri -15,4%. Kupon: 1/13 gün hepsi tuttu (%7,7, motorun beklediği %17,1); kupon oranı medyan 2,64, kupon getirisi -80,5% ± 38
- Nesine ≥ 1,30, günün ilk 5'i: 66 seçim, tek tek isabet %65,1 [%53,1, %75,5] (motor %64,8); ortalama Nesine oranı 1,32, tekli getiri -14,3%. Kupon: 2/13 gün hepsi tuttu (%15,4, motorun beklediği %11,5); kupon oranı medyan 3,97, kupon getirisi -41,1% ± 78
- Nesine ≥ 1,50, günün ilk 5'i: 66 seçim, tek tek isabet %48,5 [%36,9, %60,3] (motor %56,2); ortalama Nesine oranı 1,53, tekli getiri -25,8%. Kupon: 1/13 gün hepsi tuttu (%7,7, motorun beklediği %5,7); kupon oranı medyan 8,22, kupon getirisi -29,4% ± 138

Gün gün (Nesine ≥ 1,05):

- 2026-12-11: 3/5 tuttu, kupon oranı 1,63, kupon yattı (MS 1 1,05 ✓; MS 1 1,07 ✗; 2.5 Üst 1,11 ✓; MS 2 1,14 ✗; 2.5 Üst 1,15 ✓)
- 2026-12-12: 4/5 tuttu, kupon oranı 1,47, kupon yattı (MS 1 1,06 ✓; 2.5 Üst 1,08 ✓; MS 1 1,08 ✓; MS 1 1,07 ✓; 2.5 Üst 1,11 ✗)
- 2026-12-13: 3/5 tuttu, kupon oranı 1,34, kupon yattı (2.5 Üst 1,05 ✓; 2.5 Üst 1,07 ✗; 2.5 Üst 1,07 ✓; MS 1 1,05 ✗; 2.5 Üst 1,06 ✓)
- 2026-12-14: 4/5 tuttu, kupon oranı 1,38, kupon yattı (1.5 Üst 1,05 ✓; Ev 0.5 Üst 1,06 ✓; Hnd(+1) 1 1,05 ✓; Dep 2.5 Alt 1,09 ✓; Dep 0.5 Üst 1,08 ✗)
- 2026-12-15: 3/5 tuttu, kupon oranı 1,31, kupon yattı (Ev 0.5 Üst 1,05 ✗; İY 0.5 Üst 1,08 ✓; 3.5 Alt 1,05 ✓; 4.5 Alt 1,05 ✓; Dep 0.5 Üst 1,05 ✗)
- 2026-12-16: 4/5 tuttu, kupon oranı 1,38, kupon yattı (2.5 Üst 1,05 ✓; İY KG Yok 1,07 ✓; Ev 0.5 Üst 1,07 ✓; 2.5 Üst 1,08 ✗; İY KG Yok 1,06 ✓)
- 2026-12-17: 5/5 tuttu, kupon oranı 1,31, kupon tuttu (İY 0.5 Üst 1,05 ✓; 1.5 Üst 1,05 ✓; İY KG Yok 1,07 ✓; 4.5 Alt 1,06 ✓; İY KG Yok 1,05 ✓)
- 2026-12-18: 4/5 tuttu, kupon oranı 1,34, kupon yattı (İY 0.5 Üst 1,05 ✓; Ev 2.5 Alt 1,05 ✗; İY 0.5 Üst 1,05 ✓; Hnd(+1) 1 1,06 ✓; 3.5 Alt 1,09 ✓)
- 2026-12-19: 4/5 tuttu, kupon oranı 1,35, kupon yattı (4.5 Alt 1,05 ✓; MS 1 1,10 ✗; Ev 0.5 Üst 1,06 ✓; Ev 2.5 Alt 1,05 ✓; Ev 2.5 Alt 1,05 ✓)
- 2026-12-20: 1/5 tuttu, kupon oranı 1,29, kupon yattı (2.5 Üst 1,05 ✗; 4.5 Alt 1,05 ✓; İY 0.5 Üst 1,05 ✗; 4.5 Alt 1,05 ✗; Ev 2.5 Alt 1,06 ✗)
- 2026-12-21: 2/5 tuttu, kupon oranı 1,31, kupon yattı (İY KG Yok 1,05 ✗; İY 0.5 Üst 1,07 ✓; MS 2 1,05 ✗; 1.5 Üst 1,05 ✓; İY KG Yok 1,06 ✗)
- 2026-12-22: 4/5 tuttu, kupon oranı 1,35, kupon yattı (MS 2 1,05 ✓; Dep 0.5 Üst 1,09 ✓; İY 2.5 Alt 1,07 ✓; İY KG Yok 1,05 ✗; 2.5 Üst 1,05 ✓)
- 2026-12-23: 3/5 tuttu, kupon oranı 1,31, kupon yattı (MS 1 1,07 ✓; İY KG Yok 1,05 ✗; 3.5 Alt 1,06 ✓; İY KG Yok 1,05 ✓; Ev 0.5 Üst 1,05 ✗)
- 2026-12-24: 0/1 tuttu, kupon oranı 1,31, kupon yattı (İY 0.5 Üst 1,31 ✗)
