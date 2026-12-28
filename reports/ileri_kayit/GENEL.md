# İleriye dönük kayıt: tüm dönem

Maçlar başlamadan önce kaydedilen tahminlerin gerçek sonuçlarla karşılaştırması. Kaynak: `data/ileri_kayit/`, üreten: `scripts/ileri_kayit.py` (`ileri-kayit` iş akışı). Haftalık dosyalar: `haftalik/`. Aynı anda kaydedilen oran kıyası: [PIYASA.md](PIYASA.md). [Günlük ilk 1, 3, 5 ve 10](GUNLUK_SIRALAMA.md). Pazar pazar kör test: [KOR_PAZAR.md](KOR_PAZAR.md). Yarı pazarlarında Nesine oranının kapanışa göre değeri: [YARI_KAPANIS.md](YARI_KAPANIS.md).

**Maç önü veri kanıtı:** ESPN ilk 11 546 maç (mevki bilgisi kullanılabilir 445 maç); Premier League FPL durum bilgisi 27 maç. Ham gözlemler `mac_onu.jsonl` dosyalarında; tahmin başarısı sayımına dahil değil.

Pro Motoru maç öncesi 1X2 kaydı: 352. Aynı karar penceresinde sonuçlanan ortak maç: 240. Ortak maçlarda log-loss (Pro / Kapanış): 1.0048 / 1.0003. Eşli fark: örneklem küçük (en az 500 eşli maç gerekir): üstünlük iddiası yok.

**Pro ek lig deneyi:** 4 zaman damgalı kayıt (ARG: 1, USA: 3). Yalnız önceki skorlar; ana performansa ve seçimlere dahil değildir. Ham kayıt: `pro_golge.jsonl`.

[Günlük karneler](gunluk/) · [Haftalık karneler](haftalik/) · [Aylık karneler](aylik/) · [Motor ve oran paneli](PANEL.md)

Kayıtlı maç: 1803, sonucu doğrulanan: 1652, sonuç bekleyen ya da doğrulanamayan: 151. Seçim: 1719.
LiveScore üzerinden doğrulanan sonuç: 716.
Nesine sonuç akışından (maç koduyla) doğrulanan sonuç: 220.
Depodaki football-data lig dosyalarından doğrulanan sonuç: 2.
İki kaynak bağlantısıyla elle doğrulanan sonuç: 28.
İlk yarı skoru doğrulanan: 1633/1652 (İY, İY/MS ve yarı seçimleri yalnız bunlarda sonuçlanır).
Çalışma: 543; Nesine erişilemeyen: 1; ESPN günü okunamayan: 0.
Son sonuç turu (2026-12-28T16:48:29+00:00): 107 arandı, 1 eklendi; 106 bitmiş ESPN maçına eşleşmedi, 1 skor teyidi yok, 0 özet erişim hatası.
Son tur saatine göre açık kayıtlar: 7 başlamamış, 1 ilk 90 dakikada, 106 arama penceresinde ama doğrulanmamış, 37 arama penceresinden eski.

## Pazar bazında isabet ve kalibrasyon

İlk kayıtlar kullanılır. Yarı Motoru, Kapanış Motoru’nun skor dağılımını kullanır. Son iki sütun yalnızca her iki tarafta da fiyat veya tahmin bulunan aynı maçları karşılaştırır. Brier ve log-loss için düşük değer daha iyidir. Taban: hep en sık sonucu söyleyen tahminin isabeti; nadir pazarlarda (5.5/6.5 Üst gibi) isabet bu tabandan ibaret olabilir. Beceri: dönemin gerçek frekanslarını sabit tahmin etmeye göre Brier beceri skoru (0 = tabandan iyi değil, pozitif = daha iyi).

| Motor | Pazar | Maç | İsabet | Taban | Beceri | Brier | Log-loss | Ortak maç | Ortak log-loss (motor / piyasa) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Kapanış | MS (1X2) | 1652 | %53.7 ±2.4 | %43.3 | +0.126 | 0.568 | 0.955 | 1639 | 0.954 / 0.949 |
| Kapanış | 1.5 Alt/Üst | 1223 | %77.8 ±2.3 | %77.8 | +0.024 | 0.337 | 0.518 | - | - |
| Kapanış | 2.5 Alt/Üst | 1223 | %59.4 ±2.8 | %53.3 | +0.047 | 0.474 | 0.667 | 1134 | 0.666 / 0.666 |
| Kapanış | 3.5 Alt/Üst | 1223 | %67.5 ±2.6 | %66.2 | +0.054 | 0.423 | 0.613 | - | - |
| Kapanış | KG | 1223 | %56.3 ±2.8 | %54.8 | +0.015 | 0.488 | 0.681 | - | - |
| Kapanış | Ev 1.5 Üst | 1223 | %63.9 ±2.7 | %55.9 | +0.102 | 0.443 | 0.633 | - | - |
| Kapanış | Dep 1.5 Üst | 1223 | %68.1 ±2.6 | %63.6 | +0.099 | 0.417 | 0.605 | - | - |
| Yarı | İY (1X2) | 1633 | %47.0 ±2.4 | %38.6 | +0.073 | 0.612 | 1.013 | - | - |
| Yarı | 2Y (1X2) | 1421 | %46.9 ±2.6 | %39.0 | +0.066 | 0.618 | 1.027 | - | - |
| Yarı | İY/MS | 1633 | %34.3 ±2.3 | %25.8 | +0.061 | 0.787 | 1.836 | - | - |
| Yarı | İY 1.5 Üst | 1206 | %64.4 ±2.7 | %64.2 | +0.019 | 0.451 | 0.643 | - | - |
| Yarı | 2Y 1.5 Üst | 1206 | %56.6 ±2.8 | %53.6 | +0.018 | 0.488 | 0.681 | - | - |
| Yarı | İki Yarıda KG | 1206 | %94.3 ±1.3 | %94.3 | +0.004 | 0.107 | 0.217 | - | - |
| Yarı | 5.5 Alt/Üst | 1139 | %92.7 ±1.5 | %92.7 | +0.043 | 0.129 | 0.243 | - | - |
| Yarı | 6.5 Alt/Üst | 1139 | %97.5 ±0.9 | %97.5 | +0.029 | 0.048 | 0.110 | - | - |
| Yarı | İY 0.5 Üst | 601 | %71.7 ±3.6 | %71.7 | +0.013 | 0.400 | 0.590 | - | - |
| Yarı | İY KG | 601 | %78.2 ±3.3 | %78.2 | +0.011 | 0.337 | 0.518 | - | - |
| Yarı | 2Y KG | 601 | %73.7 ±3.5 | %73.7 | +0.004 | 0.386 | 0.574 | - | - |
| Yarı | İki Yarıda 1.5 Üst | 601 | %82.2 ±3.1 | %82.2 | +0.020 | 0.287 | 0.458 | - | - |
| Yarı | Gol aralığı | 606 | %45.0 ±4.0 | %45.4 | +0.017 | 0.663 | 1.200 | - | - |
| Yarı | İY skoru | 1122 | %29.2 ±2.7 | %27.6 | +0.019 | 0.818 | 1.995 | - | - |
| Yarı | 2Y skoru | 1122 | %20.4 ±2.4 | %20.8 | +0.008 | 0.870 | 2.263 | - | - |

Kalibrasyon tablolarında gerçekleşenin yanındaki aralık 95% Wilson aralığıdır; tahmin bu aralığın dışındaysa bant "dışında" diye işaretlenir (ortalama sapma düşük olasılık bantlarındaki hatayı gizleyebilir).

### Kalibrasyon: MS (her seçim ayrı) (ortalama sapma %0.8)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 248 | %6.6 | %3.6 (%1.9-6.8) | aralıkta |
| %10-20 | 680 | %16.0 | %15.1 (%12.6-18.0) | aralıkta |
| %20-30 | 1818 | %25.2 | %25.6 (%23.7-27.7) | aralıkta |
| %30-40 | 811 | %34.4 | %34.4 (%31.2-37.7) | aralıkta |
| %40-50 | 530 | %44.7 | %43.8 (%39.6-48.0) | aralıkta |
| %50-60 | 413 | %54.5 | %55.7 (%50.9-60.4) | aralıkta |
| %60-70 | 226 | %64.5 | %65.0 (%58.6-71.0) | aralıkta |
| %70-80 | 143 | %75.0 | %75.5 (%67.9-81.8) | aralıkta |
| %80-90 | 67 | %84.9 | %89.6 (%80.0-94.8) | aralıkta |
| %90-100 | 20 | %92.7 | %90.0 (%69.9-97.2) | aralıkta |

### Kalibrasyon: 2.5 Üst (ortalama sapma %2.8)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %20-30 | 8 | %29.1 | %12.5 (%2.2-47.1) | aralıkta |
| %30-40 | 67 | %36.1 | %37.3 (%26.7-49.3) | aralıkta |
| %40-50 | 254 | %45.9 | %39.8 (%33.9-45.9) | dışında |
| %50-60 | 520 | %54.8 | %52.9 (%48.6-57.1) | aralıkta |
| %60-70 | 282 | %64.2 | %65.2 (%59.5-70.6) | aralıkta |
| %70-80 | 80 | %74.0 | %70.0 (%59.2-78.9) | aralıkta |
| %80-90 | 12 | %82.6 | %83.3 (%55.2-95.3) | aralıkta |

### Kalibrasyon: KG Var (ortalama sapma %0.8)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %20-30 | 1 | %28.1 | %0.0 (%0.0-79.3) | aralıkta |
| %30-40 | 30 | %37.8 | %40.0 (%24.6-57.7) | aralıkta |
| %40-50 | 214 | %46.4 | %47.2 (%40.6-53.9) | aralıkta |
| %50-60 | 711 | %55.2 | %54.4 (%50.8-58.1) | aralıkta |
| %60-70 | 247 | %63.3 | %62.8 (%56.6-68.5) | aralıkta |
| %70-80 | 20 | %72.6 | %75.0 (%53.1-88.8) | aralıkta |

### Kalibrasyon: İY/MS (her seçim ayrı) (ortalama sapma %0.2)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 8345 | %4.4 | %4.3 (%3.9-4.8) | aralıkta |
| %10-20 | 4404 | %14.7 | %14.6 (%13.6-15.7) | aralıkta |
| %20-30 | 1081 | %23.8 | %23.5 (%21.1-26.1) | aralıkta |
| %30-40 | 485 | %34.2 | %35.1 (%30.9-39.4) | aralıkta |
| %40-50 | 212 | %44.1 | %43.4 (%36.9-50.1) | aralıkta |
| %50-60 | 104 | %53.9 | %60.6 (%51.0-69.4) | aralıkta |
| %60-70 | 50 | %64.3 | %74.0 (%60.4-84.1) | aralıkta |
| %70-80 | 15 | %74.4 | %66.7 (%41.7-84.8) | aralıkta |
| %80-90 | 1 | %82.2 | %100.0 (%20.7-100.0) | aralıkta |

### Kalibrasyon: İki Yarıda KG Var (ortalama sapma %0.5)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 1121 | %5.8 | %5.7 (%4.5-7.2) | aralıkta |
| %10-20 | 85 | %11.9 | %5.9 (%2.5-13.0) | aralıkta |

### Kalibrasyon: 5.5 Üst (ortalama sapma %0.8)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 877 | %5.9 | %5.0 (%3.8-6.7) | aralıkta |
| %10-20 | 231 | %13.2 | %13.0 (%9.3-17.9) | aralıkta |
| %20-30 | 28 | %23.4 | %28.6 (%15.3-47.1) | aralıkta |
| %30-40 | 3 | %32.0 | %33.3 (%6.1-79.2) | aralıkta |

## Seçimler: CLV ve sanal kâr/zarar (sabit 1 birim)

CLV: alınan oran × kapanış adil olasılığı − 1 (pozitif = kapanıştan iyi fiyat alındı). Uzun vadede kârı en iyi öngören ölçü budur; kâr/zarar çok daha gürültülüdür.

| Tür | Seçim | Sonuçlanan | Tutan | Ort. oran | Kâr (birim) | ROI | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 5 | 5 | 1 | 3.65 | -2.95 | −%59.0 ±80.4 | −%24.43 ±5.56 (n 3) |
| Düşük eşikli ayrı liste (EV ≥ -%8; değer değil, beklenen getiri eksi) | 24 | 24 | 6 | 5.17 | -8.99 | −%37.5 ±47.8 | −%20.37 ±4.72 (n 20) |
| Maç başına en olası seçenek (bilgi, oynanmaz) | 1683 | 1620 | 883 | 1.59 | -303.06 | −%18.7 ±3.8 | −%17.60 ±0.28 (n 1557) |
| Motor değerli seçimi (kayıt anındaki eşik) | 5 | 5 | 1 | 3.65 | -2.95 | −%59.0 ±80.4 | −%24.43 ±5.56 (n 3) |
| Anlık Nesine gecikme uyarısı (taze borsa fiyatına göre ≥ %4) | 1 | 1 | 0 | 2.55 | -1.00 | −%100.0 ±0.0 | - (n 0) |
| Yarı Motoru değerli seçimi (İY, İY/MS; kayıt anındaki eşik) | 1 | 1 | 0 | 6.55 | -1.00 | −%100.0 ±0.0 | −%21.20 (n 1) |

### 1,80 dahil, 5,00 hariç seçimler

Aynı seçim farklı türlerde yer alabilir. Satırlar toplanmaz. İsabet ve ROI yalnız sonuçlanan seçimleri, CLV ise sonraki fiyatı bulunan seçimleri kapsar. Az sayıda seçimden kalıcı avantaj çıkarılamaz.

| Tür | Sonuçlanan | İsabet | ROI | CLV sayısı | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 4 | %25.0 | −%48.8 | 2 | −%24.59 |
| Düşük eşikli ayrı liste (EV ≥ -%8; değer değil, beklenen getiri eksi) | 14 | %28.6 | −%16.4 | 14 | −%19.17 |
| Maç başına en olası seçenek (bilgi, oynanmaz) | 201 | %32.8 | −%24.6 | 196 | −%19.32 |
| Motor değerli seçimi (kayıt anındaki eşik) | 4 | %25.0 | −%48.8 | 2 | −%24.59 |
| Anlık Nesine gecikme uyarısı (taze borsa fiyatına göre ≥ %4) | 1 | %0.0 | −%100.0 | 0 | - |

> Sonuçlanan seçim 200'den az olan türlerde ROI tamamen şansa açık; ± aralığı sıfırı içeriyorsa kâr da zarar da kanıt değildir.

## İlk 11 güncellemesi

Geç veya zamanı doğrulanamayan 24 maç ölçüm dışında. Maç öncesi ilk 11 kaydı olan maç: 564; eksik etkisi uygulanan (fiyat ilk 11'den önce alınmış ve düzenli oyuncu eksiği var): 12. Fark: güncel tahminin log-loss'u − ilk tahminin (negatif = güncelleme iyileştirdi). Üreten: `scripts/ilk11_guncelle.py`.

- 503: kadro öncesi olduğu doğrulanmayan fiyat.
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

304 maç önü eşleştirme; 293 doğrulanmış sonuç. Aynı erken fiyatla kadrolu/kadrosuz tahmin; en güncel tahminle kıyas değildir. Yalnız yeni zaman damgalı kayıtlar. Ana tahmin ve seçimler değiştirilmez.

| Pazar | Maç | Log-loss farkı |
| --- | ---: | ---: |
| MS (1X2) | 293 | +0.0029 ±0.0029 |
| 2.5 Alt/Üst | 292 | +0.0006 ±0.0030 |
| KG | 292 | -0.0011 ±0.0019 |
| 2.5 Üst + KG Var | 108 | +0.0004 ±0.0039 |
| İY (1X2) | 293 | +0.0012 ±0.0023 |

Birleşik pazar yalnız ilk 11 öncesi gol fiyatı ve iki kayıtlı ortak olasılık varsa ölçülür. Eski kayıtlar tekil olasılıkların çarpımıyla tamamlanmaz.

### Düzenli kalecisi eksik takımların maçları

Aynı maçta başka eksikler de olabilir. Fark tüm kadro güncellemesini ölçer. Küçük örneklemlerden kaleci etkisi çıkarılamaz.

| Kayıt | Pazar | Maç | Log-loss farkı |
|---|---|---:|---:|
| Erken fiyat | 2.5 Alt/Üst | 66 | -0.0003 |
| Erken fiyat | KG | 66 | -0.0026 |
| Erken fiyat | 2.5 Üst + KG Var | 21 | +0.0044 |
