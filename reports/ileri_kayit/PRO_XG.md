# Pro: xG katkısı

87 maç önü kontrol kaydı; 82 tamamlanan ortak maç.

Aynı Pro yapısı ve geçmiş skorlar; kontrolde yalnız geçmiş xG sütunları çıkarıldı. Arşivdeki HxG/AxG kullanılır; bu deney tek başına Understat etkisini ölçmez.
Tahminler maçtan en az 60 dakika önce ve birbirinden en fazla 5 dakika arayla dondurulur. Eski maçlara tahmin üretilmez; sonuçlar yalnız 90 dakika içindir.
Küçük örneklerde fark yön gösterir, üstünlük kanıtlamaz. Canlı seçimleri değiştirmez.

| Pazar | Maç | Doğru xG / kontrol | Log-loss xG / kontrol | Brier xG / kontrol |
|---|---:|---:|---:|---:|
| 1X2 | 82 | 44 / 45 | 1.00562 / 1.03194 | 0.60162 / 0.62157 |
| MS X | 82 | 58 / 58 | 0.62186 / 0.63088 | 0.42647 / 0.43246 |
| 1.5 Üst | 82 | 66 / 66 | 0.48973 / 0.50088 | 0.31157 / 0.31851 |
| 2.5 Üst | 82 | 51 / 53 | 0.67242 / 0.68018 | 0.47939 / 0.48699 |
| 3.5 Üst | 82 | 51 / 51 | 0.63226 / 0.63486 | 0.44414 / 0.44764 |
| 4.5 Üst | 82 | 61 / 61 | 0.55366 / 0.55523 | 0.37298 / 0.37440 |
| KG Var | 82 | 49 / 50 | 0.67020 / 0.67285 | 0.47717 / 0.47978 |
| Ev 1.5 Üst | 82 | 42 / 37 | 0.69189 / 0.71389 | 0.49592 / 0.51763 |
| Dep 1.5 Üst | 82 | 58 / 60 | 0.57882 / 0.59323 | 0.39288 / 0.40528 |
