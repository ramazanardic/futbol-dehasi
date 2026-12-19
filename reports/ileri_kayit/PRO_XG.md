# Pro: xG katkısı

50 maç önü kontrol kaydı; 6 tamamlanan ortak maç.

Aynı Pro yapısı ve geçmiş skorlar; kontrolde yalnız geçmiş xG sütunları çıkarıldı. Arşivdeki HxG/AxG kullanılır; bu deney tek başına Understat etkisini ölçmez.
Tahminler maçtan en az 60 dakika önce ve birbirinden en fazla 5 dakika arayla dondurulur. Eski maçlara tahmin üretilmez; sonuçlar yalnız 90 dakika içindir.
Küçük örneklerde fark yön gösterir, üstünlük kanıtlamaz. Canlı seçimleri değiştirmez.

| Pazar | Maç | Doğru xG / kontrol | Log-loss xG / kontrol | Brier xG / kontrol |
|---|---:|---:|---:|---:|
| 1X2 | 6 | 5 / 5 | 0.82550 / 0.80577 | 0.46995 / 0.45709 |
| MS X | 6 | 5 / 5 | 0.47386 / 0.48080 | 0.29440 / 0.29975 |
| 1.5 Üst | 6 | 4 / 4 | 0.62720 / 0.61222 | 0.43912 / 0.42672 |
| 2.5 Üst | 6 | 3 / 4 | 0.66981 / 0.65421 | 0.47712 / 0.46170 |
| 3.5 Üst | 6 | 4 / 4 | 0.56258 / 0.55651 | 0.37854 / 0.37403 |
| 4.5 Üst | 6 | 4 / 4 | 0.62870 / 0.63510 | 0.44285 / 0.44473 |
| KG Var | 6 | 3 / 3 | 0.68419 / 0.67304 | 0.49138 / 0.48032 |
| Ev 1.5 Üst | 6 | 2 / 2 | 0.63807 / 0.62932 | 0.44711 / 0.44058 |
| Dep 1.5 Üst | 6 | 5 / 5 | 0.49083 / 0.47224 | 0.31594 / 0.30106 |
