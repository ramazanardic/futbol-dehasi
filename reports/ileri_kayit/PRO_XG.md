# Pro: xG katkısı

166 maç önü kontrol kaydı; 144 tamamlanan ortak maç.

Aynı Pro yapısı ve geçmiş skorlar; kontrolde yalnız geçmiş xG sütunları çıkarıldı. Arşivdeki HxG/AxG kullanılır; bu deney tek başına Understat etkisini ölçmez.
Tahminler maçtan en az 60 dakika önce ve birbirinden en fazla 5 dakika arayla dondurulur. Eski maçlara tahmin üretilmez; sonuçlar yalnız 90 dakika içindir.
Küçük örneklerde fark yön gösterir, üstünlük kanıtlamaz. Canlı seçimleri değiştirmez.

| Pazar | Maç | Doğru xG / kontrol | Log-loss xG / kontrol | Brier xG / kontrol |
|---|---:|---:|---:|---:|
| 1X2 | 144 | 69 / 71 | 1.02905 / 1.04838 | 0.62043 / 0.63544 |
| MS X | 144 | 102 / 102 | 0.61986 / 0.62659 | 0.42513 / 0.42971 |
| 1.5 Üst | 144 | 117 / 117 | 0.48763 / 0.49560 | 0.30837 / 0.31371 |
| 2.5 Üst | 144 | 86 / 87 | 0.68361 / 0.68663 | 0.49044 / 0.49328 |
| 3.5 Üst | 144 | 92 / 91 | 0.63452 / 0.63503 | 0.44520 / 0.44665 |
| 4.5 Üst | 144 | 114 / 114 | 0.49511 / 0.49842 | 0.32039 / 0.32312 |
| KG Var | 144 | 86 / 88 | 0.67324 / 0.67353 | 0.48017 / 0.48045 |
| Ev 1.5 Üst | 144 | 78 / 72 | 0.67676 / 0.68799 | 0.48265 / 0.49436 |
| Dep 1.5 Üst | 144 | 95 / 97 | 0.61030 / 0.62473 | 0.42277 / 0.43501 |
