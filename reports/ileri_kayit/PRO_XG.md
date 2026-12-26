# Pro: xG katkısı

128 maç önü kontrol kaydı; 93 tamamlanan ortak maç.

Aynı Pro yapısı ve geçmiş skorlar; kontrolde yalnız geçmiş xG sütunları çıkarıldı. Arşivdeki HxG/AxG kullanılır; bu deney tek başına Understat etkisini ölçmez.
Tahminler maçtan en az 60 dakika önce ve birbirinden en fazla 5 dakika arayla dondurulur. Eski maçlara tahmin üretilmez; sonuçlar yalnız 90 dakika içindir.
Küçük örneklerde fark yön gösterir, üstünlük kanıtlamaz. Canlı seçimleri değiştirmez.

| Pazar | Maç | Doğru xG / kontrol | Log-loss xG / kontrol | Brier xG / kontrol |
|---|---:|---:|---:|---:|
| 1X2 | 93 | 48 / 50 | 1.00727 / 1.03351 | 0.60255 / 0.62270 |
| MS X | 93 | 66 / 66 | 0.61856 / 0.62705 | 0.42358 / 0.42919 |
| 1.5 Üst | 93 | 76 / 76 | 0.47072 / 0.48186 | 0.29548 / 0.30279 |
| 2.5 Üst | 93 | 60 / 62 | 0.66795 / 0.67494 | 0.47494 / 0.48175 |
| 3.5 Üst | 93 | 57 / 56 | 0.64046 / 0.64272 | 0.45196 / 0.45522 |
| 4.5 Üst | 93 | 70 / 70 | 0.54595 / 0.54782 | 0.36554 / 0.36739 |
| KG Var | 93 | 57 / 58 | 0.66692 / 0.67011 | 0.47391 / 0.47701 |
| Ev 1.5 Üst | 93 | 48 / 42 | 0.69476 / 0.71787 | 0.49822 / 0.52106 |
| Dep 1.5 Üst | 93 | 64 / 66 | 0.59278 / 0.60584 | 0.40577 / 0.41695 |
