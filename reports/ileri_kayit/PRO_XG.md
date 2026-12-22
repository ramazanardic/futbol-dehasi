# Pro: xG katkısı

89 maç önü kontrol kaydı; 87 tamamlanan ortak maç.

Aynı Pro yapısı ve geçmiş skorlar; kontrolde yalnız geçmiş xG sütunları çıkarıldı. Arşivdeki HxG/AxG kullanılır; bu deney tek başına Understat etkisini ölçmez.
Tahminler maçtan en az 60 dakika önce ve birbirinden en fazla 5 dakika arayla dondurulur. Eski maçlara tahmin üretilmez; sonuçlar yalnız 90 dakika içindir.
Küçük örneklerde fark yön gösterir, üstünlük kanıtlamaz. Canlı seçimleri değiştirmez.

| Pazar | Maç | Doğru xG / kontrol | Log-loss xG / kontrol | Brier xG / kontrol |
|---|---:|---:|---:|---:|
| 1X2 | 87 | 47 / 48 | 0.99545 / 1.02442 | 0.59449 / 0.61647 |
| MS X | 87 | 63 / 63 | 0.60195 / 0.61050 | 0.40867 / 0.41439 |
| 1.5 Üst | 87 | 71 / 71 | 0.47486 / 0.48539 | 0.29862 / 0.30527 |
| 2.5 Üst | 87 | 55 / 57 | 0.67298 / 0.68192 | 0.47990 / 0.48860 |
| 3.5 Üst | 87 | 53 / 52 | 0.64636 / 0.64908 | 0.45734 / 0.46097 |
| 4.5 Üst | 87 | 64 / 64 | 0.57020 / 0.57160 | 0.38605 / 0.38741 |
| KG Var | 87 | 53 / 54 | 0.66991 / 0.67335 | 0.47685 / 0.48019 |
| Ev 1.5 Üst | 87 | 44 / 38 | 0.70029 / 0.72571 | 0.50342 / 0.52855 |
| Dep 1.5 Üst | 87 | 60 / 62 | 0.58906 / 0.60184 | 0.40261 / 0.41349 |
