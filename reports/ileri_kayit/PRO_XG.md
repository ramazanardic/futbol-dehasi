# Pro: xG katkısı

50 maç önü kontrol kaydı; 36 tamamlanan ortak maç.

Aynı Pro yapısı ve geçmiş skorlar; kontrolde yalnız geçmiş xG sütunları çıkarıldı. Arşivdeki HxG/AxG kullanılır; bu deney tek başına Understat etkisini ölçmez.
Tahminler maçtan en az 60 dakika önce ve birbirinden en fazla 5 dakika arayla dondurulur. Eski maçlara tahmin üretilmez; sonuçlar yalnız 90 dakika içindir.
Küçük örneklerde fark yön gösterir, üstünlük kanıtlamaz. Canlı seçimleri değiştirmez.

| Pazar | Maç | Doğru xG / kontrol | Log-loss xG / kontrol | Brier xG / kontrol |
|---|---:|---:|---:|---:|
| 1X2 | 36 | 21 / 22 | 0.98605 / 0.99709 | 0.58701 / 0.59496 |
| MS X | 36 | 27 / 27 | 0.57906 / 0.58475 | 0.38783 / 0.39196 |
| 1.5 Üst | 36 | 29 / 29 | 0.49058 / 0.49990 | 0.31211 / 0.31845 |
| 2.5 Üst | 36 | 18 / 20 | 0.69440 / 0.69807 | 0.50130 / 0.50490 |
| 3.5 Üst | 36 | 23 / 23 | 0.63040 / 0.63238 | 0.44153 / 0.44411 |
| 4.5 Üst | 36 | 26 / 26 | 0.60227 / 0.62061 | 0.40995 / 0.42004 |
| KG Var | 36 | 22 / 22 | 0.66931 / 0.66944 | 0.47629 / 0.47640 |
| Ev 1.5 Üst | 36 | 13 / 10 | 0.74774 / 0.79012 | 0.55157 / 0.59022 |
| Dep 1.5 Üst | 36 | 29 / 30 | 0.52150 / 0.51113 | 0.33870 / 0.32838 |
