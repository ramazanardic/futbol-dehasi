# Pro: xG katkısı

142 maç önü kontrol kaydı; 130 tamamlanan ortak maç.

Aynı Pro yapısı ve geçmiş skorlar; kontrolde yalnız geçmiş xG sütunları çıkarıldı. Arşivdeki HxG/AxG kullanılır; bu deney tek başına Understat etkisini ölçmez.
Tahminler maçtan en az 60 dakika önce ve birbirinden en fazla 5 dakika arayla dondurulur. Eski maçlara tahmin üretilmez; sonuçlar yalnız 90 dakika içindir.
Küçük örneklerde fark yön gösterir, üstünlük kanıtlamaz. Canlı seçimleri değiştirmez.

| Pazar | Maç | Doğru xG / kontrol | Log-loss xG / kontrol | Brier xG / kontrol |
|---|---:|---:|---:|---:|
| 1X2 | 130 | 63 / 64 | 1.03414 / 1.05936 | 0.62418 / 0.64341 |
| MS X | 130 | 90 / 90 | 0.63816 / 0.64586 | 0.44149 / 0.44674 |
| 1.5 Üst | 130 | 106 / 106 | 0.48455 / 0.49438 | 0.30548 / 0.31183 |
| 2.5 Üst | 130 | 80 / 79 | 0.68092 / 0.68601 | 0.48776 / 0.49266 |
| 3.5 Üst | 130 | 82 / 81 | 0.63871 / 0.64198 | 0.44938 / 0.45324 |
| 4.5 Üst | 130 | 101 / 101 | 0.51570 / 0.51728 | 0.33809 / 0.33972 |
| KG Var | 130 | 79 / 81 | 0.67174 / 0.67317 | 0.47866 / 0.48006 |
| Ev 1.5 Üst | 130 | 70 / 64 | 0.68117 / 0.69835 | 0.48649 / 0.50393 |
| Dep 1.5 Üst | 130 | 85 / 87 | 0.61488 / 0.63044 | 0.42669 / 0.44011 |
