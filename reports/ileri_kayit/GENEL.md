# İleriye dönük kayıt: tüm dönem

Maçlar başlamadan önce kaydedilen tahminlerin gerçek sonuçlarla karşılaştırması. Kaynak: `data/ileri_kayit/`, üreten: `scripts/ileri_kayit.py` (`ileri-kayit` iş akışı). Haftalık dosyalar: `haftalik/`. Aynı anda kaydedilen oran kıyası: [PIYASA.md](PIYASA.md). Pazar pazar kör test: [KOR_PAZAR.md](KOR_PAZAR.md).

**Maç önü veri kanıtı:** ESPN ilk 11 78 maç (mevki bilgisi kullanılabilir 58 maç); Premier League FPL durum bilgisi 4 maç. Ham gözlemler `mac_onu.jsonl` dosyalarında; tahmin başarısı sayımına dahil değil.

Pro Motoru maç öncesi 1X2 kaydı: 103. Sonuçlanan ortak maç: 15. Ortak maçlarda log-loss (Pro / Kapanış): 1.0062 / 0.9853.

Kayıtlı maç: 398, sonucu doğrulanan: 58, sonuç bekleyen ya da ESPN'de bulunamayan: 340. Seçim: 355.
İlk yarı skoru doğrulanan: 58/58 (İY, İY/MS ve yarı seçimleri yalnız bunlarda sonuçlanır).
Çalışma: 31; Nesine erişilemeyen: 0; ESPN günü okunamayan: 0.

> **Örneklem küçük (58 maç).** Aşağıdaki farklar şanstan ayırt edilemeyebilir; yorum için en az ~300 sonuçlanmış maç bekle. İsabetin yanındaki ± 95% aralıktır.

## Pazar bazında isabet ve kalibrasyon

İlk kayıtlar kullanılır. Yarı Motoru, Kapanış Motoru’nun skor dağılımını kullanır. Son iki sütun yalnızca her iki tarafta da fiyat veya tahmin bulunan aynı maçları karşılaştırır. Brier ve log-loss için düşük değer daha iyidir.

| Motor | Pazar | Maç | İsabet | Brier | Log-loss | Ortak maç | Ortak log-loss (motor / piyasa) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Kapanış | MS (1X2) | 58 | %50.0 ±12.9 | 0.599 | 0.995 | 58 | 0.995 / 0.993 |
| Kapanış | 1.5 Alt/Üst | 58 | %81.0 ±10.1 | 0.276 | 0.435 | - | - |
| Kapanış | 2.5 Alt/Üst | 58 | %74.1 ±11.3 | 0.449 | 0.639 | 17 | 0.688 / 0.701 |
| Kapanış | 3.5 Alt/Üst | 58 | %56.9 ±12.7 | 0.535 | 0.730 | - | - |
| Kapanış | KG | 58 | %62.1 ±12.5 | 0.460 | 0.652 | - | - |
| Kapanış | Ev 1.5 Üst | 58 | %67.2 ±12.1 | 0.449 | 0.642 | - | - |
| Kapanış | Dep 1.5 Üst | 58 | %60.3 ±12.6 | 0.490 | 0.684 | - | - |
| Yarı | İY (1X2) | 58 | %44.8 ±12.8 | 0.611 | 0.998 | - | - |
| Yarı | 2Y (1X2) | 1 | %0.0 ±0.0 | 0.923 | 1.340 | - | - |
| Yarı | İY/MS | 58 | %41.4 ±12.7 | 0.771 | 1.808 | - | - |
| Yarı | İY 1.5 Üst | 58 | %50.0 ±12.9 | 0.527 | 0.720 | - | - |
| Yarı | 2Y 1.5 Üst | 58 | %53.4 ±12.8 | 0.495 | 0.688 | - | - |
| Yarı | İki Yarıda KG | 58 | %82.8 ±9.7 | 0.311 | 0.537 | - | - |
| Yarı | 5.5 Alt/Üst | 19 | %73.7 ±19.8 | 0.468 | 0.776 | - | - |
| Yarı | 6.5 Alt/Üst | 19 | %94.7 ±10.0 | 0.101 | 0.211 | - | - |
| Yarı | İY skoru | 19 | %26.3 ±19.8 | 0.904 | 2.506 | - | - |
| Yarı | 2Y skoru | 19 | %31.6 ±20.9 | 0.873 | 2.367 | - | - |

### Kalibrasyon: MS (her seçim ayrı) (ortalama sapma %5.8)

| Band | n | Tahmin | Gerçekleşen |
| --- | ---: | ---: | ---: |
| %0-10 | 1 | %9.9 | %0.0 |
| %10-20 | 26 | %15.9 | %15.4 |
| %20-30 | 72 | %25.0 | %22.2 |
| %30-40 | 27 | %34.7 | %40.7 |
| %40-50 | 18 | %46.1 | %61.1 |
| %50-60 | 15 | %54.0 | %46.7 |
| %60-70 | 10 | %62.8 | %70.0 |
| %70-80 | 5 | %73.6 | %40.0 |

### Kalibrasyon: 2.5 Üst (ortalama sapma %21.0)

| Band | n | Tahmin | Gerçekleşen |
| --- | ---: | ---: | ---: |
| %40-50 | 12 | %47.1 | %16.7 |
| %50-60 | 25 | %54.7 | %76.0 |
| %60-70 | 15 | %64.7 | %53.3 |
| %70-80 | 5 | %73.4 | %100.0 |
| %80-90 | 1 | %81.3 | %100.0 |

### Kalibrasyon: KG Var (ortalama sapma %7.5)

| Band | n | Tahmin | Gerçekleşen |
| --- | ---: | ---: | ---: |
| %40-50 | 2 | %45.3 | %100.0 |
| %50-60 | 36 | %55.3 | %61.1 |
| %60-70 | 18 | %63.4 | %66.7 |
| %70-80 | 2 | %71.5 | %100.0 |

## Seçimler: CLV ve sanal kâr/zarar (sabit 1 birim)

CLV: alınan oran × kapanış adil olasılığı − 1 (pozitif = kapanıştan iyi fiyat alındı). Uzun vadede kârı en iyi öngören ölçü budur; kâr/zarar çok daha gürültülüdür.

| Tür | Seçim | Sonuçlanan | Tutan | Ort. oran | Kâr (birim) | ROI | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 3 | 0 | 0 | - | +0.00 | - | −%29.50 (n 1) |
| Maç başına en güvenli tercih (Pas, oynanmaz) | 349 | 58 | 35 | 1.69 | -4.20 | −%7.2 ±20.0 | −%18.31 ±0.53 (n 278) |
| Motor değerli seçimi (≥ %3 avantaj) | 3 | 0 | 0 | - | +0.00 | - | −%29.50 (n 1) |

### 1,80 dahil, 5,00 hariç seçimler

Aynı seçim farklı türlerde yer alabilir. Satırlar toplanmaz. İsabet ve ROI yalnız sonuçlanan seçimleri, CLV ise sonraki fiyatı bulunan seçimleri kapsar. Az sayıda seçimden kalıcı avantaj çıkarılamaz.

| Tür | Sonuçlanan | İsabet | ROI | CLV sayısı | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 0 | - | - | 1 | −%29.50 |
| Maç başına en güvenli tercih (Pas, oynanmaz) | 2 | %50.0 | +%30.0 | 48 | −%19.04 |
| Motor değerli seçimi (≥ %3 avantaj) | 0 | - | - | 1 | −%29.50 |

> Sonuçlanan seçim 200'den az olan türlerde ROI tamamen şansa açık; ± aralığı sıfırı içeriyorsa kâr da zarar da kanıt değildir.

## İlk 11 güncellemesi

Geç veya zamanı doğrulanamayan 18 maç ölçüm dışında. Maç öncesi ilk 11 kaydı olan maç: 98; eksik etkisi uygulanan (fiyat ilk 11'den önce alınmış ve düzenli oyuncu eksiği var): 2. Fark: güncel tahminin log-loss'u − ilk tahminin (negatif = güncelleme iyileştirdi). Üreten: `scripts/ilk11_guncelle.py`.

| Pazar | Maç | Log-loss farkı |
| --- | ---: | ---: |
| MS (1X2) | 2 | +0.0049 ±0.0118 |
| 2.5 Alt/Üst | 2 | +0.0012 ±0.0095 |
| KG | 2 | -0.0030 ±0.0001 |
| İY (1X2) | 2 | +0.0024 ±0.0043 |
