# Kabul kapısı — mevcut ölçümler ve 2026 holdout (29 Kas 2026)

Kural: yeni katman ancak holdout'ta log-loss %95 GA ile düşerse ve Brier güvenle kötüleşmezse üretime alınır.
Yalnız özet istatistik varsa güven aralığı kurulamaz; terfi yoktur.

| Kaynak | n | Terfi | Gerekçe |
|---|---:|---|---|
| `gfi_etki_2026-11-28:p_lig` | 1164 | HAYIR | özet: banko diliminde log-loss kötüleşiyor (+0.011500); terfi yok |
| `gfi_etki_2026-11-28:p_form` | 1164 | HAYIR | özet: banko diliminde log-loss kötüleşiyor (+0.011600); terfi yok |
| `gfi_etki_2026-11-28:p_lig_gol` | 1164 | HAYIR | özet: banko diliminde log-loss kötüleşiyor (+0.002500); terfi yok |
| `gfi_etki_2026-11-28:p_lig_w08` | 1164 | HAYIR | özet: banko diliminde log-loss kötüleşiyor (+0.003600); terfi yok |
| `holdout_2026:second_half_btts:poisson_split` | 9376 | HAYIR | log-loss GA sıfırı kesiyor veya iyileşmiyor (fark +0.000286, GA [-0.001055, +0.001683]) |
| `holdout_2026:second_half_btts:eb_poisson_blend` | 9376 | HAYIR | log-loss GA sıfırı kesiyor veya iyileşmiyor (fark -0.000214, GA [-0.001297, +0.000986]) |
| `holdout_2026:both_halves_btts:poisson_split` | 9376 | HAYIR | log-loss GA sıfırı kesiyor veya iyileşmiyor (fark -0.000241, GA [-0.001295, +0.000868]) |
| `holdout_2026:both_halves_btts:eb_poisson_blend` | 9376 | HAYIR | log-loss GA sıfırı kesiyor veya iyileşmiyor (fark -0.000794, GA [-0.001739, +0.000221]) |

Terfi: 0 / 8. Hiçbir aday üretime alınmadı.

