# İlk 11 zamanlaması: kadroya göre güncelleme kapanışa göre kazandırıyor mu?

Üreten: `python scripts/ilk11_zamanlama_olcum.py` (her pazartesi `haftalik-karne` ile yenilenir). Ölçüm amaçlıdır; canlı motor ve defter değişmez. Erken fiyat: ilk 11 kabul anından önceki son keskin fiyat; kapanış: aynı kaynağın başlamadan önceki son fiyatı; güncelleme: canlı kuralın eksik düzenli oyuncu kaydırması. Fark negatifse güncelleme iyi. Aralıklar %95, maç kümeli bootstrap.

Eşleşen maç: 230; düzenli oyuncu eksiği olan: 228; sonucu doğrulanan: 200.

| Pazar | Kapanışa yaklaşma KL(pc‖p1) − KL(pc‖p0) | Log-loss güncelleme − erken | Log-loss kapanış − erken (başvuru) | Yön korelasyonu %95 | Eğim %95 | Yön isabeti | ort. abs güncelleme | ort. abs hareket |
|---|---|---|---|---|---|---:|---:|---:|
| MS | +0.00006 [-0.00010, +0.00022] (n=228) | +0.00084 [-0.00278, +0.00453] (n=198) | -0.00416 [-0.01151, +0.00260] (n=198) | +0.281 [+0.167, +0.388] | +0.49 [+0.28, +0.71] | 0.596 | 0.0090 | 0.0129 |
| 2.5 | +0.00025 [+0.00009, +0.00043] (n=227) | +0.00117 [-0.00319, +0.00538] (n=198) | -0.00002 [-0.00523, +0.00531] (n=198) | +0.166 [+0.016, +0.308] | +0.18 [-0.01, +0.37] | 0.551 | 0.0102 | 0.0123 |

Eğim: kapanış hareketinin güncellemeye oranı (y = b·x). b > 0 yön doğru; b = 1 güncellemenin büyüklüğü kapanışla uyumlu; b < 1 güncelleme kapanışın gittiğinden fazla. Ev sahibi (MS 1) ve 2.5 Üst olasılığı.

Yorum kuralı: aralık sıfırı dışlamıyorsa güncellemenin kapanışa göre kazancı kanıtlanmış değildir. Örneklem küçükken (birkaç yüz maç) yalnız büyük etkiler görülebilir; ilk 11 eksik etkisi ise küçüktür.
