# İleriye dönük kayıt: tüm dönem

Maçlar başlamadan önce kaydedilen tahminlerin gerçek sonuçlarla karşılaştırması. Kaynak: `data/ileri_kayit/`, üreten: `scripts/ileri_kayit.py` (`ileri-kayit` iş akışı). Haftalık dosyalar: `haftalik/`. Aynı anda kaydedilen oran kıyası: [PIYASA.md](PIYASA.md). Pazar pazar kör test: [KOR_PAZAR.md](KOR_PAZAR.md).

**Maç önü veri kanıtı:** ESPN ilk 11 3 maç; Premier League FPL durum bilgisi 0 maç. Ham gözlemler `mac_onu.jsonl` dosyalarında; tahmin başarısı sayımına dahil değil.

Pro Motoru maç öncesi 1X2 kaydı: 103. Sonuçlanan ortak maç: 0. 

Kayıtlı maç: 383, sonucu doğrulanan: 38, sonuç bekleyen ya da ESPN'de bulunamayan: 345. Seçim: 330.
İlk yarı skoru doğrulanan: 38/38 (İY, İY/MS ve yarı seçimleri yalnız bunlarda sonuçlanır).
Çalışma: 24; Nesine erişilemeyen: 0; ESPN günü okunamayan: 0.

> **Örneklem küçük (38 maç).** Aşağıdaki farklar şanstan ayırt edilemeyebilir; yorum için en az ~300 sonuçlanmış maç bekle. İsabetin yanındaki ± 95% aralıktır.

## Pazar bazında isabet ve kalibrasyon

İlk kayıtlar kullanılır. Yarı Motoru, Kapanış Motoru’nun skor dağılımını kullanır. Son iki sütun yalnızca her iki tarafta da fiyat veya tahmin bulunan aynı maçları karşılaştırır. Brier ve log-loss için düşük değer daha iyidir.

| Motor | Pazar | Maç | İsabet | Brier | Log-loss | Ortak maç | Ortak log-loss (motor / piyasa) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Kapanış | MS (1X2) | 38 | %50.0 ±15.9 | 0.590 | 0.987 | 38 | 0.987 / 0.990 |
| Kapanış | 1.5 Alt/Üst | 38 | %84.2 ±11.6 | 0.243 | 0.396 | - | - |
| Kapanış | 2.5 Alt/Üst | 38 | %68.4 ±14.8 | 0.437 | 0.625 | - | - |
| Kapanış | 3.5 Alt/Üst | 38 | %60.5 ±15.5 | 0.522 | 0.718 | - | - |
| Kapanış | KG | 38 | %57.9 ±15.7 | 0.470 | 0.662 | - | - |
| Kapanış | Ev 1.5 Üst | 38 | %73.7 ±14.0 | 0.398 | 0.587 | - | - |
| Kapanış | Dep 1.5 Üst | 38 | %57.9 ±15.7 | 0.499 | 0.692 | - | - |
| Yarı | İY (1X2) | 38 | %44.7 ±15.8 | 0.605 | 0.992 | - | - |
| Yarı | İY/MS | 38 | %44.7 ±15.8 | 0.762 | 1.818 | - | - |
| Yarı | İY 1.5 Üst | 38 | %52.6 ±15.9 | 0.523 | 0.717 | - | - |
| Yarı | 2Y 1.5 Üst | 38 | %52.6 ±15.9 | 0.499 | 0.692 | - | - |
| Yarı | İki Yarıda KG | 38 | %86.8 ±10.7 | 0.237 | 0.416 | - | - |

### Kalibrasyon: MS (her seçim ayrı) (ortalama sapma %4.6)

| Band | n | Tahmin | Gerçekleşen |
| --- | ---: | ---: | ---: |
| %0-10 | 1 | %9.9 | %0.0 |
| %10-20 | 15 | %16.0 | %13.3 |
| %20-30 | 50 | %25.0 | %22.0 |
| %30-40 | 14 | %34.0 | %42.9 |
| %40-50 | 15 | %45.7 | %53.3 |
| %50-60 | 9 | %53.3 | %55.6 |
| %60-70 | 7 | %62.3 | %57.1 |
| %70-80 | 3 | %74.2 | %66.7 |

### Kalibrasyon: 2.5 Üst (ortalama sapma %13.9)

| Band | n | Tahmin | Gerçekleşen |
| --- | ---: | ---: | ---: |
| %40-50 | 7 | %46.8 | %28.6 |
| %50-60 | 14 | %54.2 | %64.3 |
| %60-70 | 11 | %64.4 | %54.5 |
| %70-80 | 5 | %73.4 | %100.0 |
| %80-90 | 1 | %81.3 | %100.0 |

### Kalibrasyon: KG Var (ortalama sapma %7.0)

| Band | n | Tahmin | Gerçekleşen |
| --- | ---: | ---: | ---: |
| %40-50 | 2 | %45.3 | %100.0 |
| %50-60 | 19 | %55.5 | %57.9 |
| %60-70 | 15 | %63.7 | %60.0 |
| %70-80 | 2 | %71.5 | %100.0 |

## Seçimler: CLV ve sanal kâr/zarar (sabit 1 birim)

CLV: alınan oran × kapanış adil olasılığı − 1 (pozitif = kapanıştan iyi fiyat alındı). Uzun vadede kârı en iyi öngören ölçü budur; kâr/zarar çok daha gürültülüdür.

| Tür | Seçim | Sonuçlanan | Tutan | Ort. oran | Kâr (birim) | ROI | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 3 | 0 | 0 | - | +0.00 | - | −%29.50 (n 1) |
| Maç başına en güvenli tercih (Pas, oynanmaz) | 324 | 37 | 21 | 1.78 | -4.62 | −%12.5 ±25.1 | −%18.19 ±0.52 (n 246) |
| Motor değerli seçimi (≥ %3 avantaj) | 3 | 0 | 0 | - | +0.00 | - | −%29.50 (n 1) |

### 1,80 dahil, 5,00 hariç seçimler

Aynı seçim farklı türlerde yer alabilir. Satırlar toplanmaz. İsabet ve ROI yalnız sonuçlanan seçimleri, CLV ise sonraki fiyatı bulunan seçimleri kapsar. Az sayıda seçimden kalıcı avantaj çıkarılamaz.

| Tür | Sonuçlanan | İsabet | ROI | CLV sayısı | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 0 | - | - | 1 | −%29.50 |
| Maç başına en güvenli tercih (Pas, oynanmaz) | 1 | %0.0 | −%100.0 | 42 | −%19.26 |
| Motor değerli seçimi (≥ %3 avantaj) | 0 | - | - | 1 | −%29.50 |

> Sonuçlanan seçim 200'den az olan türlerde ROI tamamen şansa açık; ± aralığı sıfırı içeriyorsa kâr da zarar da kanıt değildir.

## İlk 11 güncellemesi

Geç veya zamanı doğrulanamayan 18 maç ölçüm dışında. Maç öncesi ilk 11 kaydı olan maç: 20; eksik etkisi uygulanan (fiyat ilk 11'den önce alınmış ve düzenli oyuncu eksiği var): 2. Fark: güncel tahminin log-loss'u − ilk tahminin (negatif = güncelleme iyileştirdi). Üreten: `scripts/ilk11_guncelle.py`.

| Pazar | Maç | Log-loss farkı |
| --- | ---: | ---: |
| MS (1X2) | 2 | +0.0049 ±0.0118 |
| 2.5 Alt/Üst | 2 | +0.0012 ±0.0095 |
| KG | 2 | -0.0030 ±0.0001 |
| İY (1X2) | 2 | +0.0024 ±0.0043 |
