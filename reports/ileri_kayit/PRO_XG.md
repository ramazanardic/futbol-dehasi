# Pro: xG katkısı

128 maç önü kontrol kaydı; 89 tamamlanan ortak maç.

Aynı Pro yapısı ve geçmiş skorlar; kontrolde yalnız geçmiş xG sütunları çıkarıldı. Arşivdeki HxG/AxG kullanılır; bu deney tek başına Understat etkisini ölçmez.
Tahminler maçtan en az 60 dakika önce ve birbirinden en fazla 5 dakika arayla dondurulur. Eski maçlara tahmin üretilmez; sonuçlar yalnız 90 dakika içindir.
Küçük örneklerde fark yön gösterir, üstünlük kanıtlamaz. Canlı seçimleri değiştirmez.

| Pazar | Maç | Doğru xG / kontrol | Log-loss xG / kontrol | Brier xG / kontrol |
|---|---:|---:|---:|---:|
| 1X2 | 89 | 47 / 48 | 1.00310 / 1.03103 | 0.59940 / 0.62070 |
| MS X | 89 | 63 / 63 | 0.61844 / 0.62641 | 0.42383 / 0.42911 |
| 1.5 Üst | 89 | 73 / 73 | 0.46971 / 0.48048 | 0.29409 / 0.30093 |
| 2.5 Üst | 89 | 56 / 59 | 0.67171 / 0.68012 | 0.47865 / 0.48681 |
| 3.5 Üst | 89 | 54 / 53 | 0.64592 / 0.64847 | 0.45702 / 0.46055 |
| 4.5 Üst | 89 | 66 / 66 | 0.56169 / 0.56266 | 0.37884 / 0.37997 |
| KG Var | 89 | 55 / 56 | 0.66778 / 0.67159 | 0.47474 / 0.47845 |
| Ev 1.5 Üst | 89 | 45 / 39 | 0.69852 / 0.72204 | 0.50177 / 0.52511 |
| Dep 1.5 Üst | 89 | 61 / 63 | 0.58972 / 0.60320 | 0.40318 / 0.41476 |
