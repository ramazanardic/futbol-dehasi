# Pro: xG katkısı

201 maç önü kontrol kaydı; 179 tamamlanan ortak maç.

Aynı Pro yapısı ve geçmiş skorlar; kontrolde yalnız geçmiş xG sütunları çıkarıldı. Arşivdeki HxG/AxG kullanılır; bu deney tek başına Understat etkisini ölçmez.
Tahminler maçtan en az 60 dakika önce ve birbirinden en fazla 5 dakika arayla dondurulur. Eski maçlara tahmin üretilmez; sonuçlar yalnız 90 dakika içindir.
Küçük örneklerde fark yön gösterir, üstünlük kanıtlamaz. Canlı seçimleri değiştirmez.

| Pazar | Maç | Doğru xG / kontrol | Log-loss xG / kontrol | Brier xG / kontrol |
|---|---:|---:|---:|---:|
| 1X2 | 179 | 89 / 90 | 1.01960 / 1.04280 | 0.61303 / 0.63095 |
| MS X | 179 | 127 / 127 | 0.61633 / 0.62434 | 0.42234 / 0.42776 |
| 1.5 Üst | 179 | 144 / 144 | 0.49902 / 0.50918 | 0.31816 / 0.32492 |
| 2.5 Üst | 179 | 105 / 105 | 0.68356 / 0.68711 | 0.49037 / 0.49367 |
| 3.5 Üst | 179 | 116 / 114 | 0.63199 / 0.62940 | 0.44243 / 0.44102 |
| 4.5 Üst | 179 | 144 / 144 | 0.47895 / 0.48144 | 0.30623 / 0.30854 |
| KG Var | 179 | 106 / 107 | 0.67703 / 0.67833 | 0.48392 / 0.48520 |
| Ev 1.5 Üst | 179 | 101 / 95 | 0.66028 / 0.67339 | 0.46747 / 0.48103 |
| Dep 1.5 Üst | 179 | 118 / 118 | 0.62172 / 0.63689 | 0.43275 / 0.44593 |
