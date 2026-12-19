# Pro: xG katkısı

50 maç önü kontrol kaydı; 17 tamamlanan ortak maç.

Aynı Pro yapısı ve geçmiş skorlar; kontrolde yalnız geçmiş xG sütunları çıkarıldı. Arşivdeki HxG/AxG kullanılır; bu deney tek başına Understat etkisini ölçmez.
Tahminler maçtan en az 60 dakika önce ve birbirinden en fazla 5 dakika arayla dondurulur. Eski maçlara tahmin üretilmez; sonuçlar yalnız 90 dakika içindir.
Küçük örneklerde fark yön gösterir, üstünlük kanıtlamaz. Canlı seçimleri değiştirmez.

| Pazar | Maç | Doğru xG / kontrol | Log-loss xG / kontrol | Brier xG / kontrol |
|---|---:|---:|---:|---:|
| 1X2 | 17 | 10 / 10 | 0.97826 / 1.00259 | 0.58413 / 0.59859 |
| MS X | 17 | 14 / 14 | 0.49969 / 0.50362 | 0.31496 / 0.31818 |
| 1.5 Üst | 17 | 15 / 15 | 0.38731 / 0.39167 | 0.22221 / 0.22526 |
| 2.5 Üst | 17 | 9 / 10 | 0.67750 / 0.67806 | 0.48457 / 0.48512 |
| 3.5 Üst | 17 | 9 / 9 | 0.69367 / 0.70526 | 0.50237 / 0.51279 |
| 4.5 Üst | 17 | 9 / 9 | 0.89423 / 0.92505 | 0.65369 / 0.66910 |
| KG Var | 17 | 12 / 11 | 0.65856 / 0.66237 | 0.46565 / 0.46945 |
| Ev 1.5 Üst | 17 | 5 / 4 | 0.78296 / 0.81276 | 0.58414 / 0.60953 |
| Dep 1.5 Üst | 17 | 13 / 13 | 0.55056 / 0.55800 | 0.36730 / 0.37255 |
