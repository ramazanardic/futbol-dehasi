# İleriye dönük kayıt: tüm dönem

Maçlar başlamadan önce kaydedilen tahminlerin gerçek sonuçlarla karşılaştırması. Kaynak: `data/ileri_kayit/`, üreten: `scripts/ileri_kayit.py` (`ileri-kayit` iş akışı). Haftalık dosyalar: `haftalik/`. Aynı anda kaydedilen oran kıyası: [PIYASA.md](PIYASA.md). Pazar pazar kör test: [KOR_PAZAR.md](KOR_PAZAR.md). Yarı pazarlarında Nesine oranının kapanışa göre değeri: [YARI_KAPANIS.md](YARI_KAPANIS.md).

**Maç önü veri kanıtı:** ESPN ilk 11 237 maç (mevki bilgisi kullanılabilir 184 maç); Premier League FPL durum bilgisi 9 maç. Ham gözlemler `mac_onu.jsonl` dosyalarında; tahmin başarısı sayımına dahil değil.

Pro Motoru maç öncesi 1X2 kaydı: 219. Aynı karar penceresinde sonuçlanan ortak maç: 71. Ortak maçlarda log-loss (Pro / Kapanış): 0.9077 / 0.9182. Eşli fark: örneklem küçük (en az 500 eşli maç gerekir): üstünlük iddiası yok.

**Pro ek lig deneyi:** 4 zaman damgalı kayıt (ARG: 1, USA: 3). Yalnız önceki skorlar; ana performansa ve seçimlere dahil değildir. Ham kayıt: `pro_golge.jsonl`.

[Günlük karneler](gunluk/) · [Haftalık karneler](haftalik/) · [Aylık karneler](aylik/) · [Motor ve oran paneli](PANEL.md)

Kayıtlı maç: 1105, sonucu doğrulanan: 834, sonuç bekleyen ya da doğrulanamayan: 271. Seçim: 977.
LiveScore üzerinden doğrulanan sonuç: 395.
Nesine sonuç akışından (ev bilgisayarı, maç koduyla) doğrulanan sonuç: 37.
İki kaynak bağlantısıyla elle doğrulanan sonuç: 28.
İlk yarı skoru doğrulanan: 820/834 (İY, İY/MS ve yarı seçimleri yalnız bunlarda sonuçlanır).
Çalışma: 233; Nesine erişilemeyen: 0; ESPN günü okunamayan: 0.
Son sonuç turu (2026-12-19T07:24:15+00:00): 111 arandı, 3 eklendi; 105 bitmiş ESPN maçına eşleşmedi, 3 skor teyidi yok, 0 özet erişim hatası.
Son tur saatine göre açık kayıtlar: 157 başlamamış, 6 ilk 90 dakikada, 108 arama penceresinde ama doğrulanmamış, 0 arama penceresinden eski.

## Pazar bazında isabet ve kalibrasyon

İlk kayıtlar kullanılır. Yarı Motoru, Kapanış Motoru’nun skor dağılımını kullanır. Son iki sütun yalnızca her iki tarafta da fiyat veya tahmin bulunan aynı maçları karşılaştırır. Brier ve log-loss için düşük değer daha iyidir. Taban: hep en sık sonucu söyleyen tahminin isabeti; nadir pazarlarda (5.5/6.5 Üst gibi) isabet bu tabandan ibaret olabilir. Beceri: dönemin gerçek frekanslarını sabit tahmin etmeye göre Brier beceri skoru (0 = tabandan iyi değil, pozitif = daha iyi).

| Motor | Pazar | Maç | İsabet | Taban | Beceri | Brier | Log-loss | Ortak maç | Ortak log-loss (motor / piyasa) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Kapanış | MS (1X2) | 834 | %54.8 ±3.4 | %43.9 | +0.138 | 0.560 | 0.941 | 820 | 0.940 / 0.934 |
| Kapanış | 1.5 Alt/Üst | 655 | %76.9 ±3.2 | %76.9 | +0.024 | 0.346 | 0.528 | - | - |
| Kapanış | 2.5 Alt/Üst | 655 | %58.9 ±3.8 | %53.3 | +0.054 | 0.471 | 0.663 | 565 | 0.662 / 0.662 |
| Kapanış | 3.5 Alt/Üst | 655 | %67.9 ±3.6 | %66.4 | +0.052 | 0.423 | 0.613 | - | - |
| Kapanış | KG | 655 | %55.6 ±3.8 | %53.9 | +0.011 | 0.492 | 0.685 | - | - |
| Kapanış | Ev 1.5 Üst | 655 | %67.2 ±3.6 | %57.3 | +0.134 | 0.424 | 0.613 | - | - |
| Kapanış | Dep 1.5 Üst | 655 | %68.2 ±3.6 | %64.0 | +0.101 | 0.414 | 0.602 | - | - |
| Yarı | İY (1X2) | 820 | %46.5 ±3.4 | %36.6 | +0.067 | 0.617 | 1.020 | - | - |
| Yarı | 2Y (1X2) | 608 | %48.8 ±4.0 | %38.8 | +0.088 | 0.603 | 1.002 | - | - |
| Yarı | İY/MS | 820 | %35.4 ±3.3 | %27.4 | +0.063 | 0.781 | 1.819 | - | - |
| Yarı | İY 1.5 Üst | 643 | %65.3 ±3.7 | %65.2 | +0.022 | 0.444 | 0.636 | - | - |
| Yarı | 2Y 1.5 Üst | 643 | %55.5 ±3.8 | %53.7 | +0.011 | 0.492 | 0.685 | - | - |
| Yarı | İki Yarıda KG | 643 | %94.7 ±1.7 | %94.7 | +0.001 | 0.100 | 0.206 | - | - |
| Yarı | 5.5 Alt/Üst | 571 | %91.9 ±2.2 | %91.9 | +0.057 | 0.140 | 0.256 | - | - |
| Yarı | 6.5 Alt/Üst | 571 | %97.5 ±1.3 | %97.5 | +0.031 | 0.046 | 0.106 | - | - |
| Yarı | İY 0.5 Üst | 48 | %83.3 ±10.5 | %83.3 | -0.047 | 0.291 | 0.467 | - | - |
| Yarı | İY KG | 48 | %87.5 ±9.4 | %87.5 | -0.110 | 0.243 | 0.413 | - | - |
| Yarı | 2Y KG | 48 | %66.7 ±13.3 | %66.7 | -0.053 | 0.468 | 0.667 | - | - |
| Yarı | İki Yarıda 1.5 Üst | 48 | %83.3 ±10.5 | %83.3 | +0.025 | 0.271 | 0.444 | - | - |
| Yarı | Gol aralığı | 48 | %43.8 ±14.0 | %45.8 | -0.014 | 0.697 | 1.293 | - | - |
| Yarı | İY skoru | 559 | %28.3 ±3.7 | %26.5 | +0.020 | 0.816 | 1.970 | - | - |
| Yarı | 2Y skoru | 559 | %21.6 ±3.4 | %22.7 | +0.006 | 0.868 | 2.257 | - | - |

Kalibrasyon tablolarında gerçekleşenin yanındaki aralık 95% Wilson aralığıdır; tahmin bu aralığın dışındaysa bant "dışında" diye işaretlenir (ortalama sapma düşük olasılık bantlarındaki hatayı gizleyebilir).

### Kalibrasyon: MS (her seçim ayrı) (ortalama sapma %0.8)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 127 | %6.6 | %0.8 (%0.1-4.3) | dışında |
| %10-20 | 357 | %16.0 | %16.0 (%12.5-20.1) | aralıkta |
| %20-30 | 907 | %25.1 | %25.0 (%22.3-27.9) | aralıkta |
| %30-40 | 405 | %34.4 | %34.1 (%29.6-38.8) | aralıkta |
| %40-50 | 273 | %45.1 | %46.9 (%41.1-52.8) | aralıkta |
| %50-60 | 193 | %54.8 | %55.4 (%48.4-62.3) | aralıkta |
| %60-70 | 118 | %64.4 | %64.4 (%55.4-72.5) | aralıkta |
| %70-80 | 75 | %74.8 | %74.7 (%63.8-83.1) | aralıkta |
| %80-90 | 40 | %85.2 | %92.5 (%80.1-97.4) | aralıkta |
| %90-100 | 7 | %93.1 | %100.0 (%64.6-100.0) | aralıkta |

### Kalibrasyon: 2.5 Üst (ortalama sapma %2.6)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %20-30 | 5 | %29.1 | %0.0 (%0.0-43.4) | aralıkta |
| %30-40 | 38 | %36.2 | %36.8 (%23.4-52.7) | aralıkta |
| %40-50 | 144 | %46.2 | %42.4 (%34.6-50.5) | aralıkta |
| %50-60 | 265 | %54.7 | %51.7 (%45.7-57.6) | aralıkta |
| %60-70 | 139 | %64.3 | %64.0 (%55.8-71.5) | aralıkta |
| %70-80 | 55 | %73.9 | %72.7 (%59.8-82.7) | aralıkta |
| %80-90 | 9 | %82.5 | %88.9 (%56.5-98.0) | aralıkta |

### Kalibrasyon: KG Var (ortalama sapma %1.9)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %30-40 | 21 | %37.9 | %47.6 (%28.3-67.6) | aralıkta |
| %40-50 | 120 | %46.1 | %45.8 (%37.2-54.7) | aralıkta |
| %50-60 | 371 | %55.1 | %53.6 (%48.6-58.7) | aralıkta |
| %60-70 | 126 | %63.3 | %60.3 (%51.6-68.4) | aralıkta |
| %70-80 | 17 | %72.9 | %76.5 (%52.7-90.4) | aralıkta |

### Kalibrasyon: İY/MS (her seçim ayrı) (ortalama sapma %0.3)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 4210 | %4.4 | %4.3 (%3.7-5.0) | aralıkta |
| %10-20 | 2197 | %14.7 | %14.5 (%13.1-16.0) | aralıkta |
| %20-30 | 537 | %23.9 | %23.8 (%20.4-27.6) | aralıkta |
| %30-40 | 237 | %34.4 | %35.4 (%29.6-41.7) | aralıkta |
| %40-50 | 110 | %44.1 | %46.4 (%37.3-55.6) | aralıkta |
| %50-60 | 53 | %54.0 | %60.4 (%46.9-72.4) | aralıkta |
| %60-70 | 31 | %64.1 | %74.2 (%56.8-86.3) | aralıkta |
| %70-80 | 5 | %74.5 | %60.0 (%23.1-88.2) | aralıkta |

### Kalibrasyon: İki Yarıda KG Var (ortalama sapma %0.9)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 589 | %5.6 | %5.1 (%3.6-7.2) | aralıkta |
| %10-20 | 54 | %12.1 | %7.4 (%2.9-17.6) | aralıkta |

### Kalibrasyon: 5.5 Üst (ortalama sapma %1.4)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 433 | %5.7 | %4.8 (%3.2-7.3) | aralıkta |
| %10-20 | 116 | %13.5 | %16.4 (%10.7-24.2) | aralıkta |
| %20-30 | 20 | %23.0 | %25.0 (%11.2-46.9) | aralıkta |
| %30-40 | 2 | %32.5 | %50.0 (%9.5-90.5) | aralıkta |

## Seçimler: CLV ve sanal kâr/zarar (sabit 1 birim)

CLV: alınan oran × kapanış adil olasılığı − 1 (pozitif = kapanıştan iyi fiyat alındı). Uzun vadede kârı en iyi öngören ölçü budur; kâr/zarar çok daha gürültülüdür.

| Tür | Seçim | Sonuçlanan | Tutan | Ort. oran | Kâr (birim) | ROI | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 4 | 4 | 1 | 3.54 | -1.95 | −%48.8 ±100.4 | −%26.80 ±5.28 (n 2) |
| Düşük eşikli ayrı liste (EV ≥ -%8; değer değil, beklenen getiri eksi) | 6 | 1 | 0 | 6.61 | -1.00 | −%100.0 ±0.0 | −%11.25 ±3.45 (n 4) |
| Maç başına en olası seçenek (bilgi, oynanmaz) | 961 | 792 | 391 | 1.72 | -182.50 | −%23.0 ±5.9 | −%18.03 ±0.42 (n 800) |
| Motor değerli seçimi (kayıt anındaki eşik) | 4 | 4 | 1 | 3.54 | -1.95 | −%48.8 ±100.4 | −%26.80 ±5.28 (n 2) |
| Anlık Nesine gecikme uyarısı (taze borsa fiyatına göre ≥ %4) | 1 | 1 | 0 | 2.55 | -1.00 | −%100.0 ±0.0 | - (n 0) |
| Yarı Motoru değerli seçimi (İY, İY/MS; kayıt anındaki eşik) | 1 | 1 | 0 | 6.55 | -1.00 | −%100.0 ±0.0 | −%21.20 (n 1) |

### 1,80 dahil, 5,00 hariç seçimler

Aynı seçim farklı türlerde yer alabilir. Satırlar toplanmaz. İsabet ve ROI yalnız sonuçlanan seçimleri, CLV ise sonraki fiyatı bulunan seçimleri kapsar. Az sayıda seçimden kalıcı avantaj çıkarılamaz.

| Tür | Sonuçlanan | İsabet | ROI | CLV sayısı | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 3 | %33.3 | −%31.7 | 1 | −%29.50 |
| Düşük eşikli ayrı liste (EV ≥ -%8; değer değil, beklenen getiri eksi) | 0 | - | - | 3 | −%11.56 |
| Maç başına en olası seçenek (bilgi, oynanmaz) | 124 | %27.4 | −%30.4 | 122 | −%20.68 |
| Motor değerli seçimi (kayıt anındaki eşik) | 3 | %33.3 | −%31.7 | 1 | −%29.50 |
| Anlık Nesine gecikme uyarısı (taze borsa fiyatına göre ≥ %4) | 1 | %0.0 | −%100.0 | 0 | - |

> Sonuçlanan seçim 200'den az olan türlerde ROI tamamen şansa açık; ± aralığı sıfırı içeriyorsa kâr da zarar da kanıt değildir.

## İlk 11 güncellemesi

Geç veya zamanı doğrulanamayan 20 maç ölçüm dışında. Maç öncesi ilk 11 kaydı olan maç: 256; eksik etkisi uygulanan (fiyat ilk 11'den önce alınmış ve düzenli oyuncu eksiği var): 6. Fark: güncel tahminin log-loss'u − ilk tahminin (negatif = güncelleme iyileştirdi). Üreten: `scripts/ilk11_guncelle.py`.

- 233: kadro öncesi olduğu doğrulanmayan fiyat.
- 17: takım geçmişi yetersiz (en az 5 önceki ilk 11 gerekli).

75 dakikalık muhafazakâr sınırı geçmek, fiyatın kadroyu kesin içerdiğini kanıtlamaz.

| Pazar | Maç | Log-loss farkı |
| --- | ---: | ---: |
| MS (1X2) | 6 | +0.0017 ±0.0198 |
| 2.5 Alt/Üst | 2 | +0.0012 ±0.0095 |
| KG | 2 | -0.0030 ±0.0001 |
| İY (1X2) | 6 | -0.0038 ±0.0115 |

### Erken fiyatla kadro deneyi

39 maç önü eşleştirme; 32 doğrulanmış sonuç. Aynı erken fiyatla kadrolu/kadrosuz tahmin; en güncel tahminle kıyas değildir. Yalnız yeni zaman damgalı kayıtlar. Ana tahmin ve seçimler değiştirilmez.

| Pazar | Maç | Log-loss farkı |
| --- | ---: | ---: |
| MS (1X2) | 32 | -0.0033 ±0.0088 |
| 2.5 Alt/Üst | 32 | +0.0023 ±0.0074 |
| KG | 32 | -0.0022 ±0.0040 |
| İY (1X2) | 32 | -0.0052 ±0.0080 |
