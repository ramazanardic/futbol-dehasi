# İleriye dönük kayıt: tüm dönem

Maçlar başlamadan önce kaydedilen tahminlerin gerçek sonuçlarla karşılaştırması. Kaynak: `data/ileri_kayit/`, üreten: `scripts/ileri_kayit.py` (`ileri-kayit` iş akışı). Haftalık dosyalar: `haftalik/`. Aynı anda kaydedilen oran kıyası: [PIYASA.md](PIYASA.md). [Günlük ilk 1, 3, 5 ve 10](GUNLUK_SIRALAMA.md). Pazar pazar kör test: [KOR_PAZAR.md](KOR_PAZAR.md). Yarı pazarlarında Nesine oranının kapanışa göre değeri: [YARI_KAPANIS.md](YARI_KAPANIS.md).

**Maç önü veri kanıtı:** ESPN ilk 11 507 maç (mevki bilgisi kullanılabilir 413 maç); Premier League FPL durum bilgisi 23 maç. Ham gözlemler `mac_onu.jsonl` dosyalarında; tahmin başarısı sayımına dahil değil.

Pro Motoru maç öncesi 1X2 kaydı: 331. Aynı karar penceresinde sonuçlanan ortak maç: 182. Ortak maçlarda log-loss (Pro / Kapanış): 0.9781 / 0.9731. Eşli fark: örneklem küçük (en az 500 eşli maç gerekir): üstünlük iddiası yok.

**Pro ek lig deneyi:** 4 zaman damgalı kayıt (ARG: 1, USA: 3). Yalnız önceki skorlar; ana performansa ve seçimlere dahil değildir. Ham kayıt: `pro_golge.jsonl`.

[Günlük karneler](gunluk/) · [Haftalık karneler](haftalik/) · [Aylık karneler](aylik/) · [Motor ve oran paneli](PANEL.md)

Kayıtlı maç: 1689, sonucu doğrulanan: 1467, sonuç bekleyen ya da doğrulanamayan: 222. Seçim: 1582.
LiveScore üzerinden doğrulanan sonuç: 697.
Nesine sonuç akışından (maç koduyla) doğrulanan sonuç: 134.
Depodaki football-data lig dosyalarından doğrulanan sonuç: 2.
İki kaynak bağlantısıyla elle doğrulanan sonuç: 28.
İlk yarı skoru doğrulanan: 1448/1467 (İY, İY/MS ve yarı seçimleri yalnız bunlarda sonuçlanır).
Çalışma: 473; Nesine erişilemeyen: 1; ESPN günü okunamayan: 0.
Son sonuç turu (2026-12-26T14:30:19+00:00): 105 arandı, 9 eklendi; 98 bitmiş ESPN maçına eşleşmedi, 1 skor teyidi yok, 0 özet erişim hatası.
Son tur saatine göre açık kayıtlar: 102 başlamamış, 6 ilk 90 dakikada, 96 arama penceresinde ama doğrulanmamış, 18 arama penceresinden eski.

## Pazar bazında isabet ve kalibrasyon

İlk kayıtlar kullanılır. Yarı Motoru, Kapanış Motoru’nun skor dağılımını kullanır. Son iki sütun yalnızca her iki tarafta da fiyat veya tahmin bulunan aynı maçları karşılaştırır. Brier ve log-loss için düşük değer daha iyidir. Taban: hep en sık sonucu söyleyen tahminin isabeti; nadir pazarlarda (5.5/6.5 Üst gibi) isabet bu tabandan ibaret olabilir. Beceri: dönemin gerçek frekanslarını sabit tahmin etmeye göre Brier beceri skoru (0 = tabandan iyi değil, pozitif = daha iyi).

| Motor | Pazar | Maç | İsabet | Taban | Beceri | Brier | Log-loss | Ortak maç | Ortak log-loss (motor / piyasa) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Kapanış | MS (1X2) | 1467 | %53.9 ±2.6 | %43.6 | +0.126 | 0.567 | 0.954 | 1454 | 0.953 / 0.947 |
| Kapanış | 1.5 Alt/Üst | 1092 | %77.3 ±2.5 | %77.3 | +0.025 | 0.342 | 0.524 | - | - |
| Kapanış | 2.5 Alt/Üst | 1092 | %59.8 ±2.9 | %53.4 | +0.049 | 0.473 | 0.666 | 1003 | 0.665 / 0.665 |
| Kapanış | 3.5 Alt/Üst | 1092 | %66.8 ±2.8 | %65.7 | +0.053 | 0.427 | 0.617 | - | - |
| Kapanış | KG | 1092 | %56.6 ±2.9 | %54.9 | +0.017 | 0.486 | 0.679 | - | - |
| Kapanış | Ev 1.5 Üst | 1092 | %64.1 ±2.8 | %56.1 | +0.101 | 0.443 | 0.634 | - | - |
| Kapanış | Dep 1.5 Üst | 1092 | %68.0 ±2.8 | %63.2 | +0.101 | 0.418 | 0.607 | - | - |
| Yarı | İY (1X2) | 1448 | %47.5 ±2.6 | %38.3 | +0.075 | 0.611 | 1.011 | - | - |
| Yarı | 2Y (1X2) | 1236 | %46.6 ±2.8 | %38.5 | +0.068 | 0.618 | 1.026 | - | - |
| Yarı | İY/MS | 1448 | %34.5 ±2.4 | %26.2 | +0.062 | 0.786 | 1.836 | - | - |
| Yarı | İY 1.5 Üst | 1075 | %64.7 ±2.9 | %64.5 | +0.020 | 0.449 | 0.641 | - | - |
| Yarı | 2Y 1.5 Üst | 1075 | %56.9 ±3.0 | %53.2 | +0.019 | 0.489 | 0.682 | - | - |
| Yarı | İki Yarıda KG | 1075 | %94.1 ±1.4 | %94.1 | +0.005 | 0.110 | 0.220 | - | - |
| Yarı | 5.5 Alt/Üst | 1008 | %92.6 ±1.6 | %92.6 | +0.048 | 0.131 | 0.244 | - | - |
| Yarı | 6.5 Alt/Üst | 1008 | %97.3 ±1.0 | %97.3 | +0.027 | 0.051 | 0.115 | - | - |
| Yarı | İY 0.5 Üst | 470 | %71.3 ±4.1 | %71.3 | +0.020 | 0.401 | 0.591 | - | - |
| Yarı | İY KG | 470 | %79.4 ±3.7 | %79.4 | +0.009 | 0.325 | 0.504 | - | - |
| Yarı | 2Y KG | 470 | %71.9 ±4.1 | %71.9 | +0.010 | 0.400 | 0.589 | - | - |
| Yarı | İki Yarıda 1.5 Üst | 470 | %81.5 ±3.5 | %81.5 | +0.025 | 0.294 | 0.466 | - | - |
| Yarı | Gol aralığı | 475 | %42.5 ±4.4 | %43.2 | +0.015 | 0.674 | 1.216 | - | - |
| Yarı | İY skoru | 991 | %29.7 ±2.8 | %27.7 | +0.021 | 0.816 | 1.987 | - | - |
| Yarı | 2Y skoru | 991 | %20.3 ±2.5 | %20.7 | +0.008 | 0.871 | 2.269 | - | - |

Kalibrasyon tablolarında gerçekleşenin yanındaki aralık 95% Wilson aralığıdır; tahmin bu aralığın dışındaysa bant "dışında" diye işaretlenir (ortalama sapma düşük olasılık bantlarındaki hatayı gizleyebilir).

### Kalibrasyon: MS (her seçim ayrı) (ortalama sapma %1.0)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 228 | %6.5 | %3.9 (%2.1-7.3) | aralıkta |
| %10-20 | 610 | %16.1 | %15.2 (%12.6-18.3) | aralıkta |
| %20-30 | 1598 | %25.2 | %25.8 (%23.7-28.0) | aralıkta |
| %30-40 | 721 | %34.3 | %33.8 (%30.5-37.4) | aralıkta |
| %40-50 | 474 | %44.7 | %43.7 (%39.3-48.2) | aralıkta |
| %50-60 | 361 | %54.6 | %56.2 (%51.1-61.3) | aralıkta |
| %60-70 | 202 | %64.5 | %63.9 (%57.0-70.2) | aralıkta |
| %70-80 | 124 | %75.1 | %76.6 (%68.4-83.2) | aralıkta |
| %80-90 | 64 | %84.9 | %90.6 (%81.0-95.6) | aralıkta |
| %90-100 | 19 | %92.7 | %89.5 (%68.6-97.1) | aralıkta |

### Kalibrasyon: 2.5 Üst (ortalama sapma %2.4)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %20-30 | 8 | %29.1 | %12.5 (%2.2-47.1) | aralıkta |
| %30-40 | 59 | %36.2 | %37.3 (%26.1-50.0) | aralıkta |
| %40-50 | 233 | %46.0 | %39.5 (%33.4-45.9) | dışında |
| %50-60 | 458 | %54.8 | %53.7 (%49.1-58.2) | aralıkta |
| %60-70 | 246 | %64.3 | %64.6 (%58.5-70.3) | aralıkta |
| %70-80 | 76 | %73.9 | %69.7 (%58.7-78.9) | aralıkta |
| %80-90 | 12 | %82.6 | %83.3 (%55.2-95.3) | aralıkta |

### Kalibrasyon: KG Var (ortalama sapma %0.7)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %20-30 | 1 | %28.1 | %0.0 (%0.0-79.3) | aralıkta |
| %30-40 | 29 | %37.8 | %41.4 (%25.5-59.3) | aralıkta |
| %40-50 | 194 | %46.3 | %46.9 (%40.0-53.9) | aralıkta |
| %50-60 | 626 | %55.2 | %54.5 (%50.6-58.3) | aralıkta |
| %60-70 | 222 | %63.4 | %63.5 (%57.0-69.6) | aralıkta |
| %70-80 | 20 | %72.6 | %75.0 (%53.1-88.8) | aralıkta |

### Kalibrasyon: İY/MS (her seçim ayrı) (ortalama sapma %0.2)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 7411 | %4.4 | %4.3 (%3.9-4.8) | aralıkta |
| %10-20 | 3897 | %14.7 | %14.6 (%13.5-15.7) | aralıkta |
| %20-30 | 955 | %23.8 | %23.4 (%20.8-26.1) | aralıkta |
| %30-40 | 426 | %34.2 | %34.5 (%30.1-39.1) | aralıkta |
| %40-50 | 187 | %44.1 | %45.5 (%38.5-52.6) | aralıkta |
| %50-60 | 93 | %54.0 | %61.3 (%51.1-70.6) | aralıkta |
| %60-70 | 48 | %64.3 | %72.9 (%59.0-83.4) | aralıkta |
| %70-80 | 14 | %74.4 | %64.3 (%38.8-83.7) | aralıkta |
| %80-90 | 1 | %82.2 | %100.0 (%20.7-100.0) | aralıkta |

### Kalibrasyon: İki Yarıda KG Var (ortalama sapma %0.6)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 993 | %5.7 | %5.8 (%4.5-7.5) | aralıkta |
| %10-20 | 82 | %11.9 | %6.1 (%2.6-13.5) | aralıkta |

### Kalibrasyon: 5.5 Üst (ortalama sapma %0.9)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 771 | %5.8 | %4.9 (%3.6-6.7) | aralıkta |
| %10-20 | 208 | %13.3 | %13.9 (%9.9-19.3) | aralıkta |
| %20-30 | 26 | %23.4 | %26.9 (%13.7-46.1) | aralıkta |
| %30-40 | 3 | %32.0 | %33.3 (%6.1-79.2) | aralıkta |

## Seçimler: CLV ve sanal kâr/zarar (sabit 1 birim)

CLV: alınan oran × kapanış adil olasılığı − 1 (pozitif = kapanıştan iyi fiyat alındı). Uzun vadede kârı en iyi öngören ölçü budur; kâr/zarar çok daha gürültülüdür.

| Tür | Seçim | Sonuçlanan | Tutan | Ort. oran | Kâr (birim) | ROI | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 4 | 4 | 1 | 3.54 | -1.95 | −%48.8 ±100.4 | −%26.80 ±5.28 (n 2) |
| Düşük eşikli ayrı liste (EV ≥ -%8; değer değil, beklenen getiri eksi) | 21 | 19 | 4 | 5.45 | -8.67 | −%45.6 ±53.2 | −%20.18 ±5.47 (n 17) |
| Maç başına en olası seçenek (bilgi, oynanmaz) | 1551 | 1403 | 752 | 1.61 | -274.90 | −%19.6 ±4.2 | −%17.65 ±0.29 (n 1431) |
| Motor değerli seçimi (kayıt anındaki eşik) | 4 | 4 | 1 | 3.54 | -1.95 | −%48.8 ±100.4 | −%26.80 ±5.28 (n 2) |
| Anlık Nesine gecikme uyarısı (taze borsa fiyatına göre ≥ %4) | 1 | 1 | 0 | 2.55 | -1.00 | −%100.0 ±0.0 | - (n 0) |
| Yarı Motoru değerli seçimi (İY, İY/MS; kayıt anındaki eşik) | 1 | 1 | 0 | 6.55 | -1.00 | −%100.0 ±0.0 | −%21.20 (n 1) |

### 1,80 dahil, 5,00 hariç seçimler

Aynı seçim farklı türlerde yer alabilir. Satırlar toplanmaz. İsabet ve ROI yalnız sonuçlanan seçimleri, CLV ise sonraki fiyatı bulunan seçimleri kapsar. Az sayıda seçimden kalıcı avantaj çıkarılamaz.

| Tür | Sonuçlanan | İsabet | ROI | CLV sayısı | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 3 | %33.3 | −%31.7 | 1 | −%29.50 |
| Düşük eşikli ayrı liste (EV ≥ -%8; değer değil, beklenen getiri eksi) | 10 | %20.0 | −%29.7 | 12 | −%19.20 |
| Maç başına en olası seçenek (bilgi, oynanmaz) | 179 | %31.3 | −%26.4 | 176 | −%19.57 |
| Motor değerli seçimi (kayıt anındaki eşik) | 3 | %33.3 | −%31.7 | 1 | −%29.50 |
| Anlık Nesine gecikme uyarısı (taze borsa fiyatına göre ≥ %4) | 1 | %0.0 | −%100.0 | 0 | - |

> Sonuçlanan seçim 200'den az olan türlerde ROI tamamen şansa açık; ± aralığı sıfırı içeriyorsa kâr da zarar da kanıt değildir.

## İlk 11 güncellemesi

Geç veya zamanı doğrulanamayan 24 maç ölçüm dışında. Maç öncesi ilk 11 kaydı olan maç: 525; eksik etkisi uygulanan (fiyat ilk 11'den önce alınmış ve düzenli oyuncu eksiği var): 7. Fark: güncel tahminin log-loss'u − ilk tahminin (negatif = güncelleme iyileştirdi). Üreten: `scripts/ilk11_guncelle.py`.

- 469: kadro öncesi olduğu doğrulanmayan fiyat.
- 49: takım geçmişi yetersiz (en az 5 önceki ilk 11 gerekli).

75 dakikalık muhafazakâr sınırı geçmek, fiyatın kadroyu kesin içerdiğini kanıtlamaz.

| Pazar | Maç | Log-loss farkı |
| --- | ---: | ---: |
| MS (1X2) | 7 | -0.0091 ±0.0271 |
| 2.5 Alt/Üst | 2 | +0.0012 ±0.0095 |
| KG | 2 | -0.0030 ±0.0001 |
| İY (1X2) | 7 | -0.0125 ±0.0196 |

### Erken fiyatla kadro deneyi

271 maç önü eşleştirme; 215 doğrulanmış sonuç. Aynı erken fiyatla kadrolu/kadrosuz tahmin; en güncel tahminle kıyas değildir. Yalnız yeni zaman damgalı kayıtlar. Ana tahmin ve seçimler değiştirilmez.

| Pazar | Maç | Log-loss farkı |
| --- | ---: | ---: |
| MS (1X2) | 215 | +0.0026 ±0.0034 |
| 2.5 Alt/Üst | 214 | +0.0001 ±0.0035 |
| KG | 214 | -0.0019 ±0.0021 |
| 2.5 Üst + KG Var | 30 | -0.0049 ±0.0074 |
| İY (1X2) | 215 | +0.0014 ±0.0027 |

Birleşik pazar yalnız ilk 11 öncesi gol fiyatı ve iki kayıtlı ortak olasılık varsa ölçülür. Eski kayıtlar tekil olasılıkların çarpımıyla tamamlanmaz.

### Düzenli kalecisi eksik takımların maçları

Aynı maçta başka eksikler de olabilir. Fark tüm kadro güncellemesini ölçer. Küçük örneklemlerden kaleci etkisi çıkarılamaz.

| Kayıt | Pazar | Maç | Log-loss farkı |
|---|---|---:|---:|
| Erken fiyat | 2.5 Alt/Üst | 50 | -0.0028 |
| Erken fiyat | KG | 50 | -0.0058 |
| Erken fiyat | 2.5 Üst + KG Var | 5 | -0.0144 |
