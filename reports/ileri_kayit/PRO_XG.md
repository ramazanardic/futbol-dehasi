# Pro: xG katkısı

50 maç önü kontrol kaydı; 33 tamamlanan ortak maç.

Aynı Pro yapısı ve geçmiş skorlar; kontrolde yalnız geçmiş xG sütunları çıkarıldı. Arşivdeki HxG/AxG kullanılır; bu deney tek başına Understat etkisini ölçmez.
Tahminler maçtan en az 60 dakika önce ve birbirinden en fazla 5 dakika arayla dondurulur. Eski maçlara tahmin üretilmez; sonuçlar yalnız 90 dakika içindir.
Küçük örneklerde fark yön gösterir, üstünlük kanıtlamaz. Canlı seçimleri değiştirmez.

| Pazar | Maç | Doğru xG / kontrol | Log-loss xG / kontrol | Brier xG / kontrol |
|---|---:|---:|---:|---:|
| 1X2 | 33 | 19 / 20 | 0.99037 / 0.99918 | 0.59120 / 0.59774 |
| MS X | 33 | 25 / 25 | 0.57008 / 0.57531 | 0.37981 / 0.38356 |
| 1.5 Üst | 33 | 26 / 26 | 0.51340 / 0.52243 | 0.33223 / 0.33835 |
| 2.5 Üst | 33 | 16 / 18 | 0.69748 / 0.70229 | 0.50437 / 0.50909 |
| 3.5 Üst | 33 | 21 / 21 | 0.63250 / 0.63806 | 0.44366 / 0.44949 |
| 4.5 Üst | 33 | 23 / 23 | 0.63959 / 0.66050 | 0.44166 / 0.45309 |
| KG Var | 33 | 20 / 20 | 0.67039 / 0.67224 | 0.47735 / 0.47918 |
| Ev 1.5 Üst | 33 | 11 / 9 | 0.76214 / 0.80392 | 0.56538 / 0.60260 |
| Dep 1.5 Üst | 33 | 27 / 28 | 0.50970 / 0.50142 | 0.32746 / 0.31943 |
