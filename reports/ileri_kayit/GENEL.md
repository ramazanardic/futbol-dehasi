# İleriye dönük kayıt: tüm dönem

Maçlar başlamadan önce kaydedilen tahminlerin gerçek sonuçlarla karşılaştırması. Kaynak: `data/ileri_kayit/`, üreten: `scripts/ileri_kayit.py` (`ileri-kayit` iş akışı). Haftalık dosyalar: `haftalik/`.

Kayıtlı maç: 95, sonucu doğrulanan: 27, sonuç bekleyen ya da ESPN'de bulunamayan: 68. Seçim: 81.
İlk yarı skoru doğrulanan: 27/27 (İY, İY/MS ve yarı seçimleri yalnız bunlarda sonuçlanır).
Çalışma: 9; Nesine erişilemeyen: 0; ESPN günü okunamayan: 0.

> **Örneklem küçük (27 maç).** Aşağıdaki farklar şanstan ayırt edilemeyebilir; yorum için en az ~300 sonuçlanmış maç bekle. İsabetin yanındaki ± 95% aralıktır.

## Pazar bazında isabet ve kalibrasyon

Motor: ilk kayıt anındaki Kapanış/Yarı Motoru. Kapanış piyasası: başlamadan önceki son keskin fiyatın marjsız hâli (motor bunu geçebiliyor mu?). Log-loss ve Brier düşük olan iyidir.

| Pazar | Maç | İsabet | Brier | Log-loss | Kapanış piyasası log-loss |
| --- | ---: | ---: | ---: | ---: | ---: |
| MS (1X2) | 27 | %51.9 ±18.8 | 0.583 | 0.973 | 0.972 (n 27) |
| 1.5 Alt/Üst | 27 | %96.3 ±7.1 | 0.116 | 0.254 | - |
| 2.5 Alt/Üst | 27 | %70.4 ±17.2 | 0.437 | 0.626 | 0.629 (n 27) |
| 3.5 Alt/Üst | 27 | %51.9 ±18.8 | 0.610 | 0.811 | - |
| KG | 27 | %59.3 ±18.5 | 0.475 | 0.667 | - |
| Ev 1.5 Üst | 27 | %66.7 ±17.8 | 0.412 | 0.600 | - |
| Dep 1.5 Üst | 27 | %55.6 ±18.7 | 0.540 | 0.737 | - |
| İY (1X2) | 27 | %51.9 ±18.8 | 0.582 | 0.960 | - |
| İY/MS | 27 | %51.9 ±18.8 | 0.732 | 1.733 | - |
| İY 1.5 Üst | 27 | %44.4 ±18.7 | 0.585 | 0.782 | - |
| 2Y 1.5 Üst | 27 | %48.1 ±18.8 | 0.510 | 0.703 | - |
| İki Yarıda KG | 27 | %81.5 ±14.7 | 0.328 | 0.556 | - |

### Kalibrasyon: MS (her seçim ayrı) (ortalama sapma %8.0)

| Band | n | Tahmin | Gerçekleşen |
| --- | ---: | ---: | ---: |
| %10-20 | 10 | %16.0 | %10.0 |
| %20-30 | 36 | %24.8 | %19.4 |
| %30-40 | 9 | %32.4 | %55.6 |
| %40-50 | 12 | %44.6 | %50.0 |
| %50-60 | 7 | %53.2 | %57.1 |
| %60-70 | 6 | %61.9 | %50.0 |
| %70-80 | 1 | %77.1 | %100.0 |

### Kalibrasyon: 2.5 Üst (ortalama sapma %16.4)

| Band | n | Tahmin | Gerçekleşen |
| --- | ---: | ---: | ---: |
| %40-50 | 2 | %46.1 | %50.0 |
| %50-60 | 12 | %54.3 | %75.0 |
| %60-70 | 9 | %64.4 | %55.6 |
| %70-80 | 4 | %73.4 | %100.0 |

### Kalibrasyon: KG Var (ortalama sapma %16.5)

| Band | n | Tahmin | Gerçekleşen |
| --- | ---: | ---: | ---: |
| %40-50 | 2 | %45.3 | %100.0 |
| %50-60 | 11 | %56.7 | %72.7 |
| %60-70 | 13 | %64.0 | %53.8 |
| %70-80 | 1 | %70.3 | %100.0 |

## Seçimler: CLV ve sanal kâr/zarar (sabit 1 birim)

CLV: alınan oran × kapanış adil olasılığı − 1 (pozitif = kapanıştan iyi fiyat alındı). Uzun vadede kârı en iyi öngören ölçü budur; kâr/zarar çok daha gürültülüdür.

| Tür | Seçim | Sonuçlanan | Tutan | Ort. oran | Kâr (birim) | ROI | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 3 | 0 | 0 | - | +0.00 | - | −%3.30 ±25.95 (n 3) |
| Maç başına en güvenli tercih | 75 | 24 | 15 | 1.54 | -1.22 | −%5.1 ±30.3 | −%18.58 ±0.98 (n 75) |
| Motor değerli seçimi (≥ %3 avantaj) | 3 | 0 | 0 | - | +0.00 | - | −%3.30 ±25.95 (n 3) |

> Sonuçlanan seçim 200'den az olan türlerde ROI tamamen şansa açık; ± aralığı sıfırı içeriyorsa kâr da zarar da kanıt değildir.

## İlk 11 güncellemesi

İlk 11'i görülen maç: 30; eksik etkisi uygulanan (fiyat ilk 11'den önce alınmış ve düzenli oyuncu eksiği var): 6. Fark: güncel tahminin log-loss'u − ilk tahminin (negatif = güncelleme iyileştirdi). Üreten: `scripts/ilk11_guncelle.py`.

| Pazar | Maç | Log-loss farkı |
| --- | ---: | ---: |
| MS (1X2) | 4 | +0.0124 ±0.0101 |
| 2.5 Alt/Üst | 4 | +0.0085 ±0.0153 |
| KG | 4 | -0.0015 ±0.0080 |
| İY (1X2) | 4 | +0.0036 ±0.0105 |
