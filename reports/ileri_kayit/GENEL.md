# İleriye dönük kayıt: tüm dönem

Maçlar başlamadan önce kaydedilen tahminlerin gerçek sonuçlarla karşılaştırması. Kaynak: `data/ileri_kayit/`, üreten: `scripts/ileri_kayit.py` (`ileri-kayit` iş akışı). Haftalık dosyalar: `haftalik/`. Aynı anda kaydedilen oran kıyası: [PIYASA.md](PIYASA.md). Pazar pazar kör test: [KOR_PAZAR.md](KOR_PAZAR.md). Yarı pazarlarında Nesine oranının kapanışa göre değeri: [YARI_KAPANIS.md](YARI_KAPANIS.md).

**Maç önü veri kanıtı:** ESPN ilk 11 238 maç (mevki bilgisi kullanılabilir 185 maç); Premier League FPL durum bilgisi 9 maç. Ham gözlemler `mac_onu.jsonl` dosyalarında; tahmin başarısı sayımına dahil değil.

Pro Motoru maç öncesi 1X2 kaydı: 234. Aynı karar penceresinde sonuçlanan ortak maç: 71. Ortak maçlarda log-loss (Pro / Kapanış): 0.9077 / 0.9182. Eşli fark: örneklem küçük (en az 500 eşli maç gerekir): üstünlük iddiası yok.

**Pro ek lig deneyi:** 4 zaman damgalı kayıt (ARG: 1, USA: 3). Yalnız önceki skorlar; ana performansa ve seçimlere dahil değildir. Ham kayıt: `pro_golge.jsonl`.

[Günlük karneler](gunluk/) · [Haftalık karneler](haftalik/) · [Aylık karneler](aylik/) · [Motor ve oran paneli](PANEL.md)

Kayıtlı maç: 1173, sonucu doğrulanan: 840, sonuç bekleyen ya da doğrulanamayan: 333. Seçim: 1047.
LiveScore üzerinden doğrulanan sonuç: 395.
Nesine sonuç akışından (ev bilgisayarı, maç koduyla) doğrulanan sonuç: 37.
İki kaynak bağlantısıyla elle doğrulanan sonuç: 28.
İlk yarı skoru doğrulanan: 826/840 (İY, İY/MS ve yarı seçimleri yalnız bunlarda sonuçlanır).
Çalışma: 237; Nesine erişilemeyen: 0; ESPN günü okunamayan: 0.
Son sonuç turu (2026-12-19T09:54:33+00:00): 110 arandı, 2 eklendi; 105 bitmiş ESPN maçına eşleşmedi, 3 skor teyidi yok, 0 özet erişim hatası.
Son tur saatine göre açık kayıtlar: 223 başlamamış, 2 ilk 90 dakikada, 108 arama penceresinde ama doğrulanmamış, 0 arama penceresinden eski.

## Pazar bazında isabet ve kalibrasyon

İlk kayıtlar kullanılır. Yarı Motoru, Kapanış Motoru’nun skor dağılımını kullanır. Son iki sütun yalnızca her iki tarafta da fiyat veya tahmin bulunan aynı maçları karşılaştırır. Brier ve log-loss için düşük değer daha iyidir. Taban: hep en sık sonucu söyleyen tahminin isabeti; nadir pazarlarda (5.5/6.5 Üst gibi) isabet bu tabandan ibaret olabilir. Beceri: dönemin gerçek frekanslarını sabit tahmin etmeye göre Brier beceri skoru (0 = tabandan iyi değil, pozitif = daha iyi).

| Motor | Pazar | Maç | İsabet | Taban | Beceri | Brier | Log-loss | Ortak maç | Ortak log-loss (motor / piyasa) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Kapanış | MS (1X2) | 840 | %54.8 ±3.4 | %44.0 | +0.136 | 0.560 | 0.942 | 826 | 0.940 / 0.935 |
| Kapanış | 1.5 Alt/Üst | 661 | %77.0 ±3.2 | %77.0 | +0.024 | 0.346 | 0.528 | - | - |
| Kapanış | 2.5 Alt/Üst | 661 | %58.9 ±3.8 | %53.4 | +0.054 | 0.471 | 0.663 | 571 | 0.662 / 0.662 |
| Kapanış | 3.5 Alt/Üst | 661 | %68.1 ±3.6 | %66.6 | +0.053 | 0.422 | 0.612 | - | - |
| Kapanış | KG | 661 | %55.5 ±3.8 | %53.9 | +0.009 | 0.492 | 0.685 | - | - |
| Kapanış | Ev 1.5 Üst | 661 | %67.2 ±3.6 | %57.2 | +0.134 | 0.424 | 0.613 | - | - |
| Kapanış | Dep 1.5 Üst | 661 | %68.2 ±3.5 | %64.1 | +0.100 | 0.414 | 0.602 | - | - |
| Yarı | İY (1X2) | 826 | %46.6 ±3.4 | %36.8 | +0.068 | 0.617 | 1.020 | - | - |
| Yarı | 2Y (1X2) | 614 | %48.7 ±4.0 | %39.1 | +0.085 | 0.605 | 1.005 | - | - |
| Yarı | İY/MS | 826 | %35.2 ±3.3 | %27.4 | +0.063 | 0.782 | 1.821 | - | - |
| Yarı | İY 1.5 Üst | 649 | %65.3 ±3.7 | %65.2 | +0.021 | 0.444 | 0.636 | - | - |
| Yarı | 2Y 1.5 Üst | 649 | %55.9 ±3.8 | %53.8 | +0.012 | 0.491 | 0.684 | - | - |
| Yarı | İki Yarıda KG | 649 | %94.8 ±1.7 | %94.8 | +0.001 | 0.099 | 0.205 | - | - |
| Yarı | 5.5 Alt/Üst | 577 | %92.0 ±2.2 | %92.0 | +0.057 | 0.138 | 0.254 | - | - |
| Yarı | 6.5 Alt/Üst | 577 | %97.6 ±1.3 | %97.6 | +0.031 | 0.046 | 0.106 | - | - |
| Yarı | İY 0.5 Üst | 54 | %79.6 ±10.7 | %79.6 | -0.010 | 0.328 | 0.508 | - | - |
| Yarı | İY KG | 54 | %87.0 ±9.0 | %87.0 | -0.093 | 0.247 | 0.417 | - | - |
| Yarı | 2Y KG | 54 | %70.4 ±12.2 | %70.4 | -0.046 | 0.436 | 0.633 | - | - |
| Yarı | İki Yarıda 1.5 Üst | 54 | %85.2 ±9.5 | %85.2 | +0.017 | 0.248 | 0.417 | - | - |
| Yarı | Gol aralığı | 54 | %46.3 ±13.3 | %48.1 | -0.010 | 0.679 | 1.255 | - | - |
| Yarı | İY skoru | 565 | %28.5 ±3.7 | %26.7 | +0.020 | 0.815 | 1.967 | - | - |
| Yarı | 2Y skoru | 565 | %21.4 ±3.4 | %22.5 | +0.006 | 0.868 | 2.261 | - | - |

Kalibrasyon tablolarında gerçekleşenin yanındaki aralık 95% Wilson aralığıdır; tahmin bu aralığın dışındaysa bant "dışında" diye işaretlenir (ortalama sapma düşük olasılık bantlarındaki hatayı gizleyebilir).

### Kalibrasyon: MS (her seçim ayrı) (ortalama sapma %0.8)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 127 | %6.6 | %0.8 (%0.1-4.3) | dışında |
| %10-20 | 358 | %16.0 | %15.9 (%12.5-20.1) | aralıkta |
| %20-30 | 917 | %25.1 | %25.1 (%22.4-28.0) | aralıkta |
| %30-40 | 406 | %34.4 | %34.0 (%29.6-38.7) | aralıkta |
| %40-50 | 277 | %45.0 | %46.9 (%41.1-52.8) | aralıkta |
| %50-60 | 195 | %54.7 | %55.4 (%48.4-62.2) | aralıkta |
| %60-70 | 118 | %64.4 | %64.4 (%55.4-72.5) | aralıkta |
| %70-80 | 75 | %74.8 | %74.7 (%63.8-83.1) | aralıkta |
| %80-90 | 40 | %85.2 | %92.5 (%80.1-97.4) | aralıkta |
| %90-100 | 7 | %93.1 | %100.0 (%64.6-100.0) | aralıkta |

### Kalibrasyon: 2.5 Üst (ortalama sapma %2.6)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %20-30 | 5 | %29.1 | %0.0 (%0.0-43.4) | aralıkta |
| %30-40 | 38 | %36.2 | %36.8 (%23.4-52.7) | aralıkta |
| %40-50 | 145 | %46.2 | %42.8 (%35.0-50.9) | aralıkta |
| %50-60 | 268 | %54.7 | %51.5 (%45.5-57.4) | aralıkta |
| %60-70 | 141 | %64.2 | %64.5 (%56.4-72.0) | aralıkta |
| %70-80 | 55 | %73.9 | %72.7 (%59.8-82.7) | aralıkta |
| %80-90 | 9 | %82.5 | %88.9 (%56.5-98.0) | aralıkta |

### Kalibrasyon: KG Var (ortalama sapma %1.9)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %30-40 | 21 | %37.9 | %47.6 (%28.3-67.6) | aralıkta |
| %40-50 | 120 | %46.1 | %45.8 (%37.2-54.7) | aralıkta |
| %50-60 | 375 | %55.1 | %53.9 (%48.8-58.8) | aralıkta |
| %60-70 | 128 | %63.3 | %59.4 (%50.7-67.5) | aralıkta |
| %70-80 | 17 | %72.9 | %76.5 (%52.7-90.4) | aralıkta |

### Kalibrasyon: İY/MS (her seçim ayrı) (ortalama sapma %0.3)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 4237 | %4.4 | %4.3 (%3.7-4.9) | aralıkta |
| %10-20 | 2218 | %14.7 | %14.5 (%13.1-16.0) | aralıkta |
| %20-30 | 541 | %23.9 | %23.7 (%20.3-27.4) | aralıkta |
| %30-40 | 239 | %34.4 | %35.6 (%29.8-41.8) | aralıkta |
| %40-50 | 110 | %44.1 | %46.4 (%37.3-55.6) | aralıkta |
| %50-60 | 53 | %54.0 | %60.4 (%46.9-72.4) | aralıkta |
| %60-70 | 31 | %64.1 | %74.2 (%56.8-86.3) | aralıkta |
| %70-80 | 5 | %74.5 | %60.0 (%23.1-88.2) | aralıkta |

### Kalibrasyon: İki Yarıda KG Var (ortalama sapma %0.9)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 595 | %5.6 | %5.0 (%3.6-7.1) | aralıkta |
| %10-20 | 54 | %12.1 | %7.4 (%2.9-17.6) | aralıkta |

### Kalibrasyon: 5.5 Üst (ortalama sapma %1.5)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 439 | %5.8 | %4.8 (%3.1-7.2) | aralıkta |
| %10-20 | 116 | %13.5 | %16.4 (%10.7-24.2) | aralıkta |
| %20-30 | 20 | %23.0 | %25.0 (%11.2-46.9) | aralıkta |
| %30-40 | 2 | %32.5 | %50.0 (%9.5-90.5) | aralıkta |

## Seçimler: CLV ve sanal kâr/zarar (sabit 1 birim)

CLV: alınan oran × kapanış adil olasılığı − 1 (pozitif = kapanıştan iyi fiyat alındı). Uzun vadede kârı en iyi öngören ölçü budur; kâr/zarar çok daha gürültülüdür.

| Tür | Seçim | Sonuçlanan | Tutan | Ort. oran | Kâr (birim) | ROI | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 4 | 4 | 1 | 3.54 | -1.95 | −%48.8 ±100.4 | −%26.80 ±5.28 (n 2) |
| Düşük eşikli ayrı liste (EV ≥ -%8; değer değil, beklenen getiri eksi) | 9 | 1 | 0 | 6.61 | -1.00 | −%100.0 ±0.0 | −%17.86 ±4.62 (n 6) |
| Maç başına en olası seçenek (bilgi, oynanmaz) | 1028 | 797 | 394 | 1.72 | -183.00 | −%23.0 ±5.9 | −%18.00 ±0.37 (n 916) |
| Motor değerli seçimi (kayıt anındaki eşik) | 4 | 4 | 1 | 3.54 | -1.95 | −%48.8 ±100.4 | −%26.80 ±5.28 (n 2) |
| Anlık Nesine gecikme uyarısı (taze borsa fiyatına göre ≥ %4) | 1 | 1 | 0 | 2.55 | -1.00 | −%100.0 ±0.0 | - (n 0) |
| Yarı Motoru değerli seçimi (İY, İY/MS; kayıt anındaki eşik) | 1 | 1 | 0 | 6.55 | -1.00 | −%100.0 ±0.0 | −%21.20 (n 1) |

### 1,80 dahil, 5,00 hariç seçimler

Aynı seçim farklı türlerde yer alabilir. Satırlar toplanmaz. İsabet ve ROI yalnız sonuçlanan seçimleri, CLV ise sonraki fiyatı bulunan seçimleri kapsar. Az sayıda seçimden kalıcı avantaj çıkarılamaz.

| Tür | Sonuçlanan | İsabet | ROI | CLV sayısı | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 3 | %33.3 | −%31.7 | 1 | −%29.50 |
| Düşük eşikli ayrı liste (EV ≥ -%8; değer değil, beklenen getiri eksi) | 0 | - | - | 5 | −%19.37 |
| Maç başına en olası seçenek (bilgi, oynanmaz) | 124 | %27.4 | −%30.4 | 131 | −%20.55 |
| Motor değerli seçimi (kayıt anındaki eşik) | 3 | %33.3 | −%31.7 | 1 | −%29.50 |
| Anlık Nesine gecikme uyarısı (taze borsa fiyatına göre ≥ %4) | 1 | %0.0 | −%100.0 | 0 | - |

> Sonuçlanan seçim 200'den az olan türlerde ROI tamamen şansa açık; ± aralığı sıfırı içeriyorsa kâr da zarar da kanıt değildir.

## İlk 11 güncellemesi

Geç veya zamanı doğrulanamayan 20 maç ölçüm dışında. Maç öncesi ilk 11 kaydı olan maç: 257; eksik etkisi uygulanan (fiyat ilk 11'den önce alınmış ve düzenli oyuncu eksiği var): 6. Fark: güncel tahminin log-loss'u − ilk tahminin (negatif = güncelleme iyileştirdi). Üreten: `scripts/ilk11_guncelle.py`.

- 234: kadro öncesi olduğu doğrulanmayan fiyat.
- 17: takım geçmişi yetersiz (en az 5 önceki ilk 11 gerekli).

75 dakikalık muhafazakâr sınırı geçmek, fiyatın kadroyu kesin içerdiğini kanıtlamaz.

| Pazar | Maç | Log-loss farkı |
| --- | ---: | ---: |
| MS (1X2) | 6 | +0.0017 ±0.0198 |
| 2.5 Alt/Üst | 2 | +0.0012 ±0.0095 |
| KG | 2 | -0.0030 ±0.0001 |
| İY (1X2) | 6 | -0.0038 ±0.0115 |

### Erken fiyatla kadro deneyi

40 maç önü eşleştirme; 38 doğrulanmış sonuç. Aynı erken fiyatla kadrolu/kadrosuz tahmin; en güncel tahminle kıyas değildir. Yalnız yeni zaman damgalı kayıtlar. Ana tahmin ve seçimler değiştirilmez.

| Pazar | Maç | Log-loss farkı |
| --- | ---: | ---: |
| MS (1X2) | 38 | +0.0005 ±0.0088 |
| 2.5 Alt/Üst | 38 | +0.0003 ±0.0072 |
| KG | 38 | -0.0003 ±0.0054 |
| İY (1X2) | 38 | -0.0033 ±0.0071 |
