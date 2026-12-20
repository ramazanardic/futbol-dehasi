# Pro: xG katkısı

81 maç önü kontrol kaydı; 77 tamamlanan ortak maç.

Aynı Pro yapısı ve geçmiş skorlar; kontrolde yalnız geçmiş xG sütunları çıkarıldı. Arşivdeki HxG/AxG kullanılır; bu deney tek başına Understat etkisini ölçmez.
Tahminler maçtan en az 60 dakika önce ve birbirinden en fazla 5 dakika arayla dondurulur. Eski maçlara tahmin üretilmez; sonuçlar yalnız 90 dakika içindir.
Küçük örneklerde fark yön gösterir, üstünlük kanıtlamaz. Canlı seçimleri değiştirmez.

| Pazar | Maç | Doğru xG / kontrol | Log-loss xG / kontrol | Brier xG / kontrol |
|---|---:|---:|---:|---:|
| 1X2 | 77 | 42 / 43 | 1.00946 / 1.03669 | 0.60471 / 0.62547 |
| MS X | 77 | 55 / 55 | 0.61902 / 0.62946 | 0.42296 / 0.42989 |
| 1.5 Üst | 77 | 63 / 63 | 0.47614 / 0.49051 | 0.29879 / 0.30813 |
| 2.5 Üst | 77 | 46 / 48 | 0.67678 / 0.68685 | 0.48371 / 0.49358 |
| 3.5 Üst | 77 | 48 / 48 | 0.63785 / 0.64200 | 0.44883 / 0.45374 |
| 4.5 Üst | 77 | 57 / 57 | 0.56614 / 0.57167 | 0.38182 / 0.38605 |
| KG Var | 77 | 46 / 46 | 0.67007 / 0.67476 | 0.47705 / 0.48168 |
| Ev 1.5 Üst | 77 | 40 / 35 | 0.67807 / 0.70287 | 0.48492 / 0.50871 |
| Dep 1.5 Üst | 77 | 54 / 56 | 0.59055 / 0.60697 | 0.40340 / 0.41661 |
