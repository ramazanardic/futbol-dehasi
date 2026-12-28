# İlk 11 zamanlaması: kadroya göre güncelleme kapanışa göre kazandırıyor mu?

Üreten: `python scripts/ilk11_zamanlama_olcum.py` (her pazartesi `haftalik-karne` ile yenilenir). Ölçüm amaçlıdır; canlı motor ve defter değişmez. Erken fiyat: ilk 11 kabul anından önceki son keskin fiyat; kapanış: aynı kaynağın başlamadan önceki son fiyatı; güncelleme: canlı kuralın eksik düzenli oyuncu kaydırması. Fark negatifse güncelleme iyi. Aralıklar %95, maç kümeli bootstrap.

Eşleşen maç: 398; düzenli oyuncu eksiği olan: 394; sonucu doğrulanan: 376.

| Pazar | Kapanışa yaklaşma KL(pc‖p1) − KL(pc‖p0) | Log-loss güncelleme − erken | Log-loss kapanış − erken (başvuru) | Yön korelasyonu %95 | Eğim %95 | Yön isabeti | ort. abs güncelleme | ort. abs hareket |
|---|---|---|---|---|---|---:|---:|---:|
| MS | +0.00008 [-0.00005, +0.00022] (n=394) | +0.00140 [-0.00127, +0.00402] (n=372) | -0.00326 [-0.00897, +0.00214] (n=372) | +0.248 [+0.165, +0.326] | +0.43 [+0.28, +0.60] | 0.546 | 0.0092 | 0.0142 |
| 2.5 | +0.00026 [+0.00013, +0.00039] (n=390) | +0.00080 [-0.00205, +0.00379] (n=370) | +0.00166 [-0.00232, +0.00558] (n=370) | +0.191 [+0.096, +0.290] | +0.20 [+0.07, +0.33] | 0.518 | 0.0105 | 0.0123 |

Eğim: kapanış hareketinin güncellemeye oranı (y = b·x). b > 0 yön doğru; b = 1 güncellemenin büyüklüğü kapanışla uyumlu; b < 1 güncelleme kapanışın gittiğinden fazla. Ev sahibi (MS 1) ve 2.5 Üst olasılığı.

Yorum kuralı: aralık sıfırı dışlamıyorsa güncellemenin kapanışa göre kazancı kanıtlanmış değildir. Örneklem küçükken (birkaç yüz maç) yalnız büyük etkiler görülebilir; ilk 11 eksik etkisi ise küçüktür.
