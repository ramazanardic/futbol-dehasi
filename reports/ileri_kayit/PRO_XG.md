# Pro: xG katkısı

166 maç önü kontrol kaydı; 154 tamamlanan ortak maç.

Aynı Pro yapısı ve geçmiş skorlar; kontrolde yalnız geçmiş xG sütunları çıkarıldı. Arşivdeki HxG/AxG kullanılır; bu deney tek başına Understat etkisini ölçmez.
Tahminler maçtan en az 60 dakika önce ve birbirinden en fazla 5 dakika arayla dondurulur. Eski maçlara tahmin üretilmez; sonuçlar yalnız 90 dakika içindir.
Küçük örneklerde fark yön gösterir, üstünlük kanıtlamaz. Canlı seçimleri değiştirmez.

| Pazar | Maç | Doğru xG / kontrol | Log-loss xG / kontrol | Brier xG / kontrol |
|---|---:|---:|---:|---:|
| 1X2 | 154 | 74 / 76 | 1.02825 / 1.04761 | 0.61967 / 0.63491 |
| MS X | 154 | 108 / 108 | 0.62599 / 0.63291 | 0.43100 / 0.43576 |
| 1.5 Üst | 154 | 125 / 125 | 0.49097 / 0.50016 | 0.31108 / 0.31744 |
| 2.5 Üst | 154 | 90 / 91 | 0.68505 / 0.68812 | 0.49187 / 0.49477 |
| 3.5 Üst | 154 | 98 / 97 | 0.63792 / 0.63811 | 0.44832 / 0.44955 |
| 4.5 Üst | 154 | 123 / 123 | 0.48074 / 0.48393 | 0.30962 / 0.31230 |
| KG Var | 154 | 92 / 93 | 0.67383 / 0.67434 | 0.48076 / 0.48126 |
| Ev 1.5 Üst | 154 | 84 / 78 | 0.67347 / 0.68529 | 0.47979 / 0.49212 |
| Dep 1.5 Üst | 154 | 100 / 102 | 0.61661 / 0.62941 | 0.42849 / 0.43937 |
