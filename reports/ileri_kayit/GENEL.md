# İleriye dönük kayıt: tüm dönem

Maçlar başlamadan önce kaydedilen tahminlerin gerçek sonuçlarla karşılaştırması. Kaynak: `data/ileri_kayit/`, üreten: `scripts/ileri_kayit.py` (`ileri-kayit` iş akışı). Haftalık dosyalar: `haftalik/`. Aynı anda kaydedilen oran kıyası: [PIYASA.md](PIYASA.md). Pazar pazar kör test: [KOR_PAZAR.md](KOR_PAZAR.md).

**Maç önü veri kanıtı:** ESPN ilk 11 71 maç (mevki bilgisi kullanılabilir 53 maç); Premier League FPL durum bilgisi 3 maç. Ham gözlemler `mac_onu.jsonl` dosyalarında; tahmin başarısı sayımına dahil değil.

Pro Motoru maç öncesi 1X2 kaydı: 103. Sonuçlanan ortak maç: 10. Ortak maçlarda log-loss (Pro / Kapanış): 0.9236 / 0.9121.

Kayıtlı maç: 396, sonucu doğrulanan: 52, sonuç bekleyen ya da ESPN'de bulunamayan: 344. Seçim: 351.
İlk yarı skoru doğrulanan: 52/52 (İY, İY/MS ve yarı seçimleri yalnız bunlarda sonuçlanır).
Çalışma: 29; Nesine erişilemeyen: 0; ESPN günü okunamayan: 0.

> **Örneklem küçük (52 maç).** Aşağıdaki farklar şanstan ayırt edilemeyebilir; yorum için en az ~300 sonuçlanmış maç bekle. İsabetin yanındaki ± 95% aralıktır.

## Pazar bazında isabet ve kalibrasyon

İlk kayıtlar kullanılır. Yarı Motoru, Kapanış Motoru’nun skor dağılımını kullanır. Son iki sütun yalnızca her iki tarafta da fiyat veya tahmin bulunan aynı maçları karşılaştırır. Brier ve log-loss için düşük değer daha iyidir.

| Motor | Pazar | Maç | İsabet | Brier | Log-loss | Ortak maç | Ortak log-loss (motor / piyasa) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Kapanış | MS (1X2) | 52 | %53.8 ±13.5 | 0.584 | 0.975 | 52 | 0.975 / 0.976 |
| Kapanış | 1.5 Alt/Üst | 52 | %82.7 ±10.3 | 0.256 | 0.411 | - | - |
| Kapanış | 2.5 Alt/Üst | 52 | %71.2 ±12.3 | 0.446 | 0.636 | 11 | 0.702 / 0.699 |
| Kapanış | 3.5 Alt/Üst | 52 | %57.7 ±13.4 | 0.530 | 0.724 | - | - |
| Kapanış | KG | 52 | %61.5 ±13.2 | 0.463 | 0.655 | - | - |
| Kapanış | Ev 1.5 Üst | 52 | %69.2 ±12.5 | 0.428 | 0.619 | - | - |
| Kapanış | Dep 1.5 Üst | 52 | %61.5 ±13.2 | 0.485 | 0.680 | - | - |
| Yarı | İY (1X2) | 52 | %46.2 ±13.5 | 0.608 | 0.994 | - | - |
| Yarı | 2Y (1X2) | 1 | %0.0 ±0.0 | 0.923 | 1.340 | - | - |
| Yarı | İY/MS | 52 | %46.2 ±13.5 | 0.754 | 1.768 | - | - |
| Yarı | İY 1.5 Üst | 52 | %51.9 ±13.6 | 0.512 | 0.705 | - | - |
| Yarı | 2Y 1.5 Üst | 52 | %53.8 ±13.5 | 0.495 | 0.688 | - | - |
| Yarı | İki Yarıda KG | 52 | %84.6 ±9.8 | 0.277 | 0.482 | - | - |
| Yarı | 5.5 Alt/Üst | 13 | %84.6 ±19.6 | 0.272 | 0.457 | - | - |
| Yarı | 6.5 Alt/Üst | 13 | %92.3 ±14.5 | 0.147 | 0.300 | - | - |
| Yarı | İY skoru | 13 | %23.1 ±22.9 | 0.906 | 2.592 | - | - |
| Yarı | 2Y skoru | 13 | %30.8 ±25.1 | 0.857 | 2.179 | - | - |

### Kalibrasyon: MS (her seçim ayrı) (ortalama sapma %7.4)

| Band | n | Tahmin | Gerçekleşen |
| --- | ---: | ---: | ---: |
| %0-10 | 1 | %9.9 | %0.0 |
| %10-20 | 24 | %15.8 | %16.7 |
| %20-30 | 64 | %25.0 | %18.8 |
| %30-40 | 23 | %34.5 | %43.5 |
| %40-50 | 18 | %46.1 | %61.1 |
| %50-60 | 11 | %53.7 | %54.5 |
| %60-70 | 10 | %62.8 | %70.0 |
| %70-80 | 5 | %73.6 | %40.0 |

### Kalibrasyon: 2.5 Üst (ortalama sapma %17.9)

| Band | n | Tahmin | Gerçekleşen |
| --- | ---: | ---: | ---: |
| %40-50 | 10 | %46.7 | %20.0 |
| %50-60 | 21 | %55.3 | %71.4 |
| %60-70 | 15 | %64.7 | %53.3 |
| %70-80 | 5 | %73.4 | %100.0 |
| %80-90 | 1 | %81.3 | %100.0 |

### Kalibrasyon: KG Var (ortalama sapma %6.9)

| Band | n | Tahmin | Gerçekleşen |
| --- | ---: | ---: | ---: |
| %40-50 | 2 | %45.3 | %100.0 |
| %50-60 | 30 | %55.5 | %60.0 |
| %60-70 | 18 | %63.4 | %66.7 |
| %70-80 | 2 | %71.5 | %100.0 |

## Seçimler: CLV ve sanal kâr/zarar (sabit 1 birim)

CLV: alınan oran × kapanış adil olasılığı − 1 (pozitif = kapanıştan iyi fiyat alındı). Uzun vadede kârı en iyi öngören ölçü budur; kâr/zarar çok daha gürültülüdür.

| Tür | Seçim | Sonuçlanan | Tutan | Ort. oran | Kâr (birim) | ROI | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 3 | 0 | 0 | - | +0.00 | - | −%29.50 (n 1) |
| Maç başına en güvenli tercih (Pas, oynanmaz) | 345 | 49 | 31 | 1.71 | -1.39 | −%2.8 ±21.5 | −%18.24 ±0.52 (n 276) |
| Motor değerli seçimi (≥ %3 avantaj) | 3 | 0 | 0 | - | +0.00 | - | −%29.50 (n 1) |

### 1,80 dahil, 5,00 hariç seçimler

Aynı seçim farklı türlerde yer alabilir. Satırlar toplanmaz. İsabet ve ROI yalnız sonuçlanan seçimleri, CLV ise sonraki fiyatı bulunan seçimleri kapsar. Az sayıda seçimden kalıcı avantaj çıkarılamaz.

| Tür | Sonuçlanan | İsabet | ROI | CLV sayısı | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 0 | - | - | 1 | −%29.50 |
| Maç başına en güvenli tercih (Pas, oynanmaz) | 2 | %50.0 | +%30.0 | 48 | −%19.15 |
| Motor değerli seçimi (≥ %3 avantaj) | 0 | - | - | 1 | −%29.50 |

> Sonuçlanan seçim 200'den az olan türlerde ROI tamamen şansa açık; ± aralığı sıfırı içeriyorsa kâr da zarar da kanıt değildir.

## İlk 11 güncellemesi

Geç veya zamanı doğrulanamayan 18 maç ölçüm dışında. Maç öncesi ilk 11 kaydı olan maç: 91; eksik etkisi uygulanan (fiyat ilk 11'den önce alınmış ve düzenli oyuncu eksiği var): 2. Fark: güncel tahminin log-loss'u − ilk tahminin (negatif = güncelleme iyileştirdi). Üreten: `scripts/ilk11_guncelle.py`.

| Pazar | Maç | Log-loss farkı |
| --- | ---: | ---: |
| MS (1X2) | 2 | +0.0049 ±0.0118 |
| 2.5 Alt/Üst | 2 | +0.0012 ±0.0095 |
| KG | 2 | -0.0030 ±0.0001 |
| İY (1X2) | 2 | +0.0024 ±0.0043 |
