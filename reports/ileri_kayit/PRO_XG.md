# Pro: xG katkısı

128 maç önü kontrol kaydı; 123 tamamlanan ortak maç.

Aynı Pro yapısı ve geçmiş skorlar; kontrolde yalnız geçmiş xG sütunları çıkarıldı. Arşivdeki HxG/AxG kullanılır; bu deney tek başına Understat etkisini ölçmez.
Tahminler maçtan en az 60 dakika önce ve birbirinden en fazla 5 dakika arayla dondurulur. Eski maçlara tahmin üretilmez; sonuçlar yalnız 90 dakika içindir.
Küçük örneklerde fark yön gösterir, üstünlük kanıtlamaz. Canlı seçimleri değiştirmez.

| Pazar | Maç | Doğru xG / kontrol | Log-loss xG / kontrol | Brier xG / kontrol |
|---|---:|---:|---:|---:|
| 1X2 | 123 | 59 / 61 | 1.03937 / 1.06503 | 0.62790 / 0.64722 |
| MS X | 123 | 86 / 86 | 0.63379 / 0.64220 | 0.43698 / 0.44271 |
| 1.5 Üst | 123 | 100 / 100 | 0.48537 / 0.49374 | 0.30666 / 0.31215 |
| 2.5 Üst | 123 | 74 / 75 | 0.68178 / 0.68695 | 0.48863 / 0.49365 |
| 3.5 Üst | 123 | 78 / 77 | 0.63544 / 0.63804 | 0.44634 / 0.44947 |
| 4.5 Üst | 123 | 95 / 95 | 0.52463 / 0.52521 | 0.34502 / 0.34585 |
| KG Var | 123 | 73 / 76 | 0.67352 / 0.67431 | 0.48044 / 0.48120 |
| Ev 1.5 Üst | 123 | 65 / 59 | 0.68517 / 0.70025 | 0.49010 / 0.50559 |
| Dep 1.5 Üst | 123 | 80 / 82 | 0.61732 / 0.63379 | 0.42920 / 0.44340 |
