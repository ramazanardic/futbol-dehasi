# Pro: xG katkısı

201 maç önü kontrol kaydı; 196 tamamlanan ortak maç.

Aynı Pro yapısı ve geçmiş skorlar; kontrolde yalnız geçmiş xG sütunları çıkarıldı. Arşivdeki HxG/AxG kullanılır; bu deney tek başına Understat etkisini ölçmez.
Tahminler maçtan en az 60 dakika önce ve birbirinden en fazla 5 dakika arayla dondurulur. Eski maçlara tahmin üretilmez; sonuçlar yalnız 90 dakika içindir.
Küçük örneklerde fark yön gösterir, üstünlük kanıtlamaz. Canlı seçimleri değiştirmez.

| Pazar | Maç | Doğru xG / kontrol | Log-loss xG / kontrol | Brier xG / kontrol |
|---|---:|---:|---:|---:|
| 1X2 | 196 | 100 / 101 | 1.00966 / 1.02847 | 0.60549 / 0.62039 |
| MS X | 196 | 142 / 142 | 0.59854 / 0.60526 | 0.40639 / 0.41085 |
| 1.5 Üst | 196 | 157 / 157 | 0.50256 / 0.51141 | 0.32145 / 0.32727 |
| 2.5 Üst | 196 | 116 / 115 | 0.68175 / 0.68480 | 0.48860 / 0.49143 |
| 3.5 Üst | 196 | 130 / 128 | 0.61944 / 0.61820 | 0.43081 / 0.43059 |
| 4.5 Üst | 196 | 159 / 159 | 0.46670 / 0.46998 | 0.29682 / 0.29958 |
| KG Var | 196 | 114 / 115 | 0.67835 / 0.68043 | 0.48525 / 0.48731 |
| Ev 1.5 Üst | 196 | 115 / 108 | 0.65212 / 0.66245 | 0.45976 / 0.47068 |
| Dep 1.5 Üst | 196 | 131 / 131 | 0.61827 / 0.63104 | 0.42924 / 0.44019 |
