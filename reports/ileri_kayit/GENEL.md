# İleriye dönük kayıt: tüm dönem

Maçlar başlamadan önce kaydedilen tahminlerin gerçek sonuçlarla karşılaştırması. Kaynak: `data/ileri_kayit/`, üreten: `scripts/ileri_kayit.py` (`ileri-kayit` iş akışı). Haftalık dosyalar: `haftalik/`.

Kayıtlı maç: 83, sonucu doğrulanan: 4, sonuç bekleyen ya da ESPN'de bulunamayan: 79. Seçim: 74.
İlk yarı skoru doğrulanan: 4/4 (İY, İY/MS ve yarı seçimleri yalnız bunlarda sonuçlanır).
Çalışma: 7; Nesine erişilemeyen: 0; ESPN günü okunamayan: 0.

> **Örneklem küçük (4 maç).** Aşağıdaki farklar şanstan ayırt edilemeyebilir; yorum için en az ~300 sonuçlanmış maç bekle. İsabetin yanındaki ± 95% aralıktır.

## Pazar bazında isabet ve kalibrasyon

Motor: ilk kayıt anındaki Kapanış/Yarı Motoru. Kapanış piyasası: başlamadan önceki son keskin fiyatın marjsız hâli (motor bunu geçebiliyor mu?). Log-loss ve Brier düşük olan iyidir.

| Pazar | Maç | İsabet | Brier | Log-loss | Kapanış piyasası log-loss |
| --- | ---: | ---: | ---: | ---: | ---: |
| MS (1X2) | 4 | %0.0 ±0.0 | 0.818 | 1.314 | 1.316 (n 4) |
| 1.5 Alt/Üst | 4 | %100.0 ±0.0 | 0.075 | 0.210 | - |
| 2.5 Alt/Üst | 4 | %50.0 ±49.0 | 0.672 | 0.872 | 0.874 (n 4) |
| 3.5 Alt/Üst | 4 | %50.0 ±49.0 | 0.693 | 0.903 | - |
| KG | 4 | %75.0 ±42.4 | 0.392 | 0.581 | - |
| Ev 1.5 Üst | 4 | %50.0 ±49.0 | 0.524 | 0.719 | - |
| Dep 1.5 Üst | 4 | %25.0 ±42.4 | 0.647 | 0.849 | - |
| İY (1X2) | 4 | %25.0 ±42.4 | 0.651 | 1.065 | - |
| İY/MS | 4 | %0.0 ±0.0 | 0.902 | 2.119 | - |
| İY 1.5 Üst | 4 | %50.0 ±49.0 | 0.632 | 0.832 | - |
| 2Y 1.5 Üst | 4 | %25.0 ±42.4 | 0.551 | 0.745 | - |
| İki Yarıda KG | 4 | %75.0 ±42.4 | 0.460 | 0.802 | - |

### Kalibrasyon: MS (her seçim ayrı) (ortalama sapma %25.2)

| Band | n | Tahmin | Gerçekleşen |
| --- | ---: | ---: | ---: |
| %20-30 | 6 | %24.8 | %50.0 |
| %30-40 | 3 | %35.1 | %33.3 |
| %40-50 | 2 | %45.6 | %0.0 |
| %50-60 | 1 | %54.7 | %0.0 |

### Kalibrasyon: 2.5 Üst (ortalama sapma %57.3)

| Band | n | Tahmin | Gerçekleşen |
| --- | ---: | ---: | ---: |
| %50-60 | 2 | %51.4 | %100.0 |
| %60-70 | 2 | %66.0 | %0.0 |

### Kalibrasyon: KG Var (ortalama sapma %20.4)

| Band | n | Tahmin | Gerçekleşen |
| --- | ---: | ---: | ---: |
| %50-60 | 2 | %56.2 | %50.0 |
| %60-70 | 2 | %65.3 | %100.0 |

## Seçimler: CLV ve sanal kâr/zarar (sabit 1 birim)

CLV: alınan oran × kapanış adil olasılığı − 1 (pozitif = kapanıştan iyi fiyat alındı). Uzun vadede kârı en iyi öngören ölçü budur; kâr/zarar çok daha gürültülüdür.

| Tür | Seçim | Sonuçlanan | Tutan | Ort. oran | Kâr (birim) | ROI | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 3 | 0 | 0 | - | +0.00 | - | −%3.30 ±25.95 (n 3) |
| Maç başına en güvenli tercih | 68 | 2 | 1 | 1.45 | -0.41 | −%20.5 ±155.8 | −%18.05 ±0.80 (n 68) |
| Motor değerli seçimi (≥ %3 avantaj) | 3 | 0 | 0 | - | +0.00 | - | −%3.30 ±25.95 (n 3) |

> Sonuçlanan seçim 200'den az olan türlerde ROI tamamen şansa açık; ± aralığı sıfırı içeriyorsa kâr da zarar da kanıt değildir.

## İlk 11 güncellemesi

İlk 11'i görülen maç: 29; eksik etkisi uygulanan (fiyat ilk 11'den önce alınmış ve düzenli oyuncu eksiği var): 6. Fark: güncel tahminin log-loss'u − ilk tahminin (negatif = güncelleme iyileştirdi). Üreten: `scripts/ilk11_guncelle.py`.

| Pazar | Maç | Log-loss farkı |
| --- | ---: | ---: |
| MS (1X2) | 3 | +0.0074 ±0.0041 |
| 2.5 Alt/Üst | 3 | +0.0076 ±0.0214 |
| KG | 3 | -0.0050 ±0.0059 |
| İY (1X2) | 3 | +0.0086 ±0.0053 |
