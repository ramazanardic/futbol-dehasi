# İleriye dönük kayıt: tüm dönem

Maçlar başlamadan önce kaydedilen tahminlerin gerçek sonuçlarla karşılaştırması. Kaynak: `data/ileri_kayit/`, üreten: `scripts/ileri_kayit.py` (`ileri-kayit` iş akışı). Haftalık dosyalar: `haftalik/`. Aynı anda kaydedilen oran kıyası: [PIYASA.md](PIYASA.md). Pazar pazar kör test: [KOR_PAZAR.md](KOR_PAZAR.md). Yarı pazarlarında Nesine oranının kapanışa göre değeri: [YARI_KAPANIS.md](YARI_KAPANIS.md).

**Maç önü veri kanıtı:** ESPN ilk 11 225 maç (mevki bilgisi kullanılabilir 174 maç); Premier League FPL durum bilgisi 9 maç. Ham gözlemler `mac_onu.jsonl` dosyalarında; tahmin başarısı sayımına dahil değil.

Pro Motoru maç öncesi 1X2 kaydı: 175. Aynı karar penceresinde sonuçlanan ortak maç: 70. Ortak maçlarda log-loss (Pro / Kapanış): 0.9107 / 0.9200. Eşli fark: örneklem küçük (en az 500 eşli maç gerekir): üstünlük iddiası yok.

**Pro ek lig deneyi:** 4 zaman damgalı kayıt (ARG: 1, USA: 3). Yalnız önceki skorlar; ana performansa ve seçimlere dahil değildir. Ham kayıt: `pro_golge.jsonl`.

[Günlük karneler](gunluk/) · [Haftalık karneler](haftalik/) · [Aylık karneler](aylik/) · [Motor ve oran paneli](PANEL.md)

Kayıtlı maç: 944, sonucu doğrulanan: 810, sonuç bekleyen ya da doğrulanamayan: 134. Seçim: 841.
LiveScore üzerinden doğrulanan sonuç: 391.
Nesine sonuç akışından (ev bilgisayarı, maç koduyla) doğrulanan sonuç: 37.
İki kaynak bağlantısıyla elle doğrulanan sonuç: 28.
İlk yarı skoru doğrulanan: 796/810 (İY, İY/MS ve yarı seçimleri yalnız bunlarda sonuçlanır).
Çalışma: 219; Nesine erişilemeyen: 0; ESPN günü okunamayan: 0.
Son sonuç turu (2026-12-18T21:20:10+00:00): 130 arandı, 16 eklendi; 119 bitmiş ESPN maçına eşleşmedi, 1 skor teyidi yok, 0 özet erişim hatası.
Son tur saatine göre açık kayıtlar: 13 başlamamış, 7 ilk 90 dakikada, 114 arama penceresinde ama doğrulanmamış, 0 arama penceresinden eski.

## Pazar bazında isabet ve kalibrasyon

İlk kayıtlar kullanılır. Yarı Motoru, Kapanış Motoru’nun skor dağılımını kullanır. Son iki sütun yalnızca her iki tarafta da fiyat veya tahmin bulunan aynı maçları karşılaştırır. Brier ve log-loss için düşük değer daha iyidir. Taban: hep en sık sonucu söyleyen tahminin isabeti; nadir pazarlarda (5.5/6.5 Üst gibi) isabet bu tabandan ibaret olabilir. Beceri: dönemin gerçek frekanslarını sabit tahmin etmeye göre Brier beceri skoru (0 = tabandan iyi değil, pozitif = daha iyi).

| Motor | Pazar | Maç | İsabet | Taban | Beceri | Brier | Log-loss | Ortak maç | Ortak log-loss (motor / piyasa) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Kapanış | MS (1X2) | 810 | %54.6 ±3.4 | %43.7 | +0.135 | 0.562 | 0.945 | 796 | 0.943 / 0.938 |
| Kapanış | 1.5 Alt/Üst | 636 | %77.0 ±3.3 | %77.0 | +0.025 | 0.345 | 0.527 | - | - |
| Kapanış | 2.5 Alt/Üst | 636 | %59.0 ±3.8 | %53.3 | +0.055 | 0.471 | 0.662 | 546 | 0.661 / 0.661 |
| Kapanış | 3.5 Alt/Üst | 636 | %68.2 ±3.6 | %66.4 | +0.055 | 0.422 | 0.612 | - | - |
| Kapanış | KG | 636 | %55.8 ±3.9 | %53.9 | +0.013 | 0.490 | 0.683 | - | - |
| Kapanış | Ev 1.5 Üst | 636 | %67.1 ±3.7 | %57.1 | +0.133 | 0.425 | 0.614 | - | - |
| Kapanış | Dep 1.5 Üst | 636 | %68.1 ±3.6 | %63.8 | +0.103 | 0.414 | 0.602 | - | - |
| Yarı | İY (1X2) | 796 | %46.4 ±3.5 | %36.9 | +0.064 | 0.619 | 1.022 | - | - |
| Yarı | 2Y (1X2) | 584 | %49.0 ±4.1 | %38.5 | +0.088 | 0.603 | 1.004 | - | - |
| Yarı | İY/MS | 796 | %34.9 ±3.3 | %27.4 | +0.061 | 0.784 | 1.827 | - | - |
| Yarı | İY 1.5 Üst | 624 | %65.2 ±3.7 | %64.9 | +0.022 | 0.445 | 0.637 | - | - |
| Yarı | 2Y 1.5 Üst | 624 | %55.4 ±3.9 | %53.5 | +0.012 | 0.491 | 0.684 | - | - |
| Yarı | İki Yarıda KG | 624 | %94.6 ±1.8 | %94.6 | +0.002 | 0.103 | 0.210 | - | - |
| Yarı | 5.5 Alt/Üst | 552 | %92.2 ±2.2 | %92.2 | +0.063 | 0.135 | 0.247 | - | - |
| Yarı | 6.5 Alt/Üst | 552 | %97.6 ±1.3 | %97.6 | +0.037 | 0.044 | 0.101 | - | - |
| Yarı | İY 0.5 Üst | 29 | %89.7 ±11.1 | %89.7 | -0.312 | 0.243 | 0.416 | - | - |
| Yarı | İY KG | 29 | %82.8 ±13.7 | %82.8 | -0.075 | 0.307 | 0.489 | - | - |
| Yarı | 2Y KG | 29 | %69.0 ±16.8 | %69.0 | -0.006 | 0.431 | 0.625 | - | - |
| Yarı | İki Yarıda 1.5 Üst | 29 | %79.3 ±14.7 | %79.3 | +0.026 | 0.320 | 0.508 | - | - |
| Yarı | Gol aralığı | 29 | %48.3 ±18.2 | %48.3 | -0.003 | 0.672 | 1.229 | - | - |
| Yarı | İY skoru | 540 | %28.1 ±3.8 | %26.5 | +0.020 | 0.816 | 1.969 | - | - |
| Yarı | 2Y skoru | 540 | %21.9 ±3.5 | %23.0 | +0.007 | 0.868 | 2.257 | - | - |

Kalibrasyon tablolarında gerçekleşenin yanındaki aralık 95% Wilson aralığıdır; tahmin bu aralığın dışındaysa bant "dışında" diye işaretlenir (ortalama sapma düşük olasılık bantlarındaki hatayı gizleyebilir).

### Kalibrasyon: MS (her seçim ayrı) (ortalama sapma %0.9)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 119 | %6.6 | %0.8 (%0.1-4.6) | dışında |
| %10-20 | 350 | %16.0 | %16.3 (%12.8-20.5) | aralıkta |
| %20-30 | 881 | %25.1 | %25.1 (%22.3-28.1) | aralıkta |
| %30-40 | 394 | %34.4 | %33.5 (%29.0-38.3) | aralıkta |
| %40-50 | 263 | %45.0 | %47.1 (%41.2-53.2) | aralıkta |
| %50-60 | 191 | %54.7 | %55.5 (%48.4-62.4) | aralıkta |
| %60-70 | 116 | %64.3 | %64.7 (%55.6-72.8) | aralıkta |
| %70-80 | 72 | %74.8 | %73.6 (%62.4-82.4) | aralıkta |
| %80-90 | 38 | %85.2 | %92.1 (%79.2-97.3) | aralıkta |
| %90-100 | 6 | %92.8 | %100.0 (%61.0-100.0) | aralıkta |

### Kalibrasyon: 2.5 Üst (ortalama sapma %2.8)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %20-30 | 5 | %29.1 | %0.0 (%0.0-43.4) | aralıkta |
| %30-40 | 37 | %36.1 | %37.8 (%24.1-53.9) | aralıkta |
| %40-50 | 136 | %46.2 | %41.9 (%34.0-50.3) | aralıkta |
| %50-60 | 259 | %54.8 | %51.7 (%45.7-57.8) | aralıkta |
| %60-70 | 137 | %64.3 | %63.5 (%55.2-71.1) | aralıkta |
| %70-80 | 53 | %73.9 | %73.6 (%60.4-83.6) | aralıkta |
| %80-90 | 9 | %82.5 | %88.9 (%56.5-98.0) | aralıkta |

### Kalibrasyon: KG Var (ortalama sapma %1.8)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %30-40 | 21 | %37.9 | %47.6 (%28.3-67.6) | aralıkta |
| %40-50 | 115 | %46.1 | %45.2 (%36.4-54.3) | aralıkta |
| %50-60 | 360 | %55.1 | %53.6 (%48.4-58.7) | aralıkta |
| %60-70 | 124 | %63.3 | %61.3 (%52.5-69.4) | aralıkta |
| %70-80 | 16 | %73.0 | %75.0 (%50.5-89.8) | aralıkta |

### Kalibrasyon: İY/MS (her seçim ayrı) (ortalama sapma %0.3)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 4086 | %4.4 | %4.4 (%3.8-5.0) | aralıkta |
| %10-20 | 2132 | %14.7 | %14.4 (%13.0-16.0) | aralıkta |
| %20-30 | 521 | %23.9 | %23.8 (%20.3-27.6) | aralıkta |
| %30-40 | 234 | %34.4 | %35.5 (%29.6-41.8) | aralıkta |
| %40-50 | 107 | %44.1 | %46.7 (%37.6-56.1) | aralıkta |
| %50-60 | 51 | %54.1 | %58.8 (%45.2-71.2) | aralıkta |
| %60-70 | 29 | %64.1 | %72.4 (%54.3-85.3) | aralıkta |
| %70-80 | 4 | %73.3 | %50.0 (%15.0-85.0) | aralıkta |

### Kalibrasyon: İki Yarıda KG Var (ortalama sapma %0.7)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 572 | %5.6 | %5.2 (%3.7-7.4) | aralıkta |
| %10-20 | 52 | %12.1 | %7.7 (%3.0-18.2) | aralıkta |

### Kalibrasyon: 5.5 Üst (ortalama sapma %1.6)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 417 | %5.8 | %4.6 (%2.9-7.0) | aralıkta |
| %10-20 | 114 | %13.4 | %15.8 (%10.2-23.6) | aralıkta |
| %20-30 | 19 | %23.1 | %26.3 (%11.8-48.8) | aralıkta |
| %30-40 | 2 | %32.5 | %50.0 (%9.5-90.5) | aralıkta |

## Seçimler: CLV ve sanal kâr/zarar (sabit 1 birim)

CLV: alınan oran × kapanış adil olasılığı − 1 (pozitif = kapanıştan iyi fiyat alındı). Uzun vadede kârı en iyi öngören ölçü budur; kâr/zarar çok daha gürültülüdür.

| Tür | Seçim | Sonuçlanan | Tutan | Ort. oran | Kâr (birim) | ROI | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 4 | 4 | 1 | 3.54 | -1.95 | −%48.8 ±100.4 | −%26.80 ±5.28 (n 2) |
| Maç başına en olası seçenek (bilgi, oynanmaz) | 831 | 773 | 382 | 1.73 | -175.78 | −%22.7 ±6.0 | −%18.08 ±0.45 (n 738) |
| Motor değerli seçimi (kayıt anındaki eşik) | 4 | 4 | 1 | 3.54 | -1.95 | −%48.8 ±100.4 | −%26.80 ±5.28 (n 2) |
| Anlık Nesine gecikme uyarısı (taze borsa fiyatına göre ≥ %4) | 1 | 1 | 0 | 2.55 | -1.00 | −%100.0 ±0.0 | - (n 0) |
| Yarı Motoru değerli seçimi (İY, İY/MS; kayıt anındaki eşik) | 1 | 1 | 0 | 6.55 | -1.00 | −%100.0 ±0.0 | −%21.20 (n 1) |

### 1,80 dahil, 5,00 hariç seçimler

Aynı seçim farklı türlerde yer alabilir. Satırlar toplanmaz. İsabet ve ROI yalnız sonuçlanan seçimleri, CLV ise sonraki fiyatı bulunan seçimleri kapsar. Az sayıda seçimden kalıcı avantaj çıkarılamaz.

| Tür | Sonuçlanan | İsabet | ROI | CLV sayısı | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 3 | %33.3 | −%31.7 | 1 | −%29.50 |
| Maç başına en olası seçenek (bilgi, oynanmaz) | 124 | %27.4 | −%30.4 | 120 | −%20.73 |
| Motor değerli seçimi (kayıt anındaki eşik) | 3 | %33.3 | −%31.7 | 1 | −%29.50 |
| Anlık Nesine gecikme uyarısı (taze borsa fiyatına göre ≥ %4) | 1 | %0.0 | −%100.0 | 0 | - |

> Sonuçlanan seçim 200'den az olan türlerde ROI tamamen şansa açık; ± aralığı sıfırı içeriyorsa kâr da zarar da kanıt değildir.

## İlk 11 güncellemesi

Geç veya zamanı doğrulanamayan 19 maç ölçüm dışında. Maç öncesi ilk 11 kaydı olan maç: 244; eksik etkisi uygulanan (fiyat ilk 11'den önce alınmış ve düzenli oyuncu eksiği var): 6. Fark: güncel tahminin log-loss'u − ilk tahminin (negatif = güncelleme iyileştirdi). Üreten: `scripts/ilk11_guncelle.py`.

- 221: kadro öncesi olduğu doğrulanmayan fiyat.
- 17: takım geçmişi yetersiz (en az 5 önceki ilk 11 gerekli).

75 dakikalık muhafazakâr sınırı geçmek, fiyatın kadroyu kesin içerdiğini kanıtlamaz.

| Pazar | Maç | Log-loss farkı |
| --- | ---: | ---: |
| MS (1X2) | 6 | +0.0017 ±0.0198 |
| 2.5 Alt/Üst | 2 | +0.0012 ±0.0095 |
| KG | 2 | -0.0030 ±0.0001 |
| İY (1X2) | 6 | -0.0038 ±0.0115 |

### Erken fiyatla kadro deneyi

27 maç önü eşleştirme; 18 doğrulanmış sonuç. Aynı erken fiyatla kadrolu/kadrosuz tahmin; en güncel tahminle kıyas değildir. Yalnız yeni zaman damgalı kayıtlar. Ana tahmin ve seçimler değiştirilmez.

| Pazar | Maç | Log-loss farkı |
| --- | ---: | ---: |
| MS (1X2) | 18 | -0.0085 ±0.0122 |
| 2.5 Alt/Üst | 18 | -0.0008 ±0.0092 |
| KG | 18 | -0.0028 ±0.0056 |
| İY (1X2) | 18 | -0.0108 ±0.0120 |
