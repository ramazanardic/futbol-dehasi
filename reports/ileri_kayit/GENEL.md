# İleriye dönük kayıt: tüm dönem

Maçlar başlamadan önce kaydedilen tahminlerin gerçek sonuçlarla karşılaştırması. Kaynak: `data/ileri_kayit/`, üreten: `scripts/ileri_kayit.py` (`ileri-kayit` iş akışı). Haftalık dosyalar: `haftalik/`. Aynı anda kaydedilen oran kıyası: [PIYASA.md](PIYASA.md). Pazar pazar kör test: [KOR_PAZAR.md](KOR_PAZAR.md).

**Maç önü veri kanıtı:** ESPN ilk 11 106 maç (mevki bilgisi kullanılabilir 79 maç); Premier League FPL durum bilgisi 4 maç. Ham gözlemler `mac_onu.jsonl` dosyalarında; tahmin başarısı sayımına dahil değil.

Pro Motoru maç öncesi 1X2 kaydı: 104. Sonuçlanan ortak maç: 88. Ortak maçlarda log-loss (Pro / Kapanış): 1.0204 / 0.9711.

**Pro ek lig deneyi:** 3 zaman damgalı kayıt (ARG: 1, USA: 2). Yalnız önceki skorlar; ana performansa ve seçimlere dahil değildir. Ham kayıt: `pro_golge.jsonl`.

Kayıtlı maç: 419, sonucu doğrulanan: 143, sonuç bekleyen ya da ESPN'de bulunamayan: 276. Seçim: 371.
İlk yarı skoru doğrulanan: 143/143 (İY, İY/MS ve yarı seçimleri yalnız bunlarda sonuçlanır).
Çalışma: 38; Nesine erişilemeyen: 0; ESPN günü okunamayan: 0.
Son sonuç turu (2026-12-12T22:34:30+00:00): 253 arandı, 11 eklendi; 242 bitmiş ESPN maçına eşleşmedi, 0 skor teyidi yok, 0 özet erişim hatası.

> **Örneklem küçük (143 maç).** Aşağıdaki farklar şanstan ayırt edilemeyebilir; yorum için en az ~300 sonuçlanmış maç bekle. İsabetin yanındaki ± 95% aralıktır.

## Pazar bazında isabet ve kalibrasyon

İlk kayıtlar kullanılır. Yarı Motoru, Kapanış Motoru’nun skor dağılımını kullanır. Son iki sütun yalnızca her iki tarafta da fiyat veya tahmin bulunan aynı maçları karşılaştırır. Brier ve log-loss için düşük değer daha iyidir.

| Motor | Pazar | Maç | İsabet | Brier | Log-loss | Ortak maç | Ortak log-loss (motor / piyasa) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Kapanış | MS (1X2) | 143 | %54.5 ±8.2 | 0.575 | 0.966 | 143 | 0.966 / 0.966 |
| Kapanış | 1.5 Alt/Üst | 141 | %80.1 ±6.6 | 0.302 | 0.471 | - | - |
| Kapanış | 2.5 Alt/Üst | 141 | %60.3 ±8.1 | 0.470 | 0.661 | 99 | 0.682 / 0.687 |
| Kapanış | 3.5 Alt/Üst | 141 | %66.7 ±7.8 | 0.451 | 0.643 | - | - |
| Kapanış | KG | 141 | %55.3 ±8.2 | 0.481 | 0.673 | - | - |
| Kapanış | Ev 1.5 Üst | 141 | %60.3 ±8.1 | 0.462 | 0.654 | - | - |
| Kapanış | Dep 1.5 Üst | 141 | %66.7 ±7.8 | 0.424 | 0.613 | - | - |
| Yarı | İY (1X2) | 143 | %39.9 ±8.0 | 0.637 | 1.050 | - | - |
| Yarı | 2Y (1X2) | 30 | %46.7 ±17.9 | 0.572 | 0.951 | - | - |
| Yarı | İY/MS | 143 | %35.7 ±7.9 | 0.783 | 1.829 | - | - |
| Yarı | İY 1.5 Üst | 141 | %61.7 ±8.0 | 0.465 | 0.657 | - | - |
| Yarı | 2Y 1.5 Üst | 141 | %53.2 ±8.2 | 0.491 | 0.684 | - | - |
| Yarı | İki Yarıda KG | 141 | %89.4 ±5.1 | 0.189 | 0.338 | - | - |
| Yarı | 5.5 Alt/Üst | 102 | %88.2 ±6.3 | 0.200 | 0.348 | - | - |
| Yarı | 6.5 Alt/Üst | 102 | %98.0 ±2.7 | 0.037 | 0.088 | - | - |
| Yarı | İY skoru | 102 | %25.5 ±8.5 | 0.841 | 2.084 | - | - |
| Yarı | 2Y skoru | 102 | %23.5 ±8.2 | 0.865 | 2.271 | - | - |

### Kalibrasyon: MS (her seçim ayrı) (ortalama sapma %3.8)

| Band | n | Tahmin | Gerçekleşen |
| --- | ---: | ---: | ---: |
| %0-10 | 8 | %7.2 | %0.0 |
| %10-20 | 65 | %16.5 | %13.8 |
| %20-30 | 167 | %25.1 | %22.8 |
| %30-40 | 71 | %34.6 | %40.8 |
| %40-50 | 46 | %45.8 | %43.5 |
| %50-60 | 35 | %54.7 | %62.9 |
| %60-70 | 27 | %64.1 | %66.7 |
| %70-80 | 8 | %74.1 | %62.5 |
| %80-90 | 2 | %86.8 | %100.0 |

### Kalibrasyon: 2.5 Üst (ortalama sapma %4.0)

| Band | n | Tahmin | Gerçekleşen |
| --- | ---: | ---: | ---: |
| %30-40 | 1 | %36.0 | %0.0 |
| %40-50 | 31 | %47.1 | %41.9 |
| %50-60 | 65 | %54.8 | %55.4 |
| %60-70 | 33 | %65.2 | %60.6 |
| %70-80 | 9 | %73.6 | %88.9 |
| %80-90 | 2 | %80.9 | %100.0 |

### Kalibrasyon: KG Var (ortalama sapma %3.7)

| Band | n | Tahmin | Gerçekleşen |
| --- | ---: | ---: | ---: |
| %40-50 | 11 | %46.8 | %63.6 |
| %50-60 | 91 | %55.5 | %52.7 |
| %60-70 | 36 | %63.8 | %63.9 |
| %70-80 | 3 | %72.2 | %100.0 |

## Seçimler: CLV ve sanal kâr/zarar (sabit 1 birim)

CLV: alınan oran × kapanış adil olasılığı − 1 (pozitif = kapanıştan iyi fiyat alındı). Uzun vadede kârı en iyi öngören ölçü budur; kâr/zarar çok daha gürültülüdür.

| Tür | Seçim | Sonuçlanan | Tutan | Ort. oran | Kâr (birim) | ROI | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 3 | 0 | 0 | - | +0.00 | - | −%29.50 (n 1) |
| Maç başına en güvenli tercih (Pas, oynanmaz) | 365 | 155 | 84 | 1.64 | -24.87 | −%16.0 ±12.6 | −%18.39 ±0.53 (n 294) |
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

Geç veya zamanı doğrulanamayan 18 maç ölçüm dışında. Maç öncesi ilk 11 kaydı olan maç: 127; eksik etkisi uygulanan (fiyat ilk 11'den önce alınmış ve düzenli oyuncu eksiği var): 3. Fark: güncel tahminin log-loss'u − ilk tahminin (negatif = güncelleme iyileştirdi). Üreten: `scripts/ilk11_guncelle.py`.

| Pazar | Maç | Log-loss farkı |
| --- | ---: | ---: |
| MS (1X2) | 3 | +0.0031 ±0.0077 |
| 2.5 Alt/Üst | 2 | +0.0012 ±0.0095 |
| KG | 2 | -0.0030 ±0.0001 |
| İY (1X2) | 3 | +0.0035 ±0.0033 |
