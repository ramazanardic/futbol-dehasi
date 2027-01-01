# Pro: xG katkısı

201 maç önü kontrol kaydı; 200 tamamlanan ortak maç.

Aynı Pro yapısı ve geçmiş skorlar; kontrolde yalnız geçmiş xG sütunları çıkarıldı. Arşivdeki HxG/AxG kullanılır; bu deney tek başına Understat etkisini ölçmez.
Tahminler maçtan en az 60 dakika önce ve birbirinden en fazla 5 dakika arayla dondurulur. Eski maçlara tahmin üretilmez; sonuçlar yalnız 90 dakika içindir.
Küçük örneklerde fark yön gösterir, üstünlük kanıtlamaz. Canlı seçimleri değiştirmez.

| Pazar | Maç | Doğru xG / kontrol | Log-loss xG / kontrol | Brier xG / kontrol |
|---|---:|---:|---:|---:|
| 1X2 | 200 | 103 / 104 | 1.00654 / 1.02480 | 0.60326 / 0.61776 |
| MS X | 200 | 146 / 146 | 0.59298 / 0.59957 | 0.40128 / 0.40566 |
| 1.5 Üst | 200 | 161 / 161 | 0.49855 / 0.50737 | 0.31777 / 0.32360 |
| 2.5 Üst | 200 | 118 / 117 | 0.68242 / 0.68570 | 0.48927 / 0.49233 |
| 3.5 Üst | 200 | 132 / 130 | 0.62302 / 0.62238 | 0.43409 / 0.43421 |
| 4.5 Üst | 200 | 162 / 162 | 0.46848 / 0.47110 | 0.29843 / 0.30085 |
| KG Var | 200 | 117 / 117 | 0.67770 / 0.68000 | 0.48460 / 0.48687 |
| Ev 1.5 Üst | 200 | 117 / 110 | 0.65299 / 0.66310 | 0.46065 / 0.47136 |
| Dep 1.5 Üst | 200 | 133 / 133 | 0.61754 / 0.62957 | 0.42875 / 0.43910 |
