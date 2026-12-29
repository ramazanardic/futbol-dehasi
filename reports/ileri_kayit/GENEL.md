# İleriye dönük kayıt: tüm dönem

Maçlar başlamadan önce kaydedilen tahminlerin gerçek sonuçlarla karşılaştırması. Kaynak: `data/ileri_kayit/`, üreten: `scripts/ileri_kayit.py` (`ileri-kayit` iş akışı). Haftalık dosyalar: `haftalik/`. Aynı anda kaydedilen oran kıyası: [PIYASA.md](PIYASA.md). [Günlük ilk 1, 3, 5 ve 10](GUNLUK_SIRALAMA.md). Pazar pazar kör test: [KOR_PAZAR.md](KOR_PAZAR.md). Yarı pazarlarında Nesine oranının kapanışa göre değeri: [YARI_KAPANIS.md](YARI_KAPANIS.md).

**Maç önü veri kanıtı:** ESPN ilk 11 594 maç (mevki bilgisi kullanılabilir 491 maç); Premier League FPL durum bilgisi 30 maç. Ham gözlemler `mac_onu.jsonl` dosyalarında; tahmin başarısı sayımına dahil değil.

Pro Motoru maç öncesi 1X2 kaydı: 376. Aynı karar penceresinde sonuçlanan ortak maç: 258. Ortak maçlarda log-loss (Pro / Kapanış): 0.9996 / 0.9948. Eşli fark: örneklem küçük (en az 500 eşli maç gerekir): üstünlük iddiası yok.

**Pro ek lig deneyi:** 4 zaman damgalı kayıt (ARG: 1, USA: 3). Yalnız önceki skorlar; ana performansa ve seçimlere dahil değildir. Ham kayıt: `pro_golge.jsonl`.

[Günlük karneler](gunluk/) · [Haftalık karneler](haftalik/) · [Aylık karneler](aylik/) · [Motor ve oran paneli](PANEL.md)

Kayıtlı maç: 1879, sonucu doğrulanan: 1745, sonuç bekleyen ya da doğrulanamayan: 134. Seçim: 1811.
LiveScore üzerinden doğrulanan sonuç: 725.
Nesine sonuç akışından (maç koduyla) doğrulanan sonuç: 271.
Depodaki football-data lig dosyalarından doğrulanan sonuç: 2.
İki kaynak bağlantısıyla elle doğrulanan sonuç: 28.
İlk yarı skoru doğrulanan: 1725/1745 (İY, İY/MS ve yarı seçimleri yalnız bunlarda sonuçlanır).
Çalışma: 581; Nesine erişilemeyen: 1; ESPN günü okunamayan: 0.
Son sonuç turu (2026-12-29T21:38:44+00:00): 98 arandı, 23 eklendi; 82 bitmiş ESPN maçına eşleşmedi, 1 skor teyidi yok, 0 özet erişim hatası.
Son tur saatine göre açık kayıtlar: 1 başlamamış, 3 ilk 90 dakikada, 75 arama penceresinde ama doğrulanmamış, 55 arama penceresinden eski.

## Pazar bazında isabet ve kalibrasyon

İlk kayıtlar kullanılır. Yarı Motoru, Kapanış Motoru’nun skor dağılımını kullanır. Son iki sütun yalnızca her iki tarafta da fiyat veya tahmin bulunan aynı maçları karşılaştırır. Brier ve log-loss için düşük değer daha iyidir. Taban: hep en sık sonucu söyleyen tahminin isabeti; nadir pazarlarda (5.5/6.5 Üst gibi) isabet bu tabandan ibaret olabilir. Beceri: dönemin gerçek frekanslarını sabit tahmin etmeye göre Brier beceri skoru (0 = tabandan iyi değil, pozitif = daha iyi).

| Motor | Pazar | Maç | İsabet | Taban | Beceri | Brier | Log-loss | Ortak maç | Ortak log-loss (motor / piyasa) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Kapanış | MS (1X2) | 1745 | %53.4 ±2.3 | %43.1 | +0.124 | 0.570 | 0.957 | 1732 | 0.957 / 0.952 |
| Kapanış | 1.5 Alt/Üst | 1299 | %77.6 ±2.3 | %77.6 | +0.029 | 0.338 | 0.519 | - | - |
| Kapanış | 2.5 Alt/Üst | 1299 | %59.6 ±2.7 | %53.2 | +0.050 | 0.473 | 0.666 | 1210 | 0.665 / 0.665 |
| Kapanış | 3.5 Alt/Üst | 1299 | %68.0 ±2.5 | %66.8 | +0.051 | 0.421 | 0.610 | - | - |
| Kapanış | KG | 1299 | %56.3 ±2.7 | %54.3 | +0.014 | 0.489 | 0.682 | - | - |
| Kapanış | Ev 1.5 Üst | 1299 | %63.9 ±2.6 | %56.0 | +0.101 | 0.443 | 0.633 | - | - |
| Kapanış | Dep 1.5 Üst | 1299 | %68.3 ±2.5 | %63.8 | +0.097 | 0.417 | 0.605 | - | - |
| Yarı | İY (1X2) | 1725 | %47.2 ±2.4 | %38.9 | +0.073 | 0.612 | 1.013 | - | - |
| Yarı | 2Y (1X2) | 1513 | %46.9 ±2.5 | %38.7 | +0.065 | 0.619 | 1.028 | - | - |
| Yarı | İY/MS | 1725 | %34.2 ±2.2 | %25.8 | +0.061 | 0.787 | 1.835 | - | - |
| Yarı | İY 1.5 Üst | 1282 | %64.6 ±2.6 | %64.4 | +0.018 | 0.450 | 0.642 | - | - |
| Yarı | 2Y 1.5 Üst | 1282 | %56.6 ±2.7 | %53.6 | +0.019 | 0.488 | 0.681 | - | - |
| Yarı | İki Yarıda KG | 1282 | %94.2 ±1.3 | %94.2 | +0.004 | 0.108 | 0.218 | - | - |
| Yarı | 5.5 Alt/Üst | 1215 | %92.8 ±1.5 | %92.8 | +0.040 | 0.129 | 0.243 | - | - |
| Yarı | 6.5 Alt/Üst | 1215 | %97.4 ±0.9 | %97.4 | +0.025 | 0.050 | 0.114 | - | - |
| Yarı | İY 0.5 Üst | 677 | %70.9 ±3.4 | %70.9 | +0.018 | 0.405 | 0.595 | - | - |
| Yarı | İY KG | 677 | %78.9 ±3.1 | %78.9 | +0.009 | 0.330 | 0.511 | - | - |
| Yarı | 2Y KG | 677 | %73.9 ±3.3 | %73.9 | +0.004 | 0.385 | 0.573 | - | - |
| Yarı | İki Yarıda 1.5 Üst | 677 | %82.9 ±2.8 | %82.9 | +0.017 | 0.279 | 0.449 | - | - |
| Yarı | Gol aralığı | 682 | %45.7 ±3.7 | %45.9 | +0.019 | 0.660 | 1.196 | - | - |
| Yarı | İY skoru | 1198 | %29.8 ±2.6 | %28.1 | +0.019 | 0.817 | 1.996 | - | - |
| Yarı | 2Y skoru | 1198 | %20.6 ±2.3 | %20.7 | +0.009 | 0.869 | 2.258 | - | - |

Kalibrasyon tablolarında gerçekleşenin yanındaki aralık 95% Wilson aralığıdır; tahmin bu aralığın dışındaysa bant "dışında" diye işaretlenir (ortalama sapma düşük olasılık bantlarındaki hatayı gizleyebilir).

### Kalibrasyon: MS (her seçim ayrı) (ortalama sapma %0.8)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 253 | %6.6 | %3.6 (%1.9-6.6) | aralıkta |
| %10-20 | 710 | %16.0 | %15.1 (%12.6-17.9) | aralıkta |
| %20-30 | 1933 | %25.2 | %25.6 (%23.7-27.6) | aralıkta |
| %30-40 | 864 | %34.4 | %34.8 (%31.7-38.1) | aralıkta |
| %40-50 | 565 | %44.7 | %43.5 (%39.5-47.7) | aralıkta |
| %50-60 | 439 | %54.6 | %55.1 (%50.4-59.7) | aralıkta |
| %60-70 | 232 | %64.5 | %65.1 (%58.8-70.9) | aralıkta |
| %70-80 | 151 | %74.8 | %76.2 (%68.8-82.3) | aralıkta |
| %80-90 | 68 | %85.0 | %89.7 (%80.2-94.9) | aralıkta |
| %90-100 | 20 | %92.7 | %90.0 (%69.9-97.2) | aralıkta |

### Kalibrasyon: 2.5 Üst (ortalama sapma %3.1)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %20-30 | 9 | %28.9 | %11.1 (%2.0-43.5) | aralıkta |
| %30-40 | 74 | %35.9 | %36.5 (%26.4-47.9) | aralıkta |
| %40-50 | 274 | %45.9 | %39.8 (%34.2-45.7) | dışında |
| %50-60 | 550 | %54.8 | %52.7 (%48.6-56.9) | aralıkta |
| %60-70 | 298 | %64.1 | %66.1 (%60.6-71.2) | aralıkta |
| %70-80 | 82 | %74.0 | %69.5 (%58.9-78.4) | aralıkta |
| %80-90 | 12 | %82.6 | %83.3 (%55.2-95.3) | aralıkta |

### Kalibrasyon: KG Var (ortalama sapma %0.9)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %20-30 | 1 | %28.1 | %0.0 (%0.0-79.3) | aralıkta |
| %30-40 | 32 | %37.7 | %40.6 (%25.5-57.7) | aralıkta |
| %40-50 | 228 | %46.3 | %46.1 (%39.7-52.5) | aralıkta |
| %50-60 | 752 | %55.2 | %54.4 (%50.8-57.9) | aralıkta |
| %60-70 | 265 | %63.2 | %61.9 (%55.9-67.5) | aralıkta |
| %70-80 | 21 | %72.6 | %71.4 (%50.0-86.2) | aralıkta |

### Kalibrasyon: İY/MS (her seçim ayrı) (ortalama sapma %0.3)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 8791 | %4.4 | %4.3 (%3.9-4.7) | aralıkta |
| %10-20 | 4675 | %14.7 | %14.8 (%13.8-15.8) | aralıkta |
| %20-30 | 1152 | %23.8 | %23.3 (%20.9-25.8) | aralıkta |
| %30-40 | 510 | %34.2 | %34.9 (%30.9-39.1) | aralıkta |
| %40-50 | 224 | %44.2 | %44.2 (%37.8-50.7) | aralıkta |
| %50-60 | 106 | %53.9 | %61.3 (%51.8-70.0) | aralıkta |
| %60-70 | 51 | %64.3 | %74.5 (%61.1-84.5) | aralıkta |
| %70-80 | 15 | %74.4 | %66.7 (%41.7-84.8) | aralıkta |
| %80-90 | 1 | %82.2 | %100.0 (%20.7-100.0) | aralıkta |

### Kalibrasyon: İki Yarıda KG Var (ortalama sapma %0.4)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 1196 | %5.8 | %5.8 (%4.6-7.2) | aralıkta |
| %10-20 | 86 | %11.9 | %5.8 (%2.5-12.9) | aralıkta |

### Kalibrasyon: 5.5 Üst (ortalama sapma %0.8)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 943 | %5.9 | %5.1 (%3.9-6.7) | aralıkta |
| %10-20 | 241 | %13.2 | %12.9 (%9.2-17.7) | aralıkta |
| %20-30 | 28 | %23.4 | %28.6 (%15.3-47.1) | aralıkta |
| %30-40 | 3 | %32.0 | %33.3 (%6.1-79.2) | aralıkta |

## Seçimler: CLV ve sanal kâr/zarar (sabit 1 birim)

CLV: alınan oran × kapanış adil olasılığı − 1 (pozitif = kapanıştan iyi fiyat alındı). Uzun vadede kârı en iyi öngören ölçü budur; kâr/zarar çok daha gürültülüdür.

| Tür | Seçim | Sonuçlanan | Tutan | Ort. oran | Kâr (birim) | ROI | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 5 | 5 | 1 | 3.65 | -2.95 | −%59.0 ±80.4 | −%24.43 ±5.56 (n 3) |
| Düşük eşikli ayrı liste (EV ≥ -%8; değer değil, beklenen getiri eksi) | 24 | 24 | 6 | 5.17 | -8.99 | −%37.5 ±47.8 | −%20.37 ±4.72 (n 20) |
| Maç başına en olası seçenek (bilgi, oynanmaz) | 1775 | 1733 | 954 | 1.58 | -313.65 | −%18.1 ±3.7 | −%17.60 ±0.27 (n 1645) |
| Motor değerli seçimi (kayıt anındaki eşik) | 5 | 5 | 1 | 3.65 | -2.95 | −%59.0 ±80.4 | −%24.43 ±5.56 (n 3) |
| Anlık Nesine gecikme uyarısı (taze borsa fiyatına göre ≥ %4) | 1 | 1 | 0 | 2.55 | -1.00 | −%100.0 ±0.0 | - (n 0) |
| Yarı Motoru değerli seçimi (İY, İY/MS; kayıt anındaki eşik) | 1 | 1 | 0 | 6.55 | -1.00 | −%100.0 ±0.0 | −%21.20 (n 1) |

### 1,80 dahil, 5,00 hariç seçimler

Aynı seçim farklı türlerde yer alabilir. Satırlar toplanmaz. İsabet ve ROI yalnız sonuçlanan seçimleri, CLV ise sonraki fiyatı bulunan seçimleri kapsar. Az sayıda seçimden kalıcı avantaj çıkarılamaz.

| Tür | Sonuçlanan | İsabet | ROI | CLV sayısı | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 4 | %25.0 | −%48.8 | 2 | −%24.59 |
| Düşük eşikli ayrı liste (EV ≥ -%8; değer değil, beklenen getiri eksi) | 14 | %28.6 | −%16.4 | 14 | −%19.17 |
| Maç başına en olası seçenek (bilgi, oynanmaz) | 209 | %33.5 | −%23.4 | 197 | −%19.32 |
| Motor değerli seçimi (kayıt anındaki eşik) | 4 | %25.0 | −%48.8 | 2 | −%24.59 |
| Anlık Nesine gecikme uyarısı (taze borsa fiyatına göre ≥ %4) | 1 | %0.0 | −%100.0 | 0 | - |

> Sonuçlanan seçim 200'den az olan türlerde ROI tamamen şansa açık; ± aralığı sıfırı içeriyorsa kâr da zarar da kanıt değildir.

## İlk 11 güncellemesi

Geç veya zamanı doğrulanamayan 24 maç ölçüm dışında. Maç öncesi ilk 11 kaydı olan maç: 612; eksik etkisi uygulanan (fiyat ilk 11'den önce alınmış ve düzenli oyuncu eksiği var): 12. Fark: güncel tahminin log-loss'u − ilk tahminin (negatif = güncelleme iyileştirdi). Üreten: `scripts/ilk11_guncelle.py`.

- 551: kadro öncesi olduğu doğrulanmayan fiyat.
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

352 maç önü eşleştirme; 329 doğrulanmış sonuç. Aynı erken fiyatla kadrolu/kadrosuz tahmin; en güncel tahminle kıyas değildir. Yalnız yeni zaman damgalı kayıtlar. Ana tahmin ve seçimler değiştirilmez.

| Pazar | Maç | Log-loss farkı |
| --- | ---: | ---: |
| MS (1X2) | 329 | +0.0025 ±0.0028 |
| 2.5 Alt/Üst | 328 | +0.0006 ±0.0028 |
| KG | 328 | -0.0007 ±0.0018 |
| 2.5 Üst + KG Var | 144 | +0.0011 ±0.0034 |
| İY (1X2) | 329 | +0.0013 ±0.0022 |

Birleşik pazar yalnız ilk 11 öncesi gol fiyatı ve iki kayıtlı ortak olasılık varsa ölçülür. Eski kayıtlar tekil olasılıkların çarpımıyla tamamlanmaz.

### Düzenli kalecisi eksik takımların maçları

Aynı maçta başka eksikler de olabilir. Fark tüm kadro güncellemesini ölçer. Küçük örneklemlerden kaleci etkisi çıkarılamaz.

| Kayıt | Pazar | Maç | Log-loss farkı |
|---|---|---:|---:|
| Erken fiyat | 2.5 Alt/Üst | 76 | -0.0002 |
| Erken fiyat | KG | 76 | -0.0037 |
| Erken fiyat | 2.5 Üst + KG Var | 31 | +0.0011 |
