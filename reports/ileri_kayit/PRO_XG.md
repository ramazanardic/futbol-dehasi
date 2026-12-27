# Pro: xG katkısı

142 maç önü kontrol kaydı; 129 tamamlanan ortak maç.

Aynı Pro yapısı ve geçmiş skorlar; kontrolde yalnız geçmiş xG sütunları çıkarıldı. Arşivdeki HxG/AxG kullanılır; bu deney tek başına Understat etkisini ölçmez.
Tahminler maçtan en az 60 dakika önce ve birbirinden en fazla 5 dakika arayla dondurulur. Eski maçlara tahmin üretilmez; sonuçlar yalnız 90 dakika içindir.
Küçük örneklerde fark yön gösterir, üstünlük kanıtlamaz. Canlı seçimleri değiştirmez.

| Pazar | Maç | Doğru xG / kontrol | Log-loss xG / kontrol | Brier xG / kontrol |
|---|---:|---:|---:|---:|
| 1X2 | 129 | 63 / 64 | 1.03076 / 1.05571 | 0.62170 / 0.64066 |
| MS X | 129 | 90 / 90 | 0.63172 / 0.63901 | 0.43573 / 0.44069 |
| 1.5 Üst | 129 | 105 / 105 | 0.48636 / 0.49640 | 0.30709 / 0.31357 |
| 2.5 Üst | 129 | 79 / 78 | 0.68149 / 0.68683 | 0.48833 / 0.49347 |
| 3.5 Üst | 129 | 82 / 81 | 0.63503 / 0.63876 | 0.44587 / 0.45015 |
| 4.5 Üst | 129 | 100 / 100 | 0.51828 / 0.51971 | 0.34028 / 0.34183 |
| KG Var | 129 | 78 / 80 | 0.67230 / 0.67377 | 0.47922 / 0.48066 |
| Ev 1.5 Üst | 129 | 69 / 63 | 0.68167 / 0.69946 | 0.48697 / 0.50503 |
| Dep 1.5 Üst | 129 | 85 / 87 | 0.61007 / 0.62533 | 0.42219 / 0.43539 |
