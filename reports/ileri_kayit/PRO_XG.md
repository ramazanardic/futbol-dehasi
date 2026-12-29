# Pro: xG katkısı

166 maç önü kontrol kaydı; 145 tamamlanan ortak maç.

Aynı Pro yapısı ve geçmiş skorlar; kontrolde yalnız geçmiş xG sütunları çıkarıldı. Arşivdeki HxG/AxG kullanılır; bu deney tek başına Understat etkisini ölçmez.
Tahminler maçtan en az 60 dakika önce ve birbirinden en fazla 5 dakika arayla dondurulur. Eski maçlara tahmin üretilmez; sonuçlar yalnız 90 dakika içindir.
Küçük örneklerde fark yön gösterir, üstünlük kanıtlamaz. Canlı seçimleri değiştirmez.

| Pazar | Maç | Doğru xG / kontrol | Log-loss xG / kontrol | Brier xG / kontrol |
|---|---:|---:|---:|---:|
| 1X2 | 145 | 69 / 71 | 1.03112 / 1.05061 | 0.62178 / 0.63701 |
| MS X | 145 | 102 / 102 | 0.62475 / 0.63172 | 0.42965 / 0.43442 |
| 1.5 Üst | 145 | 118 / 118 | 0.48645 / 0.49430 | 0.30726 / 0.31251 |
| 2.5 Üst | 145 | 86 / 87 | 0.68379 / 0.68672 | 0.49062 / 0.49338 |
| 3.5 Üst | 145 | 92 / 91 | 0.63937 / 0.63969 | 0.44963 / 0.45092 |
| 4.5 Üst | 145 | 115 / 115 | 0.49255 / 0.49589 | 0.31836 / 0.32110 |
| KG Var | 145 | 87 / 89 | 0.67297 / 0.67330 | 0.47990 / 0.48021 |
| Ev 1.5 Üst | 145 | 78 / 72 | 0.67963 / 0.69189 | 0.48542 / 0.49800 |
| Dep 1.5 Üst | 145 | 95 / 97 | 0.61219 / 0.62566 | 0.42461 / 0.43592 |
