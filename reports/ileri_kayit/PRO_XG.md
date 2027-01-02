# Pro: xG katkısı

229 maç önü kontrol kaydı; 202 tamamlanan ortak maç.

Aynı Pro yapısı ve geçmiş skorlar; kontrolde yalnız geçmiş xG sütunları çıkarıldı. Arşivdeki HxG/AxG kullanılır; bu deney tek başına Understat etkisini ölçmez.
Tahminler maçtan en az 60 dakika önce ve birbirinden en fazla 5 dakika arayla dondurulur. Eski maçlara tahmin üretilmez; sonuçlar yalnız 90 dakika içindir.
Küçük örneklerde fark yön gösterir, üstünlük kanıtlamaz. Canlı seçimleri değiştirmez.

| Pazar | Maç | Doğru xG / kontrol | Log-loss xG / kontrol | Brier xG / kontrol |
|---|---:|---:|---:|---:|
| 1X2 | 202 | 104 / 105 | 1.00551 / 1.02307 | 0.60238 / 0.61645 |
| MS X | 202 | 147 / 147 | 0.59504 / 0.60147 | 0.40324 / 0.40752 |
| 1.5 Üst | 202 | 163 / 163 | 0.49588 / 0.50472 | 0.31548 / 0.32131 |
| 2.5 Üst | 202 | 120 / 119 | 0.68146 / 0.68501 | 0.48832 / 0.49164 |
| 3.5 Üst | 202 | 132 / 130 | 0.62750 / 0.62744 | 0.43833 / 0.43899 |
| 4.5 Üst | 202 | 163 / 163 | 0.47174 / 0.47518 | 0.30146 / 0.30443 |
| KG Var | 202 | 119 / 119 | 0.67681 / 0.67952 | 0.48372 / 0.48640 |
| Ev 1.5 Üst | 202 | 118 / 111 | 0.65384 / 0.66403 | 0.46147 / 0.47224 |
| Dep 1.5 Üst | 202 | 133 / 133 | 0.62213 / 0.63601 | 0.43301 / 0.44452 |
