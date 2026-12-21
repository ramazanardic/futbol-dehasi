# Pro: xG katkısı

86 maç önü kontrol kaydı; 80 tamamlanan ortak maç.

Aynı Pro yapısı ve geçmiş skorlar; kontrolde yalnız geçmiş xG sütunları çıkarıldı. Arşivdeki HxG/AxG kullanılır; bu deney tek başına Understat etkisini ölçmez.
Tahminler maçtan en az 60 dakika önce ve birbirinden en fazla 5 dakika arayla dondurulur. Eski maçlara tahmin üretilmez; sonuçlar yalnız 90 dakika içindir.
Küçük örneklerde fark yön gösterir, üstünlük kanıtlamaz. Canlı seçimleri değiştirmez.

| Pazar | Maç | Doğru xG / kontrol | Log-loss xG / kontrol | Brier xG / kontrol |
|---|---:|---:|---:|---:|
| 1X2 | 80 | 43 / 44 | 1.01016 / 1.03446 | 0.60472 / 0.62371 |
| MS X | 80 | 56 / 56 | 0.63194 / 0.64119 | 0.43505 / 0.44112 |
| 1.5 Üst | 80 | 65 / 65 | 0.48312 / 0.49647 | 0.30515 / 0.31373 |
| 2.5 Üst | 80 | 49 / 51 | 0.67401 / 0.68353 | 0.48096 / 0.49028 |
| 3.5 Üst | 80 | 50 / 50 | 0.63333 / 0.63827 | 0.44506 / 0.45072 |
| 4.5 Üst | 80 | 60 / 60 | 0.54966 / 0.55418 | 0.36872 / 0.37241 |
| KG Var | 80 | 48 / 48 | 0.66956 / 0.67354 | 0.47653 / 0.48047 |
| Ev 1.5 Üst | 80 | 41 / 36 | 0.67800 / 0.70224 | 0.48494 / 0.50818 |
| Dep 1.5 Üst | 80 | 56 / 58 | 0.58505 / 0.60158 | 0.39875 / 0.41279 |
