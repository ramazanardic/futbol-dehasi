# Pro: xG katkısı

142 maç önü kontrol kaydı; 137 tamamlanan ortak maç.

Aynı Pro yapısı ve geçmiş skorlar; kontrolde yalnız geçmiş xG sütunları çıkarıldı. Arşivdeki HxG/AxG kullanılır; bu deney tek başına Understat etkisini ölçmez.
Tahminler maçtan en az 60 dakika önce ve birbirinden en fazla 5 dakika arayla dondurulur. Eski maçlara tahmin üretilmez; sonuçlar yalnız 90 dakika içindir.
Küçük örneklerde fark yön gösterir, üstünlük kanıtlamaz. Canlı seçimleri değiştirmez.

| Pazar | Maç | Doğru xG / kontrol | Log-loss xG / kontrol | Brier xG / kontrol |
|---|---:|---:|---:|---:|
| 1X2 | 137 | 66 / 67 | 1.03564 / 1.05830 | 0.62485 / 0.64217 |
| MS X | 137 | 96 / 96 | 0.62867 / 0.63549 | 0.43298 / 0.43760 |
| 1.5 Üst | 137 | 110 / 110 | 0.49964 / 0.50867 | 0.31898 / 0.32498 |
| 2.5 Üst | 137 | 82 / 83 | 0.68301 / 0.68679 | 0.48985 / 0.49344 |
| 3.5 Üst | 137 | 87 / 86 | 0.63538 / 0.63511 | 0.44623 / 0.44703 |
| 4.5 Üst | 137 | 108 / 108 | 0.49693 / 0.49860 | 0.32290 / 0.32470 |
| KG Var | 137 | 82 / 84 | 0.67257 / 0.67349 | 0.47950 / 0.48040 |
| Ev 1.5 Üst | 137 | 74 / 68 | 0.67840 / 0.69176 | 0.48401 / 0.49776 |
| Dep 1.5 Üst | 137 | 91 / 93 | 0.61017 / 0.62591 | 0.42227 / 0.43574 |
