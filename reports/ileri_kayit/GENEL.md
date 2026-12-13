# İleriye dönük kayıt: tüm dönem

Maçlar başlamadan önce kaydedilen tahminlerin gerçek sonuçlarla karşılaştırması. Kaynak: `data/ileri_kayit/`, üreten: `scripts/ileri_kayit.py` (`ileri-kayit` iş akışı). Haftalık dosyalar: `haftalik/`. Aynı anda kaydedilen oran kıyası: [PIYASA.md](PIYASA.md). Pazar pazar kör test: [KOR_PAZAR.md](KOR_PAZAR.md).

**Maç önü veri kanıtı:** ESPN ilk 11 151 maç (mevki bilgisi kullanılabilir 116 maç); Premier League FPL durum bilgisi 8 maç. Ham gözlemler `mac_onu.jsonl` dosyalarında; tahmin başarısı sayımına dahil değil.

Pro Motoru maç öncesi 1X2 kaydı: 157. Sonuçlanan ortak maç: 98. Ortak maçlarda log-loss (Pro / Kapanış): 1.0079 / 0.9664.

**Pro ek lig deneyi:** 3 zaman damgalı kayıt (ARG: 1, USA: 2). Yalnız önceki skorlar; ana performansa ve seçimlere dahil değildir. Ham kayıt: `pro_golge.jsonl`.

[Günlük karneler](gunluk/) · [Haftalık karneler](haftalik/) · [Aylık karneler](aylik/) · [Motor ve oran paneli](PANEL.md)

Kayıtlı maç: 638, sonucu doğrulanan: 177, sonuç bekleyen ya da ESPN'de bulunamayan: 461. Seçim: 535.
İlk yarı skoru doğrulanan: 177/177 (İY, İY/MS ve yarı seçimleri yalnız bunlarda sonuçlanır).
Çalışma: 58; Nesine erişilemeyen: 0; ESPN günü okunamayan: 0.
Son sonuç turu (2026-12-13T15:04:50+00:00): 336 arandı, 8 eklendi; 328 bitmiş ESPN maçına eşleşmedi, 0 skor teyidi yok, 0 özet erişim hatası.

> **Örneklem küçük (177 maç).** Aşağıdaki farklar şanstan ayırt edilemeyebilir; yorum için en az ~300 sonuçlanmış maç bekle. İsabetin yanındaki ± 95% aralıktır.

## Pazar bazında isabet ve kalibrasyon

İlk kayıtlar kullanılır. Yarı Motoru, Kapanış Motoru’nun skor dağılımını kullanır. Son iki sütun yalnızca her iki tarafta da fiyat veya tahmin bulunan aynı maçları karşılaştırır. Brier ve log-loss için düşük değer daha iyidir.

| Motor | Pazar | Maç | İsabet | Brier | Log-loss | Ortak maç | Ortak log-loss (motor / piyasa) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Kapanış | MS (1X2) | 177 | %55.9 ±7.3 | 0.559 | 0.943 | 177 | 0.943 / 0.943 |
| Kapanış | 1.5 Alt/Üst | 153 | %79.7 ±6.4 | 0.309 | 0.479 | - | - |
| Kapanış | 2.5 Alt/Üst | 153 | %58.8 ±7.8 | 0.472 | 0.663 | 111 | 0.682 / 0.689 |
| Kapanış | 3.5 Alt/Üst | 153 | %67.3 ±7.4 | 0.446 | 0.638 | - | - |
| Kapanış | KG | 153 | %54.2 ±7.9 | 0.486 | 0.678 | - | - |
| Kapanış | Ev 1.5 Üst | 153 | %60.1 ±7.8 | 0.460 | 0.652 | - | - |
| Kapanış | Dep 1.5 Üst | 153 | %67.3 ±7.4 | 0.419 | 0.606 | - | - |
| Yarı | İY (1X2) | 177 | %42.9 ±7.3 | 0.625 | 1.030 | - | - |
| Yarı | 2Y (1X2) | 64 | %48.4 ±12.2 | 0.573 | 0.953 | - | - |
| Yarı | İY/MS | 177 | %37.9 ±7.1 | 0.768 | 1.782 | - | - |
| Yarı | İY 1.5 Üst | 153 | %62.7 ±7.7 | 0.460 | 0.653 | - | - |
| Yarı | 2Y 1.5 Üst | 153 | %53.6 ±7.9 | 0.492 | 0.685 | - | - |
| Yarı | İki Yarıda KG | 153 | %90.2 ±4.7 | 0.175 | 0.316 | - | - |
| Yarı | 5.5 Alt/Üst | 114 | %89.5 ±5.6 | 0.180 | 0.318 | - | - |
| Yarı | 6.5 Alt/Üst | 114 | %98.2 ±2.4 | 0.033 | 0.081 | - | - |
| Yarı | İY skoru | 114 | %26.3 ±8.1 | 0.833 | 2.049 | - | - |
| Yarı | 2Y skoru | 114 | %23.7 ±7.8 | 0.866 | 2.272 | - | - |

### Kalibrasyon: MS (her seçim ayrı) (ortalama sapma %4.3)

| Band | n | Tahmin | Gerçekleşen |
| --- | ---: | ---: | ---: |
| %0-10 | 15 | %7.5 | %0.0 |
| %10-20 | 77 | %16.6 | %13.0 |
| %20-30 | 208 | %25.1 | %22.6 |
| %30-40 | 83 | %34.5 | %39.8 |
| %40-50 | 57 | %45.8 | %43.9 |
| %50-60 | 45 | %54.6 | %64.4 |
| %60-70 | 31 | %64.0 | %71.0 |
| %70-80 | 11 | %73.9 | %63.6 |
| %80-90 | 4 | %86.7 | %100.0 |

### Kalibrasyon: 2.5 Üst (ortalama sapma %4.6)

| Band | n | Tahmin | Gerçekleşen |
| --- | ---: | ---: | ---: |
| %30-40 | 1 | %36.0 | %0.0 |
| %40-50 | 34 | %47.1 | %41.2 |
| %50-60 | 73 | %54.5 | %52.1 |
| %60-70 | 34 | %65.1 | %61.8 |
| %70-80 | 9 | %73.6 | %88.9 |
| %80-90 | 2 | %80.9 | %100.0 |

### Kalibrasyon: KG Var (ortalama sapma %4.5)

| Band | n | Tahmin | Gerçekleşen |
| --- | ---: | ---: | ---: |
| %40-50 | 13 | %46.4 | %61.5 |
| %50-60 | 100 | %55.5 | %52.0 |
| %60-70 | 37 | %63.8 | %62.2 |
| %70-80 | 3 | %72.2 | %100.0 |

## Seçimler: CLV ve sanal kâr/zarar (sabit 1 birim)

CLV: alınan oran × kapanış adil olasılığı − 1 (pozitif = kapanıştan iyi fiyat alındı). Uzun vadede kârı en iyi öngören ölçü budur; kâr/zarar çok daha gürültülüdür.

| Tür | Seçim | Sonuçlanan | Tutan | Ort. oran | Kâr (birim) | ROI | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 3 | 0 | 0 | - | +0.00 | - | −%29.50 (n 1) |
| Maç başına en güvenli tercih (Pas, oynanmaz) | 529 | 178 | 96 | 1.67 | -29.77 | −%16.7 ±11.7 | −%18.22 ±0.44 (n 451) |
| Motor değerli seçimi (≥ %3 avantaj) | 3 | 0 | 0 | - | +0.00 | - | −%29.50 (n 1) |

### 1,80 dahil, 5,00 hariç seçimler

Aynı seçim farklı türlerde yer alabilir. Satırlar toplanmaz. İsabet ve ROI yalnız sonuçlanan seçimleri, CLV ise sonraki fiyatı bulunan seçimleri kapsar. Az sayıda seçimden kalıcı avantaj çıkarılamaz.

| Tür | Sonuçlanan | İsabet | ROI | CLV sayısı | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 0 | - | - | 1 | −%29.50 |
| Maç başına en güvenli tercih (Pas, oynanmaz) | 12 | %33.3 | −%15.7 | 74 | −%19.78 |
| Motor değerli seçimi (≥ %3 avantaj) | 0 | - | - | 1 | −%29.50 |

> Sonuçlanan seçim 200'den az olan türlerde ROI tamamen şansa açık; ± aralığı sıfırı içeriyorsa kâr da zarar da kanıt değildir.

## İlk 11 güncellemesi

Geç veya zamanı doğrulanamayan 18 maç ölçüm dışında. Maç öncesi ilk 11 kaydı olan maç: 177; eksik etkisi uygulanan (fiyat ilk 11'den önce alınmış ve düzenli oyuncu eksiği var): 5. Fark: güncel tahminin log-loss'u − ilk tahminin (negatif = güncelleme iyileştirdi). Üreten: `scripts/ilk11_guncelle.py`.

| Pazar | Maç | Log-loss farkı |
| --- | ---: | ---: |
| MS (1X2) | 4 | +0.0029 ±0.0054 |
| 2.5 Alt/Üst | 2 | +0.0012 ±0.0095 |
| KG | 2 | -0.0030 ±0.0001 |
| İY (1X2) | 4 | +0.0032 ±0.0024 |
