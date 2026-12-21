# Pro: xG katkısı

87 maç önü kontrol kaydı; 81 tamamlanan ortak maç.

Aynı Pro yapısı ve geçmiş skorlar; kontrolde yalnız geçmiş xG sütunları çıkarıldı. Arşivdeki HxG/AxG kullanılır; bu deney tek başına Understat etkisini ölçmez.
Tahminler maçtan en az 60 dakika önce ve birbirinden en fazla 5 dakika arayla dondurulur. Eski maçlara tahmin üretilmez; sonuçlar yalnız 90 dakika içindir.
Küçük örneklerde fark yön gösterir, üstünlük kanıtlamaz. Canlı seçimleri değiştirmez.

| Pazar | Maç | Doğru xG / kontrol | Log-loss xG / kontrol | Brier xG / kontrol |
|---|---:|---:|---:|---:|
| 1X2 | 81 | 43 / 44 | 1.01516 / 1.04212 | 0.60823 / 0.62858 |
| MS X | 81 | 57 / 57 | 0.62780 / 0.63715 | 0.43131 / 0.43746 |
| 1.5 Üst | 81 | 65 / 65 | 0.49363 / 0.50521 | 0.31478 / 0.32196 |
| 2.5 Üst | 81 | 50 / 52 | 0.67423 / 0.68274 | 0.48118 / 0.48949 |
| 3.5 Üst | 81 | 51 / 51 | 0.62943 / 0.63355 | 0.44139 / 0.44642 |
| 4.5 Üst | 81 | 61 / 61 | 0.54444 / 0.54847 | 0.36452 / 0.36801 |
| KG Var | 81 | 48 / 49 | 0.67043 / 0.67352 | 0.47741 / 0.48045 |
| Ev 1.5 Üst | 81 | 42 / 37 | 0.67756 / 0.70138 | 0.48449 / 0.50733 |
| Dep 1.5 Üst | 81 | 57 / 59 | 0.58186 / 0.59702 | 0.39575 / 0.40875 |
