# Pro: xG katkısı

128 maç önü kontrol kaydı; 126 tamamlanan ortak maç.

Aynı Pro yapısı ve geçmiş skorlar; kontrolde yalnız geçmiş xG sütunları çıkarıldı. Arşivdeki HxG/AxG kullanılır; bu deney tek başına Understat etkisini ölçmez.
Tahminler maçtan en az 60 dakika önce ve birbirinden en fazla 5 dakika arayla dondurulur. Eski maçlara tahmin üretilmez; sonuçlar yalnız 90 dakika içindir.
Küçük örneklerde fark yön gösterir, üstünlük kanıtlamaz. Canlı seçimleri değiştirmez.

| Pazar | Maç | Doğru xG / kontrol | Log-loss xG / kontrol | Brier xG / kontrol |
|---|---:|---:|---:|---:|
| 1X2 | 126 | 60 / 62 | 1.04097 / 1.06698 | 0.62912 / 0.64874 |
| MS X | 126 | 87 / 87 | 0.64102 / 0.64903 | 0.44387 / 0.44929 |
| 1.5 Üst | 126 | 103 / 103 | 0.48092 / 0.48957 | 0.30253 / 0.30830 |
| 2.5 Üst | 126 | 77 / 76 | 0.68156 / 0.68615 | 0.48841 / 0.49286 |
| 3.5 Üst | 126 | 80 / 79 | 0.63527 / 0.63759 | 0.44615 / 0.44909 |
| 4.5 Üst | 126 | 98 / 98 | 0.51508 / 0.51541 | 0.33745 / 0.33819 |
| KG Var | 126 | 76 / 78 | 0.67246 / 0.67363 | 0.47938 / 0.48052 |
| Ev 1.5 Üst | 126 | 67 / 61 | 0.68394 / 0.69983 | 0.48898 / 0.50523 |
| Dep 1.5 Üst | 126 | 83 / 85 | 0.61202 / 0.62761 | 0.42409 / 0.43753 |
