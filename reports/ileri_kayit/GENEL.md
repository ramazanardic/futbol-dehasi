# İleriye dönük kayıt: tüm dönem

Maçlar başlamadan önce kaydedilen tahminlerin gerçek sonuçlarla karşılaştırması. Kaynak: `data/ileri_kayit/`, üreten: `scripts/ileri_kayit.py` (`ileri-kayit` iş akışı). Haftalık dosyalar: `haftalik/`. Aynı anda kaydedilen oran kıyası: [PIYASA.md](PIYASA.md). Pazar pazar kör test: [KOR_PAZAR.md](KOR_PAZAR.md).

**Maç önü veri kanıtı:** ESPN ilk 11 19 maç (mevki bilgisi kullanılabilir 14 maç); Premier League FPL durum bilgisi 0 maç. Ham gözlemler `mac_onu.jsonl` dosyalarında; tahmin başarısı sayımına dahil değil.

Pro Motoru maç öncesi 1X2 kaydı: 103. Sonuçlanan ortak maç: 0. 

Kayıtlı maç: 389, sonucu doğrulanan: 40, sonuç bekleyen ya da ESPN'de bulunamayan: 349. Seçim: 344.
İlk yarı skoru doğrulanan: 40/40 (İY, İY/MS ve yarı seçimleri yalnız bunlarda sonuçlanır).
Çalışma: 27; Nesine erişilemeyen: 0; ESPN günü okunamayan: 0.

> **Örneklem küçük (40 maç).** Aşağıdaki farklar şanstan ayırt edilemeyebilir; yorum için en az ~300 sonuçlanmış maç bekle. İsabetin yanındaki ± 95% aralıktır.

## Pazar bazında isabet ve kalibrasyon

İlk kayıtlar kullanılır. Yarı Motoru, Kapanış Motoru’nun skor dağılımını kullanır. Son iki sütun yalnızca her iki tarafta da fiyat veya tahmin bulunan aynı maçları karşılaştırır. Brier ve log-loss için düşük değer daha iyidir.

| Motor | Pazar | Maç | İsabet | Brier | Log-loss | Ortak maç | Ortak log-loss (motor / piyasa) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Kapanış | MS (1X2) | 40 | %50.0 ±15.5 | 0.587 | 0.983 | 40 | 0.983 / 0.986 |
| Kapanış | 1.5 Alt/Üst | 40 | %82.5 ±11.8 | 0.259 | 0.413 | - | - |
| Kapanış | 2.5 Alt/Üst | 40 | %70.0 ±14.2 | 0.432 | 0.620 | - | - |
| Kapanış | 3.5 Alt/Üst | 40 | %62.5 ±15.0 | 0.508 | 0.703 | - | - |
| Kapanış | KG | 40 | %57.5 ±15.3 | 0.468 | 0.659 | - | - |
| Kapanış | Ev 1.5 Üst | 40 | %75.0 ±13.4 | 0.394 | 0.584 | - | - |
| Kapanış | Dep 1.5 Üst | 40 | %60.0 ±15.2 | 0.488 | 0.682 | - | - |
| Yarı | İY (1X2) | 40 | %45.0 ±15.4 | 0.609 | 0.999 | - | - |
| Yarı | İY/MS | 40 | %45.0 ±15.4 | 0.758 | 1.800 | - | - |
| Yarı | İY 1.5 Üst | 40 | %55.0 ±15.4 | 0.511 | 0.705 | - | - |
| Yarı | 2Y 1.5 Üst | 40 | %55.0 ±15.4 | 0.492 | 0.686 | - | - |
| Yarı | İki Yarıda KG | 40 | %87.5 ±10.2 | 0.225 | 0.399 | - | - |
| Yarı | 5.5 Alt/Üst | 1 | %100.0 ±0.0 | 0.003 | 0.042 | - | - |
| Yarı | 6.5 Alt/Üst | 1 | %100.0 ±0.0 | 0.000 | 0.014 | - | - |
| Yarı | İY skoru | 1 | %0.0 ±0.0 | 0.836 | 1.731 | - | - |
| Yarı | 2Y skoru | 1 | %100.0 ±0.0 | 0.669 | 1.433 | - | - |

### Kalibrasyon: MS (her seçim ayrı) (ortalama sapma %5.7)

| Band | n | Tahmin | Gerçekleşen |
| --- | ---: | ---: | ---: |
| %0-10 | 1 | %9.9 | %0.0 |
| %10-20 | 15 | %16.0 | %13.3 |
| %20-30 | 53 | %25.2 | %20.8 |
| %30-40 | 16 | %34.1 | %43.8 |
| %40-50 | 16 | %45.9 | %56.2 |
| %50-60 | 9 | %53.3 | %55.6 |
| %60-70 | 7 | %62.3 | %57.1 |
| %70-80 | 3 | %74.2 | %66.7 |

### Kalibrasyon: 2.5 Üst (ortalama sapma %13.5)

| Band | n | Tahmin | Gerçekleşen |
| --- | ---: | ---: | ---: |
| %40-50 | 8 | %46.8 | %25.0 |
| %50-60 | 14 | %54.2 | %64.3 |
| %60-70 | 12 | %64.4 | %58.3 |
| %70-80 | 5 | %73.4 | %100.0 |
| %80-90 | 1 | %81.3 | %100.0 |

### Kalibrasyon: KG Var (ortalama sapma %4.9)

| Band | n | Tahmin | Gerçekleşen |
| --- | ---: | ---: | ---: |
| %40-50 | 2 | %45.3 | %100.0 |
| %50-60 | 20 | %55.4 | %55.0 |
| %60-70 | 16 | %63.8 | %62.5 |
| %70-80 | 2 | %71.5 | %100.0 |

## Seçimler: CLV ve sanal kâr/zarar (sabit 1 birim)

CLV: alınan oran × kapanış adil olasılığı − 1 (pozitif = kapanıştan iyi fiyat alındı). Uzun vadede kârı en iyi öngören ölçü budur; kâr/zarar çok daha gürültülüdür.

| Tür | Seçim | Sonuçlanan | Tutan | Ort. oran | Kâr (birim) | ROI | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 3 | 0 | 0 | - | +0.00 | - | −%29.50 (n 1) |
| Maç başına en güvenli tercih (Pas, oynanmaz) | 338 | 37 | 21 | 1.78 | -4.62 | −%12.5 ±25.1 | −%18.18 ±0.50 (n 272) |
| Motor değerli seçimi (≥ %3 avantaj) | 3 | 0 | 0 | - | +0.00 | - | −%29.50 (n 1) |

### 1,80 dahil, 5,00 hariç seçimler

Aynı seçim farklı türlerde yer alabilir. Satırlar toplanmaz. İsabet ve ROI yalnız sonuçlanan seçimleri, CLV ise sonraki fiyatı bulunan seçimleri kapsar. Az sayıda seçimden kalıcı avantaj çıkarılamaz.

| Tür | Sonuçlanan | İsabet | ROI | CLV sayısı | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 0 | - | - | 1 | −%29.50 |
| Maç başına en güvenli tercih (Pas, oynanmaz) | 1 | %0.0 | −%100.0 | 47 | −%19.51 |
| Motor değerli seçimi (≥ %3 avantaj) | 0 | - | - | 1 | −%29.50 |

> Sonuçlanan seçim 200'den az olan türlerde ROI tamamen şansa açık; ± aralığı sıfırı içeriyorsa kâr da zarar da kanıt değildir.

## İlk 11 güncellemesi

Geç veya zamanı doğrulanamayan 18 maç ölçüm dışında. Maç öncesi ilk 11 kaydı olan maç: 38; eksik etkisi uygulanan (fiyat ilk 11'den önce alınmış ve düzenli oyuncu eksiği var): 2. Fark: güncel tahminin log-loss'u − ilk tahminin (negatif = güncelleme iyileştirdi). Üreten: `scripts/ilk11_guncelle.py`.

| Pazar | Maç | Log-loss farkı |
| --- | ---: | ---: |
| MS (1X2) | 2 | +0.0049 ±0.0118 |
| 2.5 Alt/Üst | 2 | +0.0012 ±0.0095 |
| KG | 2 | -0.0030 ±0.0001 |
| İY (1X2) | 2 | +0.0024 ±0.0043 |
