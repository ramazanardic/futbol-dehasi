# Pro: xG katkısı

4 maç önü kontrol kaydı; 1 tamamlanan ortak maç.

Aynı Pro yapısı ve geçmiş skorlar; kontrolde yalnız geçmiş xG sütunları çıkarıldı. Arşivdeki HxG/AxG kullanılır; bu deney tek başına Understat etkisini ölçmez.
Tahminler maçtan en az 60 dakika önce ve birbirinden en fazla 5 dakika arayla dondurulur. Eski maçlara tahmin üretilmez; sonuçlar yalnız 90 dakika içindir.
Küçük örneklerde fark yön gösterir, üstünlük kanıtlamaz. Canlı seçimleri değiştirmez.

| Pazar | Maç | Doğru xG / kontrol | Log-loss xG / kontrol | Brier xG / kontrol |
|---|---:|---:|---:|---:|
| 1X2 | 1 | 0 / 0 | 1.41933 / 1.41469 | 0.87405 / 0.87801 |
| MS X | 1 | 0 / 0 | 1.41933 / 1.41469 | 1.14950 / 1.14610 |
| 1.5 Üst | 1 | 0 / 0 | 1.48449 / 1.45621 | 1.19624 / 1.17622 |
| 2.5 Üst | 1 | 0 / 0 | 0.77926 / 0.76407 | 0.58591 / 0.57081 |
| 3.5 Üst | 1 | 1 / 1 | 0.40251 / 0.38877 | 0.21960 / 0.20751 |
| 4.5 Üst | 1 | 1 / 1 | 0.18483 / 0.17655 | 0.05696 / 0.05238 |
| KG Var | 1 | 0 / 0 | 0.81245 / 0.79928 | 0.61878 / 0.60576 |
| Ev 1.5 Üst | 1 | 1 / 1 | 0.44893 / 0.41516 | 0.26164 / 0.23088 |
| Dep 1.5 Üst | 1 | 1 / 1 | 0.65737 / 0.67052 | 0.46424 / 0.47737 |
