# Pro: xG katkısı

128 maç önü kontrol kaydı; 127 tamamlanan ortak maç.

Aynı Pro yapısı ve geçmiş skorlar; kontrolde yalnız geçmiş xG sütunları çıkarıldı. Arşivdeki HxG/AxG kullanılır; bu deney tek başına Understat etkisini ölçmez.
Tahminler maçtan en az 60 dakika önce ve birbirinden en fazla 5 dakika arayla dondurulur. Eski maçlara tahmin üretilmez; sonuçlar yalnız 90 dakika içindir.
Küçük örneklerde fark yön gösterir, üstünlük kanıtlamaz. Canlı seçimleri değiştirmez.

| Pazar | Maç | Doğru xG / kontrol | Log-loss xG / kontrol | Brier xG / kontrol |
|---|---:|---:|---:|---:|
| 1X2 | 127 | 61 / 63 | 1.03604 / 1.06132 | 0.62553 / 0.64466 |
| MS X | 127 | 88 / 88 | 0.63757 / 0.64538 | 0.44091 / 0.44621 |
| 1.5 Üst | 127 | 104 / 104 | 0.47874 / 0.48732 | 0.30069 / 0.30641 |
| 2.5 Üst | 127 | 78 / 77 | 0.68043 / 0.68506 | 0.48729 / 0.49178 |
| 3.5 Üst | 127 | 80 / 79 | 0.63783 / 0.64025 | 0.44864 / 0.45166 |
| 4.5 Üst | 127 | 98 / 98 | 0.52290 / 0.52333 | 0.34434 / 0.34515 |
| KG Var | 127 | 77 / 79 | 0.67185 / 0.67326 | 0.47877 / 0.48015 |
| Ev 1.5 Üst | 127 | 68 / 62 | 0.68079 / 0.69613 | 0.48609 / 0.50192 |
| Dep 1.5 Üst | 127 | 84 / 86 | 0.61078 / 0.62600 | 0.42286 / 0.43596 |
