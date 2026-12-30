# İleriye dönük kayıt: tüm dönem

Maçlar başlamadan önce kaydedilen tahminlerin gerçek sonuçlarla karşılaştırması. Kaynak: `data/ileri_kayit/`, üreten: `scripts/ileri_kayit.py` (`ileri-kayit` iş akışı). Haftalık dosyalar: `haftalik/`. Aynı anda kaydedilen oran kıyası: [PIYASA.md](PIYASA.md). [Günlük ilk 1, 3, 5 ve 10](GUNLUK_SIRALAMA.md). Pazar pazar kör test: [KOR_PAZAR.md](KOR_PAZAR.md). Yarı pazarlarında Nesine oranının kapanışa göre değeri: [YARI_KAPANIS.md](YARI_KAPANIS.md).

**Maç önü veri kanıtı:** ESPN ilk 11 609 maç (mevki bilgisi kullanılabilir 506 maç); Premier League FPL durum bilgisi 37 maç. Ham gözlemler `mac_onu.jsonl` dosyalarında; tahmin başarısı sayımına dahil değil.

Pro Motoru maç öncesi 1X2 kaydı: 389. Aynı karar penceresinde sonuçlanan ortak maç: 280. Ortak maçlarda log-loss (Pro / Kapanış): 0.9959 / 0.9854. Eşli fark: örneklem küçük (en az 500 eşli maç gerekir): üstünlük iddiası yok.

**Pro ek lig deneyi:** 4 zaman damgalı kayıt (ARG: 1, USA: 3). Yalnız önceki skorlar; ana performansa ve seçimlere dahil değildir. Ham kayıt: `pro_golge.jsonl`.

[Günlük karneler](gunluk/) · [Haftalık karneler](haftalik/) · [Aylık karneler](aylik/) · [Motor ve oran paneli](PANEL.md)

Kayıtlı maç: 1934, sonucu doğrulanan: 1807, sonuç bekleyen ya da doğrulanamayan: 127. Seçim: 1865.
LiveScore üzerinden doğrulanan sonuç: 729.
Nesine sonuç akışından (maç koduyla) doğrulanan sonuç: 296.
Depodaki football-data lig dosyalarından doğrulanan sonuç: 2.
İki kaynak bağlantısıyla elle doğrulanan sonuç: 28.
İlk yarı skoru doğrulanan: 1787/1807 (İY, İY/MS ve yarı seçimleri yalnız bunlarda sonuçlanır).
Çalışma: 613; Nesine erişilemeyen: 1; ESPN günü okunamayan: 0.
Son sonuç turu (2026-12-30T21:53:59+00:00): 70 arandı, 13 eklendi; 58 bitmiş ESPN maçına eşleşmedi, 1 skor teyidi yok, 0 özet erişim hatası.
Son tur saatine göre açık kayıtlar: 3 başlamamış, 0 ilk 90 dakikada, 57 arama penceresinde ama doğrulanmamış, 67 arama penceresinden eski.

## Pazar bazında isabet ve kalibrasyon

İlk kayıtlar kullanılır. Yarı Motoru, Kapanış Motoru’nun skor dağılımını kullanır. Son iki sütun yalnızca her iki tarafta da fiyat veya tahmin bulunan aynı maçları karşılaştırır. Brier ve log-loss için düşük değer daha iyidir. Taban: hep en sık sonucu söyleyen tahminin isabeti; nadir pazarlarda (5.5/6.5 Üst gibi) isabet bu tabandan ibaret olabilir. Beceri: dönemin gerçek frekanslarını sabit tahmin etmeye göre Brier beceri skoru (0 = tabandan iyi değil, pozitif = daha iyi).

| Motor | Pazar | Maç | İsabet | Taban | Beceri | Brier | Log-loss | Ortak maç | Ortak log-loss (motor / piyasa) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Kapanış | MS (1X2) | 1807 | %53.1 ±2.3 | %43.1 | +0.120 | 0.572 | 0.961 | 1794 | 0.960 / 0.956 |
| Kapanış | 1.5 Alt/Üst | 1347 | %77.4 ±2.2 | %77.4 | +0.032 | 0.338 | 0.520 | - | - |
| Kapanış | 2.5 Alt/Üst | 1347 | %59.7 ±2.6 | %53.2 | +0.052 | 0.472 | 0.664 | 1258 | 0.664 / 0.663 |
| Kapanış | 3.5 Alt/Üst | 1347 | %67.9 ±2.5 | %66.8 | +0.051 | 0.421 | 0.610 | - | - |
| Kapanış | KG | 1347 | %56.6 ±2.6 | %54.3 | +0.017 | 0.488 | 0.681 | - | - |
| Kapanış | Ev 1.5 Üst | 1347 | %64.1 ±2.6 | %56.3 | +0.105 | 0.441 | 0.631 | - | - |
| Kapanış | Dep 1.5 Üst | 1347 | %67.9 ±2.5 | %63.7 | +0.093 | 0.420 | 0.608 | - | - |
| Yarı | İY (1X2) | 1787 | %47.5 ±2.3 | %39.3 | +0.073 | 0.611 | 1.011 | - | - |
| Yarı | 2Y (1X2) | 1575 | %46.5 ±2.5 | %38.5 | +0.063 | 0.621 | 1.030 | - | - |
| Yarı | İY/MS | 1787 | %33.9 ±2.2 | %25.7 | +0.060 | 0.788 | 1.838 | - | - |
| Yarı | İY 1.5 Üst | 1330 | %64.6 ±2.6 | %64.3 | +0.020 | 0.450 | 0.642 | - | - |
| Yarı | 2Y 1.5 Üst | 1330 | %56.6 ±2.7 | %53.7 | +0.019 | 0.488 | 0.681 | - | - |
| Yarı | İki Yarıda KG | 1330 | %94.2 ±1.3 | %94.2 | +0.005 | 0.109 | 0.219 | - | - |
| Yarı | 5.5 Alt/Üst | 1263 | %92.7 ±1.4 | %92.7 | +0.038 | 0.130 | 0.245 | - | - |
| Yarı | 6.5 Alt/Üst | 1263 | %97.4 ±0.9 | %97.4 | +0.027 | 0.050 | 0.113 | - | - |
| Yarı | İY 0.5 Üst | 725 | %70.5 ±3.3 | %70.5 | +0.018 | 0.409 | 0.598 | - | - |
| Yarı | İY KG | 725 | %78.8 ±3.0 | %78.8 | +0.012 | 0.331 | 0.511 | - | - |
| Yarı | 2Y KG | 725 | %74.1 ±3.2 | %74.1 | +0.005 | 0.382 | 0.570 | - | - |
| Yarı | İki Yarıda 1.5 Üst | 725 | %82.9 ±2.7 | %82.9 | +0.015 | 0.279 | 0.449 | - | - |
| Yarı | Gol aralığı | 730 | %45.5 ±3.6 | %45.5 | +0.019 | 0.662 | 1.199 | - | - |
| Yarı | İY skoru | 1246 | %30.1 ±2.5 | %28.4 | +0.020 | 0.816 | 1.993 | - | - |
| Yarı | 2Y skoru | 1246 | %20.8 ±2.3 | %20.7 | +0.009 | 0.868 | 2.262 | - | - |

Kalibrasyon tablolarında gerçekleşenin yanındaki aralık 95% Wilson aralığıdır; tahmin bu aralığın dışındaysa bant "dışında" diye işaretlenir (ortalama sapma düşük olasılık bantlarındaki hatayı gizleyebilir).

### Kalibrasyon: MS (her seçim ayrı) (ortalama sapma %0.7)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 258 | %6.6 | %3.9 (%2.1-7.0) | aralıkta |
| %10-20 | 737 | %16.0 | %15.3 (%12.9-18.1) | aralıkta |
| %20-30 | 2009 | %25.2 | %25.6 (%23.8-27.6) | aralıkta |
| %30-40 | 886 | %34.4 | %34.7 (%31.6-37.8) | aralıkta |
| %40-50 | 588 | %44.7 | %43.9 (%39.9-47.9) | aralıkta |
| %50-60 | 453 | %54.5 | %55.4 (%50.8-59.9) | aralıkta |
| %60-70 | 248 | %64.5 | %63.7 (%57.6-69.4) | aralıkta |
| %70-80 | 153 | %74.8 | %75.2 (%67.8-81.3) | aralıkta |
| %80-90 | 69 | %85.0 | %89.9 (%80.5-95.0) | aralıkta |
| %90-100 | 20 | %92.7 | %90.0 (%69.9-97.2) | aralıkta |

### Kalibrasyon: 2.5 Üst (ortalama sapma %3.2)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %20-30 | 10 | %28.7 | %10.0 (%1.8-40.4) | aralıkta |
| %30-40 | 76 | %36.0 | %35.5 (%25.7-46.7) | aralıkta |
| %40-50 | 279 | %45.9 | %39.8 (%34.2-45.6) | dışında |
| %50-60 | 576 | %54.8 | %52.6 (%48.5-56.7) | aralıkta |
| %60-70 | 310 | %64.1 | %66.5 (%61.0-71.5) | aralıkta |
| %70-80 | 84 | %74.0 | %70.2 (%59.8-79.0) | aralıkta |
| %80-90 | 12 | %82.6 | %83.3 (%55.2-95.3) | aralıkta |

### Kalibrasyon: KG Var (ortalama sapma %0.9)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %20-30 | 1 | %28.1 | %0.0 (%0.0-79.3) | aralıkta |
| %30-40 | 33 | %37.7 | %39.4 (%24.7-56.3) | aralıkta |
| %40-50 | 238 | %46.3 | %45.4 (%39.2-51.7) | aralıkta |
| %50-60 | 778 | %55.3 | %54.5 (%51.0-58.0) | aralıkta |
| %60-70 | 276 | %63.2 | %62.3 (%56.5-67.8) | aralıkta |
| %70-80 | 21 | %72.6 | %71.4 (%50.0-86.2) | aralıkta |

### Kalibrasyon: İY/MS (her seçim ayrı) (ortalama sapma %0.4)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 9104 | %4.4 | %4.3 (%3.9-4.7) | aralıkta |
| %10-20 | 4841 | %14.7 | %14.9 (%13.9-15.9) | aralıkta |
| %20-30 | 1200 | %23.8 | %22.8 (%20.5-25.2) | aralıkta |
| %30-40 | 527 | %34.2 | %35.1 (%31.2-39.3) | aralıkta |
| %40-50 | 237 | %44.2 | %43.5 (%37.3-49.8) | aralıkta |
| %50-60 | 106 | %53.9 | %61.3 (%51.8-70.0) | aralıkta |
| %60-70 | 52 | %64.3 | %75.0 (%61.8-84.8) | aralıkta |
| %70-80 | 15 | %74.4 | %66.7 (%41.7-84.8) | aralıkta |
| %80-90 | 1 | %82.2 | %100.0 (%20.7-100.0) | aralıkta |

### Kalibrasyon: İki Yarıda KG Var (ortalama sapma %0.4)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 1243 | %5.8 | %5.7 (%4.6-7.1) | aralıkta |
| %10-20 | 87 | %11.9 | %6.9 (%3.2-14.2) | aralıkta |

### Kalibrasyon: 5.5 Üst (ortalama sapma %0.7)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 984 | %5.9 | %5.2 (%4.0-6.8) | aralıkta |
| %10-20 | 248 | %13.2 | %12.9 (%9.3-17.6) | aralıkta |
| %20-30 | 28 | %23.4 | %28.6 (%15.3-47.1) | aralıkta |
| %30-40 | 3 | %32.0 | %33.3 (%6.1-79.2) | aralıkta |

## Seçimler: CLV ve sanal kâr/zarar (sabit 1 birim)

CLV: alınan oran × kapanış adil olasılığı − 1 (pozitif = kapanıştan iyi fiyat alındı). Uzun vadede kârı en iyi öngören ölçü budur; kâr/zarar çok daha gürültülüdür.

| Tür | Seçim | Sonuçlanan | Tutan | Ort. oran | Kâr (birim) | ROI | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 5 | 5 | 1 | 3.65 | -2.95 | −%59.0 ±80.4 | −%24.43 ±5.56 (n 3) |
| Düşük eşikli ayrı liste (EV ≥ -%8; değer değil, beklenen getiri eksi) | 27 | 24 | 6 | 5.17 | -8.99 | −%37.5 ±47.8 | −%17.55 ±5.75 (n 22) |
| Maç başına en olası seçenek (bilgi, oynanmaz) | 1826 | 1806 | 995 | 1.58 | -327.35 | −%18.1 ±3.6 | −%17.61 ±0.26 (n 1696) |
| Motor değerli seçimi (kayıt anındaki eşik) | 5 | 5 | 1 | 3.65 | -2.95 | −%59.0 ±80.4 | −%24.43 ±5.56 (n 3) |
| Anlık Nesine gecikme uyarısı (taze borsa fiyatına göre ≥ %4) | 1 | 1 | 0 | 2.55 | -1.00 | −%100.0 ±0.0 | - (n 0) |
| Yarı Motoru değerli seçimi (İY, İY/MS; kayıt anındaki eşik) | 1 | 1 | 0 | 6.55 | -1.00 | −%100.0 ±0.0 | −%21.20 (n 1) |

### 1,80 dahil, 5,00 hariç seçimler

Aynı seçim farklı türlerde yer alabilir. Satırlar toplanmaz. İsabet ve ROI yalnız sonuçlanan seçimleri, CLV ise sonraki fiyatı bulunan seçimleri kapsar. Az sayıda seçimden kalıcı avantaj çıkarılamaz.

| Tür | Sonuçlanan | İsabet | ROI | CLV sayısı | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 4 | %25.0 | −%48.8 | 2 | −%24.59 |
| Düşük eşikli ayrı liste (EV ≥ -%8; değer değil, beklenen getiri eksi) | 14 | %28.6 | −%16.4 | 15 | −%16.92 |
| Maç başına en olası seçenek (bilgi, oynanmaz) | 215 | %33.5 | −%23.8 | 203 | −%19.21 |
| Motor değerli seçimi (kayıt anındaki eşik) | 4 | %25.0 | −%48.8 | 2 | −%24.59 |
| Anlık Nesine gecikme uyarısı (taze borsa fiyatına göre ≥ %4) | 1 | %0.0 | −%100.0 | 0 | - |

> Sonuçlanan seçim 200'den az olan türlerde ROI tamamen şansa açık; ± aralığı sıfırı içeriyorsa kâr da zarar da kanıt değildir.

## İlk 11 güncellemesi

Geç veya zamanı doğrulanamayan 24 maç ölçüm dışında. Maç öncesi ilk 11 kaydı olan maç: 627; eksik etkisi uygulanan (fiyat ilk 11'den önce alınmış ve düzenli oyuncu eksiği var): 12. Fark: güncel tahminin log-loss'u − ilk tahminin (negatif = güncelleme iyileştirdi). Üreten: `scripts/ilk11_guncelle.py`.

- 566: kadro öncesi olduğu doğrulanmayan fiyat.
- 49: takım geçmişi yetersiz (en az 5 önceki ilk 11 gerekli).

75 dakikalık muhafazakâr sınırı geçmek, fiyatın kadroyu kesin içerdiğini kanıtlamaz.

| Pazar | Maç | Log-loss farkı |
| --- | ---: | ---: |
| MS (1X2) | 12 | -0.0075 ±0.0156 |
| 2.5 Alt/Üst | 7 | -0.0023 ±0.0089 |
| KG | 7 | -0.0030 ±0.0053 |
| 2.5 Üst + KG Var | 5 | -0.0047 ±0.0097 |
| İY (1X2) | 12 | -0.0072 ±0.0122 |

### Erken fiyatla kadro deneyi

367 maç önü eşleştirme; 362 doğrulanmış sonuç. Aynı erken fiyatla kadrolu/kadrosuz tahmin; en güncel tahminle kıyas değildir. Yalnız yeni zaman damgalı kayıtlar. Ana tahmin ve seçimler değiştirilmez.

| Pazar | Maç | Log-loss farkı |
| --- | ---: | ---: |
| MS (1X2) | 362 | +0.0027 ±0.0026 |
| 2.5 Alt/Üst | 361 | +0.0007 ±0.0026 |
| KG | 361 | -0.0008 ±0.0017 |
| 2.5 Üst + KG Var | 177 | +0.0003 ±0.0030 |
| İY (1X2) | 362 | +0.0014 ±0.0020 |

Birleşik pazar yalnız ilk 11 öncesi gol fiyatı ve iki kayıtlı ortak olasılık varsa ölçülür. Eski kayıtlar tekil olasılıkların çarpımıyla tamamlanmaz.

### Düzenli kalecisi eksik takımların maçları

Aynı maçta başka eksikler de olabilir. Fark tüm kadro güncellemesini ölçer. Küçük örneklemlerden kaleci etkisi çıkarılamaz.

| Kayıt | Pazar | Maç | Log-loss farkı |
|---|---|---:|---:|
| Erken fiyat | 2.5 Alt/Üst | 81 | -0.0005 |
| Erken fiyat | KG | 81 | -0.0041 |
| Erken fiyat | 2.5 Üst + KG Var | 36 | -0.0003 |
