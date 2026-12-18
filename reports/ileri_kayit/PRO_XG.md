# Pro: xG katkısı

4 maç önü kontrol kaydı; 2 tamamlanan ortak maç.

Aynı Pro yapısı ve geçmiş skorlar; kontrolde yalnız geçmiş xG sütunları çıkarıldı. Arşivdeki HxG/AxG kullanılır; bu deney tek başına Understat etkisini ölçmez.
Tahminler maçtan en az 60 dakika önce ve birbirinden en fazla 5 dakika arayla dondurulur. Eski maçlara tahmin üretilmez; sonuçlar yalnız 90 dakika içindir.
Küçük örneklerde fark yön gösterir, üstünlük kanıtlamaz. Canlı seçimleri değiştirmez.

| Pazar | Maç | Doğru xG / kontrol | Log-loss xG / kontrol | Brier xG / kontrol |
|---|---:|---:|---:|---:|
| 1X2 | 2 | 1 / 1 | 1.13708 / 1.09932 | 0.68956 / 0.66396 |
| MS X | 2 | 1 / 1 | 0.83228 / 0.82686 | 0.62205 / 0.61825 |
| 1.5 Üst | 2 | 1 / 1 | 0.83698 / 0.81992 | 0.62791 / 0.61625 |
| 2.5 Üst | 2 | 1 / 1 | 0.63773 / 0.62520 | 0.44596 / 0.43372 |
| 3.5 Üst | 2 | 1 / 1 | 0.61832 / 0.59998 | 0.42987 / 0.41252 |
| 4.5 Üst | 2 | 1 / 1 | 0.75320 / 0.72792 | 0.56619 / 0.54714 |
| KG Var | 2 | 1 / 1 | 0.65896 / 0.65014 | 0.46683 / 0.45818 |
| Ev 1.5 Üst | 2 | 1 / 1 | 0.60262 / 0.60239 | 0.41236 / 0.41354 |
| Dep 1.5 Üst | 2 | 2 / 2 | 0.65498 / 0.63655 | 0.46186 / 0.44354 |
