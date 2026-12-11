# Kapanış Motoru: piyasaya karşı ölçüm

Üretildi: 2026-12-11T11:41:50+00:00 · Test: 2023+ sezonları · Her sezon yalnız önceki sezonlarla fit edildi, takım durumları gün sonunda güncellendi (sızıntı yok). Düşük log-loss/RPS daha iyidir.

Fiyatlar: Pinnacle (bahis anı) = football-data'nın topladığı Pinnacle fiyatı (PS*); Pinnacle kapanış = PSC*; Bet365, Nesine gibi bir yumuşak büronun yerine kullanıldı.

## 1. Maç sonucu: piyasayı geçen bir şey var mı?

22,494 maç.

| Tahmin | Log-loss | RPS | Brier |
|---|---:|---:|---:|
| Pinnacle (bahis anı) | 0.99638 | 0.20231 | 0.59556 |
| Bet365 | 0.99665 | 0.20238 | 0.59573 |
| Kalibre piyasa (FLB) | 0.99635 | 0.20230 | 0.59553 |
| Piyasa + model düzeltmesi | 0.99644 | 0.20233 | 0.59559 |
| Pinnacle kapanış | 0.99286 | 0.20127 | 0.59317 |

Bahis anı Pinnacle'a göre log-loss farkı (negatif = daha iyi), %95 bootstrap aralığı:

- Piyasa + model düzeltmesi: +0.00006 [-0.00011, +0.00024]
- Kalibre piyasa (favori-sürpriz düzeltmesi): -0.00003 [-0.00027, +0.00022]
- Pinnacle kapanış (ulaşılamaz tavan): -0.00352 [-0.00452, -0.00249]

Model düzeltmesi 10 sinyal kullanır: geçmiş kapanış fiyatlarından piyasa reytingi, pi-ratings, Elo, Bet365 ve en iyi oranın Pinnacle'dan sapması, 2,5 gol fiyatı, favori gücü. Hiçbiri bahis anı fiyatının üstüne güvenilir bilgi eklemiyor. Motor bu yüzden 1X2'yi en taze Pinnacle fiyatından olduğu gibi alır.

## 2. Türetilmiş gol pazarları

22,425 maç. 'Izgara' = Pinnacle 1X2 + 2,5 gol fiyatına oturtulmuş skor tablosu; 'Kapanış Motoru' = aynı tablo, KG olasılığı geçmiş sezonlardan öğrenilen düzeltmeyle ayarlanıp yeniden oturtulmuş hâli.

| Pazar | Gerçek | Izgara | Kapanış Motoru | Δ log-loss [%95] |
|---|---:|---:|---:|---:|
| KG Var | 0.530 | 0.517 | 0.523 | -0.00031 [-0.00056, -0.00007] |
| 1.5 Üst | 0.753 | 0.754 | 0.754 | -0.00000 [-0.00000, +0.00000] |
| 2.5 Üst | 0.511 | 0.507 | 0.507 | +0.00000 [-0.00000, +0.00000] |
| 3.5 Üst | 0.290 | 0.292 | 0.292 | -0.00000 [-0.00000, +0.00000] |
| 4.5 Üst | 0.139 | 0.145 | 0.145 | -0.00000 [-0.00000, +0.00000] |
| Ev 1.5 Üst | 0.434 | 0.435 | 0.434 | +0.00001 [-0.00005, +0.00008] |
| Dep 1.5 Üst | 0.341 | 0.334 | 0.333 | +0.00001 [-0.00003, +0.00006] |

2,5 gol üstü log-loss: bahis anı Pinnacle 0.67614, Pinnacle kapanış 0.67366.

### Mevcut motorla kıyas (4,000 maçlık örneklem, aynı Pinnacle girdisi)

| Pazar | Gerçek | Mevcut motor | Kapanış Motoru | Δ log-loss [%95] |
|---|---:|---:|---:|---:|
| KG Var | 0.524 | 0.520 | 0.524 | -0.00038 [-0.00086, +0.00013] |
| 1.5 Üst | 0.745 | 0.748 | 0.755 | +0.00023 [-0.00029, +0.00075] |
| 3.5 Üst | 0.276 | 0.297 | 0.293 | -0.00038 [-0.00071, -0.00002] |
| 4.5 Üst | 0.133 | 0.148 | 0.145 | -0.00041 [-0.00075, -0.00004] |

## 3. Tercihler

22,425 maç; adaylar Bet365'in en az 1,30 verdiği MS 1/X/2 ve 2,5 Alt/Üst.

**En güvenli tercih** (en yüksek olasılıklı aday): tahmin edilen ve gerçekleşen isabet.

| Olasılık bandı | Maç | Tahmin | Gerçek | Bet365 getirisi |
|---|---:|---:|---:|---:|
| 0%-50% | 110 | 22.9% | 23.6% | -12.6% |
| 50%-60% | 14,466 | 55.0% | 55.1% | -4.4% |
| 60%-70% | 6,562 | 63.9% | 64.0% | -3.4% |
| 70%-80% | 1,287 | 72.4% | 73.7% | -0.8% |

**Değerli tercih** (olasılık × Bet365 oranı − 1 ≥ eşik): getiri ve kapanışa göre fiyat avantajı (CLV).

| Eşik | Bahis | Getiri ± SH | CLV |
|---:|---:|---:|---:|
| 2% | 111 | -19.2% ± 13.7% | +1.3% |
| 4% | 61 | -25.7% ± 17.9% | +3.4% |
| 6% | 39 | -31.4% ± 23.9% | +4.0% |

## Sonuç

- Ücretsiz veriyle Pinnacle fiyatını maç sonucunda geçen bir model bulunamadı; dünyadaki en iyi yayınlanmış modeller de (Dixon-Coles, pi-ratings + CatBoost, Elo, xG) kapanış fiyatının gerisinde kalıyor. En büyük kazanç fiyatın tazeliğinde: bahis anı ile kapanış arasındaki fark, herhangi bir modelin katkısından büyük.
- Gerçek ve ölçülen iyileştirme türetilmiş pazarlarda: KG'deki sistematik düşük tahmin düzeltildi ve kombinasyonlar aynı tablodan tutarlı fiyatlanıyor.
- En güvenli tercih isabet oranı tahminle uyumlu, ama yüksek olasılık marj yüzünden kâr demek değil. Değerli tercih sayısı az ve getiri aralığı sıfırı kapsıyor. Hiçbir tercih garanti değildir.
