# Pro: xG katkısı

201 maç önü kontrol kaydı; 198 tamamlanan ortak maç.

Aynı Pro yapısı ve geçmiş skorlar; kontrolde yalnız geçmiş xG sütunları çıkarıldı. Arşivdeki HxG/AxG kullanılır; bu deney tek başına Understat etkisini ölçmez.
Tahminler maçtan en az 60 dakika önce ve birbirinden en fazla 5 dakika arayla dondurulur. Eski maçlara tahmin üretilmez; sonuçlar yalnız 90 dakika içindir.
Küçük örneklerde fark yön gösterir, üstünlük kanıtlamaz. Canlı seçimleri değiştirmez.

| Pazar | Maç | Doğru xG / kontrol | Log-loss xG / kontrol | Brier xG / kontrol |
|---|---:|---:|---:|---:|
| 1X2 | 198 | 102 / 103 | 1.00766 / 1.02612 | 0.60404 / 0.61868 |
| MS X | 198 | 144 / 144 | 0.59587 / 0.60252 | 0.40393 / 0.40835 |
| 1.5 Üst | 198 | 159 / 159 | 0.50070 / 0.50947 | 0.31973 / 0.32549 |
| 2.5 Üst | 198 | 117 / 116 | 0.68230 / 0.68534 | 0.48915 / 0.49198 |
| 3.5 Üst | 198 | 132 / 130 | 0.61612 / 0.61489 | 0.42778 / 0.42756 |
| 4.5 Üst | 198 | 161 / 161 | 0.46317 / 0.46642 | 0.29409 / 0.29682 |
| KG Var | 198 | 116 / 116 | 0.67805 / 0.68014 | 0.48495 / 0.48701 |
| Ev 1.5 Üst | 198 | 116 / 110 | 0.65078 / 0.66087 | 0.45851 / 0.46920 |
| Dep 1.5 Üst | 198 | 132 / 132 | 0.61893 / 0.63152 | 0.42990 / 0.44070 |
