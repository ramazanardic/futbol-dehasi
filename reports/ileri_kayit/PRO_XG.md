# Pro: xG katkısı

81 maç önü kontrol kaydı; 59 tamamlanan ortak maç.

Aynı Pro yapısı ve geçmiş skorlar; kontrolde yalnız geçmiş xG sütunları çıkarıldı. Arşivdeki HxG/AxG kullanılır; bu deney tek başına Understat etkisini ölçmez.
Tahminler maçtan en az 60 dakika önce ve birbirinden en fazla 5 dakika arayla dondurulur. Eski maçlara tahmin üretilmez; sonuçlar yalnız 90 dakika içindir.
Küçük örneklerde fark yön gösterir, üstünlük kanıtlamaz. Canlı seçimleri değiştirmez.

| Pazar | Maç | Doğru xG / kontrol | Log-loss xG / kontrol | Brier xG / kontrol |
|---|---:|---:|---:|---:|
| 1X2 | 59 | 32 / 33 | 1.03023 / 1.05134 | 0.61978 / 0.63564 |
| MS X | 59 | 42 / 42 | 0.62602 / 0.63204 | 0.42840 / 0.43219 |
| 1.5 Üst | 59 | 50 / 50 | 0.44124 / 0.45475 | 0.26767 / 0.27678 |
| 2.5 Üst | 59 | 35 / 38 | 0.67948 / 0.68486 | 0.48637 / 0.49163 |
| 3.5 Üst | 59 | 36 / 36 | 0.65370 / 0.65604 | 0.46376 / 0.46697 |
| 4.5 Üst | 59 | 44 / 44 | 0.56700 / 0.57356 | 0.38079 / 0.38508 |
| KG Var | 59 | 38 / 38 | 0.66225 / 0.66690 | 0.46925 / 0.47387 |
| Ev 1.5 Üst | 59 | 27 / 23 | 0.70377 / 0.73469 | 0.50955 / 0.53856 |
| Dep 1.5 Üst | 59 | 41 / 43 | 0.58586 / 0.59192 | 0.40018 / 0.40487 |
