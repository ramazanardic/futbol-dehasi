# Pro Motoru: xG'yi çıkarma deneyi

**Geçmiş deneme (canlı ileri kayıt değil).** Aynı Pro yapısı, aynı maçlar ve aynı geçmiş skorlar. Tek fark: kontrol kolunun geçmiş HxG/AxG alanları çıkarıldı. Her iki kolda piyasa oranları ve otomatik kalibrasyon kapalıydı. Arşiv alanları kullanıldı; Understat, oyuncu etkisi veya kapanış oranlarına üstünlük ayrı ayrı sınanmadı.

- Sabit arşiv: `ec3ecb0b40d37834769d98ae65b4189b172dda45`, `data/global_odds/latest/season_2627/{E0,D1,SP1,I1,F1}.csv`.
- Ölçüm: 19 Ekim–13 Aralık 2026, sekiz hafta. Her pazartesi yalnız önceki tarihlerdeki lig maçlarıyla model yeniden eğitildi. İki takım için de en az üç geçmiş tam xG çifti şarttı.
- 359 ortak maç: E0 80, D1 63, SP1 73, I1 80, F1 63. Geçmiş arşiv bugünkü hâliyle kullanıldı; kaynak satırlarının geçmişteki yayın zamanı bu denemede kanıtlanmadı.

| Pazar | xG log-loss | Kontrol log-loss | xG − kontrol | Doğru xG / kontrol |
|---|---:|---:|---:|---:|
| 1X2 | 0.99941 | 1.01698 | −0.01757 | 188 / 184 |
| MS X | 0.54116 | 0.54247 | −0.00131 | 274 / 274 |
| 1.5 Üst | 0.49112 | 0.49939 | −0.00827 | 290 / 287 |
| 2.5 Üst | 0.66136 | 0.67006 | −0.00870 | 213 / 214 |
| 3.5 Üst | 0.62424 | 0.64196 | −0.01772 | 236 / 234 |
| 4.5 Üst | 0.43174 | 0.44361 | −0.01187 | 296 / 293 |
| KG Var | 0.67931 | 0.68833 | −0.00902 | 199 / 190 |
| Ev 1.5 Üst | 0.66559 | 0.68503 | −0.01944 | 217 / 221 |
| Dep 1.5 Üst | 0.60613 | 0.61552 | −0.00939 | 233 / 239 |

Düşük log-loss daha iyi olasılık demektir; isabet sayısı aynı yönde gitmek zorunda değildir. MS X isabeti X/berabere değil sınıflandırmasıdır, tutan beraberlik seçimi sayısı değildir. Bu pazarlar birbirine bağlıdır ve sekiz haftalık tarama bağımsız doğrulama sayılmaz. xG mevcut Pro'da zaten vardı; bu sonuca dayanarak ağırlık değiştirilmedi. İleri kayıt: [PRO_XG.md](../ileri_kayit/PRO_XG.md).
