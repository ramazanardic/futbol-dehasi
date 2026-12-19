# Pro: xG katkısı

50 maç önü kontrol kaydı; 37 tamamlanan ortak maç.

Aynı Pro yapısı ve geçmiş skorlar; kontrolde yalnız geçmiş xG sütunları çıkarıldı. Arşivdeki HxG/AxG kullanılır; bu deney tek başına Understat etkisini ölçmez.
Tahminler maçtan en az 60 dakika önce ve birbirinden en fazla 5 dakika arayla dondurulur. Eski maçlara tahmin üretilmez; sonuçlar yalnız 90 dakika içindir.
Küçük örneklerde fark yön gösterir, üstünlük kanıtlamaz. Canlı seçimleri değiştirmez.

| Pazar | Maç | Doğru xG / kontrol | Log-loss xG / kontrol | Brier xG / kontrol |
|---|---:|---:|---:|---:|
| 1X2 | 37 | 21 / 22 | 1.01159 / 1.02361 | 0.60677 / 0.61548 |
| MS X | 37 | 27 / 27 | 0.61560 / 0.62242 | 0.41686 / 0.42150 |
| 1.5 Üst | 37 | 30 / 30 | 0.48212 / 0.49121 | 0.30510 / 0.31129 |
| 2.5 Üst | 37 | 18 / 20 | 0.70012 / 0.70356 | 0.50695 / 0.51032 |
| 3.5 Üst | 37 | 24 / 24 | 0.62816 / 0.63002 | 0.43921 / 0.44165 |
| 4.5 Üst | 37 | 27 / 27 | 0.59423 / 0.61206 | 0.40260 / 0.41241 |
| KG Var | 37 | 23 / 23 | 0.66794 / 0.66843 | 0.47491 / 0.47539 |
| Ev 1.5 Üst | 37 | 13 / 10 | 0.76001 / 0.80193 | 0.56310 / 0.60128 |
| Dep 1.5 Üst | 37 | 30 / 31 | 0.51312 / 0.50253 | 0.33152 / 0.32117 |
