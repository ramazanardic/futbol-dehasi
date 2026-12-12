# İleriye dönük kayıt: tüm dönem

Maçlar başlamadan önce kaydedilen tahminlerin gerçek sonuçlarla karşılaştırması. Kaynak: `data/ileri_kayit/`, üreten: `scripts/ileri_kayit.py` (`ileri-kayit` iş akışı). Haftalık dosyalar: `haftalik/`. Aynı anda kaydedilen oran kıyası: [PIYASA.md](PIYASA.md).

**Maç önü veri kanıtı:** ESPN ilk 11 2 maç; Premier League FPL durum bilgisi 0 maç. Ham gözlemler `mac_onu.jsonl` dosyalarında; tahmin başarısı sayımına dahil değil.

Kayıtlı maç: 364, sonucu doğrulanan: 37, sonuç bekleyen ya da ESPN'de bulunamayan: 327. Seçim: 311.
İlk yarı skoru doğrulanan: 37/37 (İY, İY/MS ve yarı seçimleri yalnız bunlarda sonuçlanır).
Çalışma: 22; Nesine erişilemeyen: 0; ESPN günü okunamayan: 0.

> **Örneklem küçük (37 maç).** Aşağıdaki farklar şanstan ayırt edilemeyebilir; yorum için en az ~300 sonuçlanmış maç bekle. İsabetin yanındaki ± 95% aralıktır.

## Pazar bazında isabet ve kalibrasyon

İlk kayıtlar kullanılır. Pro Engine tahminleri bu deftere kaydedilmez. Yarı Motoru, Kapanış Motoru’nun skor dağılımını kullanır. Son iki sütun yalnızca her iki tarafta da fiyat veya tahmin bulunan aynı maçları karşılaştırır. Brier ve log-loss için düşük değer daha iyidir.

| Motor | Pazar | Maç | İsabet | Brier | Log-loss | Ortak maç | Ortak log-loss (motor / piyasa) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Kapanış | MS (1X2) | 37 | %48.6 ±16.1 | 0.597 | 0.997 | 37 | 0.997 / 0.998 |
| Kapanış | 1.5 Alt/Üst | 37 | %86.5 ±11.0 | 0.220 | 0.370 | - | - |
| Kapanış | 2.5 Alt/Üst | 37 | %67.6 ±15.1 | 0.436 | 0.624 | 37 | 0.624 / 0.615 |
| Kapanış | 3.5 Alt/Üst | 37 | %59.5 ±15.8 | 0.532 | 0.729 | - | - |
| Kapanış | KG | 37 | %59.5 ±15.8 | 0.469 | 0.661 | - | - |
| Kapanış | Ev 1.5 Üst | 37 | %73.0 ±14.3 | 0.396 | 0.585 | - | - |
| Kapanış | Dep 1.5 Üst | 37 | %56.8 ±16.0 | 0.509 | 0.704 | - | - |
| Yarı | İY (1X2) | 37 | %45.9 ±16.1 | 0.605 | 0.994 | - | - |
| Yarı | İY/MS | 37 | %43.2 ±16.0 | 0.769 | 1.837 | - | - |
| Yarı | İY 1.5 Üst | 37 | %51.4 ±16.1 | 0.532 | 0.726 | - | - |
| Yarı | 2Y 1.5 Üst | 37 | %51.4 ±16.1 | 0.503 | 0.696 | - | - |
| Yarı | İki Yarıda KG | 37 | %86.5 ±11.0 | 0.243 | 0.426 | - | - |

### Kalibrasyon: MS (her seçim ayrı) (ortalama sapma %4.3)

| Band | n | Tahmin | Gerçekleşen |
| --- | ---: | ---: | ---: |
| %0-10 | 1 | %9.9 | %0.0 |
| %10-20 | 15 | %16.0 | %13.3 |
| %20-30 | 48 | %25.1 | %22.9 |
| %30-40 | 14 | %34.0 | %42.9 |
| %40-50 | 15 | %45.7 | %53.3 |
| %50-60 | 8 | %53.1 | %50.0 |
| %60-70 | 7 | %62.3 | %57.1 |
| %70-80 | 3 | %74.2 | %66.7 |

### Kalibrasyon: 2.5 Üst (ortalama sapma %13.0)

| Band | n | Tahmin | Gerçekleşen |
| --- | ---: | ---: | ---: |
| %40-50 | 6 | %46.6 | %33.3 |
| %50-60 | 14 | %54.2 | %64.3 |
| %60-70 | 11 | %64.4 | %54.5 |
| %70-80 | 5 | %73.4 | %100.0 |
| %80-90 | 1 | %81.3 | %100.0 |

### Kalibrasyon: KG Var (ortalama sapma %8.6)

| Band | n | Tahmin | Gerçekleşen |
| --- | ---: | ---: | ---: |
| %40-50 | 2 | %45.3 | %100.0 |
| %50-60 | 18 | %55.8 | %61.1 |
| %60-70 | 15 | %63.7 | %60.0 |
| %70-80 | 2 | %71.5 | %100.0 |

## Seçimler: CLV ve sanal kâr/zarar (sabit 1 birim)

CLV: alınan oran × kapanış adil olasılığı − 1 (pozitif = kapanıştan iyi fiyat alındı). Uzun vadede kârı en iyi öngören ölçü budur; kâr/zarar çok daha gürültülüdür.

| Tür | Seçim | Sonuçlanan | Tutan | Ort. oran | Kâr (birim) | ROI | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 3 | 0 | 0 | - | +0.00 | - | −%29.50 (n 1) |
| Maç başına en güvenli tercih (Pas, oynanmaz) | 305 | 35 | 19 | 1.79 | -5.81 | −%16.6 ±25.9 | −%18.17 ±0.51 (n 240) |
| Motor değerli seçimi (≥ %3 avantaj) | 3 | 0 | 0 | - | +0.00 | - | −%29.50 (n 1) |

### 1,80 dahil, 5,00 hariç seçimler

Aynı seçim farklı türlerde yer alabilir. Satırlar toplanmaz. İsabet ve ROI yalnız sonuçlanan seçimleri, CLV ise sonraki fiyatı bulunan seçimleri kapsar. Az sayıda seçimden kalıcı avantaj çıkarılamaz.

| Tür | Sonuçlanan | İsabet | ROI | CLV sayısı | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 0 | - | - | 1 | −%29.50 |
| Maç başına en güvenli tercih (Pas, oynanmaz) | 1 | %0.0 | −%100.0 | 25 | −%20.38 |
| Motor değerli seçimi (≥ %3 avantaj) | 0 | - | - | 1 | −%29.50 |

> Sonuçlanan seçim 200'den az olan türlerde ROI tamamen şansa açık; ± aralığı sıfırı içeriyorsa kâr da zarar da kanıt değildir.

## İlk 11 güncellemesi

Geç veya zamanı doğrulanamayan 18 maç ölçüm dışında. Maç öncesi ilk 11 kaydı olan maç: 19; eksik etkisi uygulanan (fiyat ilk 11'den önce alınmış ve düzenli oyuncu eksiği var): 2. Fark: güncel tahminin log-loss'u − ilk tahminin (negatif = güncelleme iyileştirdi). Üreten: `scripts/ilk11_guncelle.py`.

| Pazar | Maç | Log-loss farkı |
| --- | ---: | ---: |
| MS (1X2) | 2 | +0.0049 ±0.0118 |
| 2.5 Alt/Üst | 2 | +0.0012 ±0.0095 |
| KG | 2 | -0.0030 ±0.0001 |
| İY (1X2) | 2 | +0.0024 ±0.0043 |
