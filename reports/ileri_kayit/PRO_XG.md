# Pro: xG katkısı

229 maç önü kontrol kaydı; 204 tamamlanan ortak maç.

Aynı Pro yapısı ve geçmiş skorlar; kontrolde yalnız geçmiş xG sütunları çıkarıldı. Arşivdeki HxG/AxG kullanılır; bu deney tek başına Understat etkisini ölçmez.
Tahminler maçtan en az 60 dakika önce ve birbirinden en fazla 5 dakika arayla dondurulur. Eski maçlara tahmin üretilmez; sonuçlar yalnız 90 dakika içindir.
Küçük örneklerde fark yön gösterir, üstünlük kanıtlamaz. Canlı seçimleri değiştirmez.

| Pazar | Maç | Doğru xG / kontrol | Log-loss xG / kontrol | Brier xG / kontrol |
|---|---:|---:|---:|---:|
| 1X2 | 204 | 105 / 106 | 1.00577 / 1.02514 | 0.60266 / 0.61772 |
| MS X | 204 | 149 / 149 | 0.59185 / 0.59783 | 0.40039 / 0.40437 |
| 1.5 Üst | 204 | 165 / 165 | 0.49368 / 0.50231 | 0.31352 / 0.31923 |
| 2.5 Üst | 204 | 121 / 120 | 0.68101 / 0.68449 | 0.48788 / 0.49114 |
| 3.5 Üst | 204 | 133 / 131 | 0.62767 / 0.62679 | 0.43857 / 0.43848 |
| 4.5 Üst | 204 | 164 / 164 | 0.47550 / 0.47764 | 0.30485 / 0.30691 |
| KG Var | 204 | 121 / 120 | 0.67610 / 0.67920 | 0.48301 / 0.48608 |
| Ev 1.5 Üst | 204 | 118 / 111 | 0.65651 / 0.66768 | 0.46408 / 0.47556 |
| Dep 1.5 Üst | 204 | 135 / 135 | 0.62063 / 0.63276 | 0.43157 / 0.44157 |
