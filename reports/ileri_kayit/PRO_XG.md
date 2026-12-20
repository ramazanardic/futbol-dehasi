# Pro: xG katkısı

81 maç önü kontrol kaydı; 61 tamamlanan ortak maç.

Aynı Pro yapısı ve geçmiş skorlar; kontrolde yalnız geçmiş xG sütunları çıkarıldı. Arşivdeki HxG/AxG kullanılır; bu deney tek başına Understat etkisini ölçmez.
Tahminler maçtan en az 60 dakika önce ve birbirinden en fazla 5 dakika arayla dondurulur. Eski maçlara tahmin üretilmez; sonuçlar yalnız 90 dakika içindir.
Küçük örneklerde fark yön gösterir, üstünlük kanıtlamaz. Canlı seçimleri değiştirmez.

| Pazar | Maç | Doğru xG / kontrol | Log-loss xG / kontrol | Brier xG / kontrol |
|---|---:|---:|---:|---:|
| 1X2 | 61 | 33 / 34 | 1.02308 / 1.04260 | 0.61469 / 0.62945 |
| MS X | 61 | 43 / 43 | 0.62910 / 0.63494 | 0.43201 / 0.43580 |
| 1.5 Üst | 61 | 51 / 51 | 0.45097 / 0.46469 | 0.27706 / 0.28640 |
| 2.5 Üst | 61 | 37 / 40 | 0.67673 / 0.68235 | 0.48365 / 0.48914 |
| 3.5 Üst | 61 | 37 / 37 | 0.65170 / 0.65420 | 0.46209 / 0.46535 |
| 4.5 Üst | 61 | 45 / 45 | 0.57318 / 0.57932 | 0.38726 / 0.39117 |
| KG Var | 61 | 39 / 39 | 0.66219 / 0.66751 | 0.46920 / 0.47448 |
| Ev 1.5 Üst | 61 | 29 / 25 | 0.69704 / 0.72645 | 0.50300 / 0.53064 |
| Dep 1.5 Üst | 61 | 43 / 45 | 0.57688 / 0.58226 | 0.39179 / 0.39608 |
