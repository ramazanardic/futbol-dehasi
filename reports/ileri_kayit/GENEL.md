# İleriye dönük kayıt: tüm dönem

Maçlar başlamadan önce kaydedilen tahminlerin gerçek sonuçlarla karşılaştırması. Kaynak: `data/ileri_kayit/`, üreten: `scripts/ileri_kayit.py` (`ileri-kayit` iş akışı). Haftalık dosyalar: `haftalik/`.

Kayıtlı maç: 145, sonucu doğrulanan: 33, sonuç bekleyen ya da ESPN'de bulunamayan: 112. Seçim: 88.
İlk yarı skoru doğrulanan: 33/33 (İY, İY/MS ve yarı seçimleri yalnız bunlarda sonuçlanır).
Çalışma: 14; Nesine erişilemeyen: 0; ESPN günü okunamayan: 0.

> **Örneklem küçük (33 maç).** Aşağıdaki farklar şanstan ayırt edilemeyebilir; yorum için en az ~300 sonuçlanmış maç bekle. İsabetin yanındaki ± 95% aralıktır.

## Pazar bazında isabet ve kalibrasyon

Motor: ilk kayıt anındaki Kapanış/Yarı Motoru. Kapanış piyasası: başlamadan önceki son keskin fiyatın marjsız hâli (motor bunu geçebiliyor mu?). Log-loss ve Brier düşük olan iyidir.

| Pazar | Maç | İsabet | Brier | Log-loss | Kapanış piyasası log-loss |
| --- | ---: | ---: | ---: | ---: | ---: |
| MS (1X2) | 33 | %45.5 ±17.0 | 0.615 | 1.021 | 1.026 (n 33) |
| 1.5 Alt/Üst | 33 | %90.9 ±9.8 | 0.168 | 0.311 | - |
| 2.5 Alt/Üst | 33 | %72.7 ±15.2 | 0.434 | 0.623 | 0.614 (n 33) |
| 3.5 Alt/Üst | 33 | %57.6 ±16.9 | 0.551 | 0.748 | - |
| KG | 33 | %60.6 ±16.7 | 0.465 | 0.657 | - |
| Ev 1.5 Üst | 33 | %69.7 ±15.7 | 0.404 | 0.593 | - |
| Dep 1.5 Üst | 33 | %57.6 ±16.9 | 0.525 | 0.720 | - |
| İY (1X2) | 33 | %48.5 ±17.1 | 0.592 | 0.974 | - |
| İY/MS | 33 | %45.5 ±17.0 | 0.753 | 1.786 | - |
| İY 1.5 Üst | 33 | %48.5 ±17.1 | 0.551 | 0.745 | - |
| 2Y 1.5 Üst | 33 | %48.5 ±17.1 | 0.510 | 0.704 | - |
| İki Yarıda KG | 33 | %84.8 ±12.2 | 0.270 | 0.467 | - |

### Kalibrasyon: MS (her seçim ayrı) (ortalama sapma %3.7)

| Band | n | Tahmin | Gerçekleşen |
| --- | ---: | ---: | ---: |
| %0-10 | 1 | %9.9 | %0.0 |
| %10-20 | 13 | %15.7 | %15.4 |
| %20-30 | 42 | %25.0 | %23.8 |
| %30-40 | 13 | %33.4 | %46.2 |
| %40-50 | 13 | %44.9 | %46.2 |
| %50-60 | 8 | %53.1 | %50.0 |
| %60-70 | 6 | %61.9 | %50.0 |
| %70-80 | 3 | %74.2 | %66.7 |

### Kalibrasyon: 2.5 Üst (ortalama sapma %18.9)

| Band | n | Tahmin | Gerçekleşen |
| --- | ---: | ---: | ---: |
| %40-50 | 5 | %47.0 | %20.0 |
| %50-60 | 12 | %54.3 | %75.0 |
| %60-70 | 11 | %64.4 | %54.5 |
| %70-80 | 5 | %73.4 | %100.0 |

### Kalibrasyon: KG Var (ortalama sapma %10.8)

| Band | n | Tahmin | Gerçekleşen |
| --- | ---: | ---: | ---: |
| %40-50 | 2 | %45.3 | %100.0 |
| %50-60 | 15 | %55.9 | %66.7 |
| %60-70 | 15 | %63.7 | %60.0 |
| %70-80 | 1 | %70.3 | %100.0 |

## Seçimler: CLV ve sanal kâr/zarar (sabit 1 birim)

CLV: alınan oran × kapanış adil olasılığı − 1 (pozitif = kapanıştan iyi fiyat alındı). Uzun vadede kârı en iyi öngören ölçü budur; kâr/zarar çok daha gürültülüdür.

| Tür | Seçim | Sonuçlanan | Tutan | Ort. oran | Kâr (birim) | ROI | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 3 | 0 | 0 | - | +0.00 | - | −%29.50 (n 1) |
| Maç başına en güvenli tercih (Pas, oynanmaz) | 82 | 31 | 17 | 1.81 | -5.16 | −%16.6 ±27.2 | −%18.68 ±1.07 (n 67) |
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
