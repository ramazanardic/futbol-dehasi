# İleriye dönük kayıt: tüm dönem

Maçlar başlamadan önce kaydedilen tahminlerin gerçek sonuçlarla karşılaştırması. Kaynak: `data/ileri_kayit/`, üreten: `scripts/ileri_kayit.py` (`ileri-kayit` iş akışı). Haftalık dosyalar: `haftalik/`. Aynı anda kaydedilen oran kıyası: [PIYASA.md](PIYASA.md). Pazar pazar kör test: [KOR_PAZAR.md](KOR_PAZAR.md).

**Maç önü veri kanıtı:** ESPN ilk 11 115 maç (mevki bilgisi kullanılabilir 87 maç); Premier League FPL durum bilgisi 4 maç. Ham gözlemler `mac_onu.jsonl` dosyalarında; tahmin başarısı sayımına dahil değil.

Pro Motoru maç öncesi 1X2 kaydı: 145. Sonuçlanan ortak maç: 88. Ortak maçlarda log-loss (Pro / Kapanış): 1.0204 / 0.9711.

**Pro ek lig deneyi:** 3 zaman damgalı kayıt (ARG: 1, USA: 2). Yalnız önceki skorlar; ana performansa ve seçimlere dahil değildir. Ham kayıt: `pro_golge.jsonl`.

Kayıtlı maç: 601, sonucu doğrulanan: 155, sonuç bekleyen ya da ESPN'de bulunamayan: 446. Seçim: 496.
İlk yarı skoru doğrulanan: 155/155 (İY, İY/MS ve yarı seçimleri yalnız bunlarda sonuçlanır).
Çalışma: 47; Nesine erişilemeyen: 0; ESPN günü okunamayan: 0.
Son sonuç turu (2026-12-13T05:51:03+00:00): 247 arandı, 1 eklendi; 246 bitmiş ESPN maçına eşleşmedi, 0 skor teyidi yok, 0 özet erişim hatası.

> **Örneklem küçük (155 maç).** Aşağıdaki farklar şanstan ayırt edilemeyebilir; yorum için en az ~300 sonuçlanmış maç bekle. İsabetin yanındaki ± 95% aralıktır.

## Pazar bazında isabet ve kalibrasyon

İlk kayıtlar kullanılır. Yarı Motoru, Kapanış Motoru’nun skor dağılımını kullanır. Son iki sütun yalnızca her iki tarafta da fiyat veya tahmin bulunan aynı maçları karşılaştırır. Brier ve log-loss için düşük değer daha iyidir.

| Motor | Pazar | Maç | İsabet | Brier | Log-loss | Ortak maç | Ortak log-loss (motor / piyasa) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Kapanış | MS (1X2) | 155 | %56.1 ±7.8 | 0.558 | 0.943 | 155 | 0.943 / 0.940 |
| Kapanış | 1.5 Alt/Üst | 145 | %80.0 ±6.5 | 0.305 | 0.475 | - | - |
| Kapanış | 2.5 Alt/Üst | 145 | %60.0 ±8.0 | 0.470 | 0.662 | 103 | 0.682 / 0.686 |
| Kapanış | 3.5 Alt/Üst | 145 | %67.6 ±7.6 | 0.443 | 0.634 | - | - |
| Kapanış | KG | 145 | %55.2 ±8.1 | 0.481 | 0.674 | - | - |
| Kapanış | Ev 1.5 Üst | 145 | %60.0 ±8.0 | 0.464 | 0.656 | - | - |
| Kapanış | Dep 1.5 Üst | 145 | %67.6 ±7.6 | 0.417 | 0.605 | - | - |
| Yarı | İY (1X2) | 155 | %42.6 ±7.8 | 0.630 | 1.039 | - | - |
| Yarı | 2Y (1X2) | 42 | %50.0 ±15.1 | 0.559 | 0.932 | - | - |
| Yarı | İY/MS | 155 | %37.4 ±7.6 | 0.772 | 1.799 | - | - |
| Yarı | İY 1.5 Üst | 145 | %62.1 ±7.9 | 0.463 | 0.656 | - | - |
| Yarı | 2Y 1.5 Üst | 145 | %53.1 ±8.1 | 0.492 | 0.685 | - | - |
| Yarı | İki Yarıda KG | 145 | %89.7 ±5.0 | 0.184 | 0.330 | - | - |
| Yarı | 5.5 Alt/Üst | 106 | %88.7 ±6.0 | 0.193 | 0.337 | - | - |
| Yarı | 6.5 Alt/Üst | 106 | %98.1 ±2.6 | 0.035 | 0.085 | - | - |
| Yarı | İY skoru | 106 | %26.4 ±8.4 | 0.836 | 2.062 | - | - |
| Yarı | 2Y skoru | 106 | %23.6 ±8.1 | 0.864 | 2.260 | - | - |

### Kalibrasyon: MS (her seçim ayrı) (ortalama sapma %4.4)

| Band | n | Tahmin | Gerçekleşen |
| --- | ---: | ---: | ---: |
| %0-10 | 10 | %7.6 | %0.0 |
| %10-20 | 73 | %16.6 | %12.3 |
| %20-30 | 177 | %25.1 | %22.0 |
| %30-40 | 78 | %34.6 | %39.7 |
| %40-50 | 47 | %45.8 | %44.7 |
| %50-60 | 38 | %54.9 | %65.8 |
| %60-70 | 30 | %63.9 | %70.0 |
| %70-80 | 10 | %74.1 | %70.0 |
| %80-90 | 2 | %86.8 | %100.0 |

### Kalibrasyon: 2.5 Üst (ortalama sapma %4.7)

| Band | n | Tahmin | Gerçekleşen |
| --- | ---: | ---: | ---: |
| %30-40 | 1 | %36.0 | %0.0 |
| %40-50 | 33 | %47.0 | %39.4 |
| %50-60 | 67 | %54.7 | %53.7 |
| %60-70 | 33 | %65.2 | %60.6 |
| %70-80 | 9 | %73.6 | %88.9 |
| %80-90 | 2 | %80.9 | %100.0 |

### Kalibrasyon: KG Var (ortalama sapma %3.7)

| Band | n | Tahmin | Gerçekleşen |
| --- | ---: | ---: | ---: |
| %40-50 | 12 | %46.5 | %58.3 |
| %50-60 | 94 | %55.5 | %52.1 |
| %60-70 | 36 | %63.8 | %63.9 |
| %70-80 | 3 | %72.2 | %100.0 |

## Seçimler: CLV ve sanal kâr/zarar (sabit 1 birim)

CLV: alınan oran × kapanış adil olasılığı − 1 (pozitif = kapanıştan iyi fiyat alındı). Uzun vadede kârı en iyi öngören ölçü budur; kâr/zarar çok daha gürültülüdür.

| Tür | Seçim | Sonuçlanan | Tutan | Ort. oran | Kâr (birim) | ROI | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 3 | 0 | 0 | - | +0.00 | - | −%29.50 (n 1) |
| Maç başına en güvenli tercih (Pas, oynanmaz) | 490 | 160 | 87 | 1.67 | -25.40 | −%15.9 ±12.3 | −%18.30 ±0.47 (n 363) |
| Motor değerli seçimi (≥ %3 avantaj) | 3 | 0 | 0 | - | +0.00 | - | −%29.50 (n 1) |

### 1,80 dahil, 5,00 hariç seçimler

Aynı seçim farklı türlerde yer alabilir. Satırlar toplanmaz. İsabet ve ROI yalnız sonuçlanan seçimleri, CLV ise sonraki fiyatı bulunan seçimleri kapsar. Az sayıda seçimden kalıcı avantaj çıkarılamaz.

| Tür | Sonuçlanan | İsabet | ROI | CLV sayısı | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 0 | - | - | 1 | −%29.50 |
| Maç başına en güvenli tercih (Pas, oynanmaz) | 10 | %30.0 | −%18.2 | 57 | −%19.25 |
| Motor değerli seçimi (≥ %3 avantaj) | 0 | - | - | 1 | −%29.50 |

> Sonuçlanan seçim 200'den az olan türlerde ROI tamamen şansa açık; ± aralığı sıfırı içeriyorsa kâr da zarar da kanıt değildir.

## İlk 11 güncellemesi

Geç veya zamanı doğrulanamayan 18 maç ölçüm dışında. Maç öncesi ilk 11 kaydı olan maç: 137; eksik etkisi uygulanan (fiyat ilk 11'den önce alınmış ve düzenli oyuncu eksiği var): 3. Fark: güncel tahminin log-loss'u − ilk tahminin (negatif = güncelleme iyileştirdi). Üreten: `scripts/ilk11_guncelle.py`.

| Pazar | Maç | Log-loss farkı |
| --- | ---: | ---: |
| MS (1X2) | 3 | +0.0031 ±0.0077 |
| 2.5 Alt/Üst | 2 | +0.0012 ±0.0095 |
| KG | 2 | -0.0030 ±0.0001 |
| İY (1X2) | 3 | +0.0035 ±0.0033 |
