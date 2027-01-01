# İleriye dönük kayıt: tüm dönem

Maçlar başlamadan önce kaydedilen tahminlerin gerçek sonuçlarla karşılaştırması. Kaynak: `data/ileri_kayit/`, üreten: `scripts/ileri_kayit.py` (`ileri-kayit` iş akışı). Haftalık dosyalar: `haftalik/`. Aynı anda kaydedilen oran kıyası: [PIYASA.md](PIYASA.md). [Günlük ilk 1, 3, 5 ve 10](GUNLUK_SIRALAMA.md). Pazar pazar kör test: [KOR_PAZAR.md](KOR_PAZAR.md). Yarı pazarlarında Nesine oranının kapanışa göre değeri: [YARI_KAPANIS.md](YARI_KAPANIS.md).

**Maç önü veri kanıtı:** ESPN ilk 11 647 maç (mevki bilgisi kullanılabilir 537 maç); Premier League FPL durum bilgisi 37 maç. Ham gözlemler `mac_onu.jsonl` dosyalarında; tahmin başarısı sayımına dahil değil.

Pro Motoru maç öncesi 1X2 kaydı: 411. Aynı karar penceresinde sonuçlanan ortak maç: 300. Ortak maçlarda log-loss (Pro / Kapanış): 0.9915 / 0.9799. Eşli fark: örneklem küçük (en az 500 eşli maç gerekir): üstünlük iddiası yok.

**Pro ek lig deneyi:** 4 zaman damgalı kayıt (ARG: 1, USA: 3). Yalnız önceki skorlar; ana performansa ve seçimlere dahil değildir. Ham kayıt: `pro_golge.jsonl`.

[Günlük karneler](gunluk/) · [Haftalık karneler](haftalik/) · [Aylık karneler](aylik/) · [Motor ve oran paneli](PANEL.md)

Kayıtlı maç: 2005, sonucu doğrulanan: 1876, sonuç bekleyen ya da doğrulanamayan: 129. Seçim: 1943.
LiveScore üzerinden doğrulanan sonuç: 740.
Nesine sonuç akışından (maç koduyla) doğrulanan sonuç: 316.
Depodaki football-data lig dosyalarından doğrulanan sonuç: 2.
İki kaynak bağlantısıyla elle doğrulanan sonuç: 28.
İlk yarı skoru doğrulanan: 1856/1876 (İY, İY/MS ve yarı seçimleri yalnız bunlarda sonuçlanır).
Çalışma: 669; Nesine erişilemeyen: 1; ESPN günü okunamayan: 0.
Son sonuç turu (2027-01-01T16:59:37+00:00): 71 arandı, 27 eklendi; 47 bitmiş ESPN maçına eşleşmedi, 0 skor teyidi yok, 0 özet erişim hatası.
Son tur saatine göre açık kayıtlar: 3 başlamamış, 2 ilk 90 dakikada, 44 arama penceresinde ama doğrulanmamış, 80 arama penceresinden eski.

## Pazar bazında isabet ve kalibrasyon

İlk kayıtlar kullanılır. Yarı Motoru, Kapanış Motoru’nun skor dağılımını kullanır. Son iki sütun yalnızca her iki tarafta da fiyat veya tahmin bulunan aynı maçları karşılaştırır. Brier ve log-loss için düşük değer daha iyidir. Taban: hep en sık sonucu söyleyen tahminin isabeti; nadir pazarlarda (5.5/6.5 Üst gibi) isabet bu tabandan ibaret olabilir. Beceri: dönemin gerçek frekanslarını sabit tahmin etmeye göre Brier beceri skoru (0 = tabandan iyi değil, pozitif = daha iyi).

| Motor | Pazar | Maç | İsabet | Taban | Beceri | Brier | Log-loss | Ortak maç | Ortak log-loss (motor / piyasa) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Kapanış | MS (1X2) | 1876 | %53.0 ±2.3 | %42.9 | +0.120 | 0.573 | 0.962 | 1863 | 0.961 / 0.956 |
| Kapanış | 1.5 Alt/Üst | 1392 | %77.6 ±2.2 | %77.6 | +0.033 | 0.336 | 0.517 | - | - |
| Kapanış | 2.5 Alt/Üst | 1392 | %60.1 ±2.6 | %53.4 | +0.055 | 0.470 | 0.663 | 1303 | 0.662 / 0.661 |
| Kapanış | 3.5 Alt/Üst | 1392 | %68.0 ±2.5 | %67.0 | +0.053 | 0.419 | 0.608 | - | - |
| Kapanış | KG | 1392 | %56.6 ±2.6 | %54.5 | +0.018 | 0.487 | 0.680 | - | - |
| Kapanış | Ev 1.5 Üst | 1392 | %64.3 ±2.5 | %56.3 | +0.106 | 0.440 | 0.630 | - | - |
| Kapanış | Dep 1.5 Üst | 1392 | %68.0 ±2.5 | %63.4 | +0.094 | 0.420 | 0.609 | - | - |
| Yarı | İY (1X2) | 1856 | %47.6 ±2.3 | %39.2 | +0.073 | 0.611 | 1.012 | - | - |
| Yarı | 2Y (1X2) | 1644 | %46.2 ±2.4 | %38.1 | +0.064 | 0.621 | 1.031 | - | - |
| Yarı | İY/MS | 1856 | %33.9 ±2.2 | %25.6 | +0.060 | 0.788 | 1.840 | - | - |
| Yarı | İY 1.5 Üst | 1375 | %64.6 ±2.5 | %64.4 | +0.022 | 0.449 | 0.640 | - | - |
| Yarı | 2Y 1.5 Üst | 1375 | %56.9 ±2.6 | %53.5 | +0.021 | 0.487 | 0.680 | - | - |
| Yarı | İki Yarıda KG | 1375 | %94.3 ±1.2 | %94.3 | +0.004 | 0.107 | 0.216 | - | - |
| Yarı | 5.5 Alt/Üst | 1308 | %92.7 ±1.4 | %92.7 | +0.039 | 0.131 | 0.246 | - | - |
| Yarı | 6.5 Alt/Üst | 1308 | %97.2 ±0.9 | %97.2 | +0.029 | 0.052 | 0.117 | - | - |
| Yarı | İY 0.5 Üst | 770 | %71.2 ±3.2 | %71.2 | +0.021 | 0.402 | 0.591 | - | - |
| Yarı | İY KG | 770 | %79.1 ±2.9 | %79.1 | +0.013 | 0.326 | 0.506 | - | - |
| Yarı | 2Y KG | 770 | %73.9 ±3.1 | %73.9 | +0.007 | 0.383 | 0.571 | - | - |
| Yarı | İki Yarıda 1.5 Üst | 770 | %83.0 ±2.7 | %83.0 | +0.020 | 0.277 | 0.446 | - | - |
| Yarı | Gol aralığı | 775 | %45.9 ±3.5 | %45.9 | +0.021 | 0.659 | 1.194 | - | - |
| Yarı | İY skoru | 1291 | %29.8 ±2.5 | %28.0 | +0.020 | 0.817 | 1.994 | - | - |
| Yarı | 2Y skoru | 1291 | %20.7 ±2.2 | %20.7 | +0.009 | 0.868 | 2.262 | - | - |

Kalibrasyon tablolarında gerçekleşenin yanındaki aralık 95% Wilson aralığıdır; tahmin bu aralığın dışındaysa bant "dışında" diye işaretlenir (ortalama sapma düşük olasılık bantlarındaki hatayı gizleyebilir).

### Kalibrasyon: MS (her seçim ayrı) (ortalama sapma %0.8)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 262 | %6.7 | %3.8 (%2.1-6.9) | aralıkta |
| %10-20 | 757 | %16.0 | %15.5 (%13.1-18.2) | aralıkta |
| %20-30 | 2096 | %25.2 | %25.6 (%23.8-27.5) | aralıkta |
| %30-40 | 926 | %34.4 | %34.8 (%31.8-37.9) | aralıkta |
| %40-50 | 614 | %44.7 | %43.3 (%39.5-47.3) | aralıkta |
| %50-60 | 473 | %54.5 | %56.0 (%51.5-60.4) | aralıkta |
| %60-70 | 253 | %64.5 | %63.6 (%57.5-69.3) | aralıkta |
| %70-80 | 158 | %74.8 | %75.3 (%68.0-81.4) | aralıkta |
| %80-90 | 69 | %85.0 | %89.9 (%80.5-95.0) | aralıkta |
| %90-100 | 20 | %92.7 | %90.0 (%69.9-97.2) | aralıkta |

### Kalibrasyon: 2.5 Üst (ortalama sapma %3.3)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %20-30 | 10 | %28.7 | %10.0 (%1.8-40.4) | aralıkta |
| %30-40 | 78 | %36.0 | %34.6 (%25.0-45.7) | aralıkta |
| %40-50 | 289 | %45.9 | %39.4 (%34.0-45.2) | dışında |
| %50-60 | 597 | %54.8 | %52.8 (%48.8-56.7) | aralıkta |
| %60-70 | 320 | %64.0 | %67.2 (%61.9-72.1) | aralıkta |
| %70-80 | 86 | %73.9 | %70.9 (%60.6-79.5) | aralıkta |
| %80-90 | 12 | %82.6 | %83.3 (%55.2-95.3) | aralıkta |

### Kalibrasyon: KG Var (ortalama sapma %0.8)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %20-30 | 1 | %28.1 | %0.0 (%0.0-79.3) | aralıkta |
| %30-40 | 33 | %37.7 | %39.4 (%24.7-56.3) | aralıkta |
| %40-50 | 241 | %46.4 | %45.6 (%39.5-52.0) | aralıkta |
| %50-60 | 809 | %55.3 | %54.3 (%50.8-57.7) | aralıkta |
| %60-70 | 285 | %63.2 | %63.2 (%57.4-68.5) | aralıkta |
| %70-80 | 23 | %72.4 | %73.9 (%53.5-87.5) | aralıkta |

### Kalibrasyon: İY/MS (her seçim ayrı) (ortalama sapma %0.4)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 9435 | %4.4 | %4.3 (%3.9-4.7) | aralıkta |
| %10-20 | 5052 | %14.7 | %14.8 (%13.9-15.8) | aralıkta |
| %20-30 | 1248 | %23.8 | %22.4 (%20.2-24.8) | aralıkta |
| %30-40 | 550 | %34.2 | %36.0 (%32.1-40.1) | aralıkta |
| %40-50 | 242 | %44.2 | %43.4 (%37.3-49.7) | aralıkta |
| %50-60 | 109 | %53.9 | %62.4 (%53.0-70.9) | aralıkta |
| %60-70 | 52 | %64.3 | %75.0 (%61.8-84.8) | aralıkta |
| %70-80 | 15 | %74.4 | %66.7 (%41.7-84.8) | aralıkta |
| %80-90 | 1 | %82.2 | %100.0 (%20.7-100.0) | aralıkta |

### Kalibrasyon: İki Yarıda KG Var (ortalama sapma %0.5)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 1286 | %5.8 | %5.6 (%4.5-7.0) | aralıkta |
| %10-20 | 89 | %12.0 | %6.7 (%3.1-13.9) | aralıkta |

### Kalibrasyon: 5.5 Üst (ortalama sapma %0.9)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 1022 | %5.9 | %5.1 (%3.9-6.6) | aralıkta |
| %10-20 | 255 | %13.2 | %13.7 (%10.0-18.5) | aralıkta |
| %20-30 | 28 | %23.4 | %28.6 (%15.3-47.1) | aralıkta |
| %30-40 | 3 | %32.0 | %33.3 (%6.1-79.2) | aralıkta |

## Seçimler: CLV ve sanal kâr/zarar (sabit 1 birim)

CLV: alınan oran × kapanış adil olasılığı − 1 (pozitif = kapanıştan iyi fiyat alındı). Uzun vadede kârı en iyi öngören ölçü budur; kâr/zarar çok daha gürültülüdür.

| Tür | Seçim | Sonuçlanan | Tutan | Ort. oran | Kâr (birim) | ROI | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 5 | 5 | 1 | 3.65 | -2.95 | −%59.0 ±80.4 | −%24.43 ±5.56 (n 3) |
| Düşük eşikli ayrı liste (EV ≥ -%8; değer değil, beklenen getiri eksi) | 27 | 27 | 8 | 4.89 | -8.42 | −%31.2 ±44.4 | −%17.00 ±6.22 (n 23) |
| Maç başına en olası seçenek (bilgi, oynanmaz) | 1904 | 1881 | 1043 | 1.58 | -331.71 | −%17.6 ±3.5 | −%17.63 ±0.25 (n 1773) |
| Motor değerli seçimi (kayıt anındaki eşik) | 5 | 5 | 1 | 3.65 | -2.95 | −%59.0 ±80.4 | −%24.43 ±5.56 (n 3) |
| Anlık Nesine gecikme uyarısı (taze borsa fiyatına göre ≥ %4) | 1 | 1 | 0 | 2.55 | -1.00 | −%100.0 ±0.0 | - (n 0) |
| Yarı Motoru değerli seçimi (İY, İY/MS; kayıt anındaki eşik) | 1 | 1 | 0 | 6.55 | -1.00 | −%100.0 ±0.0 | −%21.20 (n 1) |

### 1,80 dahil, 5,00 hariç seçimler

Aynı seçim farklı türlerde yer alabilir. Satırlar toplanmaz. İsabet ve ROI yalnız sonuçlanan seçimleri, CLV ise sonraki fiyatı bulunan seçimleri kapsar. Az sayıda seçimden kalıcı avantaj çıkarılamaz.

| Tür | Sonuçlanan | İsabet | ROI | CLV sayısı | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 4 | %25.0 | −%48.8 | 2 | −%24.59 |
| Düşük eşikli ayrı liste (EV ≥ -%8; değer değil, beklenen getiri eksi) | 16 | %31.2 | −%13.8 | 16 | −%16.65 |
| Maç başına en olası seçenek (bilgi, oynanmaz) | 222 | %34.2 | −%22.4 | 210 | −%19.31 |
| Motor değerli seçimi (kayıt anındaki eşik) | 4 | %25.0 | −%48.8 | 2 | −%24.59 |
| Anlık Nesine gecikme uyarısı (taze borsa fiyatına göre ≥ %4) | 1 | %0.0 | −%100.0 | 0 | - |

> Sonuçlanan seçim 200'den az olan türlerde ROI tamamen şansa açık; ± aralığı sıfırı içeriyorsa kâr da zarar da kanıt değildir.

## İlk 11 güncellemesi

Geç veya zamanı doğrulanamayan 24 maç ölçüm dışında. Maç öncesi ilk 11 kaydı olan maç: 665; eksik etkisi uygulanan (fiyat ilk 11'den önce alınmış ve düzenli oyuncu eksiği var): 12. Fark: güncel tahminin log-loss'u − ilk tahminin (negatif = güncelleme iyileştirdi). Üreten: `scripts/ilk11_guncelle.py`.

- 604: kadro öncesi olduğu doğrulanmayan fiyat.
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

405 maç önü eşleştirme; 398 doğrulanmış sonuç. Aynı erken fiyatla kadrolu/kadrosuz tahmin; en güncel tahminle kıyas değildir. Yalnız yeni zaman damgalı kayıtlar. Ana tahmin ve seçimler değiştirilmez.

| Pazar | Maç | Log-loss farkı |
| --- | ---: | ---: |
| MS (1X2) | 398 | +0.0027 ±0.0025 |
| 2.5 Alt/Üst | 397 | +0.0003 ±0.0025 |
| KG | 397 | -0.0012 ±0.0016 |
| 2.5 Üst + KG Var | 213 | -0.0005 ±0.0028 |
| İY (1X2) | 398 | +0.0007 ±0.0020 |

Birleşik pazar yalnız ilk 11 öncesi gol fiyatı ve iki kayıtlı ortak olasılık varsa ölçülür. Eski kayıtlar tekil olasılıkların çarpımıyla tamamlanmaz.

### Düzenli kalecisi eksik takımların maçları

Aynı maçta başka eksikler de olabilir. Fark tüm kadro güncellemesini ölçer. Küçük örneklemlerden kaleci etkisi çıkarılamaz.

| Kayıt | Pazar | Maç | Log-loss farkı |
|---|---|---:|---:|
| Erken fiyat | 2.5 Alt/Üst | 91 | -0.0012 |
| Erken fiyat | KG | 91 | -0.0046 |
| Erken fiyat | 2.5 Üst + KG Var | 46 | -0.0021 |
