# Alt liglerde ücretsiz geçmiş veri katkısı

`scripts/alt_lig_gecmis_katki.py`. 2019-22 eğitim, 2023+ test. Geçmiş özellikleri: sonuçlardan kendi Elo farkımız ve son 6 maç gol farkı. Log-loss farkı eksiyse geçmiş veri fiyata bir şey katıyor.

| Grup | Test maçı | Log-loss fiyat | fiyat + geçmiş | yalnız geçmiş | Fark (±%95) | Değer CLV fiyat | Değer CLV fiyat+geçmiş |
|---|---:|---:|---:|---:|---:|---:|---:|
| alt | 10290 | 1.0373 | 1.0373 | 1.0563 | -0.00003 ±0.00057 | +3.80% ±0.71% (n=675) | +0.79% ±0.42% (n=1715) |
| ek | 13421 | 1.0085 | 1.0085 | 1.0316 | -0.00004 ±0.00028 | +7.33% ±0.37% (n=1762) | +5.70% ±0.30% (n=2321) |

**Karar:** Geçmiş veri hiçbir grupta fiyatı anlamlı iyileştirmiyor; modele eklenmedi.
