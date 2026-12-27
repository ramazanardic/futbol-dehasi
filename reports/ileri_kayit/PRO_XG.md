# Pro: xG katkısı

142 maç önü kontrol kaydı; 141 tamamlanan ortak maç.

Aynı Pro yapısı ve geçmiş skorlar; kontrolde yalnız geçmiş xG sütunları çıkarıldı. Arşivdeki HxG/AxG kullanılır; bu deney tek başına Understat etkisini ölçmez.
Tahminler maçtan en az 60 dakika önce ve birbirinden en fazla 5 dakika arayla dondurulur. Eski maçlara tahmin üretilmez; sonuçlar yalnız 90 dakika içindir.
Küçük örneklerde fark yön gösterir, üstünlük kanıtlamaz. Canlı seçimleri değiştirmez.

| Pazar | Maç | Doğru xG / kontrol | Log-loss xG / kontrol | Brier xG / kontrol |
|---|---:|---:|---:|---:|
| 1X2 | 141 | 67 / 69 | 1.03350 / 1.05358 | 0.62340 / 0.63885 |
| MS X | 141 | 100 / 100 | 0.61915 / 0.62576 | 0.42437 / 0.42887 |
| 1.5 Üst | 141 | 114 / 114 | 0.49312 / 0.50187 | 0.31311 / 0.31896 |
| 2.5 Üst | 141 | 85 / 86 | 0.68244 / 0.68500 | 0.48929 / 0.49168 |
| 3.5 Üst | 141 | 90 / 89 | 0.63456 / 0.63504 | 0.44525 / 0.44672 |
| 4.5 Üst | 141 | 111 / 111 | 0.50118 / 0.50363 | 0.32564 / 0.32784 |
| KG Var | 141 | 84 / 86 | 0.67327 / 0.67348 | 0.48020 / 0.48040 |
| Ev 1.5 Üst | 141 | 75 / 69 | 0.68328 / 0.69532 | 0.48884 / 0.50129 |
| Dep 1.5 Üst | 141 | 94 / 95 | 0.61045 / 0.62527 | 0.42253 / 0.43523 |
