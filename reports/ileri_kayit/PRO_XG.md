# Pro: xG katkısı

50 maç önü kontrol kaydı; 38 tamamlanan ortak maç.

Aynı Pro yapısı ve geçmiş skorlar; kontrolde yalnız geçmiş xG sütunları çıkarıldı. Arşivdeki HxG/AxG kullanılır; bu deney tek başına Understat etkisini ölçmez.
Tahminler maçtan en az 60 dakika önce ve birbirinden en fazla 5 dakika arayla dondurulur. Eski maçlara tahmin üretilmez; sonuçlar yalnız 90 dakika içindir.
Küçük örneklerde fark yön gösterir, üstünlük kanıtlamaz. Canlı seçimleri değiştirmez.

| Pazar | Maç | Doğru xG / kontrol | Log-loss xG / kontrol | Brier xG / kontrol |
|---|---:|---:|---:|---:|
| 1X2 | 38 | 21 / 22 | 1.02033 / 1.03173 | 0.61266 / 0.62106 |
| MS X | 38 | 27 / 27 | 0.63476 / 0.64109 | 0.43464 / 0.43893 |
| 1.5 Üst | 38 | 31 / 31 | 0.47737 / 0.48656 | 0.30064 / 0.30693 |
| 2.5 Üst | 38 | 18 / 21 | 0.70018 / 0.70300 | 0.50701 / 0.50977 |
| 3.5 Üst | 38 | 25 / 25 | 0.62022 / 0.62154 | 0.43173 / 0.43373 |
| 4.5 Üst | 38 | 28 / 28 | 0.58204 / 0.59911 | 0.39280 / 0.40223 |
| KG Var | 38 | 24 / 24 | 0.66701 / 0.66788 | 0.47398 / 0.47484 |
| Ev 1.5 Üst | 38 | 14 / 11 | 0.75530 / 0.79599 | 0.55850 / 0.59555 |
| Dep 1.5 Üst | 38 | 31 / 32 | 0.51004 / 0.49903 | 0.32842 / 0.31774 |
