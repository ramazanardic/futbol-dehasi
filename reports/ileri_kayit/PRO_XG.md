# Pro: xG katkısı

128 maç önü kontrol kaydı; 125 tamamlanan ortak maç.

Aynı Pro yapısı ve geçmiş skorlar; kontrolde yalnız geçmiş xG sütunları çıkarıldı. Arşivdeki HxG/AxG kullanılır; bu deney tek başına Understat etkisini ölçmez.
Tahminler maçtan en az 60 dakika önce ve birbirinden en fazla 5 dakika arayla dondurulur. Eski maçlara tahmin üretilmez; sonuçlar yalnız 90 dakika içindir.
Küçük örneklerde fark yön gösterir, üstünlük kanıtlamaz. Canlı seçimleri değiştirmez.

| Pazar | Maç | Doğru xG / kontrol | Log-loss xG / kontrol | Brier xG / kontrol |
|---|---:|---:|---:|---:|
| 1X2 | 125 | 60 / 62 | 1.03961 / 1.06622 | 0.62823 / 0.64823 |
| MS X | 125 | 87 / 87 | 0.63645 / 0.64493 | 0.43953 / 0.44533 |
| 1.5 Üst | 125 | 102 / 102 | 0.48216 / 0.49042 | 0.30372 / 0.30915 |
| 2.5 Üst | 125 | 76 / 75 | 0.68188 / 0.68712 | 0.48873 / 0.49382 |
| 3.5 Üst | 125 | 79 / 78 | 0.63815 / 0.64092 | 0.44879 / 0.45205 |
| 4.5 Üst | 125 | 97 / 97 | 0.51835 / 0.51892 | 0.33999 / 0.34081 |
| KG Var | 125 | 75 / 78 | 0.67269 / 0.67344 | 0.47960 / 0.48034 |
| Ev 1.5 Üst | 125 | 66 / 60 | 0.68603 / 0.70190 | 0.49099 / 0.50723 |
| Dep 1.5 Üst | 125 | 82 / 84 | 0.61320 / 0.62993 | 0.42527 / 0.43971 |
