# Pro: xG katkısı

50 maç önü kontrol kaydı; 5 tamamlanan ortak maç.

Aynı Pro yapısı ve geçmiş skorlar; kontrolde yalnız geçmiş xG sütunları çıkarıldı. Arşivdeki HxG/AxG kullanılır; bu deney tek başına Understat etkisini ölçmez.
Tahminler maçtan en az 60 dakika önce ve birbirinden en fazla 5 dakika arayla dondurulur. Eski maçlara tahmin üretilmez; sonuçlar yalnız 90 dakika içindir.
Küçük örneklerde fark yön gösterir, üstünlük kanıtlamaz. Canlı seçimleri değiştirmez.

| Pazar | Maç | Doğru xG / kontrol | Log-loss xG / kontrol | Brier xG / kontrol |
|---|---:|---:|---:|---:|
| 1X2 | 5 | 4 / 4 | 0.82798 / 0.82252 | 0.47103 / 0.46902 |
| MS X | 5 | 4 / 4 | 0.50443 / 0.51218 | 0.32312 / 0.32908 |
| 1.5 Üst | 5 | 3 / 3 | 0.70112 / 0.67909 | 0.50632 / 0.48852 |
| 2.5 Üst | 5 | 2 / 3 | 0.67709 / 0.65088 | 0.48448 / 0.45850 |
| 3.5 Üst | 5 | 4 / 4 | 0.44500 / 0.42012 | 0.26737 / 0.24709 |
| 4.5 Üst | 5 | 4 / 4 | 0.38322 / 0.36225 | 0.24668 / 0.23468 |
| KG Var | 5 | 2 / 2 | 0.70288 / 0.68295 | 0.51006 / 0.49029 |
| Ev 1.5 Üst | 5 | 1 / 1 | 0.67977 / 0.68576 | 0.48775 / 0.49430 |
| Dep 1.5 Üst | 5 | 5 / 5 | 0.44016 / 0.42261 | 0.26893 / 0.25583 |
