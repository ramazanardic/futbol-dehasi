# Pro: xG katkısı

166 maç önü kontrol kaydı; 165 tamamlanan ortak maç.

Aynı Pro yapısı ve geçmiş skorlar; kontrolde yalnız geçmiş xG sütunları çıkarıldı. Arşivdeki HxG/AxG kullanılır; bu deney tek başına Understat etkisini ölçmez.
Tahminler maçtan en az 60 dakika önce ve birbirinden en fazla 5 dakika arayla dondurulur. Eski maçlara tahmin üretilmez; sonuçlar yalnız 90 dakika içindir.
Küçük örneklerde fark yön gösterir, üstünlük kanıtlamaz. Canlı seçimleri değiştirmez.

| Pazar | Maç | Doğru xG / kontrol | Log-loss xG / kontrol | Brier xG / kontrol |
|---|---:|---:|---:|---:|
| 1X2 | 165 | 80 / 81 | 1.03136 / 1.05173 | 0.62167 / 0.63761 |
| MS X | 165 | 116 / 116 | 0.62352 / 0.63081 | 0.42890 / 0.43396 |
| 1.5 Üst | 165 | 132 / 132 | 0.50371 / 0.51205 | 0.32263 / 0.32845 |
| 2.5 Üst | 165 | 96 / 97 | 0.68382 / 0.68637 | 0.49066 / 0.49305 |
| 3.5 Üst | 165 | 106 / 105 | 0.63534 / 0.63382 | 0.44564 / 0.44522 |
| 4.5 Üst | 165 | 131 / 131 | 0.49251 / 0.49316 | 0.31809 / 0.31909 |
| KG Var | 165 | 98 / 99 | 0.67489 / 0.67489 | 0.48181 / 0.48180 |
| Ev 1.5 Üst | 165 | 90 / 84 | 0.67316 / 0.68533 | 0.47960 / 0.49225 |
| Dep 1.5 Üst | 165 | 106 / 108 | 0.62388 / 0.63632 | 0.43487 / 0.44552 |
