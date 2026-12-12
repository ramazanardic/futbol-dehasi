# İleriye dönük kayıt: tüm dönem

Maçlar başlamadan önce kaydedilen tahminlerin gerçek sonuçlarla karşılaştırması. Kaynak: `data/ileri_kayit/`, üreten: `scripts/ileri_kayit.py` (`ileri-kayit` iş akışı). Haftalık dosyalar: `haftalik/`.

Kayıtlı maç: 291, sonucu doğrulanan: 33, sonuç bekleyen ya da ESPN'de bulunamayan: 258. Seçim: 237.
İlk yarı skoru doğrulanan: 33/33 (İY, İY/MS ve yarı seçimleri yalnız bunlarda sonuçlanır).
Çalışma: 18; Nesine erişilemeyen: 0; ESPN günü okunamayan: 0.

> **Örneklem küçük (33 maç).** Aşağıdaki farklar şanstan ayırt edilemeyebilir; yorum için en az ~300 sonuçlanmış maç bekle. İsabetin yanındaki ± 95% aralıktır.

## Pazar bazında isabet ve kalibrasyon

İlk kayıtlar kullanılır. Pro Engine tahminleri bu deftere kaydedilmez. Yarı Motoru, Kapanış Motoru’nun skor dağılımını kullanır. Son iki sütun yalnızca her iki tarafta da fiyat veya tahmin bulunan aynı maçları karşılaştırır. Brier ve log-loss için düşük değer daha iyidir.

| Motor | Pazar | Maç | İsabet | Brier | Log-loss | Ortak maç | Ortak log-loss (motor / piyasa) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Kapanış | MS (1X2) | 33 | %48.5 ±17.1 | 0.598 | 0.998 | 33 | 0.998 / 0.997 |
| Kapanış | 1.5 Alt/Üst | 33 | %90.9 ±9.8 | 0.165 | 0.304 | - | - |
| Kapanış | 2.5 Alt/Üst | 33 | %72.7 ±15.2 | 0.421 | 0.608 | 33 | 0.608 / 0.600 |
| Kapanış | 3.5 Alt/Üst | 33 | %57.6 ±16.9 | 0.544 | 0.741 | - | - |
| Kapanış | KG | 33 | %60.6 ±16.7 | 0.458 | 0.649 | - | - |
| Kapanış | Ev 1.5 Üst | 33 | %72.7 ±15.2 | 0.387 | 0.575 | - | - |
| Kapanış | Dep 1.5 Üst | 33 | %60.6 ±16.7 | 0.511 | 0.706 | - | - |
| Yarı | İY (1X2) | 33 | %48.5 ±17.1 | 0.596 | 0.978 | - | - |
| Yarı | İY/MS | 33 | %45.5 ±17.0 | 0.748 | 1.729 | - | - |
| Yarı | İY 1.5 Üst | 33 | %48.5 ±17.1 | 0.544 | 0.739 | - | - |
| Yarı | 2Y 1.5 Üst | 33 | %51.5 ±17.1 | 0.497 | 0.690 | - | - |
| Yarı | İki Yarıda KG | 33 | %84.8 ±12.2 | 0.272 | 0.471 | - | - |

### Kalibrasyon: MS (her seçim ayrı) (ortalama sapma %3.1)

| Band | n | Tahmin | Gerçekleşen |
| --- | ---: | ---: | ---: |
| %0-10 | 1 | %9.9 | %0.0 |
| %10-20 | 15 | %16.0 | %13.3 |
| %20-30 | 41 | %24.9 | %24.4 |
| %30-40 | 12 | %33.6 | %41.7 |
| %40-50 | 12 | %45.2 | %50.0 |
| %50-60 | 8 | %53.1 | %50.0 |
| %60-70 | 7 | %62.3 | %57.1 |
| %70-80 | 3 | %74.2 | %66.7 |

### Kalibrasyon: 2.5 Üst (ortalama sapma %18.0)

| Band | n | Tahmin | Gerçekleşen |
| --- | ---: | ---: | ---: |
| %40-50 | 5 | %47.0 | %20.0 |
| %50-60 | 11 | %54.6 | %72.7 |
| %60-70 | 11 | %64.4 | %54.5 |
| %70-80 | 5 | %73.4 | %100.0 |
| %80-90 | 1 | %81.3 | %100.0 |

### Kalibrasyon: KG Var (ortalama sapma %10.3)

| Band | n | Tahmin | Gerçekleşen |
| --- | ---: | ---: | ---: |
| %40-50 | 2 | %45.3 | %100.0 |
| %50-60 | 14 | %55.9 | %64.3 |
| %60-70 | 15 | %63.7 | %60.0 |
| %70-80 | 2 | %71.5 | %100.0 |

## Seçimler: CLV ve sanal kâr/zarar (sabit 1 birim)

CLV: alınan oran × kapanış adil olasılığı − 1 (pozitif = kapanıştan iyi fiyat alındı). Uzun vadede kârı en iyi öngören ölçü budur; kâr/zarar çok daha gürültülüdür.

| Tür | Seçim | Sonuçlanan | Tutan | Ort. oran | Kâr (birim) | ROI | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 3 | 0 | 0 | - | +0.00 | - | −%29.50 (n 1) |
| Maç başına en güvenli tercih (Pas, oynanmaz) | 231 | 30 | 16 | 1.82 | -5.77 | −%19.2 ±27.7 | −%18.46 ±0.75 (n 116) |
| Motor değerli seçimi (≥ %3 avantaj) | 3 | 0 | 0 | - | +0.00 | - | −%29.50 (n 1) |

### 1,80 dahil, 5,00 hariç seçimler

Aynı seçim farklı türlerde yer alabilir. Satırlar toplanmaz. İsabet ve ROI yalnız sonuçlanan seçimleri, CLV ise sonraki fiyatı bulunan seçimleri kapsar. Az sayıda seçimden kalıcı avantaj çıkarılamaz.

| Tür | Sonuçlanan | İsabet | ROI | CLV sayısı | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 0 | - | - | 1 | −%29.50 |
| Maç başına en güvenli tercih (Pas, oynanmaz) | 1 | %0.0 | −%100.0 | 12 | −%22.07 |
| Motor değerli seçimi (≥ %3 avantaj) | 0 | - | - | 1 | −%29.50 |

> Sonuçlanan seçim 200'den az olan türlerde ROI tamamen şansa açık; ± aralığı sıfırı içeriyorsa kâr da zarar da kanıt değildir.

## İlk 11 güncellemesi

Geç veya zamanı doğrulanamayan 18 maç ölçüm dışında. Maç öncesi ilk 11 kaydı olan maç: 17; eksik etkisi uygulanan (fiyat ilk 11'den önce alınmış ve düzenli oyuncu eksiği var): 2. Fark: güncel tahminin log-loss'u − ilk tahminin (negatif = güncelleme iyileştirdi). Üreten: `scripts/ilk11_guncelle.py`.

| Pazar | Maç | Log-loss farkı |
| --- | ---: | ---: |
| MS (1X2) | 2 | +0.0049 ±0.0118 |
| 2.5 Alt/Üst | 2 | +0.0012 ±0.0095 |
| KG | 2 | -0.0030 ±0.0001 |
| İY (1X2) | 2 | +0.0024 ±0.0043 |
