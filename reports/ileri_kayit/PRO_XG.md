# Pro: xG katkısı

81 maç önü kontrol kaydı; 68 tamamlanan ortak maç.

Aynı Pro yapısı ve geçmiş skorlar; kontrolde yalnız geçmiş xG sütunları çıkarıldı. Arşivdeki HxG/AxG kullanılır; bu deney tek başına Understat etkisini ölçmez.
Tahminler maçtan en az 60 dakika önce ve birbirinden en fazla 5 dakika arayla dondurulur. Eski maçlara tahmin üretilmez; sonuçlar yalnız 90 dakika içindir.
Küçük örneklerde fark yön gösterir, üstünlük kanıtlamaz. Canlı seçimleri değiştirmez.

| Pazar | Maç | Doğru xG / kontrol | Log-loss xG / kontrol | Brier xG / kontrol |
|---|---:|---:|---:|---:|
| 1X2 | 68 | 38 / 39 | 0.99964 / 1.02031 | 0.59762 / 0.61383 |
| MS X | 68 | 48 / 48 | 0.62582 / 0.63420 | 0.42943 / 0.43489 |
| 1.5 Üst | 68 | 56 / 56 | 0.47011 / 0.48473 | 0.29334 / 0.30282 |
| 2.5 Üst | 68 | 42 / 44 | 0.67463 / 0.68215 | 0.48157 / 0.48892 |
| 3.5 Üst | 68 | 41 / 41 | 0.65258 / 0.65868 | 0.46287 / 0.46940 |
| 4.5 Üst | 68 | 49 / 49 | 0.59456 / 0.60350 | 0.40590 / 0.41195 |
| KG Var | 68 | 42 / 42 | 0.66777 / 0.67308 | 0.47475 / 0.48001 |
| Ev 1.5 Üst | 68 | 35 / 31 | 0.67637 / 0.70096 | 0.48317 / 0.50640 |
| Dep 1.5 Üst | 68 | 48 / 49 | 0.58414 / 0.59977 | 0.39776 / 0.41055 |
