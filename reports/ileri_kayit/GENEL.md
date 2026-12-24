# İleriye dönük kayıt: tüm dönem

Maçlar başlamadan önce kaydedilen tahminlerin gerçek sonuçlarla karşılaştırması. Kaynak: `data/ileri_kayit/`, üreten: `scripts/ileri_kayit.py` (`ileri-kayit` iş akışı). Haftalık dosyalar: `haftalik/`. Aynı anda kaydedilen oran kıyası: [PIYASA.md](PIYASA.md). [Günlük ilk 1, 3, 5 ve 10](GUNLUK_SIRALAMA.md). Pazar pazar kör test: [KOR_PAZAR.md](KOR_PAZAR.md). Yarı pazarlarında Nesine oranının kapanışa göre değeri: [YARI_KAPANIS.md](YARI_KAPANIS.md).

**Maç önü veri kanıtı:** ESPN ilk 11 446 maç (mevki bilgisi kullanılabilir 360 maç); Premier League FPL durum bilgisi 18 maç. Ham gözlemler `mac_onu.jsonl` dosyalarında; tahmin başarısı sayımına dahil değil.

Pro Motoru maç öncesi 1X2 kaydı: 281. Aynı karar penceresinde sonuçlanan ortak maç: 177. Ortak maçlarda log-loss (Pro / Kapanış): 0.9753 / 0.9674. Eşli fark: örneklem küçük (en az 500 eşli maç gerekir): üstünlük iddiası yok.

**Pro ek lig deneyi:** 4 zaman damgalı kayıt (ARG: 1, USA: 3). Yalnız önceki skorlar; ana performansa ve seçimlere dahil değildir. Ham kayıt: `pro_golge.jsonl`.

[Günlük karneler](gunluk/) · [Haftalık karneler](haftalik/) · [Aylık karneler](aylik/) · [Motor ve oran paneli](PANEL.md)

Kayıtlı maç: 1503, sonucu doğrulanan: 1389, sonuç bekleyen ya da doğrulanamayan: 114. Seçim: 1382.
LiveScore üzerinden doğrulanan sonuç: 678.
Nesine sonuç akışından (maç koduyla) doğrulanan sonuç: 82.
Depodaki football-data lig dosyalarından doğrulanan sonuç: 2.
İki kaynak bağlantısıyla elle doğrulanan sonuç: 28.
İlk yarı skoru doğrulanan: 1370/1389 (İY, İY/MS ve yarı seçimleri yalnız bunlarda sonuçlanır).
Çalışma: 403; Nesine erişilemeyen: 1; ESPN günü okunamayan: 0.
Son sonuç turu (2026-12-24T08:35:20+00:00): 84 arandı, 2 eklendi; 83 bitmiş ESPN maçına eşleşmedi, 1 skor teyidi yok, 0 özet erişim hatası.
Son tur saatine göre açık kayıtlar: 27 başlamamış, 1 ilk 90 dakikada, 82 arama penceresinde ama doğrulanmamış, 4 arama penceresinden eski.

## Pazar bazında isabet ve kalibrasyon

İlk kayıtlar kullanılır. Yarı Motoru, Kapanış Motoru’nun skor dağılımını kullanır. Son iki sütun yalnızca her iki tarafta da fiyat veya tahmin bulunan aynı maçları karşılaştırır. Brier ve log-loss için düşük değer daha iyidir. Taban: hep en sık sonucu söyleyen tahminin isabeti; nadir pazarlarda (5.5/6.5 Üst gibi) isabet bu tabandan ibaret olabilir. Beceri: dönemin gerçek frekanslarını sabit tahmin etmeye göre Brier beceri skoru (0 = tabandan iyi değil, pozitif = daha iyi).

| Motor | Pazar | Maç | İsabet | Taban | Beceri | Brier | Log-loss | Ortak maç | Ortak log-loss (motor / piyasa) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Kapanış | MS (1X2) | 1389 | %53.9 ±2.6 | %43.8 | +0.125 | 0.567 | 0.954 | 1376 | 0.953 / 0.947 |
| Kapanış | 1.5 Alt/Üst | 1056 | %77.4 ±2.5 | %77.4 | +0.024 | 0.342 | 0.524 | - | - |
| Kapanış | 2.5 Alt/Üst | 1056 | %59.4 ±3.0 | %53.0 | +0.047 | 0.475 | 0.667 | 967 | 0.667 / 0.667 |
| Kapanış | 3.5 Alt/Üst | 1056 | %66.9 ±2.8 | %65.8 | +0.052 | 0.427 | 0.617 | - | - |
| Kapanış | KG | 1056 | %56.6 ±3.0 | %55.1 | +0.015 | 0.487 | 0.680 | - | - |
| Kapanış | Ev 1.5 Üst | 1056 | %64.1 ±2.9 | %56.4 | +0.101 | 0.442 | 0.632 | - | - |
| Kapanış | Dep 1.5 Üst | 1056 | %67.9 ±2.8 | %63.4 | +0.097 | 0.419 | 0.607 | - | - |
| Yarı | İY (1X2) | 1370 | %46.6 ±2.6 | %37.7 | +0.070 | 0.614 | 1.015 | - | - |
| Yarı | 2Y (1X2) | 1158 | %46.8 ±2.9 | %38.4 | +0.068 | 0.617 | 1.025 | - | - |
| Yarı | İY/MS | 1370 | %34.5 ±2.5 | %26.4 | +0.060 | 0.787 | 1.839 | - | - |
| Yarı | İY 1.5 Üst | 1039 | %65.1 ±2.9 | %65.0 | +0.018 | 0.447 | 0.639 | - | - |
| Yarı | 2Y 1.5 Üst | 1039 | %56.6 ±3.0 | %53.2 | +0.017 | 0.490 | 0.683 | - | - |
| Yarı | İki Yarıda KG | 1039 | %94.3 ±1.4 | %94.3 | +0.002 | 0.107 | 0.216 | - | - |
| Yarı | 5.5 Alt/Üst | 972 | %92.5 ±1.7 | %92.5 | +0.047 | 0.132 | 0.246 | - | - |
| Yarı | 6.5 Alt/Üst | 972 | %97.2 ±1.0 | %97.2 | +0.028 | 0.052 | 0.117 | - | - |
| Yarı | İY 0.5 Üst | 434 | %71.0 ±4.3 | %71.0 | +0.019 | 0.404 | 0.594 | - | - |
| Yarı | İY KG | 434 | %80.2 ±3.8 | %80.2 | +0.006 | 0.316 | 0.495 | - | - |
| Yarı | 2Y KG | 434 | %71.4 ±4.3 | %71.4 | +0.006 | 0.406 | 0.596 | - | - |
| Yarı | İki Yarıda 1.5 Üst | 434 | %82.0 ±3.6 | %82.0 | +0.018 | 0.290 | 0.462 | - | - |
| Yarı | Gol aralığı | 439 | %43.1 ±4.6 | %43.7 | +0.014 | 0.673 | 1.217 | - | - |
| Yarı | İY skoru | 955 | %29.7 ±2.9 | %27.9 | +0.020 | 0.815 | 1.980 | - | - |
| Yarı | 2Y skoru | 955 | %20.0 ±2.5 | %20.5 | +0.008 | 0.871 | 2.272 | - | - |

Kalibrasyon tablolarında gerçekleşenin yanındaki aralık 95% Wilson aralığıdır; tahmin bu aralığın dışındaysa bant "dışında" diye işaretlenir (ortalama sapma düşük olasılık bantlarındaki hatayı gizleyebilir).

### Kalibrasyon: MS (her seçim ayrı) (ortalama sapma %0.9)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 218 | %6.5 | %4.1 (%2.2-7.7) | aralıkta |
| %10-20 | 580 | %16.1 | %15.3 (%12.6-18.5) | aralıkta |
| %20-30 | 1517 | %25.2 | %26.0 (%23.8-28.2) | aralıkta |
| %30-40 | 675 | %34.4 | %33.5 (%30.0-37.1) | aralıkta |
| %40-50 | 449 | %44.8 | %44.1 (%39.6-48.7) | aralıkta |
| %50-60 | 339 | %54.6 | %55.5 (%50.1-60.7) | aralıkta |
| %60-70 | 190 | %64.5 | %64.2 (%57.2-70.7) | aralıkta |
| %70-80 | 120 | %75.1 | %76.7 (%68.3-83.3) | aralıkta |
| %80-90 | 61 | %84.9 | %90.2 (%80.2-95.4) | aralıkta |
| %90-100 | 18 | %92.7 | %88.9 (%67.2-96.9) | aralıkta |

### Kalibrasyon: 2.5 Üst (ortalama sapma %2.6)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %20-30 | 8 | %29.1 | %12.5 (%2.2-47.1) | aralıkta |
| %30-40 | 57 | %36.3 | %36.8 (%25.5-49.8) | aralıkta |
| %40-50 | 228 | %46.1 | %39.9 (%33.8-46.4) | aralıkta |
| %50-60 | 440 | %54.7 | %53.0 (%48.3-57.6) | aralıkta |
| %60-70 | 237 | %64.3 | %64.6 (%58.3-70.4) | aralıkta |
| %70-80 | 74 | %73.9 | %68.9 (%57.7-78.3) | aralıkta |
| %80-90 | 12 | %82.6 | %83.3 (%55.2-95.3) | aralıkta |

### Kalibrasyon: KG Var (ortalama sapma %0.6)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %20-30 | 1 | %28.1 | %0.0 (%0.0-79.3) | aralıkta |
| %30-40 | 29 | %37.8 | %41.4 (%25.5-59.3) | aralıkta |
| %40-50 | 188 | %46.3 | %47.3 (%40.3-54.5) | aralıkta |
| %50-60 | 603 | %55.2 | %54.9 (%50.9-58.8) | aralıkta |
| %60-70 | 215 | %63.4 | %62.8 (%56.2-69.0) | aralıkta |
| %70-80 | 20 | %72.6 | %75.0 (%53.1-88.8) | aralıkta |

### Kalibrasyon: İY/MS (her seçim ayrı) (ortalama sapma %0.2)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 7013 | %4.4 | %4.4 (%3.9-4.9) | aralıkta |
| %10-20 | 3693 | %14.7 | %14.5 (%13.4-15.7) | aralıkta |
| %20-30 | 896 | %23.8 | %23.7 (%21.0-26.6) | aralıkta |
| %30-40 | 401 | %34.2 | %33.9 (%29.5-38.7) | aralıkta |
| %40-50 | 176 | %44.1 | %45.5 (%38.3-52.8) | aralıkta |
| %50-60 | 91 | %54.0 | %61.5 (%51.3-70.9) | aralıkta |
| %60-70 | 46 | %64.2 | %71.7 (%57.5-82.7) | aralıkta |
| %70-80 | 13 | %74.3 | %61.5 (%35.5-82.3) | aralıkta |
| %80-90 | 1 | %82.2 | %100.0 (%20.7-100.0) | aralıkta |

### Kalibrasyon: İki Yarıda KG Var (ortalama sapma %0.6)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 958 | %5.7 | %5.7 (%4.4-7.4) | aralıkta |
| %10-20 | 81 | %11.9 | %4.9 (%1.9-12.0) | aralıkta |

### Kalibrasyon: 5.5 Üst (ortalama sapma %0.9)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 744 | %5.8 | %5.0 (%3.6-6.8) | aralıkta |
| %10-20 | 199 | %13.3 | %14.1 (%9.9-19.6) | aralıkta |
| %20-30 | 26 | %23.4 | %26.9 (%13.7-46.1) | aralıkta |
| %30-40 | 3 | %32.0 | %33.3 (%6.1-79.2) | aralıkta |

## Seçimler: CLV ve sanal kâr/zarar (sabit 1 birim)

CLV: alınan oran × kapanış adil olasılığı − 1 (pozitif = kapanıştan iyi fiyat alındı). Uzun vadede kârı en iyi öngören ölçü budur; kâr/zarar çok daha gürültülüdür.

| Tür | Seçim | Sonuçlanan | Tutan | Ort. oran | Kâr (birim) | ROI | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 5 | 5 | 2 | 3.60 | +0.89 | +%17.8 ±151.9 | −%23.40 ±7.33 (n 3) |
| Düşük eşikli ayrı liste (EV ≥ -%8; değer değil, beklenen getiri eksi) | 19 | 19 | 4 | 5.45 | -8.67 | −%45.6 ±53.2 | −%20.05 ±6.22 (n 15) |
| Maç başına en olası seçenek (bilgi, oynanmaz) | 1352 | 1322 | 704 | 1.61 | -266.56 | −%20.2 ±4.3 | −%17.76 ±0.32 (n 1236) |
| Motor değerli seçimi (kayıt anındaki eşik) | 4 | 4 | 1 | 3.54 | -1.95 | −%48.8 ±100.4 | −%26.80 ±5.28 (n 2) |
| Anlık Nesine gecikme uyarısı (taze borsa fiyatına göre ≥ %4) | 1 | 1 | 0 | 2.55 | -1.00 | −%100.0 ±0.0 | - (n 0) |
| Yarı Motoru değerli seçimi (İY, İY/MS; kayıt anındaki eşik) | 1 | 1 | 0 | 6.55 | -1.00 | −%100.0 ±0.0 | −%21.20 (n 1) |

### 1,80 dahil, 5,00 hariç seçimler

Aynı seçim farklı türlerde yer alabilir. Satırlar toplanmaz. İsabet ve ROI yalnız sonuçlanan seçimleri, CLV ise sonraki fiyatı bulunan seçimleri kapsar. Az sayıda seçimden kalıcı avantaj çıkarılamaz.

| Tür | Sonuçlanan | İsabet | ROI | CLV sayısı | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 4 | %50.0 | +%47.2 | 2 | −%23.05 |
| Düşük eşikli ayrı liste (EV ≥ -%8; değer değil, beklenen getiri eksi) | 10 | %20.0 | −%29.7 | 10 | −%18.82 |
| Maç başına en olası seçenek (bilgi, oynanmaz) | 162 | %30.9 | −%26.7 | 154 | −%19.73 |
| Motor değerli seçimi (kayıt anındaki eşik) | 3 | %33.3 | −%31.7 | 1 | −%29.50 |
| Anlık Nesine gecikme uyarısı (taze borsa fiyatına göre ≥ %4) | 1 | %0.0 | −%100.0 | 0 | - |

> Sonuçlanan seçim 200'den az olan türlerde ROI tamamen şansa açık; ± aralığı sıfırı içeriyorsa kâr da zarar da kanıt değildir.

## İlk 11 güncellemesi

Geç veya zamanı doğrulanamayan 24 maç ölçüm dışında. Maç öncesi ilk 11 kaydı olan maç: 464; eksik etkisi uygulanan (fiyat ilk 11'den önce alınmış ve düzenli oyuncu eksiği var): 7. Fark: güncel tahminin log-loss'u − ilk tahminin (negatif = güncelleme iyileştirdi). Üreten: `scripts/ilk11_guncelle.py`.

- 408: kadro öncesi olduğu doğrulanmayan fiyat.
- 49: takım geçmişi yetersiz (en az 5 önceki ilk 11 gerekli).

75 dakikalık muhafazakâr sınırı geçmek, fiyatın kadroyu kesin içerdiğini kanıtlamaz.

| Pazar | Maç | Log-loss farkı |
| --- | ---: | ---: |
| MS (1X2) | 7 | -0.0091 ±0.0271 |
| 2.5 Alt/Üst | 2 | +0.0012 ±0.0095 |
| KG | 2 | -0.0030 ±0.0001 |
| İY (1X2) | 7 | -0.0125 ±0.0196 |

### Erken fiyatla kadro deneyi

210 maç önü eşleştirme; 208 doğrulanmış sonuç. Aynı erken fiyatla kadrolu/kadrosuz tahmin; en güncel tahminle kıyas değildir. Yalnız yeni zaman damgalı kayıtlar. Ana tahmin ve seçimler değiştirilmez.

| Pazar | Maç | Log-loss farkı |
| --- | ---: | ---: |
| MS (1X2) | 208 | +0.0021 ±0.0034 |
| 2.5 Alt/Üst | 207 | +0.0004 ±0.0035 |
| KG | 207 | -0.0017 ±0.0021 |
| 2.5 Üst + KG Var | 23 | -0.0020 ±0.0061 |
| İY (1X2) | 208 | +0.0012 ±0.0028 |

Birleşik pazar yalnız ilk 11 öncesi gol fiyatı ve iki kayıtlı ortak olasılık varsa ölçülür. Eski kayıtlar tekil olasılıkların çarpımıyla tamamlanmaz.

### Düzenli kalecisi eksik takımların maçları

Aynı maçta başka eksikler de olabilir. Fark tüm kadro güncellemesini ölçer. Küçük örneklemlerden kaleci etkisi çıkarılamaz.

| Kayıt | Pazar | Maç | Log-loss farkı |
|---|---|---:|---:|
| Erken fiyat | 2.5 Alt/Üst | 47 | -0.0018 |
| Erken fiyat | KG | 47 | -0.0052 |
| Erken fiyat | 2.5 Üst + KG Var | 2 | +0.0070 |
