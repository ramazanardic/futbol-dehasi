# İleriye dönük kayıt: tüm dönem

Maçlar başlamadan önce kaydedilen tahminlerin gerçek sonuçlarla karşılaştırması. Kaynak: `data/ileri_kayit/`, üreten: `scripts/ileri_kayit.py` (`ileri-kayit` iş akışı). Haftalık dosyalar: `haftalik/`. Aynı anda kaydedilen oran kıyası: [PIYASA.md](PIYASA.md). Pazar pazar kör test: [KOR_PAZAR.md](KOR_PAZAR.md).

**Maç önü veri kanıtı:** ESPN ilk 11 98 maç (mevki bilgisi kullanılabilir 73 maç); Premier League FPL durum bilgisi 4 maç. Ham gözlemler `mac_onu.jsonl` dosyalarında; tahmin başarısı sayımına dahil değil.

Pro Motoru maç öncesi 1X2 kaydı: 103. Sonuçlanan ortak maç: 70. Ortak maçlarda log-loss (Pro / Kapanış): 1.0188 / 0.9589.

Kayıtlı maç: 408, sonucu doğrulanan: 118, sonuç bekleyen ya da ESPN'de bulunamayan: 290. Seçim: 364.
İlk yarı skoru doğrulanan: 118/118 (İY, İY/MS ve yarı seçimleri yalnız bunlarda sonuçlanır).
Çalışma: 34; Nesine erişilemeyen: 0; ESPN günü okunamayan: 0.
Son sonuç turu (2026-12-12T19:19:14+00:00): 240 arandı, 7 eklendi; 233 bitmiş ESPN maçına eşleşmedi, 0 skor teyidi yok, 0 özet erişim hatası.

> **Örneklem küçük (118 maç).** Aşağıdaki farklar şanstan ayırt edilemeyebilir; yorum için en az ~300 sonuçlanmış maç bekle. İsabetin yanındaki ± 95% aralıktır.

## Pazar bazında isabet ve kalibrasyon

İlk kayıtlar kullanılır. Yarı Motoru, Kapanış Motoru’nun skor dağılımını kullanır. Son iki sütun yalnızca her iki tarafta da fiyat veya tahmin bulunan aynı maçları karşılaştırır. Brier ve log-loss için düşük değer daha iyidir.

| Motor | Pazar | Maç | İsabet | Brier | Log-loss | Ortak maç | Ortak log-loss (motor / piyasa) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Kapanış | MS (1X2) | 118 | %54.2 ±9.0 | 0.571 | 0.961 | 118 | 0.961 / 0.965 |
| Kapanış | 1.5 Alt/Üst | 117 | %78.6 ±7.4 | 0.320 | 0.492 | - | - |
| Kapanış | 2.5 Alt/Üst | 117 | %59.0 ±8.9 | 0.479 | 0.671 | 76 | 0.699 / 0.708 |
| Kapanış | 3.5 Alt/Üst | 117 | %65.0 ±8.6 | 0.471 | 0.663 | - | - |
| Kapanış | KG | 117 | %54.7 ±9.0 | 0.485 | 0.677 | - | - |
| Kapanış | Ev 1.5 Üst | 117 | %61.5 ±8.8 | 0.464 | 0.656 | - | - |
| Kapanış | Dep 1.5 Üst | 117 | %65.8 ±8.6 | 0.435 | 0.624 | - | - |
| Yarı | İY (1X2) | 118 | %44.1 ±9.0 | 0.627 | 1.034 | - | - |
| Yarı | 2Y (1X2) | 5 | %40.0 ±42.9 | 0.650 | 1.047 | - | - |
| Yarı | İY/MS | 118 | %36.4 ±8.7 | 0.777 | 1.819 | - | - |
| Yarı | İY 1.5 Üst | 117 | %59.8 ±8.9 | 0.478 | 0.671 | - | - |
| Yarı | 2Y 1.5 Üst | 117 | %52.1 ±9.1 | 0.494 | 0.687 | - | - |
| Yarı | İki Yarıda KG | 117 | %90.6 ±5.3 | 0.173 | 0.321 | - | - |
| Yarı | 5.5 Alt/Üst | 78 | %89.7 ±6.7 | 0.185 | 0.333 | - | - |
| Yarı | 6.5 Alt/Üst | 78 | %98.7 ±2.5 | 0.026 | 0.074 | - | - |
| Yarı | İY skoru | 78 | %28.2 ±10.0 | 0.842 | 2.107 | - | - |
| Yarı | 2Y skoru | 78 | %26.9 ±9.8 | 0.860 | 2.264 | - | - |

### Kalibrasyon: MS (her seçim ayrı) (ortalama sapma %4.4)

| Band | n | Tahmin | Gerçekleşen |
| --- | ---: | ---: | ---: |
| %0-10 | 5 | %8.1 | %0.0 |
| %10-20 | 52 | %16.4 | %13.5 |
| %20-30 | 142 | %25.2 | %21.8 |
| %30-40 | 57 | %34.5 | %40.4 |
| %40-50 | 39 | %45.7 | %46.2 |
| %50-60 | 29 | %54.4 | %62.1 |
| %60-70 | 22 | %64.1 | %72.7 |
| %70-80 | 7 | %73.5 | %57.1 |
| %80-90 | 1 | %86.2 | %100.0 |

### Kalibrasyon: 2.5 Üst (ortalama sapma %7.0)

| Band | n | Tahmin | Gerçekleşen |
| --- | ---: | ---: | ---: |
| %30-40 | 1 | %36.0 | %0.0 |
| %40-50 | 26 | %46.9 | %38.5 |
| %50-60 | 55 | %54.7 | %54.5 |
| %60-70 | 27 | %64.7 | %51.9 |
| %70-80 | 7 | %72.8 | %100.0 |
| %80-90 | 1 | %81.3 | %100.0 |

### Kalibrasyon: KG Var (ortalama sapma %4.2)

| Band | n | Tahmin | Gerçekleşen |
| --- | ---: | ---: | ---: |
| %40-50 | 9 | %46.7 | %66.7 |
| %50-60 | 78 | %55.5 | %52.6 |
| %60-70 | 28 | %63.4 | %64.3 |
| %70-80 | 2 | %71.5 | %100.0 |

## Seçimler: CLV ve sanal kâr/zarar (sabit 1 birim)

CLV: alınan oran × kapanış adil olasılığı − 1 (pozitif = kapanıştan iyi fiyat alındı). Uzun vadede kârı en iyi öngören ölçü budur; kâr/zarar çok daha gürültülüdür.

| Tür | Seçim | Sonuçlanan | Tutan | Ort. oran | Kâr (birim) | ROI | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 3 | 0 | 0 | - | +0.00 | - | −%29.50 (n 1) |
| Maç başına en güvenli tercih (Pas, oynanmaz) | 358 | 131 | 71 | 1.62 | -22.23 | −%17.0 ±13.4 | −%18.43 ±0.54 (n 282) |
| Motor değerli seçimi (≥ %3 avantaj) | 3 | 0 | 0 | - | +0.00 | - | −%29.50 (n 1) |

### 1,80 dahil, 5,00 hariç seçimler

Aynı seçim farklı türlerde yer alabilir. Satırlar toplanmaz. İsabet ve ROI yalnız sonuçlanan seçimleri, CLV ise sonraki fiyatı bulunan seçimleri kapsar. Az sayıda seçimden kalıcı avantaj çıkarılamaz.

| Tür | Sonuçlanan | İsabet | ROI | CLV sayısı | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 0 | - | - | 1 | −%29.50 |
| Maç başına en güvenli tercih (Pas, oynanmaz) | 7 | %28.6 | −%28.6 | 48 | −%19.12 |
| Motor değerli seçimi (≥ %3 avantaj) | 0 | - | - | 1 | −%29.50 |

> Sonuçlanan seçim 200'den az olan türlerde ROI tamamen şansa açık; ± aralığı sıfırı içeriyorsa kâr da zarar da kanıt değildir.

## İlk 11 güncellemesi

Geç veya zamanı doğrulanamayan 18 maç ölçüm dışında. Maç öncesi ilk 11 kaydı olan maç: 119; eksik etkisi uygulanan (fiyat ilk 11'den önce alınmış ve düzenli oyuncu eksiği var): 3. Fark: güncel tahminin log-loss'u − ilk tahminin (negatif = güncelleme iyileştirdi). Üreten: `scripts/ilk11_guncelle.py`.

| Pazar | Maç | Log-loss farkı |
| --- | ---: | ---: |
| MS (1X2) | 2 | +0.0049 ±0.0118 |
| 2.5 Alt/Üst | 2 | +0.0012 ±0.0095 |
| KG | 2 | -0.0030 ±0.0001 |
| İY (1X2) | 2 | +0.0024 ±0.0043 |
