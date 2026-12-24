# İleriye dönük kayıt: tüm dönem

Maçlar başlamadan önce kaydedilen tahminlerin gerçek sonuçlarla karşılaştırması. Kaynak: `data/ileri_kayit/`, üreten: `scripts/ileri_kayit.py` (`ileri-kayit` iş akışı). Haftalık dosyalar: `haftalik/`. Aynı anda kaydedilen oran kıyası: [PIYASA.md](PIYASA.md). [Günlük ilk 1, 3, 5 ve 10](GUNLUK_SIRALAMA.md). Pazar pazar kör test: [KOR_PAZAR.md](KOR_PAZAR.md). Yarı pazarlarında Nesine oranının kapanışa göre değeri: [YARI_KAPANIS.md](YARI_KAPANIS.md).

**Maç önü veri kanıtı:** ESPN ilk 11 446 maç (mevki bilgisi kullanılabilir 360 maç); Premier League FPL durum bilgisi 18 maç. Ham gözlemler `mac_onu.jsonl` dosyalarında; tahmin başarısı sayımına dahil değil.

Pro Motoru maç öncesi 1X2 kaydı: 281. Aynı karar penceresinde sonuçlanan ortak maç: 176. Ortak maçlarda log-loss (Pro / Kapanış): 0.9727 / 0.9652. Eşli fark: örneklem küçük (en az 500 eşli maç gerekir): üstünlük iddiası yok.

**Pro ek lig deneyi:** 4 zaman damgalı kayıt (ARG: 1, USA: 3). Yalnız önceki skorlar; ana performansa ve seçimlere dahil değildir. Ham kayıt: `pro_golge.jsonl`.

[Günlük karneler](gunluk/) · [Haftalık karneler](haftalik/) · [Aylık karneler](aylik/) · [Motor ve oran paneli](PANEL.md)

Kayıtlı maç: 1499, sonucu doğrulanan: 1341, sonuç bekleyen ya da doğrulanamayan: 158. Seçim: 1371.
LiveScore üzerinden doğrulanan sonuç: 678.
Nesine sonuç akışından (ev bilgisayarı, maç koduyla) doğrulanan sonuç: 37.
İki kaynak bağlantısıyla elle doğrulanan sonuç: 28.
İlk yarı skoru doğrulanan: 1324/1341 (İY, İY/MS ve yarı seçimleri yalnız bunlarda sonuçlanır).
Çalışma: 398; Nesine erişilemeyen: 1; ESPN günü okunamayan: 0.
Son sonuç turu (2026-12-24T04:18:10+00:00): 140 arandı, 1 eklendi; 137 bitmiş ESPN maçına eşleşmedi, 2 skor teyidi yok, 0 özet erişim hatası.
Son tur saatine göre açık kayıtlar: 15 başlamamış, 0 ilk 90 dakikada, 139 arama penceresinde ama doğrulanmamış, 4 arama penceresinden eski.

## Pazar bazında isabet ve kalibrasyon

İlk kayıtlar kullanılır. Yarı Motoru, Kapanış Motoru’nun skor dağılımını kullanır. Son iki sütun yalnızca her iki tarafta da fiyat veya tahmin bulunan aynı maçları karşılaştırır. Brier ve log-loss için düşük değer daha iyidir. Taban: hep en sık sonucu söyleyen tahminin isabeti; nadir pazarlarda (5.5/6.5 Üst gibi) isabet bu tabandan ibaret olabilir. Beceri: dönemin gerçek frekanslarını sabit tahmin etmeye göre Brier beceri skoru (0 = tabandan iyi değil, pozitif = daha iyi).

| Motor | Pazar | Maç | İsabet | Taban | Beceri | Brier | Log-loss | Ortak maç | Ortak log-loss (motor / piyasa) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Kapanış | MS (1X2) | 1341 | %54.1 ±2.7 | %43.7 | +0.129 | 0.565 | 0.950 | 1328 | 0.949 / 0.943 |
| Kapanış | 1.5 Alt/Üst | 1037 | %77.5 ±2.5 | %77.5 | +0.023 | 0.340 | 0.522 | - | - |
| Kapanış | 2.5 Alt/Üst | 1037 | %59.5 ±3.0 | %53.0 | +0.047 | 0.475 | 0.667 | 948 | 0.667 / 0.667 |
| Kapanış | 3.5 Alt/Üst | 1037 | %66.8 ±2.9 | %65.8 | +0.052 | 0.427 | 0.617 | - | - |
| Kapanış | KG | 1037 | %56.8 ±3.0 | %55.4 | +0.016 | 0.486 | 0.679 | - | - |
| Kapanış | Ev 1.5 Üst | 1037 | %63.9 ±2.9 | %56.4 | +0.100 | 0.442 | 0.633 | - | - |
| Kapanış | Dep 1.5 Üst | 1037 | %68.0 ±2.8 | %63.3 | +0.100 | 0.418 | 0.607 | - | - |
| Yarı | İY (1X2) | 1324 | %46.7 ±2.7 | %37.7 | +0.071 | 0.614 | 1.015 | - | - |
| Yarı | 2Y (1X2) | 1112 | %47.7 ±2.9 | %38.7 | +0.072 | 0.614 | 1.020 | - | - |
| Yarı | İY/MS | 1324 | %34.2 ±2.6 | %26.1 | +0.061 | 0.786 | 1.840 | - | - |
| Yarı | İY 1.5 Üst | 1022 | %65.2 ±2.9 | %65.1 | +0.018 | 0.446 | 0.638 | - | - |
| Yarı | 2Y 1.5 Üst | 1022 | %56.7 ±3.0 | %52.7 | +0.017 | 0.490 | 0.683 | - | - |
| Yarı | İki Yarıda KG | 1022 | %94.1 ±1.4 | %94.1 | +0.002 | 0.110 | 0.222 | - | - |
| Yarı | 5.5 Alt/Üst | 953 | %92.2 ±1.7 | %92.2 | +0.045 | 0.137 | 0.253 | - | - |
| Yarı | 6.5 Alt/Üst | 953 | %97.1 ±1.1 | %97.1 | +0.026 | 0.056 | 0.124 | - | - |
| Yarı | İY 0.5 Üst | 416 | %71.4 ±4.3 | %71.4 | +0.017 | 0.401 | 0.591 | - | - |
| Yarı | İY KG | 416 | %80.3 ±3.8 | %80.3 | +0.006 | 0.315 | 0.493 | - | - |
| Yarı | 2Y KG | 416 | %70.4 ±4.4 | %70.4 | +0.006 | 0.414 | 0.604 | - | - |
| Yarı | İki Yarıda 1.5 Üst | 416 | %81.7 ±3.7 | %81.7 | +0.020 | 0.293 | 0.465 | - | - |
| Yarı | Gol aralığı | 419 | %43.4 ±4.7 | %44.2 | +0.015 | 0.673 | 1.218 | - | - |
| Yarı | İY skoru | 938 | %29.5 ±2.9 | %27.6 | +0.020 | 0.815 | 1.975 | - | - |
| Yarı | 2Y skoru | 938 | %19.9 ±2.6 | %20.4 | +0.009 | 0.872 | 2.279 | - | - |

Kalibrasyon tablolarında gerçekleşenin yanındaki aralık 95% Wilson aralığıdır; tahmin bu aralığın dışındaysa bant "dışında" diye işaretlenir (ortalama sapma düşük olasılık bantlarındaki hatayı gizleyebilir).

### Kalibrasyon: MS (her seçim ayrı) (ortalama sapma %0.9)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 215 | %6.5 | %4.2 (%2.2-7.8) | aralıkta |
| %10-20 | 562 | %16.1 | %14.9 (%12.2-18.1) | aralıkta |
| %20-30 | 1458 | %25.2 | %25.9 (%23.7-28.2) | aralıkta |
| %30-40 | 654 | %34.4 | %33.5 (%30.0-37.2) | aralıkta |
| %40-50 | 432 | %44.8 | %44.7 (%40.1-49.4) | aralıkta |
| %50-60 | 325 | %54.6 | %55.4 (%49.9-60.7) | aralıkta |
| %60-70 | 181 | %64.6 | %65.2 (%58.0-71.8) | aralıkta |
| %70-80 | 118 | %75.1 | %76.3 (%67.8-83.0) | aralıkta |
| %80-90 | 60 | %85.0 | %90.0 (%79.9-95.3) | aralıkta |
| %90-100 | 18 | %92.7 | %88.9 (%67.2-96.9) | aralıkta |

### Kalibrasyon: 2.5 Üst (ortalama sapma %2.8)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %20-30 | 7 | %29.1 | %14.3 (%2.6-51.3) | aralıkta |
| %30-40 | 54 | %36.3 | %37.0 (%25.4-50.4) | aralıkta |
| %40-50 | 224 | %46.0 | %39.3 (%33.1-45.8) | dışında |
| %50-60 | 434 | %54.7 | %53.0 (%48.3-57.6) | aralıkta |
| %60-70 | 232 | %64.3 | %64.7 (%58.3-70.5) | aralıkta |
| %70-80 | 74 | %73.9 | %68.9 (%57.7-78.3) | aralıkta |
| %80-90 | 12 | %82.6 | %83.3 (%55.2-95.3) | aralıkta |

### Kalibrasyon: KG Var (ortalama sapma %0.5)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %20-30 | 1 | %28.1 | %0.0 (%0.0-79.3) | aralıkta |
| %30-40 | 29 | %37.8 | %41.4 (%25.5-59.3) | aralıkta |
| %40-50 | 182 | %46.3 | %47.8 (%40.7-55.0) | aralıkta |
| %50-60 | 596 | %55.2 | %55.2 (%51.2-59.1) | aralıkta |
| %60-70 | 209 | %63.4 | %63.2 (%56.4-69.4) | aralıkta |
| %70-80 | 20 | %72.6 | %75.0 (%53.1-88.8) | aralıkta |

### Kalibrasyon: İY/MS (her seçim ayrı) (ortalama sapma %0.2)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 6784 | %4.4 | %4.3 (%3.9-4.9) | aralıkta |
| %10-20 | 3560 | %14.7 | %14.7 (%13.6-15.9) | aralıkta |
| %20-30 | 870 | %23.8 | %23.2 (%20.5-26.1) | aralıkta |
| %30-40 | 382 | %34.2 | %33.8 (%29.2-38.7) | aralıkta |
| %40-50 | 172 | %44.2 | %44.8 (%37.5-52.2) | aralıkta |
| %50-60 | 88 | %53.9 | %61.4 (%50.9-70.9) | aralıkta |
| %60-70 | 46 | %64.2 | %71.7 (%57.5-82.7) | aralıkta |
| %70-80 | 13 | %74.3 | %61.5 (%35.5-82.3) | aralıkta |
| %80-90 | 1 | %82.2 | %100.0 (%20.7-100.0) | aralıkta |

### Kalibrasyon: İki Yarıda KG Var (ortalama sapma %0.8)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 942 | %5.7 | %5.9 (%4.6-7.6) | aralıkta |
| %10-20 | 80 | %12.0 | %5.0 (%2.0-12.2) | aralıkta |

### Kalibrasyon: 5.5 Üst (ortalama sapma %0.8)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 728 | %5.8 | %5.2 (%3.8-7.1) | aralıkta |
| %10-20 | 196 | %13.3 | %14.3 (%10.1-19.9) | aralıkta |
| %20-30 | 26 | %23.4 | %26.9 (%13.7-46.1) | aralıkta |
| %30-40 | 3 | %32.0 | %33.3 (%6.1-79.2) | aralıkta |

## Seçimler: CLV ve sanal kâr/zarar (sabit 1 birim)

CLV: alınan oran × kapanış adil olasılığı − 1 (pozitif = kapanıştan iyi fiyat alındı). Uzun vadede kârı en iyi öngören ölçü budur; kâr/zarar çok daha gürültülüdür.

| Tür | Seçim | Sonuçlanan | Tutan | Ort. oran | Kâr (birim) | ROI | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 5 | 5 | 2 | 3.60 | +0.89 | +%17.8 ±151.9 | −%23.40 ±7.33 (n 3) |
| Düşük eşikli ayrı liste (EV ≥ -%8; değer değil, beklenen getiri eksi) | 19 | 17 | 3 | 5.80 | -8.41 | −%49.5 ±57.5 | −%20.05 ±6.22 (n 15) |
| Maç başına en olası seçenek (bilgi, oynanmaz) | 1341 | 1259 | 674 | 1.62 | -247.42 | −%19.7 ±4.4 | −%17.75 ±0.33 (n 1223) |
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

212 maç önü eşleştirme; 208 doğrulanmış sonuç. Aynı erken fiyatla kadrolu/kadrosuz tahmin; en güncel tahminle kıyas değildir. Yalnız yeni zaman damgalı kayıtlar. Ana tahmin ve seçimler değiştirilmez.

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
