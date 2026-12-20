# Pro: xG katkısı

81 maç önü kontrol kaydı; 55 tamamlanan ortak maç.

Aynı Pro yapısı ve geçmiş skorlar; kontrolde yalnız geçmiş xG sütunları çıkarıldı. Arşivdeki HxG/AxG kullanılır; bu deney tek başına Understat etkisini ölçmez.
Tahminler maçtan en az 60 dakika önce ve birbirinden en fazla 5 dakika arayla dondurulur. Eski maçlara tahmin üretilmez; sonuçlar yalnız 90 dakika içindir.
Küçük örneklerde fark yön gösterir, üstünlük kanıtlamaz. Canlı seçimleri değiştirmez.

| Pazar | Maç | Doğru xG / kontrol | Log-loss xG / kontrol | Brier xG / kontrol |
|---|---:|---:|---:|---:|
| 1X2 | 55 | 29 / 30 | 1.03573 / 1.06142 | 0.62347 / 0.64284 |
| MS X | 55 | 39 / 39 | 0.63039 / 0.63824 | 0.43207 / 0.43721 |
| 1.5 Üst | 55 | 47 / 47 | 0.43781 / 0.45113 | 0.26374 / 0.27276 |
| 2.5 Üst | 55 | 31 / 34 | 0.68563 / 0.68936 | 0.49247 / 0.49609 |
| 3.5 Üst | 55 | 34 / 34 | 0.65424 / 0.65517 | 0.46394 / 0.46582 |
| 4.5 Üst | 55 | 41 / 41 | 0.57178 / 0.58019 | 0.38377 / 0.38904 |
| KG Var | 55 | 35 / 34 | 0.66688 / 0.67087 | 0.47384 / 0.47781 |
| Ev 1.5 Üst | 55 | 23 / 21 | 0.71213 / 0.74285 | 0.51777 / 0.54622 |
| Dep 1.5 Üst | 55 | 39 / 41 | 0.57850 / 0.58563 | 0.39312 / 0.39850 |
