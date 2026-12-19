# Pro: xG katkısı

50 maç önü kontrol kaydı; 14 tamamlanan ortak maç.

Aynı Pro yapısı ve geçmiş skorlar; kontrolde yalnız geçmiş xG sütunları çıkarıldı. Arşivdeki HxG/AxG kullanılır; bu deney tek başına Understat etkisini ölçmez.
Tahminler maçtan en az 60 dakika önce ve birbirinden en fazla 5 dakika arayla dondurulur. Eski maçlara tahmin üretilmez; sonuçlar yalnız 90 dakika içindir.
Küçük örneklerde fark yön gösterir, üstünlük kanıtlamaz. Canlı seçimleri değiştirmez.

| Pazar | Maç | Doğru xG / kontrol | Log-loss xG / kontrol | Brier xG / kontrol |
|---|---:|---:|---:|---:|
| 1X2 | 14 | 8 / 8 | 0.99738 / 1.02734 | 0.59801 / 0.61608 |
| MS X | 14 | 11 / 11 | 0.53945 / 0.54124 | 0.35125 / 0.35278 |
| 1.5 Üst | 14 | 12 / 12 | 0.40932 / 0.40869 | 0.24349 / 0.24255 |
| 2.5 Üst | 14 | 7 / 8 | 0.67868 / 0.67829 | 0.48579 / 0.48540 |
| 3.5 Üst | 14 | 8 / 8 | 0.64571 / 0.65153 | 0.45793 / 0.46405 |
| 4.5 Üst | 14 | 8 / 8 | 0.79345 / 0.81280 | 0.57941 / 0.59064 |
| KG Var | 14 | 10 / 9 | 0.65700 / 0.66113 | 0.46413 / 0.46824 |
| Ev 1.5 Üst | 14 | 5 / 4 | 0.76959 / 0.79762 | 0.57011 / 0.59320 |
| Dep 1.5 Üst | 14 | 10 / 10 | 0.57375 / 0.59071 | 0.39093 / 0.40447 |
