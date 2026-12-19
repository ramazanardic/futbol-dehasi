# Pro: xG katkısı

37 maç önü kontrol kaydı; 4 tamamlanan ortak maç.

Aynı Pro yapısı ve geçmiş skorlar; kontrolde yalnız geçmiş xG sütunları çıkarıldı. Arşivdeki HxG/AxG kullanılır; bu deney tek başına Understat etkisini ölçmez.
Tahminler maçtan en az 60 dakika önce ve birbirinden en fazla 5 dakika arayla dondurulur. Eski maçlara tahmin üretilmez; sonuçlar yalnız 90 dakika içindir.
Küçük örneklerde fark yön gösterir, üstünlük kanıtlamaz. Canlı seçimleri değiştirmez.

| Pazar | Maç | Doğru xG / kontrol | Log-loss xG / kontrol | Brier xG / kontrol |
|---|---:|---:|---:|---:|
| 1X2 | 4 | 3 / 3 | 0.92309 / 0.91768 | 0.53842 / 0.53571 |
| MS X | 4 | 3 / 3 | 0.56317 / 0.56751 | 0.37600 / 0.37950 |
| 1.5 Üst | 4 | 3 / 3 | 0.55467 / 0.55445 | 0.37089 / 0.37122 |
| 2.5 Üst | 4 | 1 / 2 | 0.68753 / 0.66831 | 0.49504 / 0.47599 |
| 3.5 Üst | 4 | 3 / 3 | 0.48856 / 0.46776 | 0.30607 / 0.28783 |
| 4.5 Üst | 4 | 3 / 3 | 0.45335 / 0.43282 | 0.30358 / 0.29039 |
| KG Var | 4 | 1 / 1 | 0.71786 / 0.70539 | 0.52511 / 0.51277 |
| Ev 1.5 Üst | 4 | 1 / 1 | 0.65873 / 0.67695 | 0.46703 / 0.48591 |
| Dep 1.5 Üst | 4 | 4 / 4 | 0.51112 / 0.49795 | 0.32569 / 0.31327 |
