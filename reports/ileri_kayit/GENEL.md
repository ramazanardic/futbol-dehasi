# İleriye dönük kayıt: tüm dönem

Maçlar başlamadan önce kaydedilen tahminlerin gerçek sonuçlarla karşılaştırması. Kaynak: `data/ileri_kayit/`, üreten: `scripts/ileri_kayit.py` (`ileri-kayit` iş akışı). Haftalık dosyalar: `haftalik/`. Aynı anda kaydedilen oran kıyası: [PIYASA.md](PIYASA.md). Pazar pazar kör test: [KOR_PAZAR.md](KOR_PAZAR.md).

**Maç önü veri kanıtı:** ESPN ilk 11 188 maç (mevki bilgisi kullanılabilir 147 maç); Premier League FPL durum bilgisi 9 maç. Ham gözlemler `mac_onu.jsonl` dosyalarında; tahmin başarısı sayımına dahil değil.

Pro Motoru maç öncesi 1X2 kaydı: 169. Sonuçlanan ortak maç: 161. Ortak maçlarda log-loss (Pro / Kapanış): 0.9797 / 0.9532.

**Pro ek lig deneyi:** 3 zaman damgalı kayıt (ARG: 1, USA: 2). Yalnız önceki skorlar; ana performansa ve seçimlere dahil değildir. Ham kayıt: `pro_golge.jsonl`.

[Günlük karneler](gunluk/) · [Haftalık karneler](haftalik/) · [Aylık karneler](aylik/) · [Motor ve oran paneli](PANEL.md)

Kayıtlı maç: 711, sonucu doğrulanan: 626, sonuç bekleyen ya da doğrulanamayan: 85. Seçim: 635.
LiveScore üzerinden doğrulanan sonuç: 353.
İki kaynak bağlantısıyla elle doğrulanan sonuç: 12.
İlk yarı skoru doğrulanan: 626/626 (İY, İY/MS ve yarı seçimleri yalnız bunlarda sonuçlanır).
Çalışma: 121; Nesine erişilemeyen: 0; ESPN günü okunamayan: 0.
Son sonuç turu (2026-12-15T19:55:44+00:00): 74 arandı, 8 eklendi; 66 bitmiş ESPN maçına eşleşmedi, 0 skor teyidi yok, 0 özet erişim hatası.

## Pazar bazında isabet ve kalibrasyon

İlk kayıtlar kullanılır. Yarı Motoru, Kapanış Motoru’nun skor dağılımını kullanır. Son iki sütun yalnızca her iki tarafta da fiyat veya tahmin bulunan aynı maçları karşılaştırır. Brier ve log-loss için düşük değer daha iyidir.

| Motor | Pazar | Maç | İsabet | Brier | Log-loss | Ortak maç | Ortak log-loss (motor / piyasa) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Kapanış | MS (1X2) | 626 | %54.8 ±3.9 | 0.564 | 0.950 | 626 | 0.950 / 0.945 |
| Kapanış | 1.5 Alt/Üst | 484 | %77.3 ±3.7 | 0.346 | 0.530 | - | - |
| Kapanış | 2.5 Alt/Üst | 484 | %59.3 ±4.4 | 0.473 | 0.665 | 395 | 0.665 / 0.669 |
| Kapanış | 3.5 Alt/Üst | 484 | %66.7 ±4.2 | 0.427 | 0.617 | - | - |
| Kapanış | KG | 484 | %53.7 ±4.4 | 0.496 | 0.689 | - | - |
| Kapanış | Ev 1.5 Üst | 484 | %65.7 ±4.2 | 0.434 | 0.625 | - | - |
| Kapanış | Dep 1.5 Üst | 484 | %68.0 ±4.2 | 0.419 | 0.607 | - | - |
| Yarı | İY (1X2) | 626 | %46.8 ±3.9 | 0.620 | 1.024 | - | - |
| Yarı | 2Y (1X2) | 415 | %49.2 ±4.8 | 0.604 | 1.003 | - | - |
| Yarı | İY/MS | 626 | %34.3 ±3.7 | 0.784 | 1.818 | - | - |
| Yarı | İY 1.5 Üst | 484 | %64.0 ±4.3 | 0.452 | 0.644 | - | - |
| Yarı | 2Y 1.5 Üst | 484 | %55.8 ±4.4 | 0.490 | 0.683 | - | - |
| Yarı | İki Yarıda KG | 484 | %94.0 ±2.1 | 0.112 | 0.226 | - | - |
| Yarı | 5.5 Alt/Üst | 401 | %93.3 ±2.5 | 0.121 | 0.231 | - | - |
| Yarı | 6.5 Alt/Üst | 401 | %98.5 ±1.2 | 0.029 | 0.076 | - | - |
| Yarı | İY skoru | 401 | %29.2 ±4.4 | 0.817 | 1.981 | - | - |
| Yarı | 2Y skoru | 401 | %22.2 ±4.1 | 0.866 | 2.248 | - | - |

### Kalibrasyon: MS (her seçim ayrı) (ortalama sapma %1.3)

| Band | n | Tahmin | Gerçekleşen |
| --- | ---: | ---: | ---: |
| %0-10 | 69 | %6.9 | %1.4 |
| %10-20 | 275 | %16.0 | %15.3 |
| %20-30 | 697 | %25.2 | %24.2 |
| %30-40 | 309 | %34.4 | %34.6 |
| %40-50 | 208 | %44.9 | %45.7 |
| %50-60 | 149 | %54.8 | %58.4 |
| %60-70 | 93 | %64.2 | %67.7 |
| %70-80 | 54 | %74.8 | %75.9 |
| %80-90 | 22 | %84.3 | %86.4 |
| %90-100 | 2 | %91.5 | %100.0 |

### Kalibrasyon: 2.5 Üst (ortalama sapma %3.4)

| Band | n | Tahmin | Gerçekleşen |
| --- | ---: | ---: | ---: |
| %20-30 | 2 | %29.3 | %0.0 |
| %30-40 | 21 | %36.4 | %33.3 |
| %40-50 | 112 | %46.3 | %41.1 |
| %50-60 | 208 | %54.5 | %52.4 |
| %60-70 | 108 | %64.4 | %67.6 |
| %70-80 | 30 | %73.7 | %70.0 |
| %80-90 | 3 | %81.0 | %66.7 |

### Kalibrasyon: KG Var (ortalama sapma %3.2)

| Band | n | Tahmin | Gerçekleşen |
| --- | ---: | ---: | ---: |
| %30-40 | 12 | %37.4 | %50.0 |
| %40-50 | 74 | %46.5 | %50.0 |
| %50-60 | 295 | %55.1 | %51.9 |
| %60-70 | 96 | %63.3 | %62.5 |
| %70-80 | 7 | %72.7 | %57.1 |

## Seçimler: CLV ve sanal kâr/zarar (sabit 1 birim)

CLV: alınan oran × kapanış adil olasılığı − 1 (pozitif = kapanıştan iyi fiyat alındı). Uzun vadede kârı en iyi öngören ölçü budur; kâr/zarar çok daha gürültülüdür.

| Tür | Seçim | Sonuçlanan | Tutan | Ort. oran | Kâr (birim) | ROI | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 3 | 3 | 1 | 2.34 | -0.95 | −%31.7 ±133.9 | −%29.50 (n 1) |
| Maç başına en güvenli tercih (Pas, oynanmaz) | 628 | 553 | 282 | 1.73 | -113.62 | −%20.5 ±7.0 | −%18.27 ±0.52 (n 547) |
| Motor değerli seçimi (≥ %3 avantaj) | 3 | 3 | 1 | 2.34 | -0.95 | −%31.7 ±133.9 | −%29.50 (n 1) |
| Anlık Nesine gecikme uyarısı (taze borsa fiyatına göre ≥ %4) | 1 | 0 | 0 | - | +0.00 | - | - (n 0) |

### 1,80 dahil, 5,00 hariç seçimler

Aynı seçim farklı türlerde yer alabilir. Satırlar toplanmaz. İsabet ve ROI yalnız sonuçlanan seçimleri, CLV ise sonraki fiyatı bulunan seçimleri kapsar. Az sayıda seçimden kalıcı avantaj çıkarılamaz.

| Tür | Sonuçlanan | İsabet | ROI | CLV sayısı | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 3 | %33.3 | −%31.7 | 1 | −%29.50 |
| Maç başına en güvenli tercih (Pas, oynanmaz) | 81 | %23.5 | −%41.6 | 93 | −%20.45 |
| Motor değerli seçimi (≥ %3 avantaj) | 3 | %33.3 | −%31.7 | 1 | −%29.50 |
| Anlık Nesine gecikme uyarısı (taze borsa fiyatına göre ≥ %4) | 0 | - | - | 0 | - |

> Sonuçlanan seçim 200'den az olan türlerde ROI tamamen şansa açık; ± aralığı sıfırı içeriyorsa kâr da zarar da kanıt değildir.

## İlk 11 güncellemesi

Geç veya zamanı doğrulanamayan 18 maç ölçüm dışında. Maç öncesi ilk 11 kaydı olan maç: 205; eksik etkisi uygulanan (fiyat ilk 11'den önce alınmış ve düzenli oyuncu eksiği var): 6. Fark: güncel tahminin log-loss'u − ilk tahminin (negatif = güncelleme iyileştirdi). Üreten: `scripts/ilk11_guncelle.py`.

| Pazar | Maç | Log-loss farkı |
| --- | ---: | ---: |
| MS (1X2) | 6 | +0.0017 ±0.0198 |
| 2.5 Alt/Üst | 2 | +0.0012 ±0.0095 |
| KG | 2 | -0.0030 ±0.0001 |
| İY (1X2) | 6 | -0.0038 ±0.0115 |
