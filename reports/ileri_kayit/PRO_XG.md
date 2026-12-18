# Pro: xG katkısı

4 maç önü kontrol kaydı; 3 tamamlanan ortak maç.

Aynı Pro yapısı ve geçmiş skorlar; kontrolde yalnız geçmiş xG sütunları çıkarıldı. Arşivdeki HxG/AxG kullanılır; bu deney tek başına Understat etkisini ölçmez.
Tahminler maçtan en az 60 dakika önce ve birbirinden en fazla 5 dakika arayla dondurulur. Eski maçlara tahmin üretilmez; sonuçlar yalnız 90 dakika içindir.
Küçük örneklerde fark yön gösterir, üstünlük kanıtlamaz. Canlı seçimleri değiştirmez.

| Pazar | Maç | Doğru xG / kontrol | Log-loss xG / kontrol | Brier xG / kontrol |
|---|---:|---:|---:|---:|
| 1X2 | 3 | 2 / 2 | 0.99734 / 0.98272 | 0.59097 / 0.58175 |
| MS X | 3 | 2 / 2 | 0.64836 / 0.65008 | 0.45459 / 0.45606 |
| 1.5 Üst | 3 | 2 / 2 | 0.64378 / 0.63711 | 0.45294 / 0.44852 |
| 2.5 Üst | 3 | 1 / 1 | 0.68132 / 0.66501 | 0.48904 / 0.47296 |
| 3.5 Üst | 3 | 2 / 2 | 0.54175 / 0.52261 | 0.35571 / 0.33817 |
| 4.5 Üst | 3 | 2 / 2 | 0.55994 / 0.53796 | 0.39436 / 0.37901 |
| KG Var | 3 | 1 / 1 | 0.70582 / 0.69547 | 0.51322 / 0.50303 |
| Ev 1.5 Üst | 3 | 1 / 1 | 0.63447 / 0.64576 | 0.44325 / 0.45547 |
| Dep 1.5 Üst | 3 | 3 / 3 | 0.57010 / 0.55632 | 0.38046 / 0.36693 |
