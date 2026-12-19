# Pro: xG katkısı

50 maç önü kontrol kaydı; 39 tamamlanan ortak maç.

Aynı Pro yapısı ve geçmiş skorlar; kontrolde yalnız geçmiş xG sütunları çıkarıldı. Arşivdeki HxG/AxG kullanılır; bu deney tek başına Understat etkisini ölçmez.
Tahminler maçtan en az 60 dakika önce ve birbirinden en fazla 5 dakika arayla dondurulur. Eski maçlara tahmin üretilmez; sonuçlar yalnız 90 dakika içindir.
Küçük örneklerde fark yön gösterir, üstünlük kanıtlamaz. Canlı seçimleri değiştirmez.

| Pazar | Maç | Doğru xG / kontrol | Log-loss xG / kontrol | Brier xG / kontrol |
|---|---:|---:|---:|---:|
| 1X2 | 39 | 21 / 22 | 1.03030 / 1.04184 | 0.61894 / 0.62751 |
| MS X | 39 | 27 / 27 | 0.65462 / 0.66122 | 0.45278 / 0.45727 |
| 1.5 Üst | 39 | 32 / 32 | 0.47146 / 0.48033 | 0.29539 / 0.30146 |
| 2.5 Üst | 39 | 19 / 22 | 0.69751 / 0.70014 | 0.50435 / 0.50692 |
| 3.5 Üst | 39 | 25 / 25 | 0.63162 / 0.63267 | 0.44268 / 0.44441 |
| 4.5 Üst | 39 | 28 / 28 | 0.61136 / 0.62754 | 0.41737 / 0.42629 |
| KG Var | 39 | 25 / 25 | 0.66453 / 0.66537 | 0.47152 / 0.47235 |
| Ev 1.5 Üst | 39 | 14 / 11 | 0.75649 / 0.79443 | 0.55977 / 0.59418 |
| Dep 1.5 Üst | 39 | 31 / 32 | 0.51934 / 0.51041 | 0.33739 / 0.32871 |
