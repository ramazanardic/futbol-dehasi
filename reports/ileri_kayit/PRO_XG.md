# Pro: xG katkısı

50 maç önü kontrol kaydı; 12 tamamlanan ortak maç.

Aynı Pro yapısı ve geçmiş skorlar; kontrolde yalnız geçmiş xG sütunları çıkarıldı. Arşivdeki HxG/AxG kullanılır; bu deney tek başına Understat etkisini ölçmez.
Tahminler maçtan en az 60 dakika önce ve birbirinden en fazla 5 dakika arayla dondurulur. Eski maçlara tahmin üretilmez; sonuçlar yalnız 90 dakika içindir.
Küçük örneklerde fark yön gösterir, üstünlük kanıtlamaz. Canlı seçimleri değiştirmez.

| Pazar | Maç | Doğru xG / kontrol | Log-loss xG / kontrol | Brier xG / kontrol |
|---|---:|---:|---:|---:|
| 1X2 | 12 | 7 / 7 | 0.96397 / 0.98808 | 0.57119 / 0.58342 |
| MS X | 12 | 10 / 10 | 0.46659 / 0.46548 | 0.28875 / 0.28802 |
| 1.5 Üst | 12 | 10 / 10 | 0.42851 / 0.42399 | 0.26193 / 0.25768 |
| 2.5 Üst | 12 | 7 / 8 | 0.66089 / 0.65820 | 0.46809 / 0.46542 |
| 3.5 Üst | 12 | 6 / 6 | 0.69638 / 0.70642 | 0.50563 / 0.51525 |
| 4.5 Üst | 12 | 6 / 6 | 0.90099 / 0.92549 | 0.66899 / 0.68289 |
| KG Var | 12 | 8 / 8 | 0.65833 / 0.66006 | 0.46548 / 0.46721 |
| Ev 1.5 Üst | 12 | 5 / 4 | 0.75018 / 0.77216 | 0.55000 / 0.56669 |
| Dep 1.5 Üst | 12 | 8 / 8 | 0.62028 / 0.64043 | 0.43433 / 0.45023 |
