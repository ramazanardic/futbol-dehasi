# İleriye dönük kayıt: tüm dönem

Maçlar başlamadan önce kaydedilen tahminlerin gerçek sonuçlarla karşılaştırması. Kaynak: `data/ileri_kayit/`, üreten: `scripts/ileri_kayit.py` (`ileri-kayit` iş akışı). Haftalık dosyalar: `haftalik/`.

Kayıtlı maç: 112, sonucu doğrulanan: 31, sonuç bekleyen ya da ESPN'de bulunamayan: 81. Seçim: 84.
İlk yarı skoru doğrulanan: 31/31 (İY, İY/MS ve yarı seçimleri yalnız bunlarda sonuçlanır).
Çalışma: 12; Nesine erişilemeyen: 0; ESPN günü okunamayan: 0.

> **Örneklem küçük (31 maç).** Aşağıdaki farklar şanstan ayırt edilemeyebilir; yorum için en az ~300 sonuçlanmış maç bekle. İsabetin yanındaki ± 95% aralıktır.

## Pazar bazında isabet ve kalibrasyon

Motor: ilk kayıt anındaki Kapanış/Yarı Motoru. Kapanış piyasası: başlamadan önceki son keskin fiyatın marjsız hâli (motor bunu geçebiliyor mu?). Log-loss ve Brier düşük olan iyidir.

| Pazar | Maç | İsabet | Brier | Log-loss | Kapanış piyasası log-loss |
| --- | ---: | ---: | ---: | ---: | ---: |
| MS (1X2) | 31 | %45.2 ±17.5 | 0.609 | 1.010 | 1.010 (n 31) |
| 1.5 Alt/Üst | 31 | %90.3 ±10.4 | 0.177 | 0.322 | - |
| 2.5 Alt/Üst | 31 | %71.0 ±16.0 | 0.450 | 0.640 | 0.639 (n 31) |
| 3.5 Alt/Üst | 31 | %58.1 ±17.4 | 0.555 | 0.752 | - |
| KG | 31 | %58.1 ±17.4 | 0.472 | 0.664 | - |
| Ev 1.5 Üst | 31 | %71.0 ±16.0 | 0.389 | 0.575 | - |
| Dep 1.5 Üst | 31 | %58.1 ±17.4 | 0.524 | 0.720 | - |
| İY (1X2) | 31 | %48.4 ±17.6 | 0.594 | 0.979 | - |
| İY/MS | 31 | %45.2 ±17.5 | 0.753 | 1.780 | - |
| İY 1.5 Üst | 31 | %48.4 ±17.6 | 0.551 | 0.746 | - |
| 2Y 1.5 Üst | 31 | %51.6 ±17.6 | 0.497 | 0.690 | - |
| İki Yarıda KG | 31 | %83.9 ±12.9 | 0.287 | 0.492 | - |

### Kalibrasyon: MS (her seçim ayrı) (ortalama sapma %4.4)

| Band | n | Tahmin | Gerçekleşen |
| --- | ---: | ---: | ---: |
| %10-20 | 10 | %16.0 | %10.0 |
| %20-30 | 42 | %25.0 | %23.8 |
| %30-40 | 13 | %33.4 | %46.2 |
| %40-50 | 13 | %44.9 | %46.2 |
| %50-60 | 8 | %53.1 | %50.0 |
| %60-70 | 6 | %61.9 | %50.0 |
| %70-80 | 1 | %77.1 | %100.0 |

### Kalibrasyon: 2.5 Üst (ortalama sapma %20.4)

| Band | n | Tahmin | Gerçekleşen |
| --- | ---: | ---: | ---: |
| %40-50 | 5 | %47.0 | %20.0 |
| %50-60 | 12 | %54.3 | %75.0 |
| %60-70 | 10 | %64.2 | %50.0 |
| %70-80 | 4 | %73.4 | %100.0 |

### Kalibrasyon: KG Var (ortalama sapma %11.2)

| Band | n | Tahmin | Gerçekleşen |
| --- | ---: | ---: | ---: |
| %40-50 | 2 | %45.3 | %100.0 |
| %50-60 | 14 | %56.1 | %64.3 |
| %60-70 | 14 | %63.8 | %57.1 |
| %70-80 | 1 | %70.3 | %100.0 |

## Seçimler: CLV ve sanal kâr/zarar (sabit 1 birim)

CLV: alınan oran × kapanış adil olasılığı − 1 (pozitif = kapanıştan iyi fiyat alındı). Uzun vadede kârı en iyi öngören ölçü budur; kâr/zarar çok daha gürültülüdür.

| Tür | Seçim | Sonuçlanan | Tutan | Ort. oran | Kâr (birim) | ROI | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 3 | 0 | 0 | - | +0.00 | - | −%29.50 (n 1) |
| Maç başına en güvenli tercih (Pas, oynanmaz) | 78 | 29 | 17 | 1.54 | -3.16 | −%10.9 ±27.9 | −%18.89 ±1.13 (n 62) |
| Motor değerli seçimi (≥ %3 avantaj) | 3 | 0 | 0 | - | +0.00 | - | −%29.50 (n 1) |

> Sonuçlanan seçim 200'den az olan türlerde ROI tamamen şansa açık; ± aralığı sıfırı içeriyorsa kâr da zarar da kanıt değildir.

## İlk 11 güncellemesi

İlk 11'i görülen maç: 32; eksik etkisi uygulanan (fiyat ilk 11'den önce alınmış ve düzenli oyuncu eksiği var): 6. Fark: güncel tahminin log-loss'u − ilk tahminin (negatif = güncelleme iyileştirdi). Üreten: `scripts/ilk11_guncelle.py`.

| Pazar | Maç | Log-loss farkı |
| --- | ---: | ---: |
| MS (1X2) | 6 | +0.0099 ±0.0077 |
| 2.5 Alt/Üst | 6 | +0.0061 ±0.0104 |
| KG | 6 | -0.0020 ±0.0051 |
| İY (1X2) | 6 | +0.0032 ±0.0067 |
