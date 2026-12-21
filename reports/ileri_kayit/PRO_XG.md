# Pro: xG katkısı

87 maç önü kontrol kaydı; 86 tamamlanan ortak maç.

Aynı Pro yapısı ve geçmiş skorlar; kontrolde yalnız geçmiş xG sütunları çıkarıldı. Arşivdeki HxG/AxG kullanılır; bu deney tek başına Understat etkisini ölçmez.
Tahminler maçtan en az 60 dakika önce ve birbirinden en fazla 5 dakika arayla dondurulur. Eski maçlara tahmin üretilmez; sonuçlar yalnız 90 dakika içindir.
Küçük örneklerde fark yön gösterir, üstünlük kanıtlamaz. Canlı seçimleri değiştirmez.

| Pazar | Maç | Doğru xG / kontrol | Log-loss xG / kontrol | Brier xG / kontrol |
|---|---:|---:|---:|---:|
| 1X2 | 86 | 46 / 47 | 0.99848 / 1.02661 | 0.59668 / 0.61802 |
| MS X | 86 | 62 / 62 | 0.60567 / 0.61414 | 0.41201 / 0.41767 |
| 1.5 Üst | 86 | 70 / 70 | 0.47728 / 0.48769 | 0.30082 / 0.30736 |
| 2.5 Üst | 86 | 54 / 56 | 0.67348 / 0.68221 | 0.48039 / 0.48888 |
| 3.5 Üst | 86 | 53 / 52 | 0.64056 / 0.64257 | 0.45184 / 0.45489 |
| 4.5 Üst | 86 | 64 / 64 | 0.55525 / 0.55534 | 0.37398 / 0.37470 |
| KG Var | 86 | 52 / 53 | 0.67073 / 0.67406 | 0.47767 / 0.48090 |
| Ev 1.5 Üst | 86 | 44 / 38 | 0.70011 / 0.72475 | 0.50320 / 0.52755 |
| Dep 1.5 Üst | 86 | 60 / 62 | 0.58314 / 0.59672 | 0.39697 / 0.40855 |
