# İleriye dönük kayıt: tüm dönem

Maçlar başlamadan önce kaydedilen tahminlerin gerçek sonuçlarla karşılaştırması. Kaynak: `data/ileri_kayit/`, üreten: `scripts/ileri_kayit.py` (`ileri-kayit` iş akışı). Haftalık dosyalar: `haftalik/`. Aynı anda kaydedilen oran kıyası: [PIYASA.md](PIYASA.md). Pazar pazar kör test: [KOR_PAZAR.md](KOR_PAZAR.md). Yarı pazarlarında Nesine oranının kapanışa göre değeri: [YARI_KAPANIS.md](YARI_KAPANIS.md).

**Maç önü veri kanıtı:** ESPN ilk 11 350 maç (mevki bilgisi kullanılabilir 279 maç); Premier League FPL durum bilgisi 14 maç. Ham gözlemler `mac_onu.jsonl` dosyalarında; tahmin başarısı sayımına dahil değil.

Pro Motoru maç öncesi 1X2 kaydı: 234. Aynı karar penceresinde sonuçlanan ortak maç: 116. Ortak maçlarda log-loss (Pro / Kapanış): 0.9413 / 0.9449. Eşli fark: örneklem küçük (en az 500 eşli maç gerekir): üstünlük iddiası yok.

**Pro ek lig deneyi:** 4 zaman damgalı kayıt (ARG: 1, USA: 3). Yalnız önceki skorlar; ana performansa ve seçimlere dahil değildir. Ham kayıt: `pro_golge.jsonl`.

[Günlük karneler](gunluk/) · [Haftalık karneler](haftalik/) · [Aylık karneler](aylik/) · [Motor ve oran paneli](PANEL.md)

Kayıtlı maç: 1192, sonucu doğrulanan: 979, sonuç bekleyen ya da doğrulanamayan: 213. Seçim: 1081.
LiveScore üzerinden doğrulanan sonuç: 444.
Nesine sonuç akışından (ev bilgisayarı, maç koduyla) doğrulanan sonuç: 37.
İki kaynak bağlantısıyla elle doğrulanan sonuç: 28.
İlk yarı skoru doğrulanan: 965/979 (İY, İY/MS ve yarı seçimleri yalnız bunlarda sonuçlanır).
Çalışma: 255; Nesine erişilemeyen: 0; ESPN günü okunamayan: 0.
Son sonuç turu (2026-12-19T19:23:00+00:00): 190 arandı, 3 eklendi; 183 bitmiş ESPN maçına eşleşmedi, 4 skor teyidi yok, 0 özet erişim hatası.
Son tur saatine göre açık kayıtlar: 16 başlamamış, 10 ilk 90 dakikada, 187 arama penceresinde ama doğrulanmamış, 0 arama penceresinden eski.

## Pazar bazında isabet ve kalibrasyon

İlk kayıtlar kullanılır. Yarı Motoru, Kapanış Motoru’nun skor dağılımını kullanır. Son iki sütun yalnızca her iki tarafta da fiyat veya tahmin bulunan aynı maçları karşılaştırır. Brier ve log-loss için düşük değer daha iyidir. Taban: hep en sık sonucu söyleyen tahminin isabeti; nadir pazarlarda (5.5/6.5 Üst gibi) isabet bu tabandan ibaret olabilir. Beceri: dönemin gerçek frekanslarını sabit tahmin etmeye göre Brier beceri skoru (0 = tabandan iyi değil, pozitif = daha iyi).

| Motor | Pazar | Maç | İsabet | Taban | Beceri | Brier | Log-loss | Ortak maç | Ortak log-loss (motor / piyasa) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Kapanış | MS (1X2) | 979 | %54.0 ±3.1 | %43.4 | +0.125 | 0.569 | 0.955 | 965 | 0.954 / 0.948 |
| Kapanış | 1.5 Alt/Üst | 766 | %77.4 ±3.0 | %77.4 | +0.020 | 0.343 | 0.524 | - | - |
| Kapanış | 2.5 Alt/Üst | 766 | %58.5 ±3.5 | %52.9 | +0.045 | 0.476 | 0.668 | 676 | 0.668 / 0.668 |
| Kapanış | 3.5 Alt/Üst | 766 | %67.2 ±3.3 | %65.8 | +0.048 | 0.428 | 0.619 | - | - |
| Kapanış | KG | 766 | %56.0 ±3.5 | %55.1 | +0.011 | 0.489 | 0.682 | - | - |
| Kapanış | Ev 1.5 Üst | 766 | %65.4 ±3.4 | %56.9 | +0.115 | 0.434 | 0.624 | - | - |
| Kapanış | Dep 1.5 Üst | 766 | %67.8 ±3.3 | %64.4 | +0.093 | 0.416 | 0.604 | - | - |
| Yarı | İY (1X2) | 965 | %45.8 ±3.1 | %37.7 | +0.063 | 0.619 | 1.022 | - | - |
| Yarı | 2Y (1X2) | 753 | %47.8 ±3.6 | %38.8 | +0.072 | 0.614 | 1.021 | - | - |
| Yarı | İY/MS | 965 | %34.1 ±3.0 | %26.3 | +0.056 | 0.792 | 1.847 | - | - |
| Yarı | İY 1.5 Üst | 754 | %63.9 ±3.4 | %64.2 | +0.013 | 0.454 | 0.646 | - | - |
| Yarı | 2Y 1.5 Üst | 754 | %56.2 ±3.5 | %54.1 | +0.016 | 0.489 | 0.682 | - | - |
| Yarı | İki Yarıda KG | 754 | %94.6 ±1.6 | %94.6 | +0.004 | 0.102 | 0.209 | - | - |
| Yarı | 5.5 Alt/Üst | 682 | %92.4 ±2.0 | %92.4 | +0.048 | 0.134 | 0.249 | - | - |
| Yarı | 6.5 Alt/Üst | 682 | %97.5 ±1.2 | %97.5 | +0.026 | 0.047 | 0.109 | - | - |
| Yarı | İY 0.5 Üst | 159 | %76.1 ±6.6 | %76.1 | -0.001 | 0.364 | 0.549 | - | - |
| Yarı | İY KG | 159 | %78.0 ±6.4 | %78.0 | -0.010 | 0.347 | 0.531 | - | - |
| Yarı | 2Y KG | 159 | %71.7 ±7.0 | %71.7 | +0.008 | 0.403 | 0.593 | - | - |
| Yarı | İki Yarıda 1.5 Üst | 159 | %78.6 ±6.4 | %78.6 | +0.006 | 0.334 | 0.515 | - | - |
| Yarı | Gol aralığı | 159 | %42.8 ±7.7 | %43.4 | +0.001 | 0.682 | 1.237 | - | - |
| Yarı | İY skoru | 670 | %28.5 ±3.4 | %26.6 | +0.019 | 0.819 | 1.987 | - | - |
| Yarı | 2Y skoru | 670 | %21.2 ±3.1 | %21.6 | +0.006 | 0.869 | 2.270 | - | - |

Kalibrasyon tablolarında gerçekleşenin yanındaki aralık 95% Wilson aralığıdır; tahmin bu aralığın dışındaysa bant "dışında" diye işaretlenir (ortalama sapma düşük olasılık bantlarındaki hatayı gizleyebilir).

### Kalibrasyon: MS (her seçim ayrı) (ortalama sapma %0.7)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 138 | %6.6 | %2.2 (%0.7-6.2) | dışında |
| %10-20 | 409 | %16.1 | %16.1 (%12.9-20.0) | aralıkta |
| %20-30 | 1085 | %25.1 | %25.4 (%22.9-28.1) | aralıkta |
| %30-40 | 477 | %34.4 | %33.8 (%29.7-38.1) | aralıkta |
| %40-50 | 319 | %45.0 | %45.8 (%40.4-51.3) | aralıkta |
| %50-60 | 239 | %54.7 | %55.2 (%48.9-61.4) | aralıkta |
| %60-70 | 139 | %64.4 | %64.7 (%56.5-72.2) | aralıkta |
| %70-80 | 80 | %74.9 | %73.8 (%63.2-82.1) | aralıkta |
| %80-90 | 42 | %85.1 | %90.5 (%77.9-96.2) | aralıkta |
| %90-100 | 9 | %92.8 | %88.9 (%56.5-98.0) | aralıkta |

### Kalibrasyon: 2.5 Üst (ortalama sapma %3.3)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %20-30 | 5 | %29.1 | %0.0 (%0.0-43.4) | aralıkta |
| %30-40 | 42 | %36.4 | %40.5 (%27.0-55.5) | aralıkta |
| %40-50 | 164 | %46.2 | %40.9 (%33.6-48.5) | aralıkta |
| %50-60 | 321 | %54.7 | %51.7 (%46.3-57.1) | aralıkta |
| %60-70 | 166 | %64.2 | %62.7 (%55.1-69.6) | aralıkta |
| %70-80 | 59 | %74.0 | %72.9 (%60.4-82.6) | aralıkta |
| %80-90 | 9 | %82.5 | %88.9 (%56.5-98.0) | aralıkta |

### Kalibrasyon: KG Var (ortalama sapma %1.1)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %30-40 | 21 | %37.9 | %47.6 (%28.3-67.6) | aralıkta |
| %40-50 | 130 | %46.2 | %47.7 (%39.3-56.2) | aralıkta |
| %50-60 | 448 | %55.2 | %54.5 (%49.8-59.0) | aralıkta |
| %60-70 | 149 | %63.3 | %62.4 (%54.4-69.8) | aralıkta |
| %70-80 | 18 | %72.9 | %72.2 (%49.1-87.5) | aralıkta |

### Kalibrasyon: İY/MS (her seçim ayrı) (ortalama sapma %0.1)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 4931 | %4.4 | %4.5 (%3.9-5.1) | aralıkta |
| %10-20 | 2612 | %14.7 | %14.5 (%13.2-16.0) | aralıkta |
| %20-30 | 629 | %23.9 | %23.8 (%20.7-27.3) | aralıkta |
| %30-40 | 287 | %34.3 | %34.1 (%28.9-39.8) | aralıkta |
| %40-50 | 129 | %43.9 | %44.2 (%35.9-52.8) | aralıkta |
| %50-60 | 59 | %54.1 | %57.6 (%44.9-69.4) | aralıkta |
| %60-70 | 31 | %64.1 | %74.2 (%56.8-86.3) | aralıkta |
| %70-80 | 7 | %74.1 | %42.9 (%15.8-75.0) | aralıkta |

### Kalibrasyon: İki Yarıda KG Var (ortalama sapma %0.8)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 695 | %5.7 | %5.3 (%3.9-7.3) | aralıkta |
| %10-20 | 59 | %12.2 | %6.8 (%2.7-16.2) | aralıkta |

### Kalibrasyon: 5.5 Üst (ortalama sapma %1.1)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 524 | %5.8 | %5.0 (%3.4-7.2) | aralıkta |
| %10-20 | 134 | %13.3 | %14.9 (%9.9-21.9) | aralıkta |
| %20-30 | 22 | %23.0 | %22.7 (%10.1-43.4) | aralıkta |
| %30-40 | 2 | %32.5 | %50.0 (%9.5-90.5) | aralıkta |

## Seçimler: CLV ve sanal kâr/zarar (sabit 1 birim)

CLV: alınan oran × kapanış adil olasılığı − 1 (pozitif = kapanıştan iyi fiyat alındı). Uzun vadede kârı en iyi öngören ölçü budur; kâr/zarar çok daha gürültülüdür.

| Tür | Seçim | Sonuçlanan | Tutan | Ort. oran | Kâr (birim) | ROI | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 4 | 4 | 1 | 3.54 | -1.95 | −%48.8 ±100.4 | −%26.80 ±5.28 (n 2) |
| Düşük eşikli ayrı liste (EV ≥ -%8; değer değil, beklenen getiri eksi) | 12 | 6 | 1 | 7.05 | -3.05 | −%50.8 ±96.4 | −%24.53 ±9.77 (n 8) |
| Maç başına en olası seçenek (bilgi, oynanmaz) | 1059 | 951 | 488 | 1.68 | -200.16 | −%21.0 ±5.3 | −%17.99 ±0.37 (n 960) |
| Motor değerli seçimi (kayıt anındaki eşik) | 4 | 4 | 1 | 3.54 | -1.95 | −%48.8 ±100.4 | −%26.80 ±5.28 (n 2) |
| Anlık Nesine gecikme uyarısı (taze borsa fiyatına göre ≥ %4) | 1 | 1 | 0 | 2.55 | -1.00 | −%100.0 ±0.0 | - (n 0) |
| Yarı Motoru değerli seçimi (İY, İY/MS; kayıt anındaki eşik) | 1 | 1 | 0 | 6.55 | -1.00 | −%100.0 ±0.0 | −%21.20 (n 1) |

### 1,80 dahil, 5,00 hariç seçimler

Aynı seçim farklı türlerde yer alabilir. Satırlar toplanmaz. İsabet ve ROI yalnız sonuçlanan seçimleri, CLV ise sonraki fiyatı bulunan seçimleri kapsar. Az sayıda seçimden kalıcı avantaj çıkarılamaz.

| Tür | Sonuçlanan | İsabet | ROI | CLV sayısı | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 3 | %33.3 | −%31.7 | 1 | −%29.50 |
| Düşük eşikli ayrı liste (EV ≥ -%8; değer değil, beklenen getiri eksi) | 3 | %33.3 | −%1.7 | 6 | −%22.37 |
| Maç başına en olası seçenek (bilgi, oynanmaz) | 134 | %29.9 | −%26.5 | 132 | −%20.49 |
| Motor değerli seçimi (kayıt anındaki eşik) | 3 | %33.3 | −%31.7 | 1 | −%29.50 |
| Anlık Nesine gecikme uyarısı (taze borsa fiyatına göre ≥ %4) | 1 | %0.0 | −%100.0 | 0 | - |

> Sonuçlanan seçim 200'den az olan türlerde ROI tamamen şansa açık; ± aralığı sıfırı içeriyorsa kâr da zarar da kanıt değildir.

## İlk 11 güncellemesi

Geç veya zamanı doğrulanamayan 21 maç ölçüm dışında. Maç öncesi ilk 11 kaydı olan maç: 370; eksik etkisi uygulanan (fiyat ilk 11'den önce alınmış ve düzenli oyuncu eksiği var): 6. Fark: güncel tahminin log-loss'u − ilk tahminin (negatif = güncelleme iyileştirdi). Üreten: `scripts/ilk11_guncelle.py`.

- 333: kadro öncesi olduğu doğrulanmayan fiyat.
- 31: takım geçmişi yetersiz (en az 5 önceki ilk 11 gerekli).

75 dakikalık muhafazakâr sınırı geçmek, fiyatın kadroyu kesin içerdiğini kanıtlamaz.

| Pazar | Maç | Log-loss farkı |
| --- | ---: | ---: |
| MS (1X2) | 6 | +0.0017 ±0.0198 |
| 2.5 Alt/Üst | 2 | +0.0012 ±0.0095 |
| KG | 2 | -0.0030 ±0.0001 |
| İY (1X2) | 6 | -0.0038 ±0.0115 |

### Erken fiyatla kadro deneyi

139 maç önü eşleştirme; 116 doğrulanmış sonuç. Aynı erken fiyatla kadrolu/kadrosuz tahmin; en güncel tahminle kıyas değildir. Yalnız yeni zaman damgalı kayıtlar. Ana tahmin ve seçimler değiştirilmez.

| Pazar | Maç | Log-loss farkı |
| --- | ---: | ---: |
| MS (1X2) | 116 | +0.0022 ±0.0046 |
| 2.5 Alt/Üst | 116 | +0.0020 ±0.0046 |
| KG | 116 | -0.0001 ±0.0030 |
| İY (1X2) | 116 | -0.0005 ±0.0037 |
