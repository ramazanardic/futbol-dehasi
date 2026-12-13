# İleriye dönük kayıt: tüm dönem

Maçlar başlamadan önce kaydedilen tahminlerin gerçek sonuçlarla karşılaştırması. Kaynak: `data/ileri_kayit/`, üreten: `scripts/ileri_kayit.py` (`ileri-kayit` iş akışı). Haftalık dosyalar: `haftalik/`. Aynı anda kaydedilen oran kıyası: [PIYASA.md](PIYASA.md). Pazar pazar kör test: [KOR_PAZAR.md](KOR_PAZAR.md).

**Maç önü veri kanıtı:** ESPN ilk 11 116 maç (mevki bilgisi kullanılabilir 88 maç); Premier League FPL durum bilgisi 4 maç. Ham gözlemler `mac_onu.jsonl` dosyalarında; tahmin başarısı sayımına dahil değil.

Pro Motoru maç öncesi 1X2 kaydı: 149. Sonuçlanan ortak maç: 88. Ortak maçlarda log-loss (Pro / Kapanış): 1.0204 / 0.9711.

**Pro ek lig deneyi:** 3 zaman damgalı kayıt (ARG: 1, USA: 2). Yalnız önceki skorlar; ana performansa ve seçimlere dahil değildir. Ham kayıt: `pro_golge.jsonl`.

[Günlük karneler](gunluk/) · [Haftalık karneler](haftalik/) · [Aylık karneler](aylik/) · [Motor ve oran paneli](PANEL.md)

Kayıtlı maç: 608, sonucu doğrulanan: 156, sonuç bekleyen ya da ESPN'de bulunamayan: 452. Seçim: 501.
İlk yarı skoru doğrulanan: 156/156 (İY, İY/MS ve yarı seçimleri yalnız bunlarda sonuçlanır).
Çalışma: 48; Nesine erişilemeyen: 0; ESPN günü okunamayan: 0.
Son sonuç turu (2026-12-13T06:52:04+00:00): 255 arandı, 1 eklendi; 254 bitmiş ESPN maçına eşleşmedi, 0 skor teyidi yok, 0 özet erişim hatası.

> **Örneklem küçük (156 maç).** Aşağıdaki farklar şanstan ayırt edilemeyebilir; yorum için en az ~300 sonuçlanmış maç bekle. İsabetin yanındaki ± 95% aralıktır.

## Pazar bazında isabet ve kalibrasyon

İlk kayıtlar kullanılır. Yarı Motoru, Kapanış Motoru’nun skor dağılımını kullanır. Son iki sütun yalnızca her iki tarafta da fiyat veya tahmin bulunan aynı maçları karşılaştırır. Brier ve log-loss için düşük değer daha iyidir.

| Motor | Pazar | Maç | İsabet | Brier | Log-loss | Ortak maç | Ortak log-loss (motor / piyasa) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Kapanış | MS (1X2) | 156 | %56.4 ±7.8 | 0.557 | 0.941 | 156 | 0.941 / 0.938 |
| Kapanış | 1.5 Alt/Üst | 146 | %79.5 ±6.6 | 0.312 | 0.482 | - | - |
| Kapanış | 2.5 Alt/Üst | 146 | %59.6 ±8.0 | 0.471 | 0.663 | 104 | 0.683 / 0.688 |
| Kapanış | 3.5 Alt/Üst | 146 | %67.8 ±7.6 | 0.441 | 0.633 | - | - |
| Kapanış | KG | 146 | %54.8 ±8.1 | 0.482 | 0.675 | - | - |
| Kapanış | Ev 1.5 Üst | 146 | %59.6 ±8.0 | 0.465 | 0.657 | - | - |
| Kapanış | Dep 1.5 Üst | 146 | %67.8 ±7.6 | 0.416 | 0.603 | - | - |
| Yarı | İY (1X2) | 156 | %42.9 ±7.8 | 0.630 | 1.038 | - | - |
| Yarı | 2Y (1X2) | 43 | %48.8 ±14.9 | 0.562 | 0.936 | - | - |
| Yarı | İY/MS | 156 | %37.8 ±7.6 | 0.771 | 1.794 | - | - |
| Yarı | İY 1.5 Üst | 146 | %62.3 ±7.9 | 0.462 | 0.654 | - | - |
| Yarı | 2Y 1.5 Üst | 146 | %53.4 ±8.1 | 0.492 | 0.685 | - | - |
| Yarı | İki Yarıda KG | 146 | %89.7 ±4.9 | 0.183 | 0.328 | - | - |
| Yarı | 5.5 Alt/Üst | 107 | %88.8 ±6.0 | 0.191 | 0.334 | - | - |
| Yarı | 6.5 Alt/Üst | 107 | %98.1 ±2.6 | 0.035 | 0.085 | - | - |
| Yarı | İY skoru | 107 | %26.2 ±8.3 | 0.834 | 2.057 | - | - |
| Yarı | 2Y skoru | 107 | %23.4 ±8.0 | 0.863 | 2.254 | - | - |

### Kalibrasyon: MS (her seçim ayrı) (ortalama sapma %4.6)

| Band | n | Tahmin | Gerçekleşen |
| --- | ---: | ---: | ---: |
| %0-10 | 10 | %7.6 | %0.0 |
| %10-20 | 73 | %16.6 | %12.3 |
| %20-30 | 179 | %25.1 | %21.8 |
| %30-40 | 78 | %34.6 | %39.7 |
| %40-50 | 47 | %45.8 | %44.7 |
| %50-60 | 39 | %54.9 | %66.7 |
| %60-70 | 30 | %63.9 | %70.0 |
| %70-80 | 10 | %74.1 | %70.0 |
| %80-90 | 2 | %86.8 | %100.0 |

### Kalibrasyon: 2.5 Üst (ortalama sapma %5.0)

| Band | n | Tahmin | Gerçekleşen |
| --- | ---: | ---: | ---: |
| %30-40 | 1 | %36.0 | %0.0 |
| %40-50 | 33 | %47.0 | %39.4 |
| %50-60 | 68 | %54.7 | %52.9 |
| %60-70 | 33 | %65.2 | %60.6 |
| %70-80 | 9 | %73.6 | %88.9 |
| %80-90 | 2 | %80.9 | %100.0 |

### Kalibrasyon: KG Var (ortalama sapma %4.1)

| Band | n | Tahmin | Gerçekleşen |
| --- | ---: | ---: | ---: |
| %40-50 | 12 | %46.5 | %58.3 |
| %50-60 | 95 | %55.5 | %51.6 |
| %60-70 | 36 | %63.8 | %63.9 |
| %70-80 | 3 | %72.2 | %100.0 |

## Seçimler: CLV ve sanal kâr/zarar (sabit 1 birim)

CLV: alınan oran × kapanış adil olasılığı − 1 (pozitif = kapanıştan iyi fiyat alındı). Uzun vadede kârı en iyi öngören ölçü budur; kâr/zarar çok daha gürültülüdür.

| Tür | Seçim | Sonuçlanan | Tutan | Ort. oran | Kâr (birim) | ROI | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 3 | 0 | 0 | - | +0.00 | - | −%29.50 (n 1) |
| Maç başına en güvenli tercih (Pas, oynanmaz) | 495 | 160 | 87 | 1.67 | -25.40 | −%15.9 ±12.3 | −%18.32 ±0.46 (n 373) |
| Motor değerli seçimi (≥ %3 avantaj) | 3 | 0 | 0 | - | +0.00 | - | −%29.50 (n 1) |

### 1,80 dahil, 5,00 hariç seçimler

Aynı seçim farklı türlerde yer alabilir. Satırlar toplanmaz. İsabet ve ROI yalnız sonuçlanan seçimleri, CLV ise sonraki fiyatı bulunan seçimleri kapsar. Az sayıda seçimden kalıcı avantaj çıkarılamaz.

| Tür | Sonuçlanan | İsabet | ROI | CLV sayısı | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 0 | - | - | 1 | −%29.50 |
| Maç başına en güvenli tercih (Pas, oynanmaz) | 10 | %30.0 | −%18.2 | 59 | −%19.36 |
| Motor değerli seçimi (≥ %3 avantaj) | 0 | - | - | 1 | −%29.50 |

> Sonuçlanan seçim 200'den az olan türlerde ROI tamamen şansa açık; ± aralığı sıfırı içeriyorsa kâr da zarar da kanıt değildir.

## İlk 11 güncellemesi

Geç veya zamanı doğrulanamayan 18 maç ölçüm dışında. Maç öncesi ilk 11 kaydı olan maç: 138; eksik etkisi uygulanan (fiyat ilk 11'den önce alınmış ve düzenli oyuncu eksiği var): 3. Fark: güncel tahminin log-loss'u − ilk tahminin (negatif = güncelleme iyileştirdi). Üreten: `scripts/ilk11_guncelle.py`.

| Pazar | Maç | Log-loss farkı |
| --- | ---: | ---: |
| MS (1X2) | 3 | +0.0031 ±0.0077 |
| 2.5 Alt/Üst | 2 | +0.0012 ±0.0095 |
| KG | 2 | -0.0030 ±0.0001 |
| İY (1X2) | 3 | +0.0035 ±0.0033 |
