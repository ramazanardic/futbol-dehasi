# İleriye dönük kayıt: tüm dönem

Maçlar başlamadan önce kaydedilen tahminlerin gerçek sonuçlarla karşılaştırması. Kaynak: `data/ileri_kayit/`, üreten: `scripts/ileri_kayit.py` (`ileri-kayit` iş akışı). Haftalık dosyalar: `haftalik/`. Aynı anda kaydedilen oran kıyası: [PIYASA.md](PIYASA.md). Pazar pazar kör test: [KOR_PAZAR.md](KOR_PAZAR.md).

**Maç önü veri kanıtı:** ESPN ilk 11 112 maç (mevki bilgisi kullanılabilir 84 maç); Premier League FPL durum bilgisi 4 maç. Ham gözlemler `mac_onu.jsonl` dosyalarında; tahmin başarısı sayımına dahil değil.

Pro Motoru maç öncesi 1X2 kaydı: 138. Sonuçlanan ortak maç: 88. Ortak maçlarda log-loss (Pro / Kapanış): 1.0204 / 0.9711.

**Pro ek lig deneyi:** 3 zaman damgalı kayıt (ARG: 1, USA: 2). Yalnız önceki skorlar; ana performansa ve seçimlere dahil değildir. Ham kayıt: `pro_golge.jsonl`.

Kayıtlı maç: 555, sonucu doğrulanan: 154, sonuç bekleyen ya da ESPN'de bulunamayan: 401. Seçim: 439.
İlk yarı skoru doğrulanan: 154/154 (İY, İY/MS ve yarı seçimleri yalnız bunlarda sonuçlanır).
Çalışma: 46; Nesine erişilemeyen: 0; ESPN günü okunamayan: 0.
Son sonuç turu (2026-12-13T04:51:01+00:00): 247 arandı, 3 eklendi; 244 bitmiş ESPN maçına eşleşmedi, 0 skor teyidi yok, 0 özet erişim hatası.

> **Örneklem küçük (154 maç).** Aşağıdaki farklar şanstan ayırt edilemeyebilir; yorum için en az ~300 sonuçlanmış maç bekle. İsabetin yanındaki ± 95% aralıktır.

## Pazar bazında isabet ve kalibrasyon

İlk kayıtlar kullanılır. Yarı Motoru, Kapanış Motoru’nun skor dağılımını kullanır. Son iki sütun yalnızca her iki tarafta da fiyat veya tahmin bulunan aynı maçları karşılaştırır. Brier ve log-loss için düşük değer daha iyidir.

| Motor | Pazar | Maç | İsabet | Brier | Log-loss | Ortak maç | Ortak log-loss (motor / piyasa) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Kapanış | MS (1X2) | 154 | %55.8 ±7.8 | 0.560 | 0.946 | 154 | 0.946 / 0.943 |
| Kapanış | 1.5 Alt/Üst | 145 | %80.0 ±6.5 | 0.305 | 0.475 | - | - |
| Kapanış | 2.5 Alt/Üst | 145 | %60.0 ±8.0 | 0.470 | 0.662 | 103 | 0.682 / 0.686 |
| Kapanış | 3.5 Alt/Üst | 145 | %67.6 ±7.6 | 0.443 | 0.634 | - | - |
| Kapanış | KG | 145 | %55.2 ±8.1 | 0.481 | 0.674 | - | - |
| Kapanış | Ev 1.5 Üst | 145 | %60.0 ±8.0 | 0.464 | 0.656 | - | - |
| Kapanış | Dep 1.5 Üst | 145 | %67.6 ±7.6 | 0.417 | 0.605 | - | - |
| Yarı | İY (1X2) | 154 | %42.2 ±7.8 | 0.631 | 1.040 | - | - |
| Yarı | 2Y (1X2) | 41 | %51.2 ±15.3 | 0.556 | 0.929 | - | - |
| Yarı | İY/MS | 154 | %37.0 ±7.6 | 0.774 | 1.804 | - | - |
| Yarı | İY 1.5 Üst | 145 | %62.1 ±7.9 | 0.463 | 0.656 | - | - |
| Yarı | 2Y 1.5 Üst | 145 | %53.1 ±8.1 | 0.492 | 0.685 | - | - |
| Yarı | İki Yarıda KG | 145 | %89.7 ±5.0 | 0.184 | 0.330 | - | - |
| Yarı | 5.5 Alt/Üst | 106 | %88.7 ±6.0 | 0.193 | 0.337 | - | - |
| Yarı | 6.5 Alt/Üst | 106 | %98.1 ±2.6 | 0.035 | 0.085 | - | - |
| Yarı | İY skoru | 106 | %26.4 ±8.4 | 0.836 | 2.062 | - | - |
| Yarı | 2Y skoru | 106 | %23.6 ±8.1 | 0.864 | 2.260 | - | - |

### Kalibrasyon: MS (her seçim ayrı) (ortalama sapma %4.3)

| Band | n | Tahmin | Gerçekleşen |
| --- | ---: | ---: | ---: |
| %0-10 | 10 | %7.6 | %0.0 |
| %10-20 | 72 | %16.6 | %12.5 |
| %20-30 | 176 | %25.1 | %22.2 |
| %30-40 | 78 | %34.6 | %39.7 |
| %40-50 | 47 | %45.8 | %44.7 |
| %50-60 | 38 | %54.9 | %65.8 |
| %60-70 | 29 | %64.0 | %69.0 |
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
| Maç başına en güvenli tercih (Pas, oynanmaz) | 433 | 160 | 87 | 1.67 | -25.40 | −%15.9 ±12.3 | −%18.38 ±0.50 (n 329) |
| Motor değerli seçimi (≥ %3 avantaj) | 3 | 0 | 0 | - | +0.00 | - | −%29.50 (n 1) |

### 1,80 dahil, 5,00 hariç seçimler

Aynı seçim farklı türlerde yer alabilir. Satırlar toplanmaz. İsabet ve ROI yalnız sonuçlanan seçimleri, CLV ise sonraki fiyatı bulunan seçimleri kapsar. Az sayıda seçimden kalıcı avantaj çıkarılamaz.

| Tür | Sonuçlanan | İsabet | ROI | CLV sayısı | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 0 | - | - | 1 | −%29.50 |
| Maç başına en güvenli tercih (Pas, oynanmaz) | 10 | %30.0 | −%18.2 | 51 | −%19.18 |
| Motor değerli seçimi (≥ %3 avantaj) | 0 | - | - | 1 | −%29.50 |

> Sonuçlanan seçim 200'den az olan türlerde ROI tamamen şansa açık; ± aralığı sıfırı içeriyorsa kâr da zarar da kanıt değildir.

## İlk 11 güncellemesi

Geç veya zamanı doğrulanamayan 18 maç ölçüm dışında. Maç öncesi ilk 11 kaydı olan maç: 134; eksik etkisi uygulanan (fiyat ilk 11'den önce alınmış ve düzenli oyuncu eksiği var): 3. Fark: güncel tahminin log-loss'u − ilk tahminin (negatif = güncelleme iyileştirdi). Üreten: `scripts/ilk11_guncelle.py`.

| Pazar | Maç | Log-loss farkı |
| --- | ---: | ---: |
| MS (1X2) | 3 | +0.0031 ±0.0077 |
| 2.5 Alt/Üst | 2 | +0.0012 ±0.0095 |
| KG | 2 | -0.0030 ±0.0001 |
| İY (1X2) | 3 | +0.0035 ±0.0033 |
