# Pro: xG katkısı

81 maç önü kontrol kaydı; 50 tamamlanan ortak maç.

Aynı Pro yapısı ve geçmiş skorlar; kontrolde yalnız geçmiş xG sütunları çıkarıldı. Arşivdeki HxG/AxG kullanılır; bu deney tek başına Understat etkisini ölçmez.
Tahminler maçtan en az 60 dakika önce ve birbirinden en fazla 5 dakika arayla dondurulur. Eski maçlara tahmin üretilmez; sonuçlar yalnız 90 dakika içindir.
Küçük örneklerde fark yön gösterir, üstünlük kanıtlamaz. Canlı seçimleri değiştirmez.

| Pazar | Maç | Doğru xG / kontrol | Log-loss xG / kontrol | Brier xG / kontrol |
|---|---:|---:|---:|---:|
| 1X2 | 50 | 26 / 26 | 1.04707 / 1.07633 | 0.63150 / 0.65330 |
| MS X | 50 | 35 / 35 | 0.64321 / 0.65055 | 0.44310 / 0.44781 |
| 1.5 Üst | 50 | 42 / 42 | 0.45692 / 0.47050 | 0.28049 / 0.28959 |
| 2.5 Üst | 50 | 28 / 30 | 0.68912 / 0.69361 | 0.49593 / 0.50028 |
| 3.5 Üst | 50 | 31 / 31 | 0.65329 / 0.65574 | 0.46316 / 0.46663 |
| 4.5 Üst | 50 | 37 / 37 | 0.58295 / 0.59681 | 0.39254 / 0.40128 |
| KG Var | 50 | 32 / 31 | 0.66722 / 0.67223 | 0.47417 / 0.47914 |
| Ev 1.5 Üst | 50 | 19 / 17 | 0.73227 / 0.76722 | 0.53706 / 0.56933 |
| Dep 1.5 Üst | 50 | 37 / 38 | 0.57051 / 0.57919 | 0.38566 / 0.39231 |
