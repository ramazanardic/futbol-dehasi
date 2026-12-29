# Pro: xG katkısı

166 maç önü kontrol kaydı; 146 tamamlanan ortak maç.

Aynı Pro yapısı ve geçmiş skorlar; kontrolde yalnız geçmiş xG sütunları çıkarıldı. Arşivdeki HxG/AxG kullanılır; bu deney tek başına Understat etkisini ölçmez.
Tahminler maçtan en az 60 dakika önce ve birbirinden en fazla 5 dakika arayla dondurulur. Eski maçlara tahmin üretilmez; sonuçlar yalnız 90 dakika içindir.
Küçük örneklerde fark yön gösterir, üstünlük kanıtlamaz. Canlı seçimleri değiştirmez.

| Pazar | Maç | Doğru xG / kontrol | Log-loss xG / kontrol | Brier xG / kontrol |
|---|---:|---:|---:|---:|
| 1X2 | 146 | 69 / 71 | 1.03219 / 1.05131 | 0.62258 / 0.63776 |
| MS X | 146 | 102 / 102 | 0.62860 / 0.63529 | 0.43333 / 0.43786 |
| 1.5 Üst | 146 | 119 / 119 | 0.48548 / 0.49376 | 0.30632 / 0.31195 |
| 2.5 Üst | 146 | 87 / 88 | 0.68324 / 0.68552 | 0.49008 / 0.49219 |
| 3.5 Üst | 146 | 93 / 92 | 0.63669 / 0.63658 | 0.44721 / 0.44823 |
| 4.5 Üst | 146 | 116 / 116 | 0.48981 / 0.49291 | 0.31629 / 0.31895 |
| KG Var | 146 | 88 / 89 | 0.67298 / 0.67390 | 0.47990 / 0.48082 |
| Ev 1.5 Üst | 146 | 79 / 73 | 0.67718 / 0.68855 | 0.48313 / 0.49506 |
| Dep 1.5 Üst | 146 | 96 / 98 | 0.61155 / 0.62491 | 0.42394 / 0.43516 |
