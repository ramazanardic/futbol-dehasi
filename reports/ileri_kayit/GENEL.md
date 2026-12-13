# İleriye dönük kayıt: tüm dönem

Maçlar başlamadan önce kaydedilen tahminlerin gerçek sonuçlarla karşılaştırması. Kaynak: `data/ileri_kayit/`, üreten: `scripts/ileri_kayit.py` (`ileri-kayit` iş akışı). Haftalık dosyalar: `haftalik/`. Aynı anda kaydedilen oran kıyası: [PIYASA.md](PIYASA.md). Pazar pazar kör test: [KOR_PAZAR.md](KOR_PAZAR.md).

**Maç önü veri kanıtı:** ESPN ilk 11 108 maç (mevki bilgisi kullanılabilir 81 maç); Premier League FPL durum bilgisi 4 maç. Ham gözlemler `mac_onu.jsonl` dosyalarında; tahmin başarısı sayımına dahil değil.

Pro Motoru maç öncesi 1X2 kaydı: 125. Sonuçlanan ortak maç: 88. Ortak maçlarda log-loss (Pro / Kapanış): 1.0204 / 0.9711.

**Pro ek lig deneyi:** 3 zaman damgalı kayıt (ARG: 1, USA: 2). Yalnız önceki skorlar; ana performansa ve seçimlere dahil değildir. Ham kayıt: `pro_golge.jsonl`.

Kayıtlı maç: 523, sonucu doğrulanan: 150, sonuç bekleyen ya da ESPN'de bulunamayan: 373. Seçim: 436.
İlk yarı skoru doğrulanan: 150/150 (İY, İY/MS ve yarı seçimleri yalnız bunlarda sonuçlanır).
Çalışma: 44; Nesine erişilemeyen: 0; ESPN günü okunamayan: 0.
Son sonuç turu (2026-12-13T02:50:09+00:00): 244 arandı, 0 eklendi; 244 bitmiş ESPN maçına eşleşmedi, 0 skor teyidi yok, 0 özet erişim hatası.

> **Örneklem küçük (150 maç).** Aşağıdaki farklar şanstan ayırt edilemeyebilir; yorum için en az ~300 sonuçlanmış maç bekle. İsabetin yanındaki ± 95% aralıktır.

## Pazar bazında isabet ve kalibrasyon

İlk kayıtlar kullanılır. Yarı Motoru, Kapanış Motoru’nun skor dağılımını kullanır. Son iki sütun yalnızca her iki tarafta da fiyat veya tahmin bulunan aynı maçları karşılaştırır. Brier ve log-loss için düşük değer daha iyidir.

| Motor | Pazar | Maç | İsabet | Brier | Log-loss | Ortak maç | Ortak log-loss (motor / piyasa) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Kapanış | MS (1X2) | 150 | %55.3 ±8.0 | 0.566 | 0.954 | 150 | 0.954 / 0.951 |
| Kapanış | 1.5 Alt/Üst | 144 | %79.9 ±6.6 | 0.307 | 0.476 | - | - |
| Kapanış | 2.5 Alt/Üst | 144 | %59.7 ±8.0 | 0.471 | 0.662 | 102 | 0.682 / 0.686 |
| Kapanış | 3.5 Alt/Üst | 144 | %67.4 ±7.7 | 0.445 | 0.637 | - | - |
| Kapanış | KG | 144 | %55.6 ±8.1 | 0.481 | 0.673 | - | - |
| Kapanış | Ev 1.5 Üst | 144 | %60.4 ±8.0 | 0.461 | 0.653 | - | - |
| Kapanış | Dep 1.5 Üst | 144 | %67.4 ±7.7 | 0.418 | 0.606 | - | - |
| Yarı | İY (1X2) | 150 | %41.3 ±7.9 | 0.632 | 1.040 | - | - |
| Yarı | 2Y (1X2) | 37 | %48.6 ±16.1 | 0.563 | 0.938 | - | - |
| Yarı | İY/MS | 150 | %36.7 ±7.7 | 0.775 | 1.803 | - | - |
| Yarı | İY 1.5 Üst | 144 | %61.8 ±7.9 | 0.465 | 0.658 | - | - |
| Yarı | 2Y 1.5 Üst | 144 | %53.5 ±8.1 | 0.491 | 0.684 | - | - |
| Yarı | İki Yarıda KG | 144 | %89.6 ±5.0 | 0.185 | 0.332 | - | - |
| Yarı | 5.5 Alt/Üst | 105 | %88.6 ±6.1 | 0.195 | 0.340 | - | - |
| Yarı | 6.5 Alt/Üst | 105 | %98.1 ±2.6 | 0.036 | 0.086 | - | - |
| Yarı | İY skoru | 105 | %25.7 ±8.4 | 0.838 | 2.071 | - | - |
| Yarı | 2Y skoru | 105 | %23.8 ±8.1 | 0.862 | 2.254 | - | - |

### Kalibrasyon: MS (her seçim ayrı) (ortalama sapma %3.7)

| Band | n | Tahmin | Gerçekleşen |
| --- | ---: | ---: | ---: |
| %0-10 | 10 | %7.6 | %0.0 |
| %10-20 | 69 | %16.6 | %13.0 |
| %20-30 | 172 | %25.2 | %22.7 |
| %30-40 | 76 | %34.6 | %39.5 |
| %40-50 | 47 | %45.8 | %44.7 |
| %50-60 | 37 | %54.8 | %64.9 |
| %60-70 | 27 | %64.1 | %66.7 |
| %70-80 | 10 | %74.1 | %70.0 |
| %80-90 | 2 | %86.8 | %100.0 |

### Kalibrasyon: 2.5 Üst (ortalama sapma %4.4)

| Band | n | Tahmin | Gerçekleşen |
| --- | ---: | ---: | ---: |
| %30-40 | 1 | %36.0 | %0.0 |
| %40-50 | 32 | %47.1 | %40.6 |
| %50-60 | 67 | %54.7 | %53.7 |
| %60-70 | 33 | %65.2 | %60.6 |
| %70-80 | 9 | %73.6 | %88.9 |
| %80-90 | 2 | %80.9 | %100.0 |

### Kalibrasyon: KG Var (ortalama sapma %3.4)

| Band | n | Tahmin | Gerçekleşen |
| --- | ---: | ---: | ---: |
| %40-50 | 12 | %46.5 | %58.3 |
| %50-60 | 93 | %55.5 | %52.7 |
| %60-70 | 36 | %63.8 | %63.9 |
| %70-80 | 3 | %72.2 | %100.0 |

## Seçimler: CLV ve sanal kâr/zarar (sabit 1 birim)

CLV: alınan oran × kapanış adil olasılığı − 1 (pozitif = kapanıştan iyi fiyat alındı). Uzun vadede kârı en iyi öngören ölçü budur; kâr/zarar çok daha gürültülüdür.

| Tür | Seçim | Sonuçlanan | Tutan | Ort. oran | Kâr (birim) | ROI | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 3 | 0 | 0 | - | +0.00 | - | −%29.50 (n 1) |
| Maç başına en güvenli tercih (Pas, oynanmaz) | 430 | 158 | 85 | 1.67 | -26.27 | −%16.6 ±12.4 | −%18.40 ±0.52 (n 304) |
| Motor değerli seçimi (≥ %3 avantaj) | 3 | 0 | 0 | - | +0.00 | - | −%29.50 (n 1) |

### 1,80 dahil, 5,00 hariç seçimler

Aynı seçim farklı türlerde yer alabilir. Satırlar toplanmaz. İsabet ve ROI yalnız sonuçlanan seçimleri, CLV ise sonraki fiyatı bulunan seçimleri kapsar. Az sayıda seçimden kalıcı avantaj çıkarılamaz.

| Tür | Sonuçlanan | İsabet | ROI | CLV sayısı | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 0 | - | - | 1 | −%29.50 |
| Maç başına en güvenli tercih (Pas, oynanmaz) | 10 | %30.0 | −%18.2 | 50 | −%19.16 |
| Motor değerli seçimi (≥ %3 avantaj) | 0 | - | - | 1 | −%29.50 |

> Sonuçlanan seçim 200'den az olan türlerde ROI tamamen şansa açık; ± aralığı sıfırı içeriyorsa kâr da zarar da kanıt değildir.

## İlk 11 güncellemesi

Geç veya zamanı doğrulanamayan 18 maç ölçüm dışında. Maç öncesi ilk 11 kaydı olan maç: 130; eksik etkisi uygulanan (fiyat ilk 11'den önce alınmış ve düzenli oyuncu eksiği var): 3. Fark: güncel tahminin log-loss'u − ilk tahminin (negatif = güncelleme iyileştirdi). Üreten: `scripts/ilk11_guncelle.py`.

| Pazar | Maç | Log-loss farkı |
| --- | ---: | ---: |
| MS (1X2) | 3 | +0.0031 ±0.0077 |
| 2.5 Alt/Üst | 2 | +0.0012 ±0.0095 |
| KG | 2 | -0.0030 ±0.0001 |
| İY (1X2) | 3 | +0.0035 ±0.0033 |
