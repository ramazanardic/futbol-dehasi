# İleriye dönük kayıt: tüm dönem

Maçlar başlamadan önce kaydedilen tahminlerin gerçek sonuçlarla karşılaştırması. Kaynak: `data/ileri_kayit/`, üreten: `scripts/ileri_kayit.py` (`ileri-kayit` iş akışı). Haftalık dosyalar: `haftalik/`.

Kayıtlı maç: 55, sonucu doğrulanan: 0, sonuç bekleyen ya da ESPN'de bulunamayan: 55. Seçim: 42.
Çalışma: 1; Nesine erişilemeyen: 0; ESPN günü okunamayan: 0.

> **Örneklem küçük (0 maç).** Aşağıdaki farklar şanstan ayırt edilemeyebilir; yorum için en az ~300 sonuçlanmış maç bekle. İsabetin yanındaki ± 95% aralıktır.

## Pazar bazında isabet ve kalibrasyon

Motor: ilk kayıt anındaki Kapanış/Yarı Motoru. Kapanış piyasası: başlamadan önceki son keskin fiyatın marjsız hâli (motor bunu geçebiliyor mu?). Log-loss ve Brier düşük olan iyidir.

| Pazar | Maç | İsabet | Brier | Log-loss | Kapanış piyasası log-loss |
| --- | ---: | ---: | ---: | ---: | ---: |

## Seçimler: CLV ve sanal kâr/zarar (sabit 1 birim)

CLV: alınan oran × kapanış adil olasılığı − 1 (pozitif = kapanıştan iyi fiyat alındı). Uzun vadede kârı en iyi öngören ölçü budur; kâr/zarar çok daha gürültülüdür.

| Tür | Seçim | Sonuçlanan | Tutan | Ort. oran | Kâr (birim) | ROI | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 2 | 0 | 0 | - | +0.00 | - | +%5.80 ±1.39 (n 2) |
| Maç başına en güvenli tercih | 38 | 0 | 0 | - | +0.00 | - | −%17.08 ±1.11 (n 38) |
| Motor değerli seçimi (≥ %3 avantaj) | 2 | 0 | 0 | - | +0.00 | - | +%5.80 ±1.39 (n 2) |

> Sonuçlanan seçim 200'den az olan türlerde ROI tamamen şansa açık; ± aralığı sıfırı içeriyorsa kâr da zarar da kanıt değildir.

