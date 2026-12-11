# İleriye dönük kayıt: tüm dönem

Maçlar başlamadan önce kaydedilen tahminlerin gerçek sonuçlarla karşılaştırması. Kaynak: `data/ileri_kayit/`, üreten: `scripts/ileri_kayit.py` (`ileri-kayit` iş akışı). Haftalık dosyalar: `haftalik/`.

Kayıtlı maç: 89, sonucu doğrulanan: 5, sonuç bekleyen ya da ESPN'de bulunamayan: 84. Seçim: 78.
İlk yarı skoru doğrulanan: 5/5 (İY, İY/MS ve yarı seçimleri yalnız bunlarda sonuçlanır).
Çalışma: 8; Nesine erişilemeyen: 0; ESPN günü okunamayan: 0.

> **Örneklem küçük (5 maç).** Aşağıdaki farklar şanstan ayırt edilemeyebilir; yorum için en az ~300 sonuçlanmış maç bekle. İsabetin yanındaki ± 95% aralıktır.

## Pazar bazında isabet ve kalibrasyon

Motor: ilk kayıt anındaki Kapanış/Yarı Motoru. Kapanış piyasası: başlamadan önceki son keskin fiyatın marjsız hâli (motor bunu geçebiliyor mu?). Log-loss ve Brier düşük olan iyidir.

| Pazar | Maç | İsabet | Brier | Log-loss | Kapanış piyasası log-loss |
| --- | ---: | ---: | ---: | ---: | ---: |
| MS (1X2) | 5 | %20.0 ±35.1 | 0.736 | 1.199 | 1.206 (n 5) |
| 1.5 Alt/Üst | 5 | %100.0 ±0.0 | 0.072 | 0.206 | - |
| 2.5 Alt/Üst | 5 | %60.0 ±42.9 | 0.601 | 0.799 | 0.797 (n 5) |
| 3.5 Alt/Üst | 5 | %40.0 ±42.9 | 0.708 | 0.916 | - |
| KG | 5 | %60.0 ±42.9 | 0.466 | 0.658 | - |
| Ev 1.5 Üst | 5 | %60.0 ±42.9 | 0.477 | 0.670 | - |
| Dep 1.5 Üst | 5 | %40.0 ±42.9 | 0.603 | 0.803 | - |
| İY (1X2) | 5 | %20.0 ±35.1 | 0.643 | 1.053 | - |
| İY/MS | 5 | %20.0 ±35.1 | 0.841 | 1.946 | - |
| İY 1.5 Üst | 5 | %40.0 ±42.9 | 0.649 | 0.849 | - |
| 2Y 1.5 Üst | 5 | %40.0 ±42.9 | 0.533 | 0.726 | - |
| İki Yarıda KG | 5 | %80.0 ±35.1 | 0.371 | 0.659 | - |

### Kalibrasyon: MS (her seçim ayrı) (ortalama sapma %13.2)

| Band | n | Tahmin | Gerçekleşen |
| --- | ---: | ---: | ---: |
| %20-30 | 8 | %25.1 | %37.5 |
| %30-40 | 3 | %35.1 | %33.3 |
| %40-50 | 3 | %46.4 | %33.3 |
| %50-60 | 1 | %54.7 | %0.0 |

### Kalibrasyon: 2.5 Üst (ortalama sapma %37.9)

| Band | n | Tahmin | Gerçekleşen |
| --- | ---: | ---: | ---: |
| %50-60 | 2 | %51.4 | %100.0 |
| %60-70 | 3 | %64.1 | %33.3 |

### Kalibrasyon: KG Var (ortalama sapma %4.0)

| Band | n | Tahmin | Gerçekleşen |
| --- | ---: | ---: | ---: |
| %50-60 | 2 | %56.2 | %50.0 |
| %60-70 | 3 | %64.2 | %66.7 |

## Seçimler: CLV ve sanal kâr/zarar (sabit 1 birim)

CLV: alınan oran × kapanış adil olasılığı − 1 (pozitif = kapanıştan iyi fiyat alındı). Uzun vadede kârı en iyi öngören ölçü budur; kâr/zarar çok daha gürültülüdür.

| Tür | Seçim | Sonuçlanan | Tutan | Ort. oran | Kâr (birim) | ROI | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 3 | 0 | 0 | - | +0.00 | - | −%3.30 ±25.95 (n 3) |
| Maç başına en güvenli tercih | 72 | 3 | 2 | 1.43 | -0.02 | −%0.7 ±98.0 | −%18.51 ±0.95 (n 72) |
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
