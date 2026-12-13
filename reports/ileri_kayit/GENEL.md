# İleriye dönük kayıt: tüm dönem

Maçlar başlamadan önce kaydedilen tahminlerin gerçek sonuçlarla karşılaştırması. Kaynak: `data/ileri_kayit/`, üreten: `scripts/ileri_kayit.py` (`ileri-kayit` iş akışı). Haftalık dosyalar: `haftalik/`. Aynı anda kaydedilen oran kıyası: [PIYASA.md](PIYASA.md). Pazar pazar kör test: [KOR_PAZAR.md](KOR_PAZAR.md).

**Maç önü veri kanıtı:** ESPN ilk 11 107 maç (mevki bilgisi kullanılabilir 80 maç); Premier League FPL durum bilgisi 4 maç. Ham gözlemler `mac_onu.jsonl` dosyalarında; tahmin başarısı sayımına dahil değil.

Pro Motoru maç öncesi 1X2 kaydı: 110. Sonuçlanan ortak maç: 88. Ortak maçlarda log-loss (Pro / Kapanış): 1.0204 / 0.9711.

**Pro ek lig deneyi:** 3 zaman damgalı kayıt (ARG: 1, USA: 2). Yalnız önceki skorlar; ana performansa ve seçimlere dahil değildir. Ham kayıt: `pro_golge.jsonl`.

Kayıtlı maç: 436, sonucu doğrulanan: 146, sonuç bekleyen ya da ESPN'de bulunamayan: 290. Seçim: 374.
İlk yarı skoru doğrulanan: 146/146 (İY, İY/MS ve yarı seçimleri yalnız bunlarda sonuçlanır).
Çalışma: 40; Nesine erişilemeyen: 0; ESPN günü okunamayan: 0.
Son sonuç turu (2026-12-13T00:34:27+00:00): 243 arandı, 0 eklendi; 243 bitmiş ESPN maçına eşleşmedi, 0 skor teyidi yok, 0 özet erişim hatası.

> **Örneklem küçük (146 maç).** Aşağıdaki farklar şanstan ayırt edilemeyebilir; yorum için en az ~300 sonuçlanmış maç bekle. İsabetin yanındaki ± 95% aralıktır.

## Pazar bazında isabet ve kalibrasyon

İlk kayıtlar kullanılır. Yarı Motoru, Kapanış Motoru’nun skor dağılımını kullanır. Son iki sütun yalnızca her iki tarafta da fiyat veya tahmin bulunan aynı maçları karşılaştırır. Brier ve log-loss için düşük değer daha iyidir.

| Motor | Pazar | Maç | İsabet | Brier | Log-loss | Ortak maç | Ortak log-loss (motor / piyasa) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Kapanış | MS (1X2) | 146 | %54.8 ±8.1 | 0.571 | 0.960 | 146 | 0.960 / 0.959 |
| Kapanış | 1.5 Alt/Üst | 142 | %80.3 ±6.5 | 0.301 | 0.470 | - | - |
| Kapanış | 2.5 Alt/Üst | 142 | %60.6 ±8.0 | 0.470 | 0.661 | 100 | 0.681 / 0.686 |
| Kapanış | 3.5 Alt/Üst | 142 | %66.9 ±7.7 | 0.449 | 0.640 | - | - |
| Kapanış | KG | 142 | %55.6 ±8.2 | 0.481 | 0.673 | - | - |
| Kapanış | Ev 1.5 Üst | 142 | %60.6 ±8.0 | 0.461 | 0.653 | - | - |
| Kapanış | Dep 1.5 Üst | 142 | %66.9 ±7.7 | 0.423 | 0.611 | - | - |
| Yarı | İY (1X2) | 146 | %41.1 ±8.0 | 0.633 | 1.043 | - | - |
| Yarı | 2Y (1X2) | 33 | %48.5 ±17.1 | 0.564 | 0.940 | - | - |
| Yarı | İY/MS | 146 | %36.3 ±7.8 | 0.778 | 1.814 | - | - |
| Yarı | İY 1.5 Üst | 142 | %61.3 ±8.0 | 0.468 | 0.661 | - | - |
| Yarı | 2Y 1.5 Üst | 142 | %53.5 ±8.2 | 0.490 | 0.683 | - | - |
| Yarı | İki Yarıda KG | 142 | %89.4 ±5.1 | 0.188 | 0.336 | - | - |
| Yarı | 5.5 Alt/Üst | 103 | %88.3 ±6.2 | 0.198 | 0.345 | - | - |
| Yarı | 6.5 Alt/Üst | 103 | %98.1 ±2.7 | 0.036 | 0.087 | - | - |
| Yarı | İY skoru | 103 | %25.2 ±8.4 | 0.842 | 2.086 | - | - |
| Yarı | 2Y skoru | 103 | %24.3 ±8.3 | 0.863 | 2.263 | - | - |

### Kalibrasyon: MS (her seçim ayrı) (ortalama sapma %3.6)

| Band | n | Tahmin | Gerçekleşen |
| --- | ---: | ---: | ---: |
| %0-10 | 9 | %7.3 | %0.0 |
| %10-20 | 67 | %16.5 | %13.4 |
| %20-30 | 169 | %25.1 | %23.1 |
| %30-40 | 73 | %34.6 | %39.7 |
| %40-50 | 46 | %45.8 | %43.5 |
| %50-60 | 36 | %54.7 | %63.9 |
| %60-70 | 27 | %64.1 | %66.7 |
| %70-80 | 9 | %74.4 | %66.7 |
| %80-90 | 2 | %86.8 | %100.0 |

### Kalibrasyon: 2.5 Üst (ortalama sapma %4.3)

| Band | n | Tahmin | Gerçekleşen |
| --- | ---: | ---: | ---: |
| %30-40 | 1 | %36.0 | %0.0 |
| %40-50 | 32 | %47.1 | %40.6 |
| %50-60 | 65 | %54.8 | %55.4 |
| %60-70 | 33 | %65.2 | %60.6 |
| %70-80 | 9 | %73.6 | %88.9 |
| %80-90 | 2 | %80.9 | %100.0 |

### Kalibrasyon: KG Var (ortalama sapma %3.4)

| Band | n | Tahmin | Gerçekleşen |
| --- | ---: | ---: | ---: |
| %40-50 | 11 | %46.8 | %63.6 |
| %50-60 | 92 | %55.5 | %53.3 |
| %60-70 | 36 | %63.8 | %63.9 |
| %70-80 | 3 | %72.2 | %100.0 |

## Seçimler: CLV ve sanal kâr/zarar (sabit 1 birim)

CLV: alınan oran × kapanış adil olasılığı − 1 (pozitif = kapanıştan iyi fiyat alındı). Uzun vadede kârı en iyi öngören ölçü budur; kâr/zarar çok daha gürültülüdür.

| Tür | Seçim | Sonuçlanan | Tutan | Ort. oran | Kâr (birim) | ROI | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 3 | 0 | 0 | - | +0.00 | - | −%29.50 (n 1) |
| Maç başına en güvenli tercih (Pas, oynanmaz) | 368 | 156 | 84 | 1.67 | -25.87 | −%16.6 ±12.5 | −%18.42 ±0.53 (n 294) |
| Motor değerli seçimi (≥ %3 avantaj) | 3 | 0 | 0 | - | +0.00 | - | −%29.50 (n 1) |

### 1,80 dahil, 5,00 hariç seçimler

Aynı seçim farklı türlerde yer alabilir. Satırlar toplanmaz. İsabet ve ROI yalnız sonuçlanan seçimleri, CLV ise sonraki fiyatı bulunan seçimleri kapsar. Az sayıda seçimden kalıcı avantaj çıkarılamaz.

| Tür | Sonuçlanan | İsabet | ROI | CLV sayısı | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 0 | - | - | 1 | −%29.50 |
| Maç başına en güvenli tercih (Pas, oynanmaz) | 10 | %30.0 | −%18.2 | 48 | −%19.12 |
| Motor değerli seçimi (≥ %3 avantaj) | 0 | - | - | 1 | −%29.50 |

> Sonuçlanan seçim 200'den az olan türlerde ROI tamamen şansa açık; ± aralığı sıfırı içeriyorsa kâr da zarar da kanıt değildir.

## İlk 11 güncellemesi

Geç veya zamanı doğrulanamayan 18 maç ölçüm dışında. Maç öncesi ilk 11 kaydı olan maç: 128; eksik etkisi uygulanan (fiyat ilk 11'den önce alınmış ve düzenli oyuncu eksiği var): 3. Fark: güncel tahminin log-loss'u − ilk tahminin (negatif = güncelleme iyileştirdi). Üreten: `scripts/ilk11_guncelle.py`.

| Pazar | Maç | Log-loss farkı |
| --- | ---: | ---: |
| MS (1X2) | 3 | +0.0031 ±0.0077 |
| 2.5 Alt/Üst | 2 | +0.0012 ±0.0095 |
| KG | 2 | -0.0030 ±0.0001 |
| İY (1X2) | 3 | +0.0035 ±0.0033 |
