# İleriye dönük kayıt: tüm dönem

Maçlar başlamadan önce kaydedilen tahminlerin gerçek sonuçlarla karşılaştırması. Kaynak: `data/ileri_kayit/`, üreten: `scripts/ileri_kayit.py` (`ileri-kayit` iş akışı). Haftalık dosyalar: `haftalik/`. Aynı anda kaydedilen oran kıyası: [PIYASA.md](PIYASA.md). Pazar pazar kör test: [KOR_PAZAR.md](KOR_PAZAR.md).

**Maç önü veri kanıtı:** ESPN ilk 11 84 maç (mevki bilgisi kullanılabilir 63 maç); Premier League FPL durum bilgisi 4 maç. Ham gözlemler `mac_onu.jsonl` dosyalarında; tahmin başarısı sayımına dahil değil.

Pro Motoru maç öncesi 1X2 kaydı: 103. Sonuçlanan ortak maç: 22. Ortak maçlarda log-loss (Pro / Kapanış): 1.0079 / 0.9602.

Kayıtlı maç: 405, sonucu doğrulanan: 67, sonuç bekleyen ya da ESPN'de bulunamayan: 338. Seçim: 360.
İlk yarı skoru doğrulanan: 67/67 (İY, İY/MS ve yarı seçimleri yalnız bunlarda sonuçlanır).
Çalışma: 32; Nesine erişilemeyen: 0; ESPN günü okunamayan: 0.

> **Örneklem küçük (67 maç).** Aşağıdaki farklar şanstan ayırt edilemeyebilir; yorum için en az ~300 sonuçlanmış maç bekle. İsabetin yanındaki ± 95% aralıktır.

## Pazar bazında isabet ve kalibrasyon

İlk kayıtlar kullanılır. Yarı Motoru, Kapanış Motoru’nun skor dağılımını kullanır. Son iki sütun yalnızca her iki tarafta da fiyat veya tahmin bulunan aynı maçları karşılaştırır. Brier ve log-loss için düşük değer daha iyidir.

| Motor | Pazar | Maç | İsabet | Brier | Log-loss | Ortak maç | Ortak log-loss (motor / piyasa) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Kapanış | MS (1X2) | 67 | %50.7 ±12.0 | 0.582 | 0.973 | 67 | 0.973 / 0.971 |
| Kapanış | 1.5 Alt/Üst | 66 | %81.8 ±9.3 | 0.266 | 0.423 | - | - |
| Kapanış | 2.5 Alt/Üst | 66 | %72.7 ±10.7 | 0.441 | 0.631 | 25 | 0.652 / 0.656 |
| Kapanış | 3.5 Alt/Üst | 66 | %59.1 ±11.9 | 0.508 | 0.701 | - | - |
| Kapanış | KG | 66 | %65.2 ±11.5 | 0.448 | 0.640 | - | - |
| Kapanış | Ev 1.5 Üst | 66 | %66.7 ±11.4 | 0.441 | 0.633 | - | - |
| Kapanış | Dep 1.5 Üst | 66 | %62.1 ±11.7 | 0.469 | 0.662 | - | - |
| Yarı | İY (1X2) | 67 | %47.8 ±12.0 | 0.600 | 0.983 | - | - |
| Yarı | 2Y (1X2) | 1 | %0.0 ±0.0 | 0.923 | 1.340 | - | - |
| Yarı | İY/MS | 67 | %38.8 ±11.7 | 0.765 | 1.772 | - | - |
| Yarı | İY 1.5 Üst | 66 | %50.0 ±12.1 | 0.523 | 0.717 | - | - |
| Yarı | 2Y 1.5 Üst | 66 | %56.1 ±12.0 | 0.485 | 0.679 | - | - |
| Yarı | İki Yarıda KG | 66 | %84.8 ±8.7 | 0.274 | 0.481 | - | - |
| Yarı | 5.5 Alt/Üst | 27 | %77.8 ±15.7 | 0.386 | 0.636 | - | - |
| Yarı | 6.5 Alt/Üst | 27 | %96.3 ±7.1 | 0.072 | 0.160 | - | - |
| Yarı | İY skoru | 27 | %33.3 ±17.8 | 0.875 | 2.362 | - | - |
| Yarı | 2Y skoru | 27 | %29.6 ±17.2 | 0.870 | 2.324 | - | - |

### Kalibrasyon: MS (her seçim ayrı) (ortalama sapma %5.9)

| Band | n | Tahmin | Gerçekleşen |
| --- | ---: | ---: | ---: |
| %0-10 | 1 | %9.9 | %0.0 |
| %10-20 | 31 | %16.0 | %12.9 |
| %20-30 | 82 | %25.0 | %22.0 |
| %30-40 | 32 | %34.7 | %40.6 |
| %40-50 | 19 | %46.0 | %57.9 |
| %50-60 | 18 | %53.6 | %50.0 |
| %60-70 | 13 | %63.4 | %76.9 |
| %70-80 | 5 | %73.6 | %40.0 |

### Kalibrasyon: 2.5 Üst (ortalama sapma %16.9)

| Band | n | Tahmin | Gerçekleşen |
| --- | ---: | ---: | ---: |
| %40-50 | 14 | %47.2 | %21.4 |
| %50-60 | 28 | %54.6 | %71.4 |
| %60-70 | 17 | %65.1 | %58.8 |
| %70-80 | 6 | %73.0 | %100.0 |
| %80-90 | 1 | %81.3 | %100.0 |

### Kalibrasyon: KG Var (ortalama sapma %10.1)

| Band | n | Tahmin | Gerçekleşen |
| --- | ---: | ---: | ---: |
| %40-50 | 2 | %45.3 | %100.0 |
| %50-60 | 41 | %55.3 | %63.4 |
| %60-70 | 21 | %63.5 | %71.4 |
| %70-80 | 2 | %71.5 | %100.0 |

## Seçimler: CLV ve sanal kâr/zarar (sabit 1 birim)

CLV: alınan oran × kapanış adil olasılığı − 1 (pozitif = kapanıştan iyi fiyat alındı). Uzun vadede kârı en iyi öngören ölçü budur; kâr/zarar çok daha gürültülüdür.

| Tür | Seçim | Sonuçlanan | Tutan | Ort. oran | Kâr (birim) | ROI | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 3 | 0 | 0 | - | +0.00 | - | −%29.50 (n 1) |
| Maç başına en güvenli tercih (Pas, oynanmaz) | 354 | 70 | 42 | 1.68 | -5.80 | −%8.3 ±18.1 | −%18.36 ±0.53 (n 280) |
| Motor değerli seçimi (≥ %3 avantaj) | 3 | 0 | 0 | - | +0.00 | - | −%29.50 (n 1) |

### 1,80 dahil, 5,00 hariç seçimler

Aynı seçim farklı türlerde yer alabilir. Satırlar toplanmaz. İsabet ve ROI yalnız sonuçlanan seçimleri, CLV ise sonraki fiyatı bulunan seçimleri kapsar. Az sayıda seçimden kalıcı avantaj çıkarılamaz.

| Tür | Sonuçlanan | İsabet | ROI | CLV sayısı | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 0 | - | - | 1 | −%29.50 |
| Maç başına en güvenli tercih (Pas, oynanmaz) | 4 | %25.0 | −%35.0 | 48 | −%19.08 |
| Motor değerli seçimi (≥ %3 avantaj) | 0 | - | - | 1 | −%29.50 |

> Sonuçlanan seçim 200'den az olan türlerde ROI tamamen şansa açık; ± aralığı sıfırı içeriyorsa kâr da zarar da kanıt değildir.

## İlk 11 güncellemesi

Geç veya zamanı doğrulanamayan 18 maç ölçüm dışında. Maç öncesi ilk 11 kaydı olan maç: 105; eksik etkisi uygulanan (fiyat ilk 11'den önce alınmış ve düzenli oyuncu eksiği var): 3. Fark: güncel tahminin log-loss'u − ilk tahminin (negatif = güncelleme iyileştirdi). Üreten: `scripts/ilk11_guncelle.py`.

| Pazar | Maç | Log-loss farkı |
| --- | ---: | ---: |
| MS (1X2) | 2 | +0.0049 ±0.0118 |
| 2.5 Alt/Üst | 2 | +0.0012 ±0.0095 |
| KG | 2 | -0.0030 ±0.0001 |
| İY (1X2) | 2 | +0.0024 ±0.0043 |
