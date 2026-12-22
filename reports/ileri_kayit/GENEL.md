# İleriye dönük kayıt: tüm dönem

Maçlar başlamadan önce kaydedilen tahminlerin gerçek sonuçlarla karşılaştırması. Kaynak: `data/ileri_kayit/`, üreten: `scripts/ileri_kayit.py` (`ileri-kayit` iş akışı). Haftalık dosyalar: `haftalik/`. Aynı anda kaydedilen oran kıyası: [PIYASA.md](PIYASA.md). [Günlük ilk 1, 3, 5 ve 10](GUNLUK_SIRALAMA.md). Pazar pazar kör test: [KOR_PAZAR.md](KOR_PAZAR.md). Yarı pazarlarında Nesine oranının kapanışa göre değeri: [YARI_KAPANIS.md](YARI_KAPANIS.md).

**Maç önü veri kanıtı:** ESPN ilk 11 435 maç (mevki bilgisi kullanılabilir 352 maç); Premier League FPL durum bilgisi 18 maç. Ham gözlemler `mac_onu.jsonl` dosyalarında; tahmin başarısı sayımına dahil değil.

Pro Motoru maç öncesi 1X2 kaydı: 275. Aynı karar penceresinde sonuçlanan ortak maç: 166. Ortak maçlarda log-loss (Pro / Kapanış): 0.9528 / 0.9462. Eşli fark: örneklem küçük (en az 500 eşli maç gerekir): üstünlük iddiası yok.

**Pro ek lig deneyi:** 4 zaman damgalı kayıt (ARG: 1, USA: 3). Yalnız önceki skorlar; ana performansa ve seçimlere dahil değildir. Ham kayıt: `pro_golge.jsonl`.

[Günlük karneler](gunluk/) · [Haftalık karneler](haftalik/) · [Aylık karneler](aylik/) · [Motor ve oran paneli](PANEL.md)

Kayıtlı maç: 1462, sonucu doğrulanan: 1153, sonuç bekleyen ya da doğrulanamayan: 309. Seçim: 1307.
LiveScore üzerinden doğrulanan sonuç: 503.
Nesine sonuç akışından (ev bilgisayarı, maç koduyla) doğrulanan sonuç: 37.
İki kaynak bağlantısıyla elle doğrulanan sonuç: 28.
İlk yarı skoru doğrulanan: 1138/1153 (İY, İY/MS ve yarı seçimleri yalnız bunlarda sonuçlanır).
Çalışma: 350; Nesine erişilemeyen: 1; ESPN günü okunamayan: 0.
Son sonuç turu (2026-12-22T17:16:50+00:00): 286 arandı, 2 eklendi; 278 bitmiş ESPN maçına eşleşmedi, 8 skor teyidi yok, 0 özet erişim hatası.
Son tur saatine göre açık kayıtlar: 20 başlamamış, 1 ilk 90 dakikada, 284 arama penceresinde ama doğrulanmamış, 4 arama penceresinden eski.

## Pazar bazında isabet ve kalibrasyon

İlk kayıtlar kullanılır. Yarı Motoru, Kapanış Motoru’nun skor dağılımını kullanır. Son iki sütun yalnızca her iki tarafta da fiyat veya tahmin bulunan aynı maçları karşılaştırır. Brier ve log-loss için düşük değer daha iyidir. Taban: hep en sık sonucu söyleyen tahminin isabeti; nadir pazarlarda (5.5/6.5 Üst gibi) isabet bu tabandan ibaret olabilir. Beceri: dönemin gerçek frekanslarını sabit tahmin etmeye göre Brier beceri skoru (0 = tabandan iyi değil, pozitif = daha iyi).

| Motor | Pazar | Maç | İsabet | Taban | Beceri | Brier | Log-loss | Ortak maç | Ortak log-loss (motor / piyasa) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Kapanış | MS (1X2) | 1153 | %54.5 ±2.9 | %43.4 | +0.136 | 0.561 | 0.945 | 1139 | 0.944 / 0.937 |
| Kapanış | 1.5 Alt/Üst | 903 | %77.7 ±2.7 | %77.7 | +0.021 | 0.339 | 0.521 | - | - |
| Kapanış | 2.5 Alt/Üst | 903 | %59.8 ±3.2 | %53.7 | +0.047 | 0.474 | 0.666 | 813 | 0.666 / 0.666 |
| Kapanış | 3.5 Alt/Üst | 903 | %66.2 ±3.1 | %65.2 | +0.044 | 0.434 | 0.624 | - | - |
| Kapanış | KG | 903 | %57.0 ±3.2 | %55.8 | +0.016 | 0.485 | 0.678 | - | - |
| Kapanış | Ev 1.5 Üst | 903 | %64.9 ±3.1 | %56.4 | +0.109 | 0.438 | 0.628 | - | - |
| Kapanış | Dep 1.5 Üst | 903 | %67.4 ±3.1 | %63.3 | +0.100 | 0.418 | 0.605 | - | - |
| Yarı | İY (1X2) | 1138 | %46.0 ±2.9 | %37.2 | +0.073 | 0.614 | 1.013 | - | - |
| Yarı | 2Y (1X2) | 926 | %48.1 ±3.2 | %38.8 | +0.076 | 0.612 | 1.018 | - | - |
| Yarı | İY/MS | 1138 | %34.6 ±2.8 | %26.0 | +0.064 | 0.786 | 1.839 | - | - |
| Yarı | İY 1.5 Üst | 890 | %63.9 ±3.2 | %64.0 | +0.015 | 0.454 | 0.645 | - | - |
| Yarı | 2Y 1.5 Üst | 890 | %56.6 ±3.3 | %53.1 | +0.015 | 0.491 | 0.684 | - | - |
| Yarı | İki Yarıda KG | 890 | %94.0 ±1.6 | %94.0 | +0.002 | 0.112 | 0.224 | - | - |
| Yarı | 5.5 Alt/Üst | 819 | %92.4 ±1.8 | %92.4 | +0.043 | 0.134 | 0.249 | - | - |
| Yarı | 6.5 Alt/Üst | 819 | %97.2 ±1.1 | %97.2 | +0.025 | 0.053 | 0.119 | - | - |
| Yarı | İY 0.5 Üst | 295 | %75.3 ±4.9 | %75.3 | +0.013 | 0.368 | 0.554 | - | - |
| Yarı | İY KG | 295 | %78.6 ±4.7 | %78.6 | +0.001 | 0.336 | 0.517 | - | - |
| Yarı | 2Y KG | 295 | %69.2 ±5.3 | %69.2 | +0.006 | 0.424 | 0.615 | - | - |
| Yarı | İki Yarıda 1.5 Üst | 295 | %80.0 ±4.6 | %80.0 | +0.003 | 0.319 | 0.498 | - | - |
| Yarı | Gol aralığı | 296 | %41.9 ±5.6 | %42.6 | +0.004 | 0.682 | 1.233 | - | - |
| Yarı | İY skoru | 806 | %28.8 ±3.1 | %26.4 | +0.021 | 0.819 | 1.991 | - | - |
| Yarı | 2Y skoru | 806 | %20.1 ±2.8 | %20.5 | +0.007 | 0.871 | 2.276 | - | - |

Kalibrasyon tablolarında gerçekleşenin yanındaki aralık 95% Wilson aralığıdır; tahmin bu aralığın dışındaysa bant "dışında" diye işaretlenir (ortalama sapma düşük olasılık bantlarındaki hatayı gizleyebilir).

### Kalibrasyon: MS (her seçim ayrı) (ortalama sapma %1.2)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 175 | %6.5 | %2.3 (%0.9-5.7) | dışında |
| %10-20 | 476 | %16.1 | %14.9 (%12.0-18.4) | aralıkta |
| %20-30 | 1268 | %25.2 | %25.7 (%23.4-28.2) | aralıkta |
| %30-40 | 567 | %34.4 | %33.0 (%29.2-37.0) | aralıkta |
| %40-50 | 375 | %44.9 | %45.6 (%40.6-50.7) | aralıkta |
| %50-60 | 278 | %54.7 | %55.8 (%49.9-61.5) | aralıkta |
| %60-70 | 159 | %64.5 | %66.7 (%59.0-73.5) | aralıkta |
| %70-80 | 96 | %74.8 | %77.1 (%67.7-84.4) | aralıkta |
| %80-90 | 50 | %85.0 | %90.0 (%78.6-95.7) | aralıkta |
| %90-100 | 15 | %92.9 | %93.3 (%70.2-98.8) | aralıkta |

### Kalibrasyon: 2.5 Üst (ortalama sapma %2.7)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %20-30 | 6 | %29.1 | %16.7 (%3.0-56.4) | aralıkta |
| %30-40 | 48 | %36.4 | %39.6 (%27.0-53.7) | aralıkta |
| %40-50 | 195 | %46.1 | %39.5 (%32.9-46.5) | aralıkta |
| %50-60 | 372 | %54.7 | %53.5 (%48.4-58.5) | aralıkta |
| %60-70 | 205 | %64.4 | %65.4 (%58.6-71.5) | aralıkta |
| %70-80 | 66 | %73.8 | %69.7 (%57.8-79.4) | aralıkta |
| %80-90 | 11 | %82.6 | %81.8 (%52.3-94.9) | aralıkta |

### Kalibrasyon: KG Var (ortalama sapma %0.7)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %20-30 | 1 | %28.1 | %0.0 (%0.0-79.3) | aralıkta |
| %30-40 | 24 | %37.7 | %41.7 (%24.5-61.2) | aralıkta |
| %40-50 | 156 | %46.3 | %48.1 (%40.4-55.9) | aralıkta |
| %50-60 | 514 | %55.1 | %55.3 (%50.9-59.5) | aralıkta |
| %60-70 | 189 | %63.4 | %64.0 (%57.0-70.5) | aralıkta |
| %70-80 | 19 | %72.7 | %73.7 (%51.2-88.2) | aralıkta |

### Kalibrasyon: İY/MS (her seçim ayrı) (ortalama sapma %0.2)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 5821 | %4.4 | %4.4 (%3.9-5.0) | aralıkta |
| %10-20 | 3072 | %14.7 | %14.4 (%13.2-15.7) | aralıkta |
| %20-30 | 745 | %23.8 | %23.6 (%20.7-26.8) | aralıkta |
| %30-40 | 334 | %34.2 | %34.7 (%29.8-40.0) | aralıkta |
| %40-50 | 150 | %44.1 | %44.7 (%36.9-52.7) | aralıkta |
| %50-60 | 71 | %54.0 | %62.0 (%50.3-72.4) | aralıkta |
| %60-70 | 38 | %64.3 | %73.7 (%58.0-85.0) | aralıkta |
| %70-80 | 10 | %74.6 | %60.0 (%31.3-83.2) | aralıkta |
| %80-90 | 1 | %82.2 | %100.0 (%20.7-100.0) | aralıkta |

### Kalibrasyon: İki Yarıda KG Var (ortalama sapma %0.8)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 815 | %5.7 | %6.0 (%4.6-7.9) | aralıkta |
| %10-20 | 75 | %12.0 | %5.3 (%2.1-12.9) | aralıkta |

### Kalibrasyon: 5.5 Üst (ortalama sapma %1.1)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 617 | %5.8 | %4.9 (%3.4-6.9) | aralıkta |
| %10-20 | 176 | %13.3 | %14.8 (%10.3-20.8) | aralıkta |
| %20-30 | 23 | %23.2 | %21.7 (%9.7-41.9) | aralıkta |
| %30-40 | 3 | %32.0 | %33.3 (%6.1-79.2) | aralıkta |

## Seçimler: CLV ve sanal kâr/zarar (sabit 1 birim)

CLV: alınan oran × kapanış adil olasılığı − 1 (pozitif = kapanıştan iyi fiyat alındı). Uzun vadede kârı en iyi öngören ölçü budur; kâr/zarar çok daha gürültülüdür.

| Tür | Seçim | Sonuçlanan | Tutan | Ort. oran | Kâr (birim) | ROI | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 5 | 5 | 2 | 3.60 | +0.89 | +%17.8 ±151.9 | −%23.40 ±7.33 (n 3) |
| Düşük eşikli ayrı liste (EV ≥ -%8; değer değil, beklenen getiri eksi) | 17 | 13 | 1 | 6.37 | -10.05 | −%77.3 ±44.5 | −%19.29 ±7.22 (n 13) |
| Maç başına en olası seçenek (bilgi, oynanmaz) | 1279 | 1116 | 597 | 1.64 | -213.41 | −%19.1 ±4.8 | −%17.73 ±0.33 (n 1171) |
| Motor değerli seçimi (kayıt anındaki eşik) | 4 | 4 | 1 | 3.54 | -1.95 | −%48.8 ±100.4 | −%26.80 ±5.28 (n 2) |
| Anlık Nesine gecikme uyarısı (taze borsa fiyatına göre ≥ %4) | 1 | 1 | 0 | 2.55 | -1.00 | −%100.0 ±0.0 | - (n 0) |
| Yarı Motoru değerli seçimi (İY, İY/MS; kayıt anındaki eşik) | 1 | 1 | 0 | 6.55 | -1.00 | −%100.0 ±0.0 | −%21.20 (n 1) |

### 1,80 dahil, 5,00 hariç seçimler

Aynı seçim farklı türlerde yer alabilir. Satırlar toplanmaz. İsabet ve ROI yalnız sonuçlanan seçimleri, CLV ise sonraki fiyatı bulunan seçimleri kapsar. Az sayıda seçimden kalıcı avantaj çıkarılamaz.

| Tür | Sonuçlanan | İsabet | ROI | CLV sayısı | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 4 | %50.0 | +%47.2 | 2 | −%23.05 |
| Düşük eşikli ayrı liste (EV ≥ -%8; değer değil, beklenen getiri eksi) | 7 | %14.3 | −%57.9 | 9 | −%18.34 |
| Maç başına en olası seçenek (bilgi, oynanmaz) | 140 | %30.0 | −%26.6 | 147 | −%19.85 |
| Motor değerli seçimi (kayıt anındaki eşik) | 3 | %33.3 | −%31.7 | 1 | −%29.50 |
| Anlık Nesine gecikme uyarısı (taze borsa fiyatına göre ≥ %4) | 1 | %0.0 | −%100.0 | 0 | - |

> Sonuçlanan seçim 200'den az olan türlerde ROI tamamen şansa açık; ± aralığı sıfırı içeriyorsa kâr da zarar da kanıt değildir.

## İlk 11 güncellemesi

Geç veya zamanı doğrulanamayan 24 maç ölçüm dışında. Maç öncesi ilk 11 kaydı olan maç: 460; eksik etkisi uygulanan (fiyat ilk 11'den önce alınmış ve düzenli oyuncu eksiği var): 7. Fark: güncel tahminin log-loss'u − ilk tahminin (negatif = güncelleme iyileştirdi). Üreten: `scripts/ilk11_guncelle.py`.

- 406: kadro öncesi olduğu doğrulanmayan fiyat.
- 47: takım geçmişi yetersiz (en az 5 önceki ilk 11 gerekli).

75 dakikalık muhafazakâr sınırı geçmek, fiyatın kadroyu kesin içerdiğini kanıtlamaz.

| Pazar | Maç | Log-loss farkı |
| --- | ---: | ---: |
| MS (1X2) | 7 | -0.0091 ±0.0271 |
| 2.5 Alt/Üst | 2 | +0.0012 ±0.0095 |
| KG | 2 | -0.0030 ±0.0001 |
| İY (1X2) | 7 | -0.0125 ±0.0196 |

### Erken fiyatla kadro deneyi

209 maç önü eşleştirme; 203 doğrulanmış sonuç. Aynı erken fiyatla kadrolu/kadrosuz tahmin; en güncel tahminle kıyas değildir. Yalnız yeni zaman damgalı kayıtlar. Ana tahmin ve seçimler değiştirilmez.

| Pazar | Maç | Log-loss farkı |
| --- | ---: | ---: |
| MS (1X2) | 203 | +0.0023 ±0.0035 |
| 2.5 Alt/Üst | 202 | +0.0003 ±0.0036 |
| KG | 202 | -0.0017 ±0.0022 |
| 2.5 Üst + KG Var | 18 | -0.0024 ±0.0075 |
| İY (1X2) | 203 | +0.0014 ±0.0028 |

Birleşik pazar yalnız ilk 11 öncesi gol fiyatı ve iki kayıtlı ortak olasılık varsa ölçülür. Eski kayıtlar tekil olasılıkların çarpımıyla tamamlanmaz.

### Düzenli kalecisi eksik takımların maçları

Aynı maçta başka eksikler de olabilir. Fark tüm kadro güncellemesini ölçer. Küçük örneklemlerden kaleci etkisi çıkarılamaz.

| Kayıt | Pazar | Maç | Log-loss farkı |
|---|---|---:|---:|
| Erken fiyat | 2.5 Alt/Üst | 47 | -0.0018 |
| Erken fiyat | KG | 47 | -0.0052 |
| Erken fiyat | 2.5 Üst + KG Var | 2 | +0.0070 |
