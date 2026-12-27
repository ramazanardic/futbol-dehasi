# Pro: xG katkısı

142 maç önü kontrol kaydı; 135 tamamlanan ortak maç.

Aynı Pro yapısı ve geçmiş skorlar; kontrolde yalnız geçmiş xG sütunları çıkarıldı. Arşivdeki HxG/AxG kullanılır; bu deney tek başına Understat etkisini ölçmez.
Tahminler maçtan en az 60 dakika önce ve birbirinden en fazla 5 dakika arayla dondurulur. Eski maçlara tahmin üretilmez; sonuçlar yalnız 90 dakika içindir.
Küçük örneklerde fark yön gösterir, üstünlük kanıtlamaz. Canlı seçimleri değiştirmez.

| Pazar | Maç | Doğru xG / kontrol | Log-loss xG / kontrol | Brier xG / kontrol |
|---|---:|---:|---:|---:|
| 1X2 | 135 | 65 / 66 | 1.03305 / 1.05828 | 0.62319 / 0.64222 |
| MS X | 135 | 94 / 94 | 0.63390 / 0.64084 | 0.43767 / 0.44238 |
| 1.5 Üst | 135 | 109 / 109 | 0.49351 / 0.50331 | 0.31361 / 0.32017 |
| 2.5 Üst | 135 | 82 / 82 | 0.68201 / 0.68641 | 0.48885 / 0.49306 |
| 3.5 Üst | 135 | 86 / 85 | 0.63180 / 0.63253 | 0.44309 / 0.44470 |
| 4.5 Üst | 135 | 106 / 106 | 0.50209 / 0.50369 | 0.32710 / 0.32890 |
| KG Var | 135 | 82 / 84 | 0.67133 / 0.67200 | 0.47827 / 0.47892 |
| Ev 1.5 Üst | 135 | 74 / 68 | 0.67634 / 0.69135 | 0.48194 / 0.49733 |
| Dep 1.5 Üst | 135 | 89 / 91 | 0.61451 / 0.63012 | 0.42633 / 0.43971 |
