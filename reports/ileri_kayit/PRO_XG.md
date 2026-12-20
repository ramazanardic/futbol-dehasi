# Pro: xG katkısı

56 maç önü kontrol kaydı; 49 tamamlanan ortak maç.

Aynı Pro yapısı ve geçmiş skorlar; kontrolde yalnız geçmiş xG sütunları çıkarıldı. Arşivdeki HxG/AxG kullanılır; bu deney tek başına Understat etkisini ölçmez.
Tahminler maçtan en az 60 dakika önce ve birbirinden en fazla 5 dakika arayla dondurulur. Eski maçlara tahmin üretilmez; sonuçlar yalnız 90 dakika içindir.
Küçük örneklerde fark yön gösterir, üstünlük kanıtlamaz. Canlı seçimleri değiştirmez.

| Pazar | Maç | Doğru xG / kontrol | Log-loss xG / kontrol | Brier xG / kontrol |
|---|---:|---:|---:|---:|
| 1X2 | 49 | 25 / 25 | 1.05470 / 1.08364 | 0.63704 / 0.65859 |
| MS X | 49 | 34 / 34 | 0.65081 / 0.65795 | 0.44985 / 0.45440 |
| 1.5 Üst | 49 | 41 / 41 | 0.46124 / 0.47484 | 0.28429 / 0.29339 |
| 2.5 Üst | 49 | 27 / 29 | 0.69083 / 0.69502 | 0.49764 / 0.50168 |
| 3.5 Üst | 49 | 30 / 30 | 0.65827 / 0.66117 | 0.46800 / 0.47190 |
| 4.5 Üst | 49 | 36 / 36 | 0.59100 / 0.60546 | 0.39935 / 0.40844 |
| KG Var | 49 | 32 / 31 | 0.66432 / 0.66963 | 0.47127 / 0.47655 |
| Ev 1.5 Üst | 49 | 18 / 17 | 0.73386 / 0.76871 | 0.53862 / 0.57073 |
| Dep 1.5 Üst | 49 | 36 / 37 | 0.57416 / 0.58291 | 0.38924 / 0.39593 |
