# İleriye dönük kayıt: tüm dönem

Maçlar başlamadan önce kaydedilen tahminlerin gerçek sonuçlarla karşılaştırması. Kaynak: `data/ileri_kayit/`, üreten: `scripts/ileri_kayit.py` (`ileri-kayit` iş akışı). Haftalık dosyalar: `haftalik/`. Aynı anda kaydedilen oran kıyası: [PIYASA.md](PIYASA.md). Pazar pazar kör test: [KOR_PAZAR.md](KOR_PAZAR.md).

**Maç önü veri kanıtı:** ESPN ilk 11 86 maç (mevki bilgisi kullanılabilir 64 maç); Premier League FPL durum bilgisi 4 maç. Ham gözlemler `mac_onu.jsonl` dosyalarında; tahmin başarısı sayımına dahil değil.

Pro Motoru maç öncesi 1X2 kaydı: 103. Sonuçlanan ortak maç: 65. Ortak maçlarda log-loss (Pro / Kapanış): 1.0203 / 0.9662.

Kayıtlı maç: 408, sonucu doğrulanan: 111, sonuç bekleyen ya da ESPN'de bulunamayan: 297. Seçim: 363.
İlk yarı skoru doğrulanan: 111/111 (İY, İY/MS ve yarı seçimleri yalnız bunlarda sonuçlanır).
Çalışma: 33; Nesine erişilemeyen: 0; ESPN günü okunamayan: 0.

> **Örneklem küçük (111 maç).** Aşağıdaki farklar şanstan ayırt edilemeyebilir; yorum için en az ~300 sonuçlanmış maç bekle. İsabetin yanındaki ± 95% aralıktır.

## Pazar bazında isabet ve kalibrasyon

İlk kayıtlar kullanılır. Yarı Motoru, Kapanış Motoru’nun skor dağılımını kullanır. Son iki sütun yalnızca her iki tarafta da fiyat veya tahmin bulunan aynı maçları karşılaştırır. Brier ve log-loss için düşük değer daha iyidir.

| Motor | Pazar | Maç | İsabet | Brier | Log-loss | Ortak maç | Ortak log-loss (motor / piyasa) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Kapanış | MS (1X2) | 111 | %53.2 ±9.3 | 0.581 | 0.976 | 111 | 0.976 / 0.977 |
| Kapanış | 1.5 Alt/Üst | 110 | %79.1 ±7.6 | 0.314 | 0.485 | - | - |
| Kapanış | 2.5 Alt/Üst | 110 | %59.1 ±9.2 | 0.481 | 0.673 | 69 | 0.706 / 0.714 |
| Kapanış | 3.5 Alt/Üst | 110 | %63.6 ±9.0 | 0.475 | 0.669 | - | - |
| Kapanış | KG | 110 | %55.5 ±9.3 | 0.481 | 0.674 | - | - |
| Kapanış | Ev 1.5 Üst | 110 | %60.0 ±9.2 | 0.476 | 0.670 | - | - |
| Kapanış | Dep 1.5 Üst | 110 | %64.5 ±8.9 | 0.443 | 0.633 | - | - |
| Yarı | İY (1X2) | 111 | %44.1 ±9.2 | 0.625 | 1.028 | - | - |
| Yarı | 2Y (1X2) | 2 | %0.0 ±0.0 | 0.778 | 1.180 | - | - |
| Yarı | İY/MS | 111 | %36.0 ±8.9 | 0.777 | 1.811 | - | - |
| Yarı | İY 1.5 Üst | 110 | %59.1 ±9.2 | 0.486 | 0.679 | - | - |
| Yarı | 2Y 1.5 Üst | 110 | %51.8 ±9.3 | 0.493 | 0.687 | - | - |
| Yarı | İki Yarıda KG | 110 | %90.0 ±5.6 | 0.183 | 0.337 | - | - |
| Yarı | 5.5 Alt/Üst | 71 | %88.7 ±7.4 | 0.201 | 0.357 | - | - |
| Yarı | 6.5 Alt/Üst | 71 | %98.6 ±2.7 | 0.029 | 0.078 | - | - |
| Yarı | İY skoru | 71 | %29.6 ±10.6 | 0.841 | 2.124 | - | - |
| Yarı | 2Y skoru | 71 | %26.8 ±10.3 | 0.866 | 2.299 | - | - |

### Kalibrasyon: MS (her seçim ayrı) (ortalama sapma %4.0)

| Band | n | Tahmin | Gerçekleşen |
| --- | ---: | ---: | ---: |
| %0-10 | 3 | %8.8 | %0.0 |
| %10-20 | 48 | %16.3 | %14.6 |
| %20-30 | 137 | %25.1 | %21.9 |
| %30-40 | 53 | %34.5 | %39.6 |
| %40-50 | 36 | %45.9 | %47.2 |
| %50-60 | 29 | %54.4 | %62.1 |
| %60-70 | 20 | %63.8 | %70.0 |
| %70-80 | 7 | %73.5 | %57.1 |

### Kalibrasyon: 2.5 Üst (ortalama sapma %7.0)

| Band | n | Tahmin | Gerçekleşen |
| --- | ---: | ---: | ---: |
| %40-50 | 26 | %46.9 | %38.5 |
| %50-60 | 52 | %54.8 | %55.8 |
| %60-70 | 25 | %64.5 | %52.0 |
| %70-80 | 6 | %73.0 | %100.0 |
| %80-90 | 1 | %81.3 | %100.0 |

### Kalibrasyon: KG Var (ortalama sapma %3.1)

| Band | n | Tahmin | Gerçekleşen |
| --- | ---: | ---: | ---: |
| %40-50 | 7 | %47.0 | %71.4 |
| %50-60 | 74 | %55.4 | %54.1 |
| %60-70 | 27 | %63.4 | %63.0 |
| %70-80 | 2 | %71.5 | %100.0 |

## Seçimler: CLV ve sanal kâr/zarar (sabit 1 birim)

CLV: alınan oran × kapanış adil olasılığı − 1 (pozitif = kapanıştan iyi fiyat alındı). Uzun vadede kârı en iyi öngören ölçü budur; kâr/zarar çok daha gürültülüdür.

| Tür | Seçim | Sonuçlanan | Tutan | Ort. oran | Kâr (birim) | ROI | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 3 | 0 | 0 | - | +0.00 | - | −%29.50 (n 1) |
| Maç başına en güvenli tercih (Pas, oynanmaz) | 357 | 122 | 67 | 1.61 | -20.25 | −%16.6 ±13.7 | −%18.36 ±0.53 (n 282) |
| Motor değerli seçimi (≥ %3 avantaj) | 3 | 0 | 0 | - | +0.00 | - | −%29.50 (n 1) |

### 1,80 dahil, 5,00 hariç seçimler

Aynı seçim farklı türlerde yer alabilir. Satırlar toplanmaz. İsabet ve ROI yalnız sonuçlanan seçimleri, CLV ise sonraki fiyatı bulunan seçimleri kapsar. Az sayıda seçimden kalıcı avantaj çıkarılamaz.

| Tür | Sonuçlanan | İsabet | ROI | CLV sayısı | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 0 | - | - | 1 | −%29.50 |
| Maç başına en güvenli tercih (Pas, oynanmaz) | 5 | %20.0 | −%48.0 | 48 | −%19.07 |
| Motor değerli seçimi (≥ %3 avantaj) | 0 | - | - | 1 | −%29.50 |

> Sonuçlanan seçim 200'den az olan türlerde ROI tamamen şansa açık; ± aralığı sıfırı içeriyorsa kâr da zarar da kanıt değildir.

## İlk 11 güncellemesi

Geç veya zamanı doğrulanamayan 18 maç ölçüm dışında. Maç öncesi ilk 11 kaydı olan maç: 107; eksik etkisi uygulanan (fiyat ilk 11'den önce alınmış ve düzenli oyuncu eksiği var): 3. Fark: güncel tahminin log-loss'u − ilk tahminin (negatif = güncelleme iyileştirdi). Üreten: `scripts/ilk11_guncelle.py`.

| Pazar | Maç | Log-loss farkı |
| --- | ---: | ---: |
| MS (1X2) | 2 | +0.0049 ±0.0118 |
| 2.5 Alt/Üst | 2 | +0.0012 ±0.0095 |
| KG | 2 | -0.0030 ±0.0001 |
| İY (1X2) | 2 | +0.0024 ±0.0043 |
