# Pro: xG katkısı

81 maç önü kontrol kaydı; 53 tamamlanan ortak maç.

Aynı Pro yapısı ve geçmiş skorlar; kontrolde yalnız geçmiş xG sütunları çıkarıldı. Arşivdeki HxG/AxG kullanılır; bu deney tek başına Understat etkisini ölçmez.
Tahminler maçtan en az 60 dakika önce ve birbirinden en fazla 5 dakika arayla dondurulur. Eski maçlara tahmin üretilmez; sonuçlar yalnız 90 dakika içindir.
Küçük örneklerde fark yön gösterir, üstünlük kanıtlamaz. Canlı seçimleri değiştirmez.

| Pazar | Maç | Doğru xG / kontrol | Log-loss xG / kontrol | Brier xG / kontrol |
|---|---:|---:|---:|---:|
| 1X2 | 53 | 28 / 29 | 1.03178 / 1.05870 | 0.62069 / 0.64065 |
| MS X | 53 | 38 / 38 | 0.62200 / 0.62960 | 0.42435 / 0.42929 |
| 1.5 Üst | 53 | 45 / 45 | 0.44532 / 0.45952 | 0.27028 / 0.27986 |
| 2.5 Üst | 53 | 30 / 33 | 0.68644 / 0.69108 | 0.49327 / 0.49778 |
| 3.5 Üst | 53 | 33 / 33 | 0.65317 / 0.65583 | 0.46288 / 0.46643 |
| 4.5 Üst | 53 | 40 / 40 | 0.56068 / 0.57215 | 0.37378 / 0.38117 |
| KG Var | 53 | 33 / 32 | 0.67048 / 0.67478 | 0.47741 / 0.48168 |
| Ev 1.5 Üst | 53 | 22 / 20 | 0.71534 / 0.74589 | 0.52091 / 0.54911 |
| Dep 1.5 Üst | 53 | 38 / 39 | 0.57970 / 0.58948 | 0.39438 / 0.40219 |
