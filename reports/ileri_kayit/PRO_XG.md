# Pro: xG katkısı

179 maç önü kontrol kaydı; 176 tamamlanan ortak maç.

Aynı Pro yapısı ve geçmiş skorlar; kontrolde yalnız geçmiş xG sütunları çıkarıldı. Arşivdeki HxG/AxG kullanılır; bu deney tek başına Understat etkisini ölçmez.
Tahminler maçtan en az 60 dakika önce ve birbirinden en fazla 5 dakika arayla dondurulur. Eski maçlara tahmin üretilmez; sonuçlar yalnız 90 dakika içindir.
Küçük örneklerde fark yön gösterir, üstünlük kanıtlamaz. Canlı seçimleri değiştirmez.

| Pazar | Maç | Doğru xG / kontrol | Log-loss xG / kontrol | Brier xG / kontrol |
|---|---:|---:|---:|---:|
| 1X2 | 176 | 88 / 89 | 1.01886 / 1.04216 | 0.61252 / 0.63042 |
| MS X | 176 | 125 / 125 | 0.61557 / 0.62349 | 0.42164 / 0.42697 |
| 1.5 Üst | 176 | 141 / 141 | 0.50326 / 0.51353 | 0.32189 / 0.32869 |
| 2.5 Üst | 176 | 103 / 102 | 0.68463 / 0.68820 | 0.49143 / 0.49474 |
| 3.5 Üst | 176 | 115 / 113 | 0.62872 / 0.62594 | 0.43927 / 0.43780 |
| 4.5 Üst | 176 | 142 / 142 | 0.47457 / 0.47524 | 0.30275 / 0.30412 |
| KG Var | 176 | 104 / 105 | 0.67680 / 0.67750 | 0.48369 / 0.48439 |
| Ev 1.5 Üst | 176 | 99 / 93 | 0.66214 / 0.67565 | 0.46922 / 0.48310 |
| Dep 1.5 Üst | 176 | 116 / 117 | 0.61996 / 0.63467 | 0.43108 / 0.44381 |
