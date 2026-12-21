# Pro: xG katkısı

87 maç önü kontrol kaydı; 85 tamamlanan ortak maç.

Aynı Pro yapısı ve geçmiş skorlar; kontrolde yalnız geçmiş xG sütunları çıkarıldı. Arşivdeki HxG/AxG kullanılır; bu deney tek başına Understat etkisini ölçmez.
Tahminler maçtan en az 60 dakika önce ve birbirinden en fazla 5 dakika arayla dondurulur. Eski maçlara tahmin üretilmez; sonuçlar yalnız 90 dakika içindir.
Küçük örneklerde fark yön gösterir, üstünlük kanıtlamaz. Canlı seçimleri değiştirmez.

| Pazar | Maç | Doğru xG / kontrol | Log-loss xG / kontrol | Brier xG / kontrol |
|---|---:|---:|---:|---:|
| 1X2 | 85 | 45 / 46 | 1.00495 / 1.03402 | 0.60138 / 0.62339 |
| MS X | 85 | 61 / 61 | 0.61015 / 0.61898 | 0.41590 / 0.42180 |
| 1.5 Üst | 85 | 69 / 69 | 0.48019 / 0.49102 | 0.30337 / 0.31018 |
| 2.5 Üst | 85 | 53 / 55 | 0.67432 / 0.68366 | 0.48124 / 0.49032 |
| 3.5 Üst | 85 | 53 / 52 | 0.63558 / 0.63888 | 0.44708 / 0.45132 |
| 4.5 Üst | 85 | 64 / 64 | 0.54218 / 0.54446 | 0.36290 / 0.36506 |
| KG Var | 85 | 51 / 52 | 0.67128 / 0.67487 | 0.47821 / 0.48171 |
| Ev 1.5 Üst | 85 | 44 / 38 | 0.69098 / 0.71606 | 0.49512 / 0.51986 |
| Dep 1.5 Üst | 85 | 59 / 61 | 0.58397 / 0.59844 | 0.39785 / 0.41026 |
