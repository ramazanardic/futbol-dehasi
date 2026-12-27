# Pro: xG katkısı

142 maç önü kontrol kaydı; 142 tamamlanan ortak maç.

Aynı Pro yapısı ve geçmiş skorlar; kontrolde yalnız geçmiş xG sütunları çıkarıldı. Arşivdeki HxG/AxG kullanılır; bu deney tek başına Understat etkisini ölçmez.
Tahminler maçtan en az 60 dakika önce ve birbirinden en fazla 5 dakika arayla dondurulur. Eski maçlara tahmin üretilmez; sonuçlar yalnız 90 dakika içindir.
Küçük örneklerde fark yön gösterir, üstünlük kanıtlamaz. Canlı seçimleri değiştirmez.

| Pazar | Maç | Doğru xG / kontrol | Log-loss xG / kontrol | Brier xG / kontrol |
|---|---:|---:|---:|---:|
| 1X2 | 142 | 67 / 69 | 1.03690 / 1.05745 | 0.62604 / 0.64193 |
| MS X | 142 | 100 / 100 | 0.62546 / 0.63264 | 0.42996 / 0.43483 |
| 1.5 Üst | 142 | 115 / 115 | 0.49097 / 0.49955 | 0.31132 / 0.31707 |
| 2.5 Üst | 142 | 85 / 86 | 0.68398 / 0.68677 | 0.49080 / 0.49342 |
| 3.5 Üst | 142 | 91 / 90 | 0.63360 / 0.63434 | 0.44429 / 0.44600 |
| 4.5 Üst | 142 | 112 / 112 | 0.49947 / 0.50212 | 0.32407 / 0.32642 |
| KG Var | 142 | 85 / 87 | 0.67245 / 0.67268 | 0.47938 / 0.47960 |
| Ev 1.5 Üst | 142 | 76 / 70 | 0.68096 / 0.69270 | 0.48664 / 0.49883 |
| Dep 1.5 Üst | 142 | 94 / 95 | 0.61284 / 0.62828 | 0.42486 / 0.43813 |
