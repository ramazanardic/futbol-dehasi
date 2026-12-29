# Pro: xG katkısı

166 maç önü kontrol kaydı; 166 tamamlanan ortak maç.

Aynı Pro yapısı ve geçmiş skorlar; kontrolde yalnız geçmiş xG sütunları çıkarıldı. Arşivdeki HxG/AxG kullanılır; bu deney tek başına Understat etkisini ölçmez.
Tahminler maçtan en az 60 dakika önce ve birbirinden en fazla 5 dakika arayla dondurulur. Eski maçlara tahmin üretilmez; sonuçlar yalnız 90 dakika içindir.
Küçük örneklerde fark yön gösterir, üstünlük kanıtlamaz. Canlı seçimleri değiştirmez.

| Pazar | Maç | Doğru xG / kontrol | Log-loss xG / kontrol | Brier xG / kontrol |
|---|---:|---:|---:|---:|
| 1X2 | 166 | 81 / 82 | 1.02872 / 1.04924 | 0.61974 / 0.63579 |
| MS X | 166 | 117 / 117 | 0.62120 / 0.62840 | 0.42686 / 0.43186 |
| 1.5 Üst | 166 | 133 / 133 | 0.50192 / 0.51005 | 0.32111 / 0.32680 |
| 2.5 Üst | 166 | 97 / 98 | 0.68284 / 0.68502 | 0.48968 / 0.49173 |
| 3.5 Üst | 166 | 106 / 105 | 0.63717 / 0.63493 | 0.44743 / 0.44631 |
| 4.5 Üst | 166 | 132 / 132 | 0.49106 / 0.49208 | 0.31677 / 0.31804 |
| KG Var | 166 | 99 / 100 | 0.67411 / 0.67385 | 0.48103 / 0.48079 |
| Ev 1.5 Üst | 166 | 91 / 85 | 0.67240 / 0.68434 | 0.47885 / 0.49126 |
| Dep 1.5 Üst | 166 | 107 / 109 | 0.62265 / 0.63558 | 0.43367 / 0.44478 |
