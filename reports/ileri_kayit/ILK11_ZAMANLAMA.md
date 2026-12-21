# İlk 11 zamanlaması: kadroya göre güncelleme kapanışa göre kazandırıyor mu?

Üreten: `python scripts/ilk11_zamanlama_olcum.py` (her pazartesi `haftalik-karne` ile yenilenir). Ölçüm amaçlıdır; canlı motor ve defter değişmez. Erken fiyat: ilk 11 kabul anından önceki son keskin fiyat; kapanış: aynı kaynağın başlamadan önceki son fiyatı; güncelleme: canlı kuralın eksik düzenli oyuncu kaydırması. Fark negatifse güncelleme iyi. Aralıklar %95, maç kümeli bootstrap.

Eşleşen maç: 333; düzenli oyuncu eksiği olan: 330; sonucu doğrulanan: 313.

| Pazar | Kapanışa yaklaşma KL(pc‖p1) − KL(pc‖p0) | Log-loss güncelleme − erken | Log-loss kapanış − erken (başvuru) | Yön korelasyonu %95 | Eğim %95 | Yön isabeti | ort. abs güncelleme | ort. abs hareket |
|---|---|---|---|---|---|---:|---:|---:|
| MS | +0.00010 [-0.00005, +0.00026] (n=330) | +0.00033 [-0.00264, +0.00332] (n=310) | -0.00562 [-0.01165, +0.00034] (n=310) | +0.232 [+0.139, +0.320] | +0.40 [+0.23, +0.57] | 0.533 | 0.0093 | 0.0137 |
| 2.5 | +0.00026 [+0.00012, +0.00040] (n=326) | +0.00088 [-0.00235, +0.00423] (n=308) | +0.00102 [-0.00349, +0.00565] (n=308) | +0.188 [+0.082, +0.302] | +0.19 [+0.05, +0.34] | 0.525 | 0.0105 | 0.0125 |

Eğim: kapanış hareketinin güncellemeye oranı (y = b·x). b > 0 yön doğru; b = 1 güncellemenin büyüklüğü kapanışla uyumlu; b < 1 güncelleme kapanışın gittiğinden fazla. Ev sahibi (MS 1) ve 2.5 Üst olasılığı.

Yorum kuralı: aralık sıfırı dışlamıyorsa güncellemenin kapanışa göre kazancı kanıtlanmış değildir. Örneklem küçükken (birkaç yüz maç) yalnız büyük etkiler görülebilir; ilk 11 eksik etkisi ise küçüktür.
