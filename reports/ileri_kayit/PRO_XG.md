# Pro: xG katkısı

142 maç önü kontrol kaydı; 138 tamamlanan ortak maç.

Aynı Pro yapısı ve geçmiş skorlar; kontrolde yalnız geçmiş xG sütunları çıkarıldı. Arşivdeki HxG/AxG kullanılır; bu deney tek başına Understat etkisini ölçmez.
Tahminler maçtan en az 60 dakika önce ve birbirinden en fazla 5 dakika arayla dondurulur. Eski maçlara tahmin üretilmez; sonuçlar yalnız 90 dakika içindir.
Küçük örneklerde fark yön gösterir, üstünlük kanıtlamaz. Canlı seçimleri değiştirmez.

| Pazar | Maç | Doğru xG / kontrol | Log-loss xG / kontrol | Brier xG / kontrol |
|---|---:|---:|---:|---:|
| 1X2 | 138 | 66 / 68 | 1.03559 / 1.05714 | 0.62485 / 0.64134 |
| MS X | 138 | 97 / 97 | 0.62639 / 0.63329 | 0.43090 / 0.43559 |
| 1.5 Üst | 138 | 111 / 111 | 0.49800 / 0.50725 | 0.31750 / 0.32367 |
| 2.5 Üst | 138 | 82 / 84 | 0.68344 / 0.68666 | 0.49028 / 0.49332 |
| 3.5 Üst | 138 | 88 / 87 | 0.63337 / 0.63268 | 0.44431 / 0.44476 |
| 4.5 Üst | 138 | 109 / 109 | 0.49445 / 0.49585 | 0.32086 / 0.32253 |
| KG Var | 138 | 82 / 84 | 0.67354 / 0.67410 | 0.48046 / 0.48101 |
| Ev 1.5 Üst | 138 | 74 / 68 | 0.68018 / 0.69327 | 0.48578 / 0.49925 |
| Dep 1.5 Üst | 138 | 92 / 94 | 0.60959 / 0.62433 | 0.42166 / 0.43421 |
