# İleriye dönük kayıt: tüm dönem

Maçlar başlamadan önce kaydedilen tahminlerin gerçek sonuçlarla karşılaştırması. Kaynak: `data/ileri_kayit/`, üreten: `scripts/ileri_kayit.py` (`ileri-kayit` iş akışı). Haftalık dosyalar: `haftalik/`. Aynı anda kaydedilen oran kıyası: [PIYASA.md](PIYASA.md). Pazar pazar kör test: [KOR_PAZAR.md](KOR_PAZAR.md).

**Maç önü veri kanıtı:** ESPN ilk 11 102 maç (mevki bilgisi kullanılabilir 76 maç); Premier League FPL durum bilgisi 4 maç. Ham gözlemler `mac_onu.jsonl` dosyalarında; tahmin başarısı sayımına dahil değil.

Pro Motoru maç öncesi 1X2 kaydı: 103. Sonuçlanan ortak maç: 76. Ortak maçlarda log-loss (Pro / Kapanış): 1.0156 / 0.9589.

Kayıtlı maç: 410, sonucu doğrulanan: 126, sonuç bekleyen ya da ESPN'de bulunamayan: 284. Seçim: 365.
İlk yarı skoru doğrulanan: 126/126 (İY, İY/MS ve yarı seçimleri yalnız bunlarda sonuçlanır).
Çalışma: 35; Nesine erişilemeyen: 0; ESPN günü okunamayan: 0.
Son sonuç turu (2026-12-12T20:19:00+00:00): 241 arandı, 8 eklendi; 233 bitmiş ESPN maçına eşleşmedi, 0 skor teyidi yok, 0 özet erişim hatası.

> **Örneklem küçük (126 maç).** Aşağıdaki farklar şanstan ayırt edilemeyebilir; yorum için en az ~300 sonuçlanmış maç bekle. İsabetin yanındaki ± 95% aralıktır.

## Pazar bazında isabet ve kalibrasyon

İlk kayıtlar kullanılır. Yarı Motoru, Kapanış Motoru’nun skor dağılımını kullanır. Son iki sütun yalnızca her iki tarafta da fiyat veya tahmin bulunan aynı maçları karşılaştırır. Brier ve log-loss için düşük değer daha iyidir.

| Motor | Pazar | Maç | İsabet | Brier | Log-loss | Ortak maç | Ortak log-loss (motor / piyasa) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Kapanış | MS (1X2) | 126 | %53.2 ±8.7 | 0.577 | 0.969 | 126 | 0.969 / 0.973 |
| Kapanış | 1.5 Alt/Üst | 125 | %79.2 ±7.1 | 0.312 | 0.481 | - | - |
| Kapanış | 2.5 Alt/Üst | 125 | %60.8 ±8.6 | 0.468 | 0.658 | 83 | 0.682 / 0.690 |
| Kapanış | 3.5 Alt/Üst | 125 | %64.8 ±8.4 | 0.463 | 0.655 | - | - |
| Kapanış | KG | 125 | %56.0 ±8.7 | 0.480 | 0.673 | - | - |
| Kapanış | Ev 1.5 Üst | 125 | %60.8 ±8.6 | 0.460 | 0.651 | - | - |
| Kapanış | Dep 1.5 Üst | 125 | %66.4 ±8.3 | 0.432 | 0.621 | - | - |
| Yarı | İY (1X2) | 126 | %42.1 ±8.6 | 0.630 | 1.037 | - | - |
| Yarı | 2Y (1X2) | 13 | %38.5 ±26.4 | 0.583 | 0.958 | - | - |
| Yarı | İY/MS | 126 | %35.7 ±8.4 | 0.779 | 1.821 | - | - |
| Yarı | İY 1.5 Üst | 125 | %60.8 ±8.6 | 0.471 | 0.664 | - | - |
| Yarı | 2Y 1.5 Üst | 125 | %53.6 ±8.7 | 0.487 | 0.680 | - | - |
| Yarı | İki Yarıda KG | 125 | %89.6 ±5.4 | 0.187 | 0.337 | - | - |
| Yarı | 5.5 Alt/Üst | 86 | %88.4 ±6.8 | 0.200 | 0.350 | - | - |
| Yarı | 6.5 Alt/Üst | 86 | %98.8 ±2.3 | 0.025 | 0.073 | - | - |
| Yarı | İY skoru | 86 | %26.7 ±9.4 | 0.840 | 2.083 | - | - |
| Yarı | 2Y skoru | 86 | %24.4 ±9.1 | 0.863 | 2.281 | - | - |

### Kalibrasyon: MS (her seçim ayrı) (ortalama sapma %3.3)

| Band | n | Tahmin | Gerçekleşen |
| --- | ---: | ---: | ---: |
| %0-10 | 7 | %7.6 | %0.0 |
| %10-20 | 55 | %16.4 | %12.7 |
| %20-30 | 151 | %25.1 | %23.8 |
| %30-40 | 59 | %34.4 | %39.0 |
| %40-50 | 43 | %45.7 | %44.2 |
| %50-60 | 30 | %54.5 | %63.3 |
| %60-70 | 24 | %64.0 | %66.7 |
| %70-80 | 7 | %73.5 | %57.1 |
| %80-90 | 2 | %86.8 | %100.0 |

### Kalibrasyon: 2.5 Üst (ortalama sapma %6.0)

| Band | n | Tahmin | Gerçekleşen |
| --- | ---: | ---: | ---: |
| %30-40 | 1 | %36.0 | %0.0 |
| %40-50 | 28 | %47.0 | %39.3 |
| %50-60 | 56 | %54.6 | %55.4 |
| %60-70 | 31 | %65.2 | %58.1 |
| %70-80 | 7 | %72.8 | %100.0 |
| %80-90 | 2 | %80.9 | %100.0 |

### Kalibrasyon: KG Var (ortalama sapma %3.5)

| Band | n | Tahmin | Gerçekleşen |
| --- | ---: | ---: | ---: |
| %40-50 | 10 | %46.5 | %60.0 |
| %50-60 | 81 | %55.4 | %53.1 |
| %60-70 | 32 | %63.8 | %65.6 |
| %70-80 | 2 | %71.5 | %100.0 |

## Seçimler: CLV ve sanal kâr/zarar (sabit 1 birim)

CLV: alınan oran × kapanış adil olasılığı − 1 (pozitif = kapanıştan iyi fiyat alındı). Uzun vadede kârı en iyi öngören ölçü budur; kâr/zarar çok daha gürültülüdür.

| Tür | Seçim | Sonuçlanan | Tutan | Ort. oran | Kâr (birim) | ROI | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 3 | 0 | 0 | - | +0.00 | - | −%29.50 (n 1) |
| Maç başına en güvenli tercih (Pas, oynanmaz) | 359 | 139 | 75 | 1.63 | -24.23 | −%17.4 ±13.0 | −%18.44 ±0.55 (n 282) |
| Motor değerli seçimi (≥ %3 avantaj) | 3 | 0 | 0 | - | +0.00 | - | −%29.50 (n 1) |

### 1,80 dahil, 5,00 hariç seçimler

Aynı seçim farklı türlerde yer alabilir. Satırlar toplanmaz. İsabet ve ROI yalnız sonuçlanan seçimleri, CLV ise sonraki fiyatı bulunan seçimleri kapsar. Az sayıda seçimden kalıcı avantaj çıkarılamaz.

| Tür | Sonuçlanan | İsabet | ROI | CLV sayısı | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 0 | - | - | 1 | −%29.50 |
| Maç başına en güvenli tercih (Pas, oynanmaz) | 8 | %25.0 | −%37.5 | 48 | −%19.12 |
| Motor değerli seçimi (≥ %3 avantaj) | 0 | - | - | 1 | −%29.50 |

> Sonuçlanan seçim 200'den az olan türlerde ROI tamamen şansa açık; ± aralığı sıfırı içeriyorsa kâr da zarar da kanıt değildir.

## İlk 11 güncellemesi

Geç veya zamanı doğrulanamayan 18 maç ölçüm dışında. Maç öncesi ilk 11 kaydı olan maç: 123; eksik etkisi uygulanan (fiyat ilk 11'den önce alınmış ve düzenli oyuncu eksiği var): 3. Fark: güncel tahminin log-loss'u − ilk tahminin (negatif = güncelleme iyileştirdi). Üreten: `scripts/ilk11_guncelle.py`.

| Pazar | Maç | Log-loss farkı |
| --- | ---: | ---: |
| MS (1X2) | 3 | +0.0031 ±0.0077 |
| 2.5 Alt/Üst | 2 | +0.0012 ±0.0095 |
| KG | 2 | -0.0030 ±0.0001 |
| İY (1X2) | 3 | +0.0035 ±0.0033 |
