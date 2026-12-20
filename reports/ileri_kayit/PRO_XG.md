# Pro: xG katkısı

81 maç önü kontrol kaydı; 51 tamamlanan ortak maç.

Aynı Pro yapısı ve geçmiş skorlar; kontrolde yalnız geçmiş xG sütunları çıkarıldı. Arşivdeki HxG/AxG kullanılır; bu deney tek başına Understat etkisini ölçmez.
Tahminler maçtan en az 60 dakika önce ve birbirinden en fazla 5 dakika arayla dondurulur. Eski maçlara tahmin üretilmez; sonuçlar yalnız 90 dakika içindir.
Küçük örneklerde fark yön gösterir, üstünlük kanıtlamaz. Canlı seçimleri değiştirmez.

| Pazar | Maç | Doğru xG / kontrol | Log-loss xG / kontrol | Brier xG / kontrol |
|---|---:|---:|---:|---:|
| 1X2 | 51 | 26 / 27 | 1.04636 / 1.07167 | 0.63121 / 0.65000 |
| MS X | 51 | 36 / 36 | 0.63619 / 0.64359 | 0.43683 / 0.44159 |
| 1.5 Üst | 51 | 43 / 43 | 0.45311 / 0.46694 | 0.27709 / 0.28638 |
| 2.5 Üst | 51 | 29 / 31 | 0.68779 / 0.69302 | 0.49461 / 0.49969 |
| 3.5 Üst | 51 | 31 / 31 | 0.66258 / 0.66692 | 0.47199 / 0.47705 |
| 4.5 Üst | 51 | 38 / 38 | 0.57495 / 0.58797 | 0.38585 / 0.39413 |
| KG Var | 51 | 33 / 32 | 0.66565 / 0.67116 | 0.47261 / 0.47807 |
| Ev 1.5 Üst | 51 | 20 / 18 | 0.72883 / 0.76055 | 0.53368 / 0.56291 |
| Dep 1.5 Üst | 51 | 37 / 38 | 0.57680 / 0.58381 | 0.39174 / 0.39679 |
