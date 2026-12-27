# Pro: xG katkısı

137 maç önü kontrol kaydı; 128 tamamlanan ortak maç.

Aynı Pro yapısı ve geçmiş skorlar; kontrolde yalnız geçmiş xG sütunları çıkarıldı. Arşivdeki HxG/AxG kullanılır; bu deney tek başına Understat etkisini ölçmez.
Tahminler maçtan en az 60 dakika önce ve birbirinden en fazla 5 dakika arayla dondurulur. Eski maçlara tahmin üretilmez; sonuçlar yalnız 90 dakika içindir.
Küçük örneklerde fark yön gösterir, üstünlük kanıtlamaz. Canlı seçimleri değiştirmez.

| Pazar | Maç | Doğru xG / kontrol | Log-loss xG / kontrol | Brier xG / kontrol |
|---|---:|---:|---:|---:|
| 1X2 | 128 | 62 / 63 | 1.03503 / 1.06113 | 0.62483 / 0.64458 |
| MS X | 128 | 89 / 89 | 0.63497 / 0.64264 | 0.43854 / 0.44373 |
| 1.5 Üst | 128 | 105 / 105 | 0.47683 / 0.48521 | 0.29902 / 0.30461 |
| 2.5 Üst | 128 | 79 / 78 | 0.67972 / 0.68404 | 0.48658 / 0.49077 |
| 3.5 Üst | 128 | 81 / 80 | 0.63605 / 0.63877 | 0.44690 / 0.45019 |
| 4.5 Üst | 128 | 99 / 99 | 0.52030 / 0.52094 | 0.34212 / 0.34305 |
| KG Var | 128 | 78 / 80 | 0.67097 / 0.67221 | 0.47790 / 0.47911 |
| Ev 1.5 Üst | 128 | 69 / 63 | 0.67951 / 0.69556 | 0.48484 / 0.50135 |
| Dep 1.5 Üst | 128 | 84 / 86 | 0.61209 / 0.62757 | 0.42412 / 0.43750 |
