# Pro: xG katkısı

50 maç önü kontrol kaydı; 48 tamamlanan ortak maç.

Aynı Pro yapısı ve geçmiş skorlar; kontrolde yalnız geçmiş xG sütunları çıkarıldı. Arşivdeki HxG/AxG kullanılır; bu deney tek başına Understat etkisini ölçmez.
Tahminler maçtan en az 60 dakika önce ve birbirinden en fazla 5 dakika arayla dondurulur. Eski maçlara tahmin üretilmez; sonuçlar yalnız 90 dakika içindir.
Küçük örneklerde fark yön gösterir, üstünlük kanıtlamaz. Canlı seçimleri değiştirmez.

| Pazar | Maç | Doğru xG / kontrol | Log-loss xG / kontrol | Brier xG / kontrol |
|---|---:|---:|---:|---:|
| 1X2 | 48 | 25 / 25 | 1.05013 / 1.08141 | 0.63327 / 0.65606 |
| MS X | 48 | 34 / 34 | 0.63783 / 0.64685 | 0.43760 / 0.44367 |
| 1.5 Üst | 48 | 40 / 40 | 0.46329 / 0.47577 | 0.28635 / 0.29441 |
| 2.5 Üst | 48 | 26 / 28 | 0.69249 / 0.69823 | 0.49930 / 0.50486 |
| 3.5 Üst | 48 | 29 / 29 | 0.66682 / 0.67086 | 0.47574 / 0.48041 |
| 4.5 Üst | 48 | 35 / 35 | 0.60154 / 0.61683 | 0.40739 / 0.41681 |
| KG Var | 48 | 32 / 31 | 0.66335 / 0.66737 | 0.47031 / 0.47429 |
| Ev 1.5 Üst | 48 | 17 / 16 | 0.73703 / 0.77342 | 0.54173 / 0.57531 |
| Dep 1.5 Üst | 48 | 35 / 36 | 0.58071 / 0.59095 | 0.39517 / 0.40285 |
