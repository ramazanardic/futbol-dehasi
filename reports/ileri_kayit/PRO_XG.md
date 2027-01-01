# Pro: xG katkısı

201 maç önü kontrol kaydı; 180 tamamlanan ortak maç.

Aynı Pro yapısı ve geçmiş skorlar; kontrolde yalnız geçmiş xG sütunları çıkarıldı. Arşivdeki HxG/AxG kullanılır; bu deney tek başına Understat etkisini ölçmez.
Tahminler maçtan en az 60 dakika önce ve birbirinden en fazla 5 dakika arayla dondurulur. Eski maçlara tahmin üretilmez; sonuçlar yalnız 90 dakika içindir.
Küçük örneklerde fark yön gösterir, üstünlük kanıtlamaz. Canlı seçimleri değiştirmez.

| Pazar | Maç | Doğru xG / kontrol | Log-loss xG / kontrol | Brier xG / kontrol |
|---|---:|---:|---:|---:|
| 1X2 | 180 | 89 / 90 | 1.02049 / 1.04345 | 0.61369 / 0.63143 |
| MS X | 180 | 128 / 128 | 0.61465 / 0.62261 | 0.42080 / 0.42618 |
| 1.5 Üst | 180 | 145 / 145 | 0.49783 / 0.50791 | 0.31708 / 0.32378 |
| 2.5 Üst | 180 | 105 / 105 | 0.68376 / 0.68733 | 0.49057 / 0.49389 |
| 3.5 Üst | 180 | 117 / 115 | 0.63036 / 0.62782 | 0.44090 / 0.43951 |
| 4.5 Üst | 180 | 145 / 145 | 0.47709 / 0.47959 | 0.30473 / 0.30704 |
| KG Var | 180 | 106 / 107 | 0.67764 / 0.67897 | 0.48452 / 0.48584 |
| Ev 1.5 Üst | 180 | 101 / 95 | 0.66249 / 0.67539 | 0.46960 / 0.48297 |
| Dep 1.5 Üst | 180 | 119 / 119 | 0.62148 / 0.63655 | 0.43249 / 0.44557 |
