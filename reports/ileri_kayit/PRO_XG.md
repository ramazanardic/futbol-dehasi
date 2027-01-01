# Pro: xG katkısı

201 maç önü kontrol kaydı; 199 tamamlanan ortak maç.

Aynı Pro yapısı ve geçmiş skorlar; kontrolde yalnız geçmiş xG sütunları çıkarıldı. Arşivdeki HxG/AxG kullanılır; bu deney tek başına Understat etkisini ölçmez.
Tahminler maçtan en az 60 dakika önce ve birbirinden en fazla 5 dakika arayla dondurulur. Eski maçlara tahmin üretilmez; sonuçlar yalnız 90 dakika içindir.
Küçük örneklerde fark yön gösterir, üstünlük kanıtlamaz. Canlı seçimleri değiştirmez.

| Pazar | Maç | Doğru xG / kontrol | Log-loss xG / kontrol | Brier xG / kontrol |
|---|---:|---:|---:|---:|
| 1X2 | 199 | 102 / 103 | 1.00880 / 1.02727 | 0.60489 / 0.61953 |
| MS X | 199 | 145 / 145 | 0.59438 / 0.60096 | 0.40257 / 0.40694 |
| 1.5 Üst | 199 | 160 / 160 | 0.49950 / 0.50815 | 0.31866 / 0.32433 |
| 2.5 Üst | 199 | 118 / 117 | 0.68205 / 0.68494 | 0.48890 / 0.49157 |
| 3.5 Üst | 199 | 132 / 130 | 0.61889 / 0.61739 | 0.43040 / 0.42994 |
| 4.5 Üst | 199 | 161 / 161 | 0.47030 / 0.47306 | 0.29983 / 0.30230 |
| KG Var | 199 | 117 / 117 | 0.67761 / 0.67961 | 0.48451 / 0.48649 |
| Ev 1.5 Üst | 199 | 116 / 110 | 0.65282 / 0.66277 | 0.46049 / 0.47104 |
| Dep 1.5 Üst | 199 | 132 / 132 | 0.61959 / 0.63192 | 0.43054 / 0.44108 |
