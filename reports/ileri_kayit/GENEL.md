# İleriye dönük kayıt: tüm dönem

Maçlar başlamadan önce kaydedilen tahminlerin gerçek sonuçlarla karşılaştırması. Kaynak: `data/ileri_kayit/`, üreten: `scripts/ileri_kayit.py` (`ileri-kayit` iş akışı). Haftalık dosyalar: `haftalik/`. Aynı anda kaydedilen oran kıyası: [PIYASA.md](PIYASA.md).

**Maç önü veri kanıtı:** ESPN ilk 11 1 maç; Premier League FPL durum bilgisi 0 maç. Ham gözlemler `mac_onu.jsonl` dosyalarında; tahmin başarısı sayımına dahil değil.

Kayıtlı maç: 334, sonucu doğrulanan: 36, sonuç bekleyen ya da ESPN'de bulunamayan: 298. Seçim: 281.
İlk yarı skoru doğrulanan: 36/36 (İY, İY/MS ve yarı seçimleri yalnız bunlarda sonuçlanır).
Çalışma: 20; Nesine erişilemeyen: 0; ESPN günü okunamayan: 0.

> **Örneklem küçük (36 maç).** Aşağıdaki farklar şanstan ayırt edilemeyebilir; yorum için en az ~300 sonuçlanmış maç bekle. İsabetin yanındaki ± 95% aralıktır.

## Pazar bazında isabet ve kalibrasyon

İlk kayıtlar kullanılır. Pro Engine tahminleri bu deftere kaydedilmez. Yarı Motoru, Kapanış Motoru’nun skor dağılımını kullanır. Son iki sütun yalnızca her iki tarafta da fiyat veya tahmin bulunan aynı maçları karşılaştırır. Brier ve log-loss için düşük değer daha iyidir.

| Motor | Pazar | Maç | İsabet | Brier | Log-loss | Ortak maç | Ortak log-loss (motor / piyasa) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Kapanış | MS (1X2) | 36 | %47.2 ±16.3 | 0.602 | 1.003 | 36 | 1.003 / 0.999 |
| Kapanış | 1.5 Alt/Üst | 36 | %88.9 ±10.3 | 0.191 | 0.335 | - | - |
| Kapanış | 2.5 Alt/Üst | 36 | %69.4 ±15.0 | 0.430 | 0.618 | 36 | 0.618 / 0.609 |
| Kapanış | 3.5 Alt/Üst | 36 | %58.3 ±16.1 | 0.540 | 0.737 | - | - |
| Kapanış | KG | 36 | %61.1 ±15.9 | 0.462 | 0.654 | - | - |
| Kapanış | Ev 1.5 Üst | 36 | %72.2 ±14.6 | 0.399 | 0.588 | - | - |
| Kapanış | Dep 1.5 Üst | 36 | %58.3 ±16.1 | 0.509 | 0.704 | - | - |
| Yarı | İY (1X2) | 36 | %47.2 ±16.3 | 0.604 | 0.992 | - | - |
| Yarı | İY/MS | 36 | %41.7 ±16.1 | 0.773 | 1.852 | - | - |
| Yarı | İY 1.5 Üst | 36 | %50.0 ±16.3 | 0.539 | 0.733 | - | - |
| Yarı | 2Y 1.5 Üst | 36 | %50.0 ±16.3 | 0.503 | 0.696 | - | - |
| Yarı | İki Yarıda KG | 36 | %86.1 ±11.3 | 0.249 | 0.436 | - | - |

### Kalibrasyon: MS (her seçim ayrı) (ortalama sapma %3.4)

| Band | n | Tahmin | Gerçekleşen |
| --- | ---: | ---: | ---: |
| %0-10 | 1 | %9.9 | %0.0 |
| %10-20 | 15 | %16.0 | %13.3 |
| %20-30 | 46 | %25.0 | %23.9 |
| %30-40 | 14 | %34.0 | %42.9 |
| %40-50 | 14 | %45.7 | %50.0 |
| %50-60 | 8 | %53.1 | %50.0 |
| %60-70 | 7 | %62.3 | %57.1 |
| %70-80 | 3 | %74.2 | %66.7 |

### Kalibrasyon: 2.5 Üst (ortalama sapma %14.9)

| Band | n | Tahmin | Gerçekleşen |
| --- | ---: | ---: | ---: |
| %40-50 | 6 | %46.6 | %33.3 |
| %50-60 | 13 | %54.0 | %69.2 |
| %60-70 | 11 | %64.4 | %54.5 |
| %70-80 | 5 | %73.4 | %100.0 |
| %80-90 | 1 | %81.3 | %100.0 |

### Kalibrasyon: KG Var (ortalama sapma %10.5)

| Band | n | Tahmin | Gerçekleşen |
| --- | ---: | ---: | ---: |
| %40-50 | 2 | %45.3 | %100.0 |
| %50-60 | 17 | %55.6 | %64.7 |
| %60-70 | 15 | %63.7 | %60.0 |
| %70-80 | 2 | %71.5 | %100.0 |

## Seçimler: CLV ve sanal kâr/zarar (sabit 1 birim)

CLV: alınan oran × kapanış adil olasılığı − 1 (pozitif = kapanıştan iyi fiyat alındı). Uzun vadede kârı en iyi öngören ölçü budur; kâr/zarar çok daha gürültülüdür.

| Tür | Seçim | Sonuçlanan | Tutan | Ort. oran | Kâr (birim) | ROI | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 3 | 0 | 0 | - | +0.00 | - | −%29.50 (n 1) |
| Maç başına en güvenli tercih (Pas, oynanmaz) | 275 | 35 | 19 | 1.79 | -5.81 | −%16.6 ±25.9 | −%18.24 ±0.49 (n 224) |
| Motor değerli seçimi (≥ %3 avantaj) | 3 | 0 | 0 | - | +0.00 | - | −%29.50 (n 1) |

### 1,80 dahil, 5,00 hariç seçimler

Aynı seçim farklı türlerde yer alabilir. Satırlar toplanmaz. İsabet ve ROI yalnız sonuçlanan seçimleri, CLV ise sonraki fiyatı bulunan seçimleri kapsar. Az sayıda seçimden kalıcı avantaj çıkarılamaz.

| Tür | Sonuçlanan | İsabet | ROI | CLV sayısı | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 0 | - | - | 1 | −%29.50 |
| Maç başına en güvenli tercih (Pas, oynanmaz) | 1 | %0.0 | −%100.0 | 23 | −%20.95 |
| Motor değerli seçimi (≥ %3 avantaj) | 0 | - | - | 1 | −%29.50 |

> Sonuçlanan seçim 200'den az olan türlerde ROI tamamen şansa açık; ± aralığı sıfırı içeriyorsa kâr da zarar da kanıt değildir.

## İlk 11 güncellemesi

Geç veya zamanı doğrulanamayan 18 maç ölçüm dışında. Maç öncesi ilk 11 kaydı olan maç: 18; eksik etkisi uygulanan (fiyat ilk 11'den önce alınmış ve düzenli oyuncu eksiği var): 2. Fark: güncel tahminin log-loss'u − ilk tahminin (negatif = güncelleme iyileştirdi). Üreten: `scripts/ilk11_guncelle.py`.

| Pazar | Maç | Log-loss farkı |
| --- | ---: | ---: |
| MS (1X2) | 2 | +0.0049 ±0.0118 |
| 2.5 Alt/Üst | 2 | +0.0012 ±0.0095 |
| KG | 2 | -0.0030 ±0.0001 |
| İY (1X2) | 2 | +0.0024 ±0.0043 |
