# İleriye dönük kayıt: tüm dönem

Maçlar başlamadan önce kaydedilen tahminlerin gerçek sonuçlarla karşılaştırması. Kaynak: `data/ileri_kayit/`, üreten: `scripts/ileri_kayit.py` (`ileri-kayit` iş akışı). Haftalık dosyalar: `haftalik/`. Aynı anda kaydedilen oran kıyası: [PIYASA.md](PIYASA.md). Pazar pazar kör test: [KOR_PAZAR.md](KOR_PAZAR.md).

**Maç önü veri kanıtı:** ESPN ilk 11 116 maç (mevki bilgisi kullanılabilir 88 maç); Premier League FPL durum bilgisi 4 maç. Ham gözlemler `mac_onu.jsonl` dosyalarında; tahmin başarısı sayımına dahil değil.

Pro Motoru maç öncesi 1X2 kaydı: 153. Sonuçlanan ortak maç: 88. Ortak maçlarda log-loss (Pro / Kapanış): 1.0204 / 0.9711.

**Pro ek lig deneyi:** 3 zaman damgalı kayıt (ARG: 1, USA: 2). Yalnız önceki skorlar; ana performansa ve seçimlere dahil değildir. Ham kayıt: `pro_golge.jsonl`.

[Günlük karneler](gunluk/) · [Haftalık karneler](haftalik/) · [Aylık karneler](aylik/) · [Motor ve oran paneli](PANEL.md)

Kayıtlı maç: 614, sonucu doğrulanan: 159, sonuç bekleyen ya da ESPN'de bulunamayan: 455. Seçim: 504.
İlk yarı skoru doğrulanan: 159/159 (İY, İY/MS ve yarı seçimleri yalnız bunlarda sonuçlanır).
Çalışma: 49; Nesine erişilemeyen: 0; ESPN günü okunamayan: 0.
Son sonuç turu (2026-12-13T07:52:06+00:00): 258 arandı, 3 eklendi; 255 bitmiş ESPN maçına eşleşmedi, 0 skor teyidi yok, 0 özet erişim hatası.

> **Örneklem küçük (159 maç).** Aşağıdaki farklar şanstan ayırt edilemeyebilir; yorum için en az ~300 sonuçlanmış maç bekle. İsabetin yanındaki ± 95% aralıktır.

## Pazar bazında isabet ve kalibrasyon

İlk kayıtlar kullanılır. Yarı Motoru, Kapanış Motoru’nun skor dağılımını kullanır. Son iki sütun yalnızca her iki tarafta da fiyat veya tahmin bulunan aynı maçları karşılaştırır. Brier ve log-loss için düşük değer daha iyidir.

| Motor | Pazar | Maç | İsabet | Brier | Log-loss | Ortak maç | Ortak log-loss (motor / piyasa) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Kapanış | MS (1X2) | 159 | %56.0 ±7.7 | 0.559 | 0.944 | 159 | 0.944 / 0.942 |
| Kapanış | 1.5 Alt/Üst | 149 | %79.2 ±6.5 | 0.315 | 0.485 | - | - |
| Kapanış | 2.5 Alt/Üst | 149 | %59.7 ±7.9 | 0.471 | 0.663 | 107 | 0.682 / 0.688 |
| Kapanış | 3.5 Alt/Üst | 149 | %67.1 ±7.5 | 0.447 | 0.638 | - | - |
| Kapanış | KG | 149 | %55.0 ±8.0 | 0.482 | 0.674 | - | - |
| Kapanış | Ev 1.5 Üst | 149 | %59.7 ±7.9 | 0.463 | 0.655 | - | - |
| Kapanış | Dep 1.5 Üst | 149 | %67.8 ±7.5 | 0.418 | 0.606 | - | - |
| Yarı | İY (1X2) | 159 | %42.8 ±7.7 | 0.632 | 1.042 | - | - |
| Yarı | 2Y (1X2) | 46 | %47.8 ±14.4 | 0.565 | 0.940 | - | - |
| Yarı | İY/MS | 159 | %37.1 ±7.5 | 0.774 | 1.806 | - | - |
| Yarı | İY 1.5 Üst | 149 | %62.4 ±7.8 | 0.462 | 0.654 | - | - |
| Yarı | 2Y 1.5 Üst | 149 | %53.0 ±8.0 | 0.493 | 0.686 | - | - |
| Yarı | İki Yarıda KG | 149 | %89.9 ±4.8 | 0.179 | 0.323 | - | - |
| Yarı | 5.5 Alt/Üst | 110 | %89.1 ±5.8 | 0.186 | 0.327 | - | - |
| Yarı | 6.5 Alt/Üst | 110 | %98.2 ±2.5 | 0.034 | 0.083 | - | - |
| Yarı | İY skoru | 110 | %26.4 ±8.2 | 0.835 | 2.058 | - | - |
| Yarı | 2Y skoru | 110 | %23.6 ±7.9 | 0.863 | 2.259 | - | - |

### Kalibrasyon: MS (her seçim ayrı) (ortalama sapma %4.3)

| Band | n | Tahmin | Gerçekleşen |
| --- | ---: | ---: | ---: |
| %0-10 | 10 | %7.6 | %0.0 |
| %10-20 | 73 | %16.6 | %12.3 |
| %20-30 | 185 | %25.1 | %22.2 |
| %30-40 | 78 | %34.6 | %39.7 |
| %40-50 | 49 | %45.7 | %44.9 |
| %50-60 | 40 | %54.8 | %65.0 |
| %60-70 | 30 | %63.9 | %70.0 |
| %70-80 | 10 | %74.1 | %70.0 |
| %80-90 | 2 | %86.8 | %100.0 |

### Kalibrasyon: 2.5 Üst (ortalama sapma %4.6)

| Band | n | Tahmin | Gerçekleşen |
| --- | ---: | ---: | ---: |
| %30-40 | 1 | %36.0 | %0.0 |
| %40-50 | 33 | %47.0 | %39.4 |
| %50-60 | 71 | %54.6 | %53.5 |
| %60-70 | 33 | %65.2 | %60.6 |
| %70-80 | 9 | %73.6 | %88.9 |
| %80-90 | 2 | %80.9 | %100.0 |

### Kalibrasyon: KG Var (ortalama sapma %3.8)

| Band | n | Tahmin | Gerçekleşen |
| --- | ---: | ---: | ---: |
| %40-50 | 12 | %46.5 | %58.3 |
| %50-60 | 98 | %55.5 | %52.0 |
| %60-70 | 36 | %63.8 | %63.9 |
| %70-80 | 3 | %72.2 | %100.0 |

## Seçimler: CLV ve sanal kâr/zarar (sabit 1 birim)

CLV: alınan oran × kapanış adil olasılığı − 1 (pozitif = kapanıştan iyi fiyat alındı). Uzun vadede kârı en iyi öngören ölçü budur; kâr/zarar çok daha gürültülüdür.

| Tür | Seçim | Sonuçlanan | Tutan | Ort. oran | Kâr (birim) | ROI | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 3 | 0 | 0 | - | +0.00 | - | −%29.50 (n 1) |
| Maç başına en güvenli tercih (Pas, oynanmaz) | 498 | 162 | 87 | 1.67 | -27.40 | −%16.9 ±12.3 | −%18.28 ±0.45 (n 388) |
| Motor değerli seçimi (≥ %3 avantaj) | 3 | 0 | 0 | - | +0.00 | - | −%29.50 (n 1) |

### 1,80 dahil, 5,00 hariç seçimler

Aynı seçim farklı türlerde yer alabilir. Satırlar toplanmaz. İsabet ve ROI yalnız sonuçlanan seçimleri, CLV ise sonraki fiyatı bulunan seçimleri kapsar. Az sayıda seçimden kalıcı avantaj çıkarılamaz.

| Tür | Sonuçlanan | İsabet | ROI | CLV sayısı | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 0 | - | - | 1 | −%29.50 |
| Maç başına en güvenli tercih (Pas, oynanmaz) | 10 | %30.0 | −%18.2 | 62 | −%19.39 |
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
