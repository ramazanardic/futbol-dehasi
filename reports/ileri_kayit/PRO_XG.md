# Pro: xG katkısı

81 maç önü kontrol kaydı; 74 tamamlanan ortak maç.

Aynı Pro yapısı ve geçmiş skorlar; kontrolde yalnız geçmiş xG sütunları çıkarıldı. Arşivdeki HxG/AxG kullanılır; bu deney tek başına Understat etkisini ölçmez.
Tahminler maçtan en az 60 dakika önce ve birbirinden en fazla 5 dakika arayla dondurulur. Eski maçlara tahmin üretilmez; sonuçlar yalnız 90 dakika içindir.
Küçük örneklerde fark yön gösterir, üstünlük kanıtlamaz. Canlı seçimleri değiştirmez.

| Pazar | Maç | Doğru xG / kontrol | Log-loss xG / kontrol | Brier xG / kontrol |
|---|---:|---:|---:|---:|
| 1X2 | 74 | 41 / 42 | 1.00306 / 1.02910 | 0.60001 / 0.61999 |
| MS X | 74 | 53 / 53 | 0.61671 / 0.62573 | 0.42088 / 0.42681 |
| 1.5 Üst | 74 | 60 / 60 | 0.48549 / 0.50079 | 0.30705 / 0.31695 |
| 2.5 Üst | 74 | 44 / 46 | 0.67738 / 0.68558 | 0.48432 / 0.49233 |
| 3.5 Üst | 74 | 46 / 46 | 0.63701 / 0.64291 | 0.44821 / 0.45464 |
| 4.5 Üst | 74 | 55 / 55 | 0.55898 / 0.56776 | 0.37648 / 0.38253 |
| KG Var | 74 | 43 / 43 | 0.67372 / 0.67889 | 0.48068 / 0.48578 |
| Ev 1.5 Üst | 74 | 40 / 35 | 0.67197 / 0.69457 | 0.47894 / 0.50052 |
| Dep 1.5 Üst | 74 | 52 / 53 | 0.59173 / 0.61161 | 0.40464 / 0.42113 |
