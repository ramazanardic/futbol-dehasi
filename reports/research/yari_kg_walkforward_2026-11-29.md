# 2Y KG ve iki yarıda KG — gün-bazlı walk-forward (2026-11-29)

Çalıştırma: 2026-11-29 12:36 TSİ. Veri: `data/matches.csv` (İY+MS tutarlı maçlar). 
Aynı gün sızıntısı yok; ısınma lig ≥20, takım ≥5 maç. Dev: 2016–2025, holdout: 2026-01-01 sonrası.
Kupon kuralları değişmedi. Üretim bayrağı yalnız kapı EVET derse açılır.

- Toplam satır (İY tutarlı): 198720
- Isınma dışı (tahmin yok): 6066
- Değerlendirilen dev 2016–2025: 82056
- Değerlendirilen holdout 2026: 9376

## GFI referansı (okundu, kopyalanmadı)

- GLOBAL FOOTBALL INTELLIGENCE, state/football_charts_full_benchmark.json (2026-11-29 09:53 TSİ). Farklı arşiv (Football Charts, 76.902 maç); birebir karşılaştırma değil, yalnız yöntem referansı.
- GFI holdout n=11426. 2Y KG'de EB karışımı lig bazına göre çok küçük bir Brier/log-loss farkı; iki yarıda KG'de Poisson/EB ligin biraz önünde (log-loss 0,214368 → 0,213007; terfi etmemişler).

## dev_2016_2025

### second_half_btts

| Model | n | taban oran | Brier | log-loss |
|---|---:|---:|---:|---:|
| league_empirical | 82056 | 0.2572 | 0.190758 | 0.569328 |
| poisson_split | 82056 | 0.2572 | 0.190898 | 0.569647 |
| eb_poisson_blend | 82056 | 0.2572 | 0.190726 | 0.569224 |

### both_halves_btts

| Model | n | taban oran | Brier | log-loss |
|---|---:|---:|---:|---:|
| league_empirical | 82056 | 0.0499 | 0.047349 | 0.198071 |
| poisson_split | 82056 | 0.0499 | 0.047336 | 0.197644 |
| eb_poisson_blend | 82056 | 0.0499 | 0.047331 | 0.197606 |

## holdout_2026

### second_half_btts

| Model | n | taban oran | Brier | log-loss |
|---|---:|---:|---:|---:|
| league_empirical | 9376 | 0.2853 | 0.203871 | 0.597899 |
| poisson_split | 9376 | 0.2853 | 0.203941 | 0.598184 |
| eb_poisson_blend | 9376 | 0.2853 | 0.203753 | 0.597684 |

### both_halves_btts

| Model | n | taban oran | Brier | log-loss |
|---|---:|---:|---:|---:|
| league_empirical | 9376 | 0.0610 | 0.057264 | 0.229551 |
| poisson_split | 9376 | 0.0610 | 0.057182 | 0.229310 |
| eb_poisson_blend | 9376 | 0.0610 | 0.057131 | 0.228756 |

## Holdout kabul kapısı (baz = lig ampirik)

Terfi kuralı: log-loss %95 GA tamamen 0'ın altında ve Brier güvenle kötüleşmiyor.

| Aday | n | Terfi | Gerekçe |
|---|---:|---|---|
| `holdout_2026:second_half_btts:poisson_split` | 9376 | HAYIR | log-loss GA sıfırı kesiyor veya iyileşmiyor (fark +0.000286, GA [-0.001055, +0.001683]) |
| `holdout_2026:second_half_btts:eb_poisson_blend` | 9376 | HAYIR | log-loss GA sıfırı kesiyor veya iyileşmiyor (fark -0.000214, GA [-0.001297, +0.000986]) |
| `holdout_2026:both_halves_btts:poisson_split` | 9376 | HAYIR | log-loss GA sıfırı kesiyor veya iyileşmiyor (fark -0.000241, GA [-0.001295, +0.000868]) |
| `holdout_2026:both_halves_btts:eb_poisson_blend` | 9376 | HAYIR | log-loss GA sıfırı kesiyor veya iyileşmiyor (fark -0.000794, GA [-0.001739, +0.000221]) |

## Üretim kararı

**Üretime alınmadı.** Holdout'ta lig bazına göre güven aralığını geçen bir iyileşme yok (veya Brier/banko kuralı tutmadı). Mevcut 2Y KG hattı (`yuksek_oran_modeli` / araştırma modeli) olduğu gibi kalır;
iki yarıda KG için yeni üretim katmanı açılmaz.
