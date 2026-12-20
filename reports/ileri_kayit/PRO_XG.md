# Pro: xG katkısı

81 maç önü kontrol kaydı; 58 tamamlanan ortak maç.

Aynı Pro yapısı ve geçmiş skorlar; kontrolde yalnız geçmiş xG sütunları çıkarıldı. Arşivdeki HxG/AxG kullanılır; bu deney tek başına Understat etkisini ölçmez.
Tahminler maçtan en az 60 dakika önce ve birbirinden en fazla 5 dakika arayla dondurulur. Eski maçlara tahmin üretilmez; sonuçlar yalnız 90 dakika içindir.
Küçük örneklerde fark yön gösterir, üstünlük kanıtlamaz. Canlı seçimleri değiştirmez.

| Pazar | Maç | Doğru xG / kontrol | Log-loss xG / kontrol | Brier xG / kontrol |
|---|---:|---:|---:|---:|
| 1X2 | 58 | 31 / 32 | 1.03473 / 1.05312 | 0.62295 / 0.63670 |
| MS X | 58 | 41 / 41 | 0.63241 / 0.63843 | 0.43403 / 0.43782 |
| 1.5 Üst | 58 | 49 / 49 | 0.44523 / 0.45887 | 0.27105 / 0.28026 |
| 2.5 Üst | 58 | 34 / 37 | 0.68192 / 0.68727 | 0.48879 / 0.49400 |
| 3.5 Üst | 58 | 36 / 36 | 0.64888 / 0.65096 | 0.45907 / 0.46205 |
| 4.5 Üst | 58 | 44 / 44 | 0.55105 / 0.55722 | 0.36663 / 0.37065 |
| KG Var | 58 | 37 / 37 | 0.66442 / 0.66914 | 0.47140 / 0.47608 |
| Ev 1.5 Üst | 58 | 26 / 23 | 0.70470 / 0.73412 | 0.51046 / 0.53794 |
| Dep 1.5 Üst | 58 | 40 / 42 | 0.58690 / 0.59145 | 0.40131 / 0.40450 |
