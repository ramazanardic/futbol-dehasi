# Pro: xG katkısı

144 maç önü kontrol kaydı; 143 tamamlanan ortak maç.

Aynı Pro yapısı ve geçmiş skorlar; kontrolde yalnız geçmiş xG sütunları çıkarıldı. Arşivdeki HxG/AxG kullanılır; bu deney tek başına Understat etkisini ölçmez.
Tahminler maçtan en az 60 dakika önce ve birbirinden en fazla 5 dakika arayla dondurulur. Eski maçlara tahmin üretilmez; sonuçlar yalnız 90 dakika içindir.
Küçük örneklerde fark yön gösterir, üstünlük kanıtlamaz. Canlı seçimleri değiştirmez.

| Pazar | Maç | Doğru xG / kontrol | Log-loss xG / kontrol | Brier xG / kontrol |
|---|---:|---:|---:|---:|
| 1X2 | 143 | 68 / 70 | 1.03429 / 1.05392 | 0.62413 / 0.63933 |
| MS X | 143 | 101 / 101 | 0.62300 / 0.62989 | 0.42776 / 0.43243 |
| 1.5 Üst | 143 | 116 / 116 | 0.48950 / 0.49771 | 0.30998 / 0.31547 |
| 2.5 Üst | 143 | 85 / 86 | 0.68430 / 0.68771 | 0.49113 / 0.49435 |
| 3.5 Üst | 143 | 92 / 91 | 0.63162 / 0.63290 | 0.44241 / 0.44458 |
| 4.5 Üst | 143 | 113 / 113 | 0.49706 / 0.50006 | 0.32210 / 0.32463 |
| KG Var | 143 | 85 / 87 | 0.67315 / 0.67363 | 0.48008 / 0.48055 |
| Ev 1.5 Üst | 143 | 77 / 71 | 0.67862 / 0.69024 | 0.48443 / 0.49651 |
| Dep 1.5 Üst | 143 | 94 / 96 | 0.61343 / 0.62785 | 0.42541 / 0.43768 |
