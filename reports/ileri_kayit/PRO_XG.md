# Pro: xG katkısı

142 maç önü kontrol kaydı; 139 tamamlanan ortak maç.

Aynı Pro yapısı ve geçmiş skorlar; kontrolde yalnız geçmiş xG sütunları çıkarıldı. Arşivdeki HxG/AxG kullanılır; bu deney tek başına Understat etkisini ölçmez.
Tahminler maçtan en az 60 dakika önce ve birbirinden en fazla 5 dakika arayla dondurulur. Eski maçlara tahmin üretilmez; sonuçlar yalnız 90 dakika içindir.
Küçük örneklerde fark yön gösterir, üstünlük kanıtlamaz. Canlı seçimleri değiştirmez.

| Pazar | Maç | Doğru xG / kontrol | Log-loss xG / kontrol | Brier xG / kontrol |
|---|---:|---:|---:|---:|
| 1X2 | 139 | 67 / 69 | 1.03199 / 1.05329 | 0.62222 / 0.63851 |
| MS X | 139 | 98 / 98 | 0.62369 / 0.63051 | 0.42850 / 0.43314 |
| 1.5 Üst | 139 | 112 / 112 | 0.49619 / 0.50535 | 0.31590 / 0.32202 |
| 2.5 Üst | 139 | 83 / 85 | 0.68288 / 0.68605 | 0.48973 / 0.49270 |
| 3.5 Üst | 139 | 89 / 88 | 0.63169 / 0.63104 | 0.44268 / 0.44316 |
| 4.5 Üst | 139 | 110 / 110 | 0.49222 / 0.49364 | 0.31896 / 0.32063 |
| KG Var | 139 | 82 / 84 | 0.67433 / 0.67489 | 0.48125 / 0.48180 |
| Ev 1.5 Üst | 139 | 75 / 69 | 0.67944 / 0.69235 | 0.48505 / 0.49834 |
| Dep 1.5 Üst | 139 | 93 / 95 | 0.60741 / 0.62201 | 0.41963 / 0.43206 |
