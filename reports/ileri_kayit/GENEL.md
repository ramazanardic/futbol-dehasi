# İleriye dönük kayıt: tüm dönem

Maçlar başlamadan önce kaydedilen tahminlerin gerçek sonuçlarla karşılaştırması. Kaynak: `data/ileri_kayit/`, üreten: `scripts/ileri_kayit.py` (`ileri-kayit` iş akışı). Haftalık dosyalar: `haftalik/`. Aynı anda kaydedilen oran kıyası: [PIYASA.md](PIYASA.md). Pazar pazar kör test: [KOR_PAZAR.md](KOR_PAZAR.md).

**Maç önü veri kanıtı:** ESPN ilk 11 132 maç (mevki bilgisi kullanılabilir 101 maç); Premier League FPL durum bilgisi 7 maç. Ham gözlemler `mac_onu.jsonl` dosyalarında; tahmin başarısı sayımına dahil değil.

Pro Motoru maç öncesi 1X2 kaydı: 156. Sonuçlanan ortak maç: 89. Ortak maçlarda log-loss (Pro / Kapanış): 1.0143 / 0.9668.

**Pro ek lig deneyi:** 3 zaman damgalı kayıt (ARG: 1, USA: 2). Yalnız önceki skorlar; ana performansa ve seçimlere dahil değildir. Ham kayıt: `pro_golge.jsonl`.

[Günlük karneler](gunluk/) · [Haftalık karneler](haftalik/) · [Aylık karneler](aylik/) · [Motor ve oran paneli](PANEL.md)

Kayıtlı maç: 635, sonucu doğrulanan: 164, sonuç bekleyen ya da ESPN'de bulunamayan: 471. Seçim: 526.
İlk yarı skoru doğrulanan: 164/164 (İY, İY/MS ve yarı seçimleri yalnız bunlarda sonuçlanır).
Çalışma: 55; Nesine erişilemeyen: 0; ESPN günü okunamayan: 0.
Son sonuç turu (2026-12-13T13:07:52+00:00): 285 arandı, 1 eklendi; 284 bitmiş ESPN maçına eşleşmedi, 0 skor teyidi yok, 0 özet erişim hatası.

> **Örneklem küçük (164 maç).** Aşağıdaki farklar şanstan ayırt edilemeyebilir; yorum için en az ~300 sonuçlanmış maç bekle. İsabetin yanındaki ± 95% aralıktır.

## Pazar bazında isabet ve kalibrasyon

İlk kayıtlar kullanılır. Yarı Motoru, Kapanış Motoru’nun skor dağılımını kullanır. Son iki sütun yalnızca her iki tarafta da fiyat veya tahmin bulunan aynı maçları karşılaştırır. Brier ve log-loss için düşük değer daha iyidir.

| Motor | Pazar | Maç | İsabet | Brier | Log-loss | Ortak maç | Ortak log-loss (motor / piyasa) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Kapanış | MS (1X2) | 164 | %55.5 ±7.6 | 0.560 | 0.945 | 164 | 0.945 / 0.945 |
| Kapanış | 1.5 Alt/Üst | 152 | %79.6 ±6.4 | 0.311 | 0.481 | - | - |
| Kapanış | 2.5 Alt/Üst | 152 | %59.2 ±7.8 | 0.471 | 0.662 | 110 | 0.681 / 0.688 |
| Kapanış | 3.5 Alt/Üst | 152 | %67.1 ±7.5 | 0.448 | 0.640 | - | - |
| Kapanış | KG | 152 | %54.6 ±7.9 | 0.484 | 0.677 | - | - |
| Kapanış | Ev 1.5 Üst | 152 | %59.9 ±7.8 | 0.461 | 0.652 | - | - |
| Kapanış | Dep 1.5 Üst | 152 | %67.8 ±7.4 | 0.417 | 0.605 | - | - |
| Yarı | İY (1X2) | 164 | %42.1 ±7.6 | 0.633 | 1.043 | - | - |
| Yarı | 2Y (1X2) | 51 | %45.1 ±13.7 | 0.579 | 0.962 | - | - |
| Yarı | İY/MS | 164 | %36.6 ±7.4 | 0.775 | 1.807 | - | - |
| Yarı | İY 1.5 Üst | 152 | %63.2 ±7.7 | 0.458 | 0.650 | - | - |
| Yarı | 2Y 1.5 Üst | 152 | %53.3 ±7.9 | 0.493 | 0.686 | - | - |
| Yarı | İki Yarıda KG | 152 | %90.1 ±4.7 | 0.176 | 0.317 | - | - |
| Yarı | 5.5 Alt/Üst | 113 | %89.4 ±5.7 | 0.181 | 0.320 | - | - |
| Yarı | 6.5 Alt/Üst | 113 | %98.2 ±2.4 | 0.033 | 0.082 | - | - |
| Yarı | İY skoru | 113 | %26.5 ±8.1 | 0.831 | 2.042 | - | - |
| Yarı | 2Y skoru | 113 | %23.0 ±7.8 | 0.867 | 2.277 | - | - |

### Kalibrasyon: MS (her seçim ayrı) (ortalama sapma %4.3)

| Band | n | Tahmin | Gerçekleşen |
| --- | ---: | ---: | ---: |
| %0-10 | 10 | %7.6 | %0.0 |
| %10-20 | 76 | %16.6 | %11.8 |
| %20-30 | 191 | %25.1 | %22.5 |
| %30-40 | 79 | %34.6 | %40.5 |
| %40-50 | 50 | %45.6 | %44.0 |
| %50-60 | 43 | %54.8 | %62.8 |
| %60-70 | 31 | %64.0 | %71.0 |
| %70-80 | 10 | %74.1 | %70.0 |
| %80-90 | 2 | %86.8 | %100.0 |

### Kalibrasyon: 2.5 Üst (ortalama sapma %4.3)

| Band | n | Tahmin | Gerçekleşen |
| --- | ---: | ---: | ---: |
| %30-40 | 1 | %36.0 | %0.0 |
| %40-50 | 34 | %47.1 | %41.2 |
| %50-60 | 72 | %54.6 | %52.8 |
| %60-70 | 34 | %65.1 | %61.8 |
| %70-80 | 9 | %73.6 | %88.9 |
| %80-90 | 2 | %80.9 | %100.0 |

### Kalibrasyon: KG Var (ortalama sapma %4.1)

| Band | n | Tahmin | Gerçekleşen |
| --- | ---: | ---: | ---: |
| %40-50 | 13 | %46.4 | %61.5 |
| %50-60 | 99 | %55.4 | %52.5 |
| %60-70 | 37 | %63.8 | %62.2 |
| %70-80 | 3 | %72.2 | %100.0 |

## Seçimler: CLV ve sanal kâr/zarar (sabit 1 birim)

CLV: alınan oran × kapanış adil olasılığı − 1 (pozitif = kapanıştan iyi fiyat alındı). Uzun vadede kârı en iyi öngören ölçü budur; kâr/zarar çok daha gürültülüdür.

| Tür | Seçim | Sonuçlanan | Tutan | Ort. oran | Kâr (birim) | ROI | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 3 | 0 | 0 | - | +0.00 | - | −%29.50 (n 1) |
| Maç başına en güvenli tercih (Pas, oynanmaz) | 520 | 168 | 90 | 1.66 | -29.17 | −%17.4 ±12.0 | −%18.19 ±0.43 (n 446) |
| Motor değerli seçimi (≥ %3 avantaj) | 3 | 0 | 0 | - | +0.00 | - | −%29.50 (n 1) |

### 1,80 dahil, 5,00 hariç seçimler

Aynı seçim farklı türlerde yer alabilir. Satırlar toplanmaz. İsabet ve ROI yalnız sonuçlanan seçimleri, CLV ise sonraki fiyatı bulunan seçimleri kapsar. Az sayıda seçimden kalıcı avantaj çıkarılamaz.

| Tür | Sonuçlanan | İsabet | ROI | CLV sayısı | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 0 | - | - | 1 | −%29.50 |
| Maç başına en güvenli tercih (Pas, oynanmaz) | 10 | %30.0 | −%18.2 | 72 | −%19.23 |
| Motor değerli seçimi (≥ %3 avantaj) | 0 | - | - | 1 | −%29.50 |

> Sonuçlanan seçim 200'den az olan türlerde ROI tamamen şansa açık; ± aralığı sıfırı içeriyorsa kâr da zarar da kanıt değildir.

## İlk 11 güncellemesi

Geç veya zamanı doğrulanamayan 18 maç ölçüm dışında. Maç öncesi ilk 11 kaydı olan maç: 156; eksik etkisi uygulanan (fiyat ilk 11'den önce alınmış ve düzenli oyuncu eksiği var): 5. Fark: güncel tahminin log-loss'u − ilk tahminin (negatif = güncelleme iyileştirdi). Üreten: `scripts/ilk11_guncelle.py`.

| Pazar | Maç | Log-loss farkı |
| --- | ---: | ---: |
| MS (1X2) | 3 | +0.0031 ±0.0077 |
| 2.5 Alt/Üst | 2 | +0.0012 ±0.0095 |
| KG | 2 | -0.0030 ±0.0001 |
| İY (1X2) | 3 | +0.0035 ±0.0033 |
