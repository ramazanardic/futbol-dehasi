# İleriye dönük kayıt: tüm dönem

Maçlar başlamadan önce kaydedilen tahminlerin gerçek sonuçlarla karşılaştırması. Kaynak: `data/ileri_kayit/`, üreten: `scripts/ileri_kayit.py` (`ileri-kayit` iş akışı). Haftalık dosyalar: `haftalik/`. Aynı anda kaydedilen oran kıyası: [PIYASA.md](PIYASA.md). [Günlük ilk 1, 3, 5 ve 10](GUNLUK_SIRALAMA.md). Pazar pazar kör test: [KOR_PAZAR.md](KOR_PAZAR.md). Yarı pazarlarında Nesine oranının kapanışa göre değeri: [YARI_KAPANIS.md](YARI_KAPANIS.md).

**Maç önü veri kanıtı:** ESPN ilk 11 536 maç (mevki bilgisi kullanılabilir 438 maç); Premier League FPL durum bilgisi 27 maç. Ham gözlemler `mac_onu.jsonl` dosyalarında; tahmin başarısı sayımına dahil değil.

Pro Motoru maç öncesi 1X2 kaydı: 345. Aynı karar penceresinde sonuçlanan ortak maç: 239. Ortak maçlarda log-loss (Pro / Kapanış): 1.0026 / 0.9975. Eşli fark: örneklem küçük (en az 500 eşli maç gerekir): üstünlük iddiası yok.

**Pro ek lig deneyi:** 4 zaman damgalı kayıt (ARG: 1, USA: 3). Yalnız önceki skorlar; ana performansa ve seçimlere dahil değildir. Ham kayıt: `pro_golge.jsonl`.

[Günlük karneler](gunluk/) · [Haftalık karneler](haftalik/) · [Aylık karneler](aylik/) · [Motor ve oran paneli](PANEL.md)

Kayıtlı maç: 1754, sonucu doğrulanan: 1635, sonuç bekleyen ya da doğrulanamayan: 119. Seçim: 1658.
LiveScore üzerinden doğrulanan sonuç: 709.
Nesine sonuç akışından (maç koduyla) doğrulanan sonuç: 212.
Depodaki football-data lig dosyalarından doğrulanan sonuç: 2.
İki kaynak bağlantısıyla elle doğrulanan sonuç: 28.
İlk yarı skoru doğrulanan: 1616/1635 (İY, İY/MS ve yarı seçimleri yalnız bunlarda sonuçlanır).
Çalışma: 517; Nesine erişilemeyen: 1; ESPN günü okunamayan: 0.
Son sonuç turu (2026-12-27T20:45:31+00:00): 93 arandı, 7 eklendi; 90 bitmiş ESPN maçına eşleşmedi, 1 skor teyidi yok, 0 özet erişim hatası.
Son tur saatine göre açık kayıtlar: 3 başlamamış, 6 ilk 90 dakikada, 86 arama penceresinde ama doğrulanmamış, 24 arama penceresinden eski.

## Pazar bazında isabet ve kalibrasyon

İlk kayıtlar kullanılır. Yarı Motoru, Kapanış Motoru’nun skor dağılımını kullanır. Son iki sütun yalnızca her iki tarafta da fiyat veya tahmin bulunan aynı maçları karşılaştırır. Brier ve log-loss için düşük değer daha iyidir. Taban: hep en sık sonucu söyleyen tahminin isabeti; nadir pazarlarda (5.5/6.5 Üst gibi) isabet bu tabandan ibaret olabilir. Beceri: dönemin gerçek frekanslarını sabit tahmin etmeye göre Brier beceri skoru (0 = tabandan iyi değil, pozitif = daha iyi).

| Motor | Pazar | Maç | İsabet | Taban | Beceri | Brier | Log-loss | Ortak maç | Ortak log-loss (motor / piyasa) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Kapanış | MS (1X2) | 1635 | %53.8 ±2.4 | %43.3 | +0.125 | 0.568 | 0.956 | 1622 | 0.955 / 0.950 |
| Kapanış | 1.5 Alt/Üst | 1215 | %77.9 ±2.3 | %77.9 | +0.024 | 0.337 | 0.518 | - | - |
| Kapanış | 2.5 Alt/Üst | 1215 | %59.6 ±2.8 | %53.5 | +0.047 | 0.474 | 0.667 | 1126 | 0.666 / 0.666 |
| Kapanış | 3.5 Alt/Üst | 1215 | %67.2 ±2.6 | %66.1 | +0.052 | 0.425 | 0.614 | - | - |
| Kapanış | KG | 1215 | %56.3 ±2.8 | %54.7 | +0.016 | 0.488 | 0.681 | - | - |
| Kapanış | Ev 1.5 Üst | 1215 | %63.9 ±2.7 | %55.8 | +0.100 | 0.444 | 0.634 | - | - |
| Kapanış | Dep 1.5 Üst | 1215 | %68.1 ±2.6 | %63.5 | +0.099 | 0.418 | 0.606 | - | - |
| Yarı | İY (1X2) | 1616 | %47.0 ±2.4 | %38.7 | +0.071 | 0.613 | 1.014 | - | - |
| Yarı | 2Y (1X2) | 1404 | %47.2 ±2.6 | %39.0 | +0.068 | 0.617 | 1.025 | - | - |
| Yarı | İY/MS | 1616 | %34.2 ±2.3 | %25.8 | +0.060 | 0.788 | 1.838 | - | - |
| Yarı | İY 1.5 Üst | 1198 | %64.4 ±2.7 | %64.2 | +0.018 | 0.451 | 0.643 | - | - |
| Yarı | 2Y 1.5 Üst | 1198 | %56.4 ±2.8 | %53.4 | +0.017 | 0.489 | 0.682 | - | - |
| Yarı | İki Yarıda KG | 1198 | %94.2 ±1.3 | %94.2 | +0.004 | 0.108 | 0.218 | - | - |
| Yarı | 5.5 Alt/Üst | 1131 | %92.7 ±1.5 | %92.7 | +0.040 | 0.129 | 0.243 | - | - |
| Yarı | 6.5 Alt/Üst | 1131 | %97.5 ±0.9 | %97.5 | +0.022 | 0.047 | 0.109 | - | - |
| Yarı | İY 0.5 Üst | 593 | %71.8 ±3.6 | %71.8 | +0.013 | 0.399 | 0.589 | - | - |
| Yarı | İY KG | 593 | %78.1 ±3.3 | %78.1 | +0.011 | 0.339 | 0.520 | - | - |
| Yarı | 2Y KG | 593 | %73.5 ±3.6 | %73.5 | +0.005 | 0.387 | 0.575 | - | - |
| Yarı | İki Yarıda 1.5 Üst | 593 | %82.1 ±3.1 | %82.1 | +0.017 | 0.289 | 0.460 | - | - |
| Yarı | Gol aralığı | 598 | %44.8 ±4.0 | %45.2 | +0.016 | 0.665 | 1.203 | - | - |
| Yarı | İY skoru | 1114 | %29.3 ±2.7 | %27.6 | +0.019 | 0.818 | 1.995 | - | - |
| Yarı | 2Y skoru | 1114 | %20.4 ±2.4 | %20.7 | +0.008 | 0.870 | 2.266 | - | - |

Kalibrasyon tablolarında gerçekleşenin yanındaki aralık 95% Wilson aralığıdır; tahmin bu aralığın dışındaysa bant "dışında" diye işaretlenir (ortalama sapma düşük olasılık bantlarındaki hatayı gizleyebilir).

### Kalibrasyon: MS (her seçim ayrı) (ortalama sapma %0.7)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 241 | %6.6 | %3.7 (%2.0-6.9) | aralıkta |
| %10-20 | 674 | %16.0 | %15.1 (%12.6-18.0) | aralıkta |
| %20-30 | 1804 | %25.2 | %25.6 (%23.6-27.6) | aralıkta |
| %30-40 | 802 | %34.4 | %34.3 (%31.1-37.6) | aralıkta |
| %40-50 | 525 | %44.7 | %44.0 (%39.8-48.3) | aralıkta |
| %50-60 | 409 | %54.6 | %56.0 (%51.1-60.7) | aralıkta |
| %60-70 | 225 | %64.4 | %65.3 (%58.9-71.2) | aralıkta |
| %70-80 | 140 | %74.9 | %75.0 (%67.2-81.4) | aralıkta |
| %80-90 | 66 | %84.9 | %89.4 (%79.7-94.8) | aralıkta |
| %90-100 | 19 | %92.7 | %89.5 (%68.6-97.1) | aralıkta |

### Kalibrasyon: 2.5 Üst (ortalama sapma %2.8)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %20-30 | 8 | %29.1 | %12.5 (%2.2-47.1) | aralıkta |
| %30-40 | 66 | %36.1 | %37.9 (%27.1-49.9) | aralıkta |
| %40-50 | 252 | %45.9 | %39.7 (%33.8-45.8) | dışında |
| %50-60 | 517 | %54.8 | %53.2 (%48.9-57.5) | aralıkta |
| %60-70 | 281 | %64.2 | %65.5 (%59.7-70.8) | aralıkta |
| %70-80 | 79 | %74.0 | %69.6 (%58.8-78.7) | aralıkta |
| %80-90 | 12 | %82.6 | %83.3 (%55.2-95.3) | aralıkta |

### Kalibrasyon: KG Var (ortalama sapma %0.9)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %20-30 | 1 | %28.1 | %0.0 (%0.0-79.3) | aralıkta |
| %30-40 | 30 | %37.8 | %40.0 (%24.6-57.7) | aralıkta |
| %40-50 | 212 | %46.4 | %47.2 (%40.6-53.9) | aralıkta |
| %50-60 | 706 | %55.2 | %54.2 (%50.6-57.9) | aralıkta |
| %60-70 | 246 | %63.3 | %63.0 (%56.8-68.8) | aralıkta |
| %70-80 | 20 | %72.6 | %75.0 (%53.1-88.8) | aralıkta |

### Kalibrasyon: İY/MS (her seçim ayrı) (ortalama sapma %0.2)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 8253 | %4.4 | %4.3 (%3.9-4.8) | aralıkta |
| %10-20 | 4365 | %14.7 | %14.7 (%13.6-15.7) | aralıkta |
| %20-30 | 1069 | %23.8 | %23.6 (%21.1-26.2) | aralıkta |
| %30-40 | 481 | %34.2 | %35.1 (%31.0-39.5) | aralıkta |
| %40-50 | 211 | %44.1 | %43.6 (%37.1-50.3) | aralıkta |
| %50-60 | 101 | %53.9 | %59.4 (%49.7-68.5) | aralıkta |
| %60-70 | 49 | %64.3 | %73.5 (%59.7-83.8) | aralıkta |
| %70-80 | 14 | %74.4 | %64.3 (%38.8-83.7) | aralıkta |
| %80-90 | 1 | %82.2 | %100.0 (%20.7-100.0) | aralıkta |

### Kalibrasyon: İki Yarıda KG Var (ortalama sapma %0.4)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 1113 | %5.8 | %5.8 (%4.5-7.3) | aralıkta |
| %10-20 | 85 | %11.9 | %5.9 (%2.5-13.0) | aralıkta |

### Kalibrasyon: 5.5 Üst (ortalama sapma %0.7)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 870 | %5.9 | %5.1 (%3.8-6.7) | aralıkta |
| %10-20 | 231 | %13.2 | %13.0 (%9.3-17.9) | aralıkta |
| %20-30 | 27 | %23.3 | %25.9 (%13.2-44.7) | aralıkta |
| %30-40 | 3 | %32.0 | %33.3 (%6.1-79.2) | aralıkta |

## Seçimler: CLV ve sanal kâr/zarar (sabit 1 birim)

CLV: alınan oran × kapanış adil olasılığı − 1 (pozitif = kapanıştan iyi fiyat alındı). Uzun vadede kârı en iyi öngören ölçü budur; kâr/zarar çok daha gürültülüdür.

| Tür | Seçim | Sonuçlanan | Tutan | Ort. oran | Kâr (birim) | ROI | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 5 | 5 | 1 | 3.65 | -2.95 | −%59.0 ±80.4 | −%24.43 ±5.56 (n 3) |
| Düşük eşikli ayrı liste (EV ≥ -%8; değer değil, beklenen getiri eksi) | 24 | 24 | 6 | 5.17 | -8.99 | −%37.5 ±47.8 | −%20.37 ±4.72 (n 20) |
| Maç başına en olası seçenek (bilgi, oynanmaz) | 1622 | 1604 | 878 | 1.59 | -293.53 | −%18.3 ±3.9 | −%17.61 ±0.28 (n 1496) |
| Motor değerli seçimi (kayıt anındaki eşik) | 5 | 5 | 1 | 3.65 | -2.95 | −%59.0 ±80.4 | −%24.43 ±5.56 (n 3) |
| Anlık Nesine gecikme uyarısı (taze borsa fiyatına göre ≥ %4) | 1 | 1 | 0 | 2.55 | -1.00 | −%100.0 ±0.0 | - (n 0) |
| Yarı Motoru değerli seçimi (İY, İY/MS; kayıt anındaki eşik) | 1 | 1 | 0 | 6.55 | -1.00 | −%100.0 ±0.0 | −%21.20 (n 1) |

### 1,80 dahil, 5,00 hariç seçimler

Aynı seçim farklı türlerde yer alabilir. Satırlar toplanmaz. İsabet ve ROI yalnız sonuçlanan seçimleri, CLV ise sonraki fiyatı bulunan seçimleri kapsar. Az sayıda seçimden kalıcı avantaj çıkarılamaz.

| Tür | Sonuçlanan | İsabet | ROI | CLV sayısı | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 4 | %25.0 | −%48.8 | 2 | −%24.59 |
| Düşük eşikli ayrı liste (EV ≥ -%8; değer değil, beklenen getiri eksi) | 14 | %28.6 | −%16.4 | 14 | −%19.17 |
| Maç başına en olası seçenek (bilgi, oynanmaz) | 196 | %33.2 | −%23.6 | 184 | −%19.38 |
| Motor değerli seçimi (kayıt anındaki eşik) | 4 | %25.0 | −%48.8 | 2 | −%24.59 |
| Anlık Nesine gecikme uyarısı (taze borsa fiyatına göre ≥ %4) | 1 | %0.0 | −%100.0 | 0 | - |

> Sonuçlanan seçim 200'den az olan türlerde ROI tamamen şansa açık; ± aralığı sıfırı içeriyorsa kâr da zarar da kanıt değildir.

## İlk 11 güncellemesi

Geç veya zamanı doğrulanamayan 24 maç ölçüm dışında. Maç öncesi ilk 11 kaydı olan maç: 554; eksik etkisi uygulanan (fiyat ilk 11'den önce alınmış ve düzenli oyuncu eksiği var): 11. Fark: güncel tahminin log-loss'u − ilk tahminin (negatif = güncelleme iyileştirdi). Üreten: `scripts/ilk11_guncelle.py`.

- 494: kadro öncesi olduğu doğrulanmayan fiyat.
- 49: takım geçmişi yetersiz (en az 5 önceki ilk 11 gerekli).

75 dakikalık muhafazakâr sınırı geçmek, fiyatın kadroyu kesin içerdiğini kanıtlamaz.

| Pazar | Maç | Log-loss farkı |
| --- | ---: | ---: |
| MS (1X2) | 11 | -0.0073 ±0.0171 |
| 2.5 Alt/Üst | 6 | -0.0002 ±0.0093 |
| KG | 6 | -0.0042 ±0.0056 |
| 2.5 Üst + KG Var | 4 | -0.0038 ±0.0123 |
| İY (1X2) | 11 | -0.0068 ±0.0133 |

### Erken fiyatla kadro deneyi

295 maç önü eşleştirme; 292 doğrulanmış sonuç. Aynı erken fiyatla kadrolu/kadrosuz tahmin; en güncel tahminle kıyas değildir. Yalnız yeni zaman damgalı kayıtlar. Ana tahmin ve seçimler değiştirilmez.

| Pazar | Maç | Log-loss farkı |
| --- | ---: | ---: |
| MS (1X2) | 292 | +0.0031 ±0.0029 |
| 2.5 Alt/Üst | 291 | +0.0007 ±0.0030 |
| KG | 291 | -0.0011 ±0.0019 |
| 2.5 Üst + KG Var | 107 | +0.0005 ±0.0039 |
| İY (1X2) | 292 | +0.0013 ±0.0023 |

Birleşik pazar yalnız ilk 11 öncesi gol fiyatı ve iki kayıtlı ortak olasılık varsa ölçülür. Eski kayıtlar tekil olasılıkların çarpımıyla tamamlanmaz.

### Düzenli kalecisi eksik takımların maçları

Aynı maçta başka eksikler de olabilir. Fark tüm kadro güncellemesini ölçer. Küçük örneklemlerden kaleci etkisi çıkarılamaz.

| Kayıt | Pazar | Maç | Log-loss farkı |
|---|---|---:|---:|
| Erken fiyat | 2.5 Alt/Üst | 66 | -0.0003 |
| Erken fiyat | KG | 66 | -0.0026 |
| Erken fiyat | 2.5 Üst + KG Var | 21 | +0.0044 |
