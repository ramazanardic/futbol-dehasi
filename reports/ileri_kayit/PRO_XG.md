# Pro: xG katkısı

89 maç önü kontrol kaydı; 88 tamamlanan ortak maç.

Aynı Pro yapısı ve geçmiş skorlar; kontrolde yalnız geçmiş xG sütunları çıkarıldı. Arşivdeki HxG/AxG kullanılır; bu deney tek başına Understat etkisini ölçmez.
Tahminler maçtan en az 60 dakika önce ve birbirinden en fazla 5 dakika arayla dondurulur. Eski maçlara tahmin üretilmez; sonuçlar yalnız 90 dakika içindir.
Küçük örneklerde fark yön gösterir, üstünlük kanıtlamaz. Canlı seçimleri değiştirmez.

| Pazar | Maç | Doğru xG / kontrol | Log-loss xG / kontrol | Brier xG / kontrol |
|---|---:|---:|---:|---:|
| 1X2 | 88 | 47 / 48 | 0.99808 / 1.02633 | 0.59626 / 0.61779 |
| MS X | 88 | 63 / 63 | 0.60906 / 0.61711 | 0.41538 / 0.42071 |
| 1.5 Üst | 88 | 72 / 72 | 0.47277 / 0.48353 | 0.29668 / 0.30352 |
| 2.5 Üst | 88 | 55 / 58 | 0.67326 / 0.68161 | 0.48018 / 0.48829 |
| 3.5 Üst | 88 | 54 / 53 | 0.64264 / 0.64490 | 0.45384 / 0.45710 |
| 4.5 Üst | 88 | 65 / 65 | 0.56516 / 0.56629 | 0.38198 / 0.38323 |
| KG Var | 88 | 54 / 55 | 0.66937 / 0.67311 | 0.47631 / 0.47996 |
| Ev 1.5 Üst | 88 | 45 / 39 | 0.69801 / 0.72186 | 0.50122 / 0.52488 |
| Dep 1.5 Üst | 88 | 61 / 63 | 0.58765 / 0.60082 | 0.40118 / 0.41244 |
