# Pro: xG katkısı

81 maç önü kontrol kaydı; 78 tamamlanan ortak maç.

Aynı Pro yapısı ve geçmiş skorlar; kontrolde yalnız geçmiş xG sütunları çıkarıldı. Arşivdeki HxG/AxG kullanılır; bu deney tek başına Understat etkisini ölçmez.
Tahminler maçtan en az 60 dakika önce ve birbirinden en fazla 5 dakika arayla dondurulur. Eski maçlara tahmin üretilmez; sonuçlar yalnız 90 dakika içindir.
Küçük örneklerde fark yön gösterir, üstünlük kanıtlamaz. Canlı seçimleri değiştirmez.

| Pazar | Maç | Doğru xG / kontrol | Log-loss xG / kontrol | Brier xG / kontrol |
|---|---:|---:|---:|---:|
| 1X2 | 78 | 42 / 43 | 1.01481 / 1.04120 | 0.60807 / 0.62835 |
| MS X | 78 | 55 / 55 | 0.62938 / 0.63919 | 0.43235 / 0.43882 |
| 1.5 Üst | 78 | 64 / 64 | 0.47315 / 0.48773 | 0.29615 / 0.30564 |
| 2.5 Üst | 78 | 47 / 49 | 0.67566 / 0.68624 | 0.48260 / 0.49297 |
| 3.5 Üst | 78 | 48 / 48 | 0.64315 / 0.64878 | 0.45393 / 0.46013 |
| 4.5 Üst | 78 | 58 / 58 | 0.56147 / 0.56640 | 0.37778 / 0.38167 |
| KG Var | 78 | 47 / 47 | 0.66875 / 0.67382 | 0.47573 / 0.48074 |
| Ev 1.5 Üst | 78 | 40 / 35 | 0.68013 / 0.70415 | 0.48697 / 0.51001 |
| Dep 1.5 Üst | 78 | 54 / 56 | 0.59347 / 0.61201 | 0.40623 / 0.42152 |
