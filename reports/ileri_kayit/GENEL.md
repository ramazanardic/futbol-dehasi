# İleriye dönük kayıt: tüm dönem

Maçlar başlamadan önce kaydedilen tahminlerin gerçek sonuçlarla karşılaştırması. Kaynak: `data/ileri_kayit/`, üreten: `scripts/ileri_kayit.py` (`ileri-kayit` iş akışı). Haftalık dosyalar: `haftalik/`. Aynı anda kaydedilen oran kıyası: [PIYASA.md](PIYASA.md). [Günlük ilk 1, 3, 5 ve 10](GUNLUK_SIRALAMA.md). Pazar pazar kör test: [KOR_PAZAR.md](KOR_PAZAR.md). Yarı pazarlarında Nesine oranının kapanışa göre değeri: [YARI_KAPANIS.md](YARI_KAPANIS.md).

**Maç önü veri kanıtı:** ESPN ilk 11 446 maç (mevki bilgisi kullanılabilir 360 maç); Premier League FPL durum bilgisi 18 maç. Ham gözlemler `mac_onu.jsonl` dosyalarında; tahmin başarısı sayımına dahil değil.

Pro Motoru maç öncesi 1X2 kaydı: 281. Aynı karar penceresinde sonuçlanan ortak maç: 177. Ortak maçlarda log-loss (Pro / Kapanış): 0.9753 / 0.9674. Eşli fark: örneklem küçük (en az 500 eşli maç gerekir): üstünlük iddiası yok.

**Pro ek lig deneyi:** 4 zaman damgalı kayıt (ARG: 1, USA: 3). Yalnız önceki skorlar; ana performansa ve seçimlere dahil değildir. Ham kayıt: `pro_golge.jsonl`.

[Günlük karneler](gunluk/) · [Haftalık karneler](haftalik/) · [Aylık karneler](aylik/) · [Motor ve oran paneli](PANEL.md)

Kayıtlı maç: 1515, sonucu doğrulanan: 1392, sonuç bekleyen ya da doğrulanamayan: 123. Seçim: 1396.
LiveScore üzerinden doğrulanan sonuç: 680.
Nesine sonuç akışından (maç koduyla) doğrulanan sonuç: 83.
Depodaki football-data lig dosyalarından doğrulanan sonuç: 2.
İki kaynak bağlantısıyla elle doğrulanan sonuç: 28.
İlk yarı skoru doğrulanan: 1373/1392 (İY, İY/MS ve yarı seçimleri yalnız bunlarda sonuçlanır).
Çalışma: 410; Nesine erişilemeyen: 1; ESPN günü okunamayan: 0.
Son sonuç turu (2026-12-24T13:50:37+00:00): 88 arandı, 1 eklendi; 87 bitmiş ESPN maçına eşleşmedi, 1 skor teyidi yok, 0 özet erişim hatası.
Son tur saatine göre açık kayıtlar: 23 başlamamış, 8 ilk 90 dakikada, 87 arama penceresinde ama doğrulanmamış, 5 arama penceresinden eski.

## Pazar bazında isabet ve kalibrasyon

İlk kayıtlar kullanılır. Yarı Motoru, Kapanış Motoru’nun skor dağılımını kullanır. Son iki sütun yalnızca her iki tarafta da fiyat veya tahmin bulunan aynı maçları karşılaştırır. Brier ve log-loss için düşük değer daha iyidir. Taban: hep en sık sonucu söyleyen tahminin isabeti; nadir pazarlarda (5.5/6.5 Üst gibi) isabet bu tabandan ibaret olabilir. Beceri: dönemin gerçek frekanslarını sabit tahmin etmeye göre Brier beceri skoru (0 = tabandan iyi değil, pozitif = daha iyi).

| Motor | Pazar | Maç | İsabet | Taban | Beceri | Brier | Log-loss | Ortak maç | Ortak log-loss (motor / piyasa) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Kapanış | MS (1X2) | 1392 | %53.9 ±2.6 | %43.9 | +0.125 | 0.567 | 0.953 | 1379 | 0.952 / 0.946 |
| Kapanış | 1.5 Alt/Üst | 1059 | %77.4 ±2.5 | %77.4 | +0.024 | 0.341 | 0.523 | - | - |
| Kapanış | 2.5 Alt/Üst | 1059 | %59.4 ±3.0 | %53.1 | +0.047 | 0.475 | 0.667 | 970 | 0.667 / 0.667 |
| Kapanış | 3.5 Alt/Üst | 1059 | %66.9 ±2.8 | %65.7 | +0.052 | 0.427 | 0.617 | - | - |
| Kapanış | KG | 1059 | %56.6 ±3.0 | %55.1 | +0.016 | 0.487 | 0.680 | - | - |
| Kapanış | Ev 1.5 Üst | 1059 | %64.2 ±2.9 | %56.4 | +0.103 | 0.441 | 0.632 | - | - |
| Kapanış | Dep 1.5 Üst | 1059 | %67.9 ±2.8 | %63.6 | +0.097 | 0.419 | 0.607 | - | - |
| Yarı | İY (1X2) | 1373 | %46.5 ±2.6 | %37.7 | +0.071 | 0.614 | 1.015 | - | - |
| Yarı | 2Y (1X2) | 1161 | %46.9 ±2.9 | %38.6 | +0.069 | 0.617 | 1.024 | - | - |
| Yarı | İY/MS | 1373 | %34.5 ±2.5 | %26.4 | +0.060 | 0.786 | 1.839 | - | - |
| Yarı | İY 1.5 Üst | 1042 | %65.2 ±2.9 | %65.0 | +0.019 | 0.447 | 0.638 | - | - |
| Yarı | 2Y 1.5 Üst | 1042 | %56.6 ±3.0 | %53.2 | +0.017 | 0.489 | 0.682 | - | - |
| Yarı | İki Yarıda KG | 1042 | %94.3 ±1.4 | %94.3 | +0.002 | 0.107 | 0.216 | - | - |
| Yarı | 5.5 Alt/Üst | 975 | %92.5 ±1.7 | %92.5 | +0.047 | 0.132 | 0.246 | - | - |
| Yarı | 6.5 Alt/Üst | 975 | %97.2 ±1.0 | %97.2 | +0.028 | 0.052 | 0.117 | - | - |
| Yarı | İY 0.5 Üst | 437 | %70.9 ±4.3 | %70.9 | +0.020 | 0.404 | 0.594 | - | - |
| Yarı | İY KG | 437 | %80.3 ±3.7 | %80.3 | +0.005 | 0.314 | 0.493 | - | - |
| Yarı | 2Y KG | 437 | %71.6 ±4.2 | %71.6 | +0.006 | 0.404 | 0.594 | - | - |
| Yarı | İki Yarıda 1.5 Üst | 437 | %81.9 ±3.6 | %81.9 | +0.021 | 0.290 | 0.462 | - | - |
| Yarı | Gol aralığı | 442 | %43.0 ±4.6 | %43.7 | +0.015 | 0.673 | 1.216 | - | - |
| Yarı | İY skoru | 958 | %29.7 ±2.9 | %27.9 | +0.020 | 0.814 | 1.979 | - | - |
| Yarı | 2Y skoru | 958 | %19.9 ±2.5 | %20.5 | +0.008 | 0.871 | 2.273 | - | - |

Kalibrasyon tablolarında gerçekleşenin yanındaki aralık 95% Wilson aralığıdır; tahmin bu aralığın dışındaysa bant "dışında" diye işaretlenir (ortalama sapma düşük olasılık bantlarındaki hatayı gizleyebilir).

### Kalibrasyon: MS (her seçim ayrı) (ortalama sapma %1.0)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 219 | %6.5 | %4.1 (%2.2-7.6) | aralıkta |
| %10-20 | 582 | %16.1 | %15.3 (%12.6-18.4) | aralıkta |
| %20-30 | 1520 | %25.2 | %26.0 (%23.8-28.3) | aralıkta |
| %30-40 | 675 | %34.4 | %33.5 (%30.0-37.1) | aralıkta |
| %40-50 | 450 | %44.8 | %44.0 (%39.5-48.6) | aralıkta |
| %50-60 | 339 | %54.6 | %55.5 (%50.1-60.7) | aralıkta |
| %60-70 | 191 | %64.5 | %64.4 (%57.4-70.8) | aralıkta |
| %70-80 | 120 | %75.1 | %76.7 (%68.3-83.3) | aralıkta |
| %80-90 | 62 | %84.9 | %90.3 (%80.5-95.5) | aralıkta |
| %90-100 | 18 | %92.7 | %88.9 (%67.2-96.9) | aralıkta |

### Kalibrasyon: 2.5 Üst (ortalama sapma %2.6)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %20-30 | 8 | %29.1 | %12.5 (%2.2-47.1) | aralıkta |
| %30-40 | 57 | %36.3 | %36.8 (%25.5-49.8) | aralıkta |
| %40-50 | 228 | %46.1 | %39.9 (%33.8-46.4) | aralıkta |
| %50-60 | 442 | %54.7 | %52.9 (%48.3-57.5) | aralıkta |
| %60-70 | 237 | %64.3 | %64.6 (%58.3-70.4) | aralıkta |
| %70-80 | 75 | %73.9 | %69.3 (%58.2-78.6) | aralıkta |
| %80-90 | 12 | %82.6 | %83.3 (%55.2-95.3) | aralıkta |

### Kalibrasyon: KG Var (ortalama sapma %0.7)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %20-30 | 1 | %28.1 | %0.0 (%0.0-79.3) | aralıkta |
| %30-40 | 29 | %37.8 | %41.4 (%25.5-59.3) | aralıkta |
| %40-50 | 188 | %46.3 | %47.3 (%40.3-54.5) | aralıkta |
| %50-60 | 606 | %55.2 | %54.8 (%50.8-58.7) | aralıkta |
| %60-70 | 215 | %63.4 | %62.8 (%56.2-69.0) | aralıkta |
| %70-80 | 20 | %72.6 | %75.0 (%53.1-88.8) | aralıkta |

### Kalibrasyon: İY/MS (her seçim ayrı) (ortalama sapma %0.2)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 7031 | %4.4 | %4.4 (%3.9-4.9) | aralıkta |
| %10-20 | 3699 | %14.7 | %14.5 (%13.4-15.7) | aralıkta |
| %20-30 | 897 | %23.8 | %23.6 (%21.0-26.5) | aralıkta |
| %30-40 | 402 | %34.2 | %33.8 (%29.4-38.6) | aralıkta |
| %40-50 | 176 | %44.1 | %45.5 (%38.3-52.8) | aralıkta |
| %50-60 | 91 | %54.0 | %61.5 (%51.3-70.9) | aralıkta |
| %60-70 | 47 | %64.1 | %72.3 (%58.2-83.1) | aralıkta |
| %70-80 | 13 | %74.3 | %61.5 (%35.5-82.3) | aralıkta |
| %80-90 | 1 | %82.2 | %100.0 (%20.7-100.0) | aralıkta |

### Kalibrasyon: İki Yarıda KG Var (ortalama sapma %0.6)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 961 | %5.7 | %5.7 (%4.4-7.4) | aralıkta |
| %10-20 | 81 | %11.9 | %4.9 (%1.9-12.0) | aralıkta |

### Kalibrasyon: 5.5 Üst (ortalama sapma %0.9)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 746 | %5.8 | %5.0 (%3.6-6.8) | aralıkta |
| %10-20 | 200 | %13.3 | %14.0 (%9.9-19.5) | aralıkta |
| %20-30 | 26 | %23.4 | %26.9 (%13.7-46.1) | aralıkta |
| %30-40 | 3 | %32.0 | %33.3 (%6.1-79.2) | aralıkta |

## Seçimler: CLV ve sanal kâr/zarar (sabit 1 birim)

CLV: alınan oran × kapanış adil olasılığı − 1 (pozitif = kapanıştan iyi fiyat alındı). Uzun vadede kârı en iyi öngören ölçü budur; kâr/zarar çok daha gürültülüdür.

| Tür | Seçim | Sonuçlanan | Tutan | Ort. oran | Kâr (birim) | ROI | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 4 | 4 | 1 | 3.54 | -1.95 | −%48.8 ±100.4 | −%26.80 ±5.28 (n 2) |
| Düşük eşikli ayrı liste (EV ≥ -%8; değer değil, beklenen getiri eksi) | 19 | 19 | 4 | 5.45 | -8.67 | −%45.6 ±53.2 | −%20.05 ±6.22 (n 15) |
| Maç başına en olası seçenek (bilgi, oynanmaz) | 1367 | 1323 | 704 | 1.61 | -267.56 | −%20.2 ±4.3 | −%17.76 ±0.32 (n 1250) |
| Motor değerli seçimi (kayıt anındaki eşik) | 4 | 4 | 1 | 3.54 | -1.95 | −%48.8 ±100.4 | −%26.80 ±5.28 (n 2) |
| Anlık Nesine gecikme uyarısı (taze borsa fiyatına göre ≥ %4) | 1 | 1 | 0 | 2.55 | -1.00 | −%100.0 ±0.0 | - (n 0) |
| Yarı Motoru değerli seçimi (İY, İY/MS; kayıt anındaki eşik) | 1 | 1 | 0 | 6.55 | -1.00 | −%100.0 ±0.0 | −%21.20 (n 1) |

### 1,80 dahil, 5,00 hariç seçimler

Aynı seçim farklı türlerde yer alabilir. Satırlar toplanmaz. İsabet ve ROI yalnız sonuçlanan seçimleri, CLV ise sonraki fiyatı bulunan seçimleri kapsar. Az sayıda seçimden kalıcı avantaj çıkarılamaz.

| Tür | Sonuçlanan | İsabet | ROI | CLV sayısı | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 3 | %33.3 | −%31.7 | 1 | −%29.50 |
| Düşük eşikli ayrı liste (EV ≥ -%8; değer değil, beklenen getiri eksi) | 10 | %20.0 | −%29.7 | 10 | −%18.82 |
| Maç başına en olası seçenek (bilgi, oynanmaz) | 162 | %30.9 | −%26.7 | 158 | −%19.67 |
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
