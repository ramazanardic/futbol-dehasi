# İleriye dönük kayıt: tüm dönem

Maçlar başlamadan önce kaydedilen tahminlerin gerçek sonuçlarla karşılaştırması. Kaynak: `data/ileri_kayit/`, üreten: `scripts/ileri_kayit.py` (`ileri-kayit` iş akışı). Haftalık dosyalar: `haftalik/`. Aynı anda kaydedilen oran kıyası: [PIYASA.md](PIYASA.md).

**Maç önü veri kanıtı:** ESPN ilk 11 1 maç; Premier League FPL durum bilgisi 0 maç. Ham gözlemler `mac_onu.jsonl` dosyalarında; tahmin başarısı sayımına dahil değil.

Kayıtlı maç: 300, sonucu doğrulanan: 34, sonuç bekleyen ya da ESPN'de bulunamayan: 266. Seçim: 242.
İlk yarı skoru doğrulanan: 34/34 (İY, İY/MS ve yarı seçimleri yalnız bunlarda sonuçlanır).
Çalışma: 19; Nesine erişilemeyen: 0; ESPN günü okunamayan: 0.

> **Örneklem küçük (34 maç).** Aşağıdaki farklar şanstan ayırt edilemeyebilir; yorum için en az ~300 sonuçlanmış maç bekle. İsabetin yanındaki ± 95% aralıktır.

## Pazar bazında isabet ve kalibrasyon

İlk kayıtlar kullanılır. Pro Engine tahminleri bu deftere kaydedilmez. Yarı Motoru, Kapanış Motoru’nun skor dağılımını kullanır. Son iki sütun yalnızca her iki tarafta da fiyat veya tahmin bulunan aynı maçları karşılaştırır. Brier ve log-loss için düşük değer daha iyidir.

| Motor | Pazar | Maç | İsabet | Brier | Log-loss | Ortak maç | Ortak log-loss (motor / piyasa) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Kapanış | MS (1X2) | 34 | %47.1 ±16.8 | 0.600 | 1.000 | 34 | 1.000 / 1.003 |
| Kapanış | 1.5 Alt/Üst | 34 | %88.2 ±10.8 | 0.194 | 0.337 | - | - |
| Kapanış | 2.5 Alt/Üst | 34 | %70.6 ±15.3 | 0.424 | 0.611 | 34 | 0.611 / 0.602 |
| Kapanış | 3.5 Alt/Üst | 34 | %58.8 ±16.5 | 0.533 | 0.729 | - | - |
| Kapanış | KG | 34 | %58.8 ±16.5 | 0.463 | 0.654 | - | - |
| Kapanış | Ev 1.5 Üst | 34 | %73.5 ±14.8 | 0.386 | 0.573 | - | - |
| Kapanış | Dep 1.5 Üst | 34 | %61.8 ±16.3 | 0.504 | 0.699 | - | - |
| Yarı | İY (1X2) | 34 | %50.0 ±16.8 | 0.593 | 0.975 | - | - |
| Yarı | İY/MS | 34 | %44.1 ±16.7 | 0.752 | 1.739 | - | - |
| Yarı | İY 1.5 Üst | 34 | %50.0 ±16.8 | 0.535 | 0.729 | - | - |
| Yarı | 2Y 1.5 Üst | 34 | %52.9 ±16.8 | 0.493 | 0.687 | - | - |
| Yarı | İki Yarıda KG | 34 | %85.3 ±11.9 | 0.264 | 0.459 | - | - |

### Kalibrasyon: MS (her seçim ayrı) (ortalama sapma %3.6)

| Band | n | Tahmin | Gerçekleşen |
| --- | ---: | ---: | ---: |
| %0-10 | 1 | %9.9 | %0.0 |
| %10-20 | 15 | %16.0 | %13.3 |
| %20-30 | 42 | %25.0 | %23.8 |
| %30-40 | 14 | %34.0 | %42.9 |
| %40-50 | 12 | %45.2 | %50.0 |
| %50-60 | 8 | %53.1 | %50.0 |
| %60-70 | 7 | %62.3 | %57.1 |
| %70-80 | 3 | %74.2 | %66.7 |

### Kalibrasyon: 2.5 Üst (ortalama sapma %16.0)

| Band | n | Tahmin | Gerçekleşen |
| --- | ---: | ---: | ---: |
| %40-50 | 5 | %47.0 | %20.0 |
| %50-60 | 12 | %54.3 | %66.7 |
| %60-70 | 11 | %64.4 | %54.5 |
| %70-80 | 5 | %73.4 | %100.0 |
| %80-90 | 1 | %81.3 | %100.0 |

### Kalibrasyon: KG Var (ortalama sapma %8.3)

| Band | n | Tahmin | Gerçekleşen |
| --- | ---: | ---: | ---: |
| %40-50 | 2 | %45.3 | %100.0 |
| %50-60 | 15 | %56.0 | %60.0 |
| %60-70 | 15 | %63.7 | %60.0 |
| %70-80 | 2 | %71.5 | %100.0 |

## Seçimler: CLV ve sanal kâr/zarar (sabit 1 birim)

CLV: alınan oran × kapanış adil olasılığı − 1 (pozitif = kapanıştan iyi fiyat alındı). Uzun vadede kârı en iyi öngören ölçü budur; kâr/zarar çok daha gürültülüdür.

| Tür | Seçim | Sonuçlanan | Tutan | Ort. oran | Kâr (birim) | ROI | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 3 | 0 | 0 | - | +0.00 | - | −%29.50 (n 1) |
| Maç başına en güvenli tercih (Pas, oynanmaz) | 236 | 32 | 17 | 1.80 | -6.12 | −%19.1 ±26.9 | −%18.20 ±0.67 (n 135) |
| Motor değerli seçimi (≥ %3 avantaj) | 3 | 0 | 0 | - | +0.00 | - | −%29.50 (n 1) |

### 1,80 dahil, 5,00 hariç seçimler

Aynı seçim farklı türlerde yer alabilir. Satırlar toplanmaz. İsabet ve ROI yalnız sonuçlanan seçimleri, CLV ise sonraki fiyatı bulunan seçimleri kapsar. Az sayıda seçimden kalıcı avantaj çıkarılamaz.

| Tür | Sonuçlanan | İsabet | ROI | CLV sayısı | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 0 | - | - | 1 | −%29.50 |
| Maç başına en güvenli tercih (Pas, oynanmaz) | 1 | %0.0 | −%100.0 | 13 | −%21.19 |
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
