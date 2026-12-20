# Pro: xG katkısı

81 maç önü kontrol kaydı; 69 tamamlanan ortak maç.

Aynı Pro yapısı ve geçmiş skorlar; kontrolde yalnız geçmiş xG sütunları çıkarıldı. Arşivdeki HxG/AxG kullanılır; bu deney tek başına Understat etkisini ölçmez.
Tahminler maçtan en az 60 dakika önce ve birbirinden en fazla 5 dakika arayla dondurulur. Eski maçlara tahmin üretilmez; sonuçlar yalnız 90 dakika içindir.
Küçük örneklerde fark yön gösterir, üstünlük kanıtlamaz. Canlı seçimleri değiştirmez.

| Pazar | Maç | Doğru xG / kontrol | Log-loss xG / kontrol | Brier xG / kontrol |
|---|---:|---:|---:|---:|
| 1X2 | 69 | 38 / 39 | 1.00464 / 1.02608 | 0.60124 / 0.61792 |
| MS X | 69 | 49 / 49 | 0.62100 / 0.62915 | 0.42507 / 0.43037 |
| 1.5 Üst | 69 | 57 / 57 | 0.46757 / 0.48190 | 0.29097 / 0.30026 |
| 2.5 Üst | 69 | 42 / 44 | 0.67512 / 0.68261 | 0.48206 / 0.48938 |
| 3.5 Üst | 69 | 42 / 42 | 0.64793 / 0.65400 | 0.45847 / 0.46496 |
| 4.5 Üst | 69 | 50 / 50 | 0.58790 / 0.59676 | 0.40048 / 0.40647 |
| KG Var | 69 | 42 / 42 | 0.66904 / 0.67424 | 0.47601 / 0.48117 |
| Ev 1.5 Üst | 69 | 36 / 32 | 0.67578 / 0.70050 | 0.48257 / 0.50595 |
| Dep 1.5 Üst | 69 | 48 / 49 | 0.59316 / 0.60935 | 0.40623 / 0.41948 |
