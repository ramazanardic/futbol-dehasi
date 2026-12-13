# İleriye dönük kayıt: tüm dönem

Maçlar başlamadan önce kaydedilen tahminlerin gerçek sonuçlarla karşılaştırması. Kaynak: `data/ileri_kayit/`, üreten: `scripts/ileri_kayit.py` (`ileri-kayit` iş akışı). Haftalık dosyalar: `haftalik/`. Aynı anda kaydedilen oran kıyası: [PIYASA.md](PIYASA.md). Pazar pazar kör test: [KOR_PAZAR.md](KOR_PAZAR.md).

**Maç önü veri kanıtı:** ESPN ilk 11 185 maç (mevki bilgisi kullanılabilir 145 maç); Premier League FPL durum bilgisi 9 maç. Ham gözlemler `mac_onu.jsonl` dosyalarında; tahmin başarısı sayımına dahil değil.

Pro Motoru maç öncesi 1X2 kaydı: 157. Sonuçlanan ortak maç: 127. Ortak maçlarda log-loss (Pro / Kapanış): 0.9966 / 0.9680.

**Pro ek lig deneyi:** 3 zaman damgalı kayıt (ARG: 1, USA: 2). Yalnız önceki skorlar; ana performansa ve seçimlere dahil değildir. Ham kayıt: `pro_golge.jsonl`.

[Günlük karneler](gunluk/) · [Haftalık karneler](haftalik/) · [Aylık karneler](aylik/) · [Motor ve oran paneli](PANEL.md)

Kayıtlı maç: 619, sonucu doğrulanan: 226, sonuç bekleyen ya da ESPN'de bulunamayan: 393. Seçim: 518.
İlk yarı skoru doğrulanan: 226/226 (İY, İY/MS ve yarı seçimleri yalnız bunlarda sonuçlanır).
Çalışma: 64; Nesine erişilemeyen: 0; ESPN günü okunamayan: 0.
Son sonuç turu (2026-12-13T19:36:29+00:00): 366 arandı, 9 eklendi; 357 bitmiş ESPN maçına eşleşmedi, 0 skor teyidi yok, 0 özet erişim hatası.

> **Örneklem küçük (226 maç).** Aşağıdaki farklar şanstan ayırt edilemeyebilir; yorum için en az ~300 sonuçlanmış maç bekle. İsabetin yanındaki ± 95% aralıktır.

## Pazar bazında isabet ve kalibrasyon

İlk kayıtlar kullanılır. Yarı Motoru, Kapanış Motoru’nun skor dağılımını kullanır. Son iki sütun yalnızca her iki tarafta da fiyat veya tahmin bulunan aynı maçları karşılaştırır. Brier ve log-loss için düşük değer daha iyidir.

| Motor | Pazar | Maç | İsabet | Brier | Log-loss | Ortak maç | Ortak log-loss (motor / piyasa) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Kapanış | MS (1X2) | 226 | %54.9 ±6.5 | 0.563 | 0.947 | 226 | 0.947 / 0.945 |
| Kapanış | 1.5 Alt/Üst | 172 | %79.1 ±6.1 | 0.314 | 0.485 | - | - |
| Kapanış | 2.5 Alt/Üst | 172 | %59.3 ±7.3 | 0.465 | 0.657 | 130 | 0.671 / 0.678 |
| Kapanış | 3.5 Alt/Üst | 172 | %65.1 ±7.1 | 0.454 | 0.646 | - | - |
| Kapanış | KG | 172 | %55.8 ±7.4 | 0.482 | 0.674 | - | - |
| Kapanış | Ev 1.5 Üst | 172 | %61.6 ±7.3 | 0.456 | 0.648 | - | - |
| Kapanış | Dep 1.5 Üst | 172 | %66.3 ±7.1 | 0.426 | 0.614 | - | - |
| Yarı | İY (1X2) | 226 | %42.9 ±6.5 | 0.635 | 1.049 | - | - |
| Yarı | 2Y (1X2) | 113 | %54.0 ±9.2 | 0.558 | 0.936 | - | - |
| Yarı | İY/MS | 226 | %35.8 ±6.3 | 0.777 | 1.793 | - | - |
| Yarı | İY 1.5 Üst | 172 | %61.0 ±7.3 | 0.464 | 0.656 | - | - |
| Yarı | 2Y 1.5 Üst | 172 | %55.2 ±7.4 | 0.489 | 0.683 | - | - |
| Yarı | İki Yarıda KG | 172 | %89.5 ±4.6 | 0.187 | 0.338 | - | - |
| Yarı | 5.5 Alt/Üst | 133 | %89.5 ±5.2 | 0.178 | 0.310 | - | - |
| Yarı | 6.5 Alt/Üst | 133 | %98.5 ±2.1 | 0.029 | 0.073 | - | - |
| Yarı | İY skoru | 133 | %24.8 ±7.3 | 0.836 | 2.062 | - | - |
| Yarı | 2Y skoru | 133 | %23.3 ±7.2 | 0.866 | 2.262 | - | - |

### Kalibrasyon: MS (her seçim ayrı) (ortalama sapma %4.4)

| Band | n | Tahmin | Gerçekleşen |
| --- | ---: | ---: | ---: |
| %0-10 | 24 | %7.1 | %0.0 |
| %10-20 | 104 | %16.3 | %16.3 |
| %20-30 | 255 | %25.0 | %22.4 |
| %30-40 | 105 | %34.5 | %40.0 |
| %40-50 | 68 | %45.6 | %41.2 |
| %50-60 | 60 | %55.0 | %61.7 |
| %60-70 | 39 | %64.4 | %74.4 |
| %70-80 | 14 | %74.8 | %50.0 |
| %80-90 | 9 | %85.6 | %100.0 |

### Kalibrasyon: 2.5 Üst (ortalama sapma %3.1)

| Band | n | Tahmin | Gerçekleşen |
| --- | ---: | ---: | ---: |
| %30-40 | 3 | %38.1 | %33.3 |
| %40-50 | 40 | %46.8 | %42.5 |
| %50-60 | 80 | %54.5 | %52.5 |
| %60-70 | 38 | %65.4 | %65.8 |
| %70-80 | 9 | %73.6 | %88.9 |
| %80-90 | 2 | %80.9 | %100.0 |

### Kalibrasyon: KG Var (ortalama sapma %2.5)

| Band | n | Tahmin | Gerçekleşen |
| --- | ---: | ---: | ---: |
| %40-50 | 18 | %46.0 | %50.0 |
| %50-60 | 113 | %55.3 | %53.1 |
| %60-70 | 38 | %63.8 | %63.2 |
| %70-80 | 3 | %72.2 | %100.0 |

## Seçimler: CLV ve sanal kâr/zarar (sabit 1 birim)

CLV: alınan oran × kapanış adil olasılığı − 1 (pozitif = kapanıştan iyi fiyat alındı). Uzun vadede kârı en iyi öngören ölçü budur; kâr/zarar çok daha gürültülüdür.

| Tür | Seçim | Sonuçlanan | Tutan | Ort. oran | Kâr (birim) | ROI | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 3 | 0 | 0 | - | +0.00 | - | −%29.50 (n 1) |
| Maç başına en güvenli tercih (Pas, oynanmaz) | 512 | 224 | 125 | 1.68 | -27.92 | −%12.5 ±11.0 | −%18.26 ±0.46 (n 437) |
| Motor değerli seçimi (≥ %3 avantaj) | 3 | 0 | 0 | - | +0.00 | - | −%29.50 (n 1) |

### 1,80 dahil, 5,00 hariç seçimler

Aynı seçim farklı türlerde yer alabilir. Satırlar toplanmaz. İsabet ve ROI yalnız sonuçlanan seçimleri, CLV ise sonraki fiyatı bulunan seçimleri kapsar. Az sayıda seçimden kalıcı avantaj çıkarılamaz.

| Tür | Sonuçlanan | İsabet | ROI | CLV sayısı | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 0 | - | - | 1 | −%29.50 |
| Maç başına en güvenli tercih (Pas, oynanmaz) | 19 | %31.6 | −%1.1 | 68 | −%20.01 |
| Motor değerli seçimi (≥ %3 avantaj) | 0 | - | - | 1 | −%29.50 |

> Sonuçlanan seçim 200'den az olan türlerde ROI tamamen şansa açık; ± aralığı sıfırı içeriyorsa kâr da zarar da kanıt değildir.

## İlk 11 güncellemesi

Geç veya zamanı doğrulanamayan 18 maç ölçüm dışında. Maç öncesi ilk 11 kaydı olan maç: 213; eksik etkisi uygulanan (fiyat ilk 11'den önce alınmış ve düzenli oyuncu eksiği var): 6. Fark: güncel tahminin log-loss'u − ilk tahminin (negatif = güncelleme iyileştirdi). Üreten: `scripts/ilk11_guncelle.py`.

| Pazar | Maç | Log-loss farkı |
| --- | ---: | ---: |
| MS (1X2) | 6 | +0.0017 ±0.0198 |
| 2.5 Alt/Üst | 2 | +0.0012 ±0.0095 |
| KG | 2 | -0.0030 ±0.0001 |
| İY (1X2) | 6 | -0.0038 ±0.0115 |
