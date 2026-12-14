# TimesFM 2.5 · 14 Aralık 2026 pilotu

[Sayısal sonuçlar ve kırılımlar](timesfm_pilot_2026_12_14.json). [Model kartı ve sabit revizyon](https://huggingface.co/google/timesfm-2.5-200m-pytorch/tree/1d952420fba87f3c6dee4f240de0f1a0fbc790e3).

12–13 Aralık Nesine arşivinden, sıkı koşulu karşılayan **104 erkek futbolu maçı**. Amaç maç sonucunu tahmin etmek değil: başlama anından 60 dakika önce bilinen veriden son maç önü 1X2 bülten fiyatlarının marjdan arındırılmış olasılıklarını öngörmek. Zaman ızgarası 10 dakika, bağlam 18 nokta. Test geçmiş veriyle ve yeniden eğitim olmadan yapıldı; ileriye dönük veya bağımsız bir doğrulama değildir.

| Yöntem | MAE (yüzde puan) | RMSE (yüzde puan) |
|---|---:|---:|
| Son gözlemi koru | 1,70 | 2,64 |
| Son üç ızgara noktasının ortalaması | 1,85 | 2,79 |
| TimesFM 2.5 | 1,90 | 2,79 |

TimesFM, son gözlemi korumaya karşı 27 maçta daha düşük, 60 maçta daha yüksek hata verdi; 17 eşitlik. Bu pilotta **üretime eklenmedi**. Model ağırlıkları ve ham bülten verisi burada yeniden yayımlanmıyor.
