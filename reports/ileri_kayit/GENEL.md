# İleriye dönük kayıt: tüm dönem

Maçlar başlamadan önce kaydedilen tahminlerin gerçek sonuçlarla karşılaştırması. Kaynak: `data/ileri_kayit/`, üreten: `scripts/ileri_kayit.py` (`ileri-kayit` iş akışı). Haftalık dosyalar: `haftalik/`. Aynı anda kaydedilen oran kıyası: [PIYASA.md](PIYASA.md). [Günlük ilk 1, 3, 5 ve 10](GUNLUK_SIRALAMA.md). Pazar pazar kör test: [KOR_PAZAR.md](KOR_PAZAR.md). Yarı pazarlarında Nesine oranının kapanışa göre değeri: [YARI_KAPANIS.md](YARI_KAPANIS.md).

**Maç önü veri kanıtı:** ESPN ilk 11 446 maç (mevki bilgisi kullanılabilir 360 maç); Premier League FPL durum bilgisi 18 maç. Ham gözlemler `mac_onu.jsonl` dosyalarında; tahmin başarısı sayımına dahil değil.

Pro Motoru maç öncesi 1X2 kaydı: 281. Aynı karar penceresinde sonuçlanan ortak maç: 170. Ortak maçlarda log-loss (Pro / Kapanış): 0.9541 / 0.9455. Eşli fark: örneklem küçük (en az 500 eşli maç gerekir): üstünlük iddiası yok.

**Pro ek lig deneyi:** 4 zaman damgalı kayıt (ARG: 1, USA: 3). Yalnız önceki skorlar; ana performansa ve seçimlere dahil değildir. Ham kayıt: `pro_golge.jsonl`.

[Günlük karneler](gunluk/) · [Haftalık karneler](haftalik/) · [Aylık karneler](aylik/) · [Motor ve oran paneli](PANEL.md)

Kayıtlı maç: 1485, sonucu doğrulanan: 1328, sonuç bekleyen ya da doğrulanamayan: 157. Seçim: 1362.
LiveScore üzerinden doğrulanan sonuç: 669.
Nesine sonuç akışından (ev bilgisayarı, maç koduyla) doğrulanan sonuç: 37.
İki kaynak bağlantısıyla elle doğrulanan sonuç: 28.
İlk yarı skoru doğrulanan: 1312/1328 (İY, İY/MS ve yarı seçimleri yalnız bunlarda sonuçlanır).
Çalışma: 388; Nesine erişilemeyen: 1; ESPN günü okunamayan: 0.
Son sonuç turu (2026-12-23T21:02:33+00:00): 142 arandı, 1 eklendi; 139 bitmiş ESPN maçına eşleşmedi, 2 skor teyidi yok, 0 özet erişim hatası.
Son tur saatine göre açık kayıtlar: 4 başlamamış, 9 ilk 90 dakikada, 141 arama penceresinde ama doğrulanmamış, 3 arama penceresinden eski.

## Pazar bazında isabet ve kalibrasyon

İlk kayıtlar kullanılır. Yarı Motoru, Kapanış Motoru’nun skor dağılımını kullanır. Son iki sütun yalnızca her iki tarafta da fiyat veya tahmin bulunan aynı maçları karşılaştırır. Brier ve log-loss için düşük değer daha iyidir. Taban: hep en sık sonucu söyleyen tahminin isabeti; nadir pazarlarda (5.5/6.5 Üst gibi) isabet bu tabandan ibaret olabilir. Beceri: dönemin gerçek frekanslarını sabit tahmin etmeye göre Brier beceri skoru (0 = tabandan iyi değil, pozitif = daha iyi).

| Motor | Pazar | Maç | İsabet | Taban | Beceri | Brier | Log-loss | Ortak maç | Ortak log-loss (motor / piyasa) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Kapanış | MS (1X2) | 1328 | %54.1 ±2.7 | %43.7 | +0.129 | 0.565 | 0.950 | 1315 | 0.949 / 0.942 |
| Kapanış | 1.5 Alt/Üst | 1028 | %77.7 ±2.5 | %77.7 | +0.024 | 0.338 | 0.519 | - | - |
| Kapanış | 2.5 Alt/Üst | 1028 | %59.5 ±3.0 | %53.2 | +0.048 | 0.474 | 0.667 | 939 | 0.666 / 0.667 |
| Kapanış | 3.5 Alt/Üst | 1028 | %66.8 ±2.9 | %65.7 | +0.053 | 0.427 | 0.617 | - | - |
| Kapanış | KG | 1028 | %56.8 ±3.0 | %55.6 | +0.014 | 0.487 | 0.680 | - | - |
| Kapanış | Ev 1.5 Üst | 1028 | %63.9 ±2.9 | %56.4 | +0.101 | 0.442 | 0.632 | - | - |
| Kapanış | Dep 1.5 Üst | 1028 | %67.9 ±2.9 | %63.2 | +0.099 | 0.419 | 0.607 | - | - |
| Yarı | İY (1X2) | 1312 | %46.6 ±2.7 | %37.7 | +0.071 | 0.614 | 1.015 | - | - |
| Yarı | 2Y (1X2) | 1100 | %47.6 ±3.0 | %38.5 | +0.072 | 0.615 | 1.021 | - | - |
| Yarı | İY/MS | 1312 | %34.2 ±2.6 | %26.1 | +0.062 | 0.787 | 1.841 | - | - |
| Yarı | İY 1.5 Üst | 1014 | %65.2 ±2.9 | %65.0 | +0.018 | 0.447 | 0.638 | - | - |
| Yarı | 2Y 1.5 Üst | 1014 | %56.5 ±3.1 | %52.5 | +0.018 | 0.490 | 0.683 | - | - |
| Yarı | İki Yarıda KG | 1014 | %94.2 ±1.4 | %94.2 | +0.002 | 0.109 | 0.221 | - | - |
| Yarı | 5.5 Alt/Üst | 944 | %92.3 ±1.7 | %92.3 | +0.046 | 0.136 | 0.252 | - | - |
| Yarı | 6.5 Alt/Üst | 944 | %97.0 ±1.1 | %97.0 | +0.027 | 0.056 | 0.125 | - | - |
| Yarı | İY 0.5 Üst | 408 | %71.6 ±4.4 | %71.6 | +0.019 | 0.399 | 0.588 | - | - |
| Yarı | İY KG | 408 | %80.4 ±3.9 | %80.4 | +0.005 | 0.314 | 0.492 | - | - |
| Yarı | 2Y KG | 408 | %70.1 ±4.4 | %70.1 | +0.004 | 0.417 | 0.608 | - | - |
| Yarı | İki Yarıda 1.5 Üst | 408 | %81.6 ±3.8 | %81.6 | +0.021 | 0.294 | 0.466 | - | - |
| Yarı | Gol aralığı | 410 | %43.7 ±4.8 | %44.4 | +0.015 | 0.671 | 1.213 | - | - |
| Yarı | İY skoru | 930 | %29.5 ±2.9 | %27.5 | +0.020 | 0.815 | 1.975 | - | - |
| Yarı | 2Y skoru | 930 | %19.8 ±2.6 | %20.2 | +0.009 | 0.873 | 2.284 | - | - |

Kalibrasyon tablolarında gerçekleşenin yanındaki aralık 95% Wilson aralığıdır; tahmin bu aralığın dışındaysa bant "dışında" diye işaretlenir (ortalama sapma düşük olasılık bantlarındaki hatayı gizleyebilir).

### Kalibrasyon: MS (her seçim ayrı) (ortalama sapma %1.0)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 209 | %6.5 | %3.8 (%2.0-7.4) | aralıkta |
| %10-20 | 553 | %16.0 | %14.8 (%12.1-18.0) | aralıkta |
| %20-30 | 1447 | %25.2 | %26.0 (%23.8-28.3) | aralıkta |
| %30-40 | 654 | %34.4 | %33.5 (%30.0-37.2) | aralıkta |
| %40-50 | 429 | %44.8 | %44.8 (%40.1-49.5) | aralıkta |
| %50-60 | 322 | %54.6 | %55.0 (%49.5-60.3) | aralıkta |
| %60-70 | 178 | %64.6 | %65.7 (%58.5-72.3) | aralıkta |
| %70-80 | 117 | %75.1 | %76.1 (%67.6-82.9) | aralıkta |
| %80-90 | 58 | %85.0 | %91.4 (%81.4-96.3) | aralıkta |
| %90-100 | 17 | %92.7 | %88.2 (%65.7-96.7) | aralıkta |

### Kalibrasyon: 2.5 Üst (ortalama sapma %2.5)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %20-30 | 7 | %29.1 | %14.3 (%2.6-51.3) | aralıkta |
| %30-40 | 54 | %36.3 | %37.0 (%25.4-50.4) | aralıkta |
| %40-50 | 222 | %46.0 | %39.6 (%33.4-46.2) | aralıkta |
| %50-60 | 429 | %54.7 | %53.1 (%48.4-57.8) | aralıkta |
| %60-70 | 231 | %64.3 | %64.5 (%58.1-70.4) | aralıkta |
| %70-80 | 73 | %73.9 | %69.9 (%58.6-79.2) | aralıkta |
| %80-90 | 12 | %82.6 | %83.3 (%55.2-95.3) | aralıkta |

### Kalibrasyon: KG Var (ortalama sapma %0.8)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %20-30 | 1 | %28.1 | %0.0 (%0.0-79.3) | aralıkta |
| %30-40 | 28 | %37.7 | %42.9 (%26.5-60.9) | aralıkta |
| %40-50 | 181 | %46.3 | %48.1 (%40.9-55.3) | aralıkta |
| %50-60 | 590 | %55.2 | %55.4 (%51.4-59.4) | aralıkta |
| %60-70 | 208 | %63.4 | %63.0 (%56.2-69.3) | aralıkta |
| %70-80 | 20 | %72.6 | %75.0 (%53.1-88.8) | aralıkta |

### Kalibrasyon: İY/MS (her seçim ayrı) (ortalama sapma %0.2)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 6715 | %4.4 | %4.3 (%3.9-4.9) | aralıkta |
| %10-20 | 3534 | %14.7 | %14.7 (%13.6-15.9) | aralıkta |
| %20-30 | 865 | %23.8 | %23.4 (%20.7-26.3) | aralıkta |
| %30-40 | 379 | %34.2 | %33.8 (%29.2-38.7) | aralıkta |
| %40-50 | 170 | %44.1 | %44.7 (%37.4-52.2) | aralıkta |
| %50-60 | 87 | %53.9 | %60.9 (%50.4-70.5) | aralıkta |
| %60-70 | 45 | %64.2 | %73.3 (%59.0-84.0) | aralıkta |
| %70-80 | 12 | %74.1 | %58.3 (%32.0-80.7) | aralıkta |
| %80-90 | 1 | %82.2 | %100.0 (%20.7-100.0) | aralıkta |

### Kalibrasyon: İki Yarıda KG Var (ortalama sapma %0.7)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 934 | %5.7 | %5.9 (%4.6-7.6) | aralıkta |
| %10-20 | 80 | %12.0 | %5.0 (%2.0-12.2) | aralıkta |

### Kalibrasyon: 5.5 Üst (ortalama sapma %0.9)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 721 | %5.8 | %5.1 (%3.7-7.0) | aralıkta |
| %10-20 | 194 | %13.2 | %14.4 (%10.2-20.1) | aralıkta |
| %20-30 | 26 | %23.4 | %26.9 (%13.7-46.1) | aralıkta |
| %30-40 | 3 | %32.0 | %33.3 (%6.1-79.2) | aralıkta |

## Seçimler: CLV ve sanal kâr/zarar (sabit 1 birim)

CLV: alınan oran × kapanış adil olasılığı − 1 (pozitif = kapanıştan iyi fiyat alındı). Uzun vadede kârı en iyi öngören ölçü budur; kâr/zarar çok daha gürültülüdür.

| Tür | Seçim | Sonuçlanan | Tutan | Ort. oran | Kâr (birim) | ROI | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 5 | 5 | 2 | 3.60 | +0.89 | +%17.8 ±151.9 | −%23.40 ±7.33 (n 3) |
| Düşük eşikli ayrı liste (EV ≥ -%8; değer değil, beklenen getiri eksi) | 19 | 17 | 3 | 5.80 | -8.41 | −%49.5 ±57.5 | −%20.05 ±6.22 (n 15) |
| Maç başına en olası seçenek (bilgi, oynanmaz) | 1332 | 1249 | 667 | 1.62 | -247.72 | −%19.8 ±4.5 | −%17.74 ±0.33 (n 1221) |
| Motor değerli seçimi (kayıt anındaki eşik) | 4 | 4 | 1 | 3.54 | -1.95 | −%48.8 ±100.4 | −%26.80 ±5.28 (n 2) |
| Anlık Nesine gecikme uyarısı (taze borsa fiyatına göre ≥ %4) | 1 | 1 | 0 | 2.55 | -1.00 | −%100.0 ±0.0 | - (n 0) |
| Yarı Motoru değerli seçimi (İY, İY/MS; kayıt anındaki eşik) | 1 | 1 | 0 | 6.55 | -1.00 | −%100.0 ±0.0 | −%21.20 (n 1) |

### 1,80 dahil, 5,00 hariç seçimler

Aynı seçim farklı türlerde yer alabilir. Satırlar toplanmaz. İsabet ve ROI yalnız sonuçlanan seçimleri, CLV ise sonraki fiyatı bulunan seçimleri kapsar. Az sayıda seçimden kalıcı avantaj çıkarılamaz.

| Tür | Sonuçlanan | İsabet | ROI | CLV sayısı | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 4 | %50.0 | +%47.2 | 2 | −%23.05 |
| Düşük eşikli ayrı liste (EV ≥ -%8; değer değil, beklenen getiri eksi) | 9 | %22.2 | −%21.9 | 10 | −%18.82 |
| Maç başına en olası seçenek (bilgi, oynanmaz) | 149 | %30.9 | −%25.6 | 151 | −%19.74 |
| Motor değerli seçimi (kayıt anındaki eşik) | 3 | %33.3 | −%31.7 | 1 | −%29.50 |
| Anlık Nesine gecikme uyarısı (taze borsa fiyatına göre ≥ %4) | 1 | %0.0 | −%100.0 | 0 | - |

> Sonuçlanan seçim 200'den az olan türlerde ROI tamamen şansa açık; ± aralığı sıfırı içeriyorsa kâr da zarar da kanıt değildir.

## İlk 11 güncellemesi

Geç veya zamanı doğrulanamayan 24 maç ölçüm dışında. Maç öncesi ilk 11 kaydı olan maç: 466; eksik etkisi uygulanan (fiyat ilk 11'den önce alınmış ve düzenli oyuncu eksiği var): 7. Fark: güncel tahminin log-loss'u − ilk tahminin (negatif = güncelleme iyileştirdi). Üreten: `scripts/ilk11_guncelle.py`.

- 410: kadro öncesi olduğu doğrulanmayan fiyat.
- 49: takım geçmişi yetersiz (en az 5 önceki ilk 11 gerekli).

75 dakikalık muhafazakâr sınırı geçmek, fiyatın kadroyu kesin içerdiğini kanıtlamaz.

| Pazar | Maç | Log-loss farkı |
| --- | ---: | ---: |
| MS (1X2) | 7 | -0.0091 ±0.0271 |
| 2.5 Alt/Üst | 2 | +0.0012 ±0.0095 |
| KG | 2 | -0.0030 ±0.0001 |
| İY (1X2) | 7 | -0.0125 ±0.0196 |

### Erken fiyatla kadro deneyi

212 maç önü eşleştirme; 206 doğrulanmış sonuç. Aynı erken fiyatla kadrolu/kadrosuz tahmin; en güncel tahminle kıyas değildir. Yalnız yeni zaman damgalı kayıtlar. Ana tahmin ve seçimler değiştirilmez.

| Pazar | Maç | Log-loss farkı |
| --- | ---: | ---: |
| MS (1X2) | 206 | +0.0023 ±0.0034 |
| 2.5 Alt/Üst | 205 | +0.0003 ±0.0035 |
| KG | 205 | -0.0017 ±0.0021 |
| 2.5 Üst + KG Var | 21 | -0.0025 ±0.0065 |
| İY (1X2) | 206 | +0.0012 ±0.0028 |

Birleşik pazar yalnız ilk 11 öncesi gol fiyatı ve iki kayıtlı ortak olasılık varsa ölçülür. Eski kayıtlar tekil olasılıkların çarpımıyla tamamlanmaz.

### Düzenli kalecisi eksik takımların maçları

Aynı maçta başka eksikler de olabilir. Fark tüm kadro güncellemesini ölçer. Küçük örneklemlerden kaleci etkisi çıkarılamaz.

| Kayıt | Pazar | Maç | Log-loss farkı |
|---|---|---:|---:|
| Erken fiyat | 2.5 Alt/Üst | 47 | -0.0018 |
| Erken fiyat | KG | 47 | -0.0052 |
| Erken fiyat | 2.5 Üst + KG Var | 2 | +0.0070 |
