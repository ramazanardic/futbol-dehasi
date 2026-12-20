# Pro: xG katkısı

81 maç önü kontrol kaydı; 52 tamamlanan ortak maç.

Aynı Pro yapısı ve geçmiş skorlar; kontrolde yalnız geçmiş xG sütunları çıkarıldı. Arşivdeki HxG/AxG kullanılır; bu deney tek başına Understat etkisini ölçmez.
Tahminler maçtan en az 60 dakika önce ve birbirinden en fazla 5 dakika arayla dondurulur. Eski maçlara tahmin üretilmez; sonuçlar yalnız 90 dakika içindir.
Küçük örneklerde fark yön gösterir, üstünlük kanıtlamaz. Canlı seçimleri değiştirmez.

| Pazar | Maç | Doğru xG / kontrol | Log-loss xG / kontrol | Brier xG / kontrol |
|---|---:|---:|---:|---:|
| 1X2 | 52 | 27 / 28 | 1.03517 / 1.06021 | 0.62306 / 0.64164 |
| MS X | 52 | 37 / 37 | 0.62824 / 0.63565 | 0.42996 / 0.43474 |
| 1.5 Üst | 52 | 44 / 44 | 0.44846 / 0.46232 | 0.27316 / 0.28245 |
| 2.5 Üst | 52 | 30 / 32 | 0.68549 / 0.69113 | 0.49233 / 0.49782 |
| 3.5 Üst | 52 | 32 / 32 | 0.65881 / 0.66237 | 0.46826 / 0.47258 |
| 4.5 Üst | 52 | 39 / 39 | 0.56851 / 0.58076 | 0.38019 / 0.38797 |
| KG Var | 52 | 33 / 32 | 0.66828 / 0.67327 | 0.47522 / 0.48017 |
| Ev 1.5 Üst | 52 | 21 / 19 | 0.72053 / 0.75133 | 0.52597 / 0.55440 |
| Dep 1.5 Üst | 52 | 38 / 39 | 0.57524 / 0.58264 | 0.39009 / 0.39554 |
