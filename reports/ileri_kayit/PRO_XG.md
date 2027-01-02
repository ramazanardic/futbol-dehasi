# Pro: xG katkısı

229 maç önü kontrol kaydı; 203 tamamlanan ortak maç.

Aynı Pro yapısı ve geçmiş skorlar; kontrolde yalnız geçmiş xG sütunları çıkarıldı. Arşivdeki HxG/AxG kullanılır; bu deney tek başına Understat etkisini ölçmez.
Tahminler maçtan en az 60 dakika önce ve birbirinden en fazla 5 dakika arayla dondurulur. Eski maçlara tahmin üretilmez; sonuçlar yalnız 90 dakika içindir.
Küçük örneklerde fark yön gösterir, üstünlük kanıtlamaz. Canlı seçimleri değiştirmez.

| Pazar | Maç | Doğru xG / kontrol | Log-loss xG / kontrol | Brier xG / kontrol |
|---|---:|---:|---:|---:|
| 1X2 | 203 | 105 / 106 | 1.00414 / 1.02067 | 0.60139 / 0.61470 |
| MS X | 203 | 148 / 148 | 0.59355 / 0.59986 | 0.40189 / 0.40608 |
| 1.5 Üst | 203 | 164 / 164 | 0.49502 / 0.50390 | 0.31467 / 0.32053 |
| 2.5 Üst | 203 | 120 / 119 | 0.68166 / 0.68544 | 0.48852 / 0.49208 |
| 3.5 Üst | 203 | 133 / 131 | 0.62586 / 0.62563 | 0.43682 / 0.43735 |
| 4.5 Üst | 203 | 164 / 164 | 0.47000 / 0.47334 | 0.30010 / 0.30302 |
| KG Var | 203 | 120 / 119 | 0.67669 / 0.67971 | 0.48359 / 0.48658 |
| Ev 1.5 Üst | 203 | 118 / 111 | 0.65457 / 0.66424 | 0.46220 / 0.47244 |
| Dep 1.5 Üst | 203 | 134 / 134 | 0.62071 / 0.63390 | 0.43167 / 0.44267 |
