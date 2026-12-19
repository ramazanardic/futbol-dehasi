# Pro: xG katkısı

50 maç önü kontrol kaydı; 43 tamamlanan ortak maç.

Aynı Pro yapısı ve geçmiş skorlar; kontrolde yalnız geçmiş xG sütunları çıkarıldı. Arşivdeki HxG/AxG kullanılır; bu deney tek başına Understat etkisini ölçmez.
Tahminler maçtan en az 60 dakika önce ve birbirinden en fazla 5 dakika arayla dondurulur. Eski maçlara tahmin üretilmez; sonuçlar yalnız 90 dakika içindir.
Küçük örneklerde fark yön gösterir, üstünlük kanıtlamaz. Canlı seçimleri değiştirmez.

| Pazar | Maç | Doğru xG / kontrol | Log-loss xG / kontrol | Brier xG / kontrol |
|---|---:|---:|---:|---:|
| 1X2 | 43 | 25 / 25 | 1.00697 / 1.01945 | 0.60228 / 0.61148 |
| MS X | 43 | 31 / 31 | 0.62391 / 0.63065 | 0.42497 / 0.42970 |
| 1.5 Üst | 43 | 36 / 36 | 0.45307 / 0.46319 | 0.27865 / 0.28585 |
| 2.5 Üst | 43 | 22 / 24 | 0.69446 / 0.70010 | 0.50130 / 0.50687 |
| 3.5 Üst | 43 | 27 / 27 | 0.64308 / 0.64481 | 0.45349 / 0.45592 |
| 4.5 Üst | 43 | 32 / 32 | 0.56839 / 0.58160 | 0.38224 / 0.38976 |
| KG Var | 43 | 29 / 28 | 0.65998 / 0.66332 | 0.46698 / 0.47029 |
| Ev 1.5 Üst | 43 | 16 / 13 | 0.74281 / 0.78108 | 0.54705 / 0.58223 |
| Dep 1.5 Üst | 43 | 35 / 36 | 0.52062 / 0.51122 | 0.33825 / 0.32928 |
