# İleriye dönük kayıt: tüm dönem

Maçlar başlamadan önce kaydedilen tahminlerin gerçek sonuçlarla karşılaştırması. Kaynak: `data/ileri_kayit/`, üreten: `scripts/ileri_kayit.py` (`ileri-kayit` iş akışı). Haftalık dosyalar: `haftalik/`. Aynı anda kaydedilen oran kıyası: [PIYASA.md](PIYASA.md). Pazar pazar kör test: [KOR_PAZAR.md](KOR_PAZAR.md). Yarı pazarlarında Nesine oranının kapanışa göre değeri: [YARI_KAPANIS.md](YARI_KAPANIS.md).

**Maç önü veri kanıtı:** ESPN ilk 11 238 maç (mevki bilgisi kullanılabilir 185 maç); Premier League FPL durum bilgisi 9 maç. Ham gözlemler `mac_onu.jsonl` dosyalarında; tahmin başarısı sayımına dahil değil.

Pro Motoru maç öncesi 1X2 kaydı: 234. Aynı karar penceresinde sonuçlanan ortak maç: 71. Ortak maçlarda log-loss (Pro / Kapanış): 0.9077 / 0.9182. Eşli fark: örneklem küçük (en az 500 eşli maç gerekir): üstünlük iddiası yok.

**Pro ek lig deneyi:** 4 zaman damgalı kayıt (ARG: 1, USA: 3). Yalnız önceki skorlar; ana performansa ve seçimlere dahil değildir. Ham kayıt: `pro_golge.jsonl`.

[Günlük karneler](gunluk/) · [Haftalık karneler](haftalik/) · [Aylık karneler](aylik/) · [Motor ve oran paneli](PANEL.md)

Kayıtlı maç: 1172, sonucu doğrulanan: 838, sonuç bekleyen ya da doğrulanamayan: 334. Seçim: 1039.
LiveScore üzerinden doğrulanan sonuç: 395.
Nesine sonuç akışından (ev bilgisayarı, maç koduyla) doğrulanan sonuç: 37.
İki kaynak bağlantısıyla elle doğrulanan sonuç: 28.
İlk yarı skoru doğrulanan: 824/838 (İY, İY/MS ve yarı seçimleri yalnız bunlarda sonuçlanır).
Çalışma: 236; Nesine erişilemeyen: 0; ESPN günü okunamayan: 0.
Son sonuç turu (2026-12-19T08:54:37+00:00): 110 arandı, 0 eklendi; 107 bitmiş ESPN maçına eşleşmedi, 3 skor teyidi yok, 0 özet erişim hatası.
Son tur saatine göre açık kayıtlar: 222 başlamamış, 2 ilk 90 dakikada, 110 arama penceresinde ama doğrulanmamış, 0 arama penceresinden eski.

## Pazar bazında isabet ve kalibrasyon

İlk kayıtlar kullanılır. Yarı Motoru, Kapanış Motoru’nun skor dağılımını kullanır. Son iki sütun yalnızca her iki tarafta da fiyat veya tahmin bulunan aynı maçları karşılaştırır. Brier ve log-loss için düşük değer daha iyidir. Taban: hep en sık sonucu söyleyen tahminin isabeti; nadir pazarlarda (5.5/6.5 Üst gibi) isabet bu tabandan ibaret olabilir. Beceri: dönemin gerçek frekanslarını sabit tahmin etmeye göre Brier beceri skoru (0 = tabandan iyi değil, pozitif = daha iyi).

| Motor | Pazar | Maç | İsabet | Taban | Beceri | Brier | Log-loss | Ortak maç | Ortak log-loss (motor / piyasa) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Kapanış | MS (1X2) | 838 | %54.9 ±3.4 | %43.9 | +0.138 | 0.560 | 0.941 | 824 | 0.940 / 0.934 |
| Kapanış | 1.5 Alt/Üst | 659 | %77.1 ±3.2 | %77.1 | +0.024 | 0.345 | 0.527 | - | - |
| Kapanış | 2.5 Alt/Üst | 659 | %58.9 ±3.8 | %53.4 | +0.053 | 0.471 | 0.663 | 569 | 0.662 / 0.662 |
| Kapanış | 3.5 Alt/Üst | 659 | %68.1 ±3.6 | %66.6 | +0.052 | 0.422 | 0.612 | - | - |
| Kapanış | KG | 659 | %55.7 ±3.8 | %54.0 | +0.010 | 0.492 | 0.685 | - | - |
| Kapanış | Ev 1.5 Üst | 659 | %67.2 ±3.6 | %57.2 | +0.134 | 0.424 | 0.613 | - | - |
| Kapanış | Dep 1.5 Üst | 659 | %68.3 ±3.6 | %64.0 | +0.101 | 0.414 | 0.601 | - | - |
| Yarı | İY (1X2) | 824 | %46.5 ±3.4 | %36.7 | +0.067 | 0.617 | 1.020 | - | - |
| Yarı | 2Y (1X2) | 612 | %48.9 ±4.0 | %38.9 | +0.086 | 0.604 | 1.004 | - | - |
| Yarı | İY/MS | 824 | %35.3 ±3.3 | %27.4 | +0.063 | 0.781 | 1.820 | - | - |
| Yarı | İY 1.5 Üst | 647 | %65.2 ±3.7 | %65.1 | +0.021 | 0.445 | 0.637 | - | - |
| Yarı | 2Y 1.5 Üst | 647 | %55.8 ±3.8 | %53.8 | +0.011 | 0.491 | 0.685 | - | - |
| Yarı | İki Yarıda KG | 647 | %94.7 ±1.7 | %94.7 | +0.001 | 0.099 | 0.205 | - | - |
| Yarı | 5.5 Alt/Üst | 575 | %92.0 ±2.2 | %92.0 | +0.057 | 0.139 | 0.255 | - | - |
| Yarı | 6.5 Alt/Üst | 575 | %97.6 ±1.3 | %97.6 | +0.031 | 0.046 | 0.106 | - | - |
| Yarı | İY 0.5 Üst | 52 | %82.7 ±10.3 | %82.7 | -0.051 | 0.301 | 0.479 | - | - |
| Yarı | İY KG | 52 | %86.5 ±9.3 | %86.5 | -0.084 | 0.253 | 0.423 | - | - |
| Yarı | 2Y KG | 52 | %69.2 ±12.5 | %69.2 | -0.046 | 0.445 | 0.643 | - | - |
| Yarı | İki Yarıda 1.5 Üst | 52 | %84.6 ±9.8 | %84.6 | +0.020 | 0.255 | 0.425 | - | - |
| Yarı | Gol aralığı | 52 | %48.1 ±13.6 | %50.0 | -0.019 | 0.674 | 1.253 | - | - |
| Yarı | İY skoru | 563 | %28.2 ±3.7 | %26.5 | +0.020 | 0.816 | 1.970 | - | - |
| Yarı | 2Y skoru | 563 | %21.5 ±3.4 | %22.6 | +0.006 | 0.868 | 2.258 | - | - |

Kalibrasyon tablolarında gerçekleşenin yanındaki aralık 95% Wilson aralığıdır; tahmin bu aralığın dışındaysa bant "dışında" diye işaretlenir (ortalama sapma düşük olasılık bantlarındaki hatayı gizleyebilir).

### Kalibrasyon: MS (her seçim ayrı) (ortalama sapma %0.9)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 127 | %6.6 | %0.8 (%0.1-4.3) | dışında |
| %10-20 | 358 | %16.0 | %15.9 (%12.5-20.1) | aralıkta |
| %20-30 | 913 | %25.1 | %25.0 (%22.3-27.9) | aralıkta |
| %30-40 | 406 | %34.4 | %34.0 (%29.6-38.7) | aralıkta |
| %40-50 | 275 | %45.0 | %47.3 (%41.5-53.2) | aralıkta |
| %50-60 | 195 | %54.7 | %55.4 (%48.4-62.2) | aralıkta |
| %60-70 | 118 | %64.4 | %64.4 (%55.4-72.5) | aralıkta |
| %70-80 | 75 | %74.8 | %74.7 (%63.8-83.1) | aralıkta |
| %80-90 | 40 | %85.2 | %92.5 (%80.1-97.4) | aralıkta |
| %90-100 | 7 | %93.1 | %100.0 (%64.6-100.0) | aralıkta |

### Kalibrasyon: 2.5 Üst (ortalama sapma %2.4)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %20-30 | 5 | %29.1 | %0.0 (%0.0-43.4) | aralıkta |
| %30-40 | 38 | %36.2 | %36.8 (%23.4-52.7) | aralıkta |
| %40-50 | 145 | %46.2 | %42.8 (%35.0-50.9) | aralıkta |
| %50-60 | 267 | %54.7 | %51.7 (%45.7-57.6) | aralıkta |
| %60-70 | 140 | %64.3 | %64.3 (%56.1-71.7) | aralıkta |
| %70-80 | 55 | %73.9 | %72.7 (%59.8-82.7) | aralıkta |
| %80-90 | 9 | %82.5 | %88.9 (%56.5-98.0) | aralıkta |

### Kalibrasyon: KG Var (ortalama sapma %1.7)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %30-40 | 21 | %37.9 | %47.6 (%28.3-67.6) | aralıkta |
| %40-50 | 120 | %46.1 | %45.8 (%37.2-54.7) | aralıkta |
| %50-60 | 374 | %55.1 | %54.0 (%48.9-59.0) | aralıkta |
| %60-70 | 127 | %63.3 | %59.8 (%51.1-68.0) | aralıkta |
| %70-80 | 17 | %72.9 | %76.5 (%52.7-90.4) | aralıkta |

### Kalibrasyon: İY/MS (her seçim ayrı) (ortalama sapma %0.3)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 4229 | %4.4 | %4.3 (%3.7-5.0) | aralıkta |
| %10-20 | 2210 | %14.7 | %14.5 (%13.1-16.0) | aralıkta |
| %20-30 | 539 | %23.9 | %23.7 (%20.3-27.5) | aralıkta |
| %30-40 | 239 | %34.4 | %35.6 (%29.8-41.8) | aralıkta |
| %40-50 | 110 | %44.1 | %46.4 (%37.3-55.6) | aralıkta |
| %50-60 | 53 | %54.0 | %60.4 (%46.9-72.4) | aralıkta |
| %60-70 | 31 | %64.1 | %74.2 (%56.8-86.3) | aralıkta |
| %70-80 | 5 | %74.5 | %60.0 (%23.1-88.2) | aralıkta |

### Kalibrasyon: İki Yarıda KG Var (ortalama sapma %0.9)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 593 | %5.6 | %5.1 (%3.6-7.1) | aralıkta |
| %10-20 | 54 | %12.1 | %7.4 (%2.9-17.6) | aralıkta |

### Kalibrasyon: 5.5 Üst (ortalama sapma %1.4)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 437 | %5.8 | %4.8 (%3.2-7.2) | aralıkta |
| %10-20 | 116 | %13.5 | %16.4 (%10.7-24.2) | aralıkta |
| %20-30 | 20 | %23.0 | %25.0 (%11.2-46.9) | aralıkta |
| %30-40 | 2 | %32.5 | %50.0 (%9.5-90.5) | aralıkta |

## Seçimler: CLV ve sanal kâr/zarar (sabit 1 birim)

CLV: alınan oran × kapanış adil olasılığı − 1 (pozitif = kapanıştan iyi fiyat alındı). Uzun vadede kârı en iyi öngören ölçü budur; kâr/zarar çok daha gürültülüdür.

| Tür | Seçim | Sonuçlanan | Tutan | Ort. oran | Kâr (birim) | ROI | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 4 | 4 | 1 | 3.54 | -1.95 | −%48.8 ±100.4 | −%26.80 ±5.28 (n 2) |
| Düşük eşikli ayrı liste (EV ≥ -%8; değer değil, beklenen getiri eksi) | 9 | 1 | 0 | 6.61 | -1.00 | −%100.0 ±0.0 | −%11.12 ±5.54 (n 4) |
| Maç başına en olası seçenek (bilgi, oynanmaz) | 1020 | 794 | 392 | 1.72 | -183.01 | −%23.0 ±5.9 | −%18.05 ±0.38 (n 896) |
| Motor değerli seçimi (kayıt anındaki eşik) | 4 | 4 | 1 | 3.54 | -1.95 | −%48.8 ±100.4 | −%26.80 ±5.28 (n 2) |
| Anlık Nesine gecikme uyarısı (taze borsa fiyatına göre ≥ %4) | 1 | 1 | 0 | 2.55 | -1.00 | −%100.0 ±0.0 | - (n 0) |
| Yarı Motoru değerli seçimi (İY, İY/MS; kayıt anındaki eşik) | 1 | 1 | 0 | 6.55 | -1.00 | −%100.0 ±0.0 | −%21.20 (n 1) |

### 1,80 dahil, 5,00 hariç seçimler

Aynı seçim farklı türlerde yer alabilir. Satırlar toplanmaz. İsabet ve ROI yalnız sonuçlanan seçimleri, CLV ise sonraki fiyatı bulunan seçimleri kapsar. Az sayıda seçimden kalıcı avantaj çıkarılamaz.

| Tür | Sonuçlanan | İsabet | ROI | CLV sayısı | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 3 | %33.3 | −%31.7 | 1 | −%29.50 |
| Düşük eşikli ayrı liste (EV ≥ -%8; değer değil, beklenen getiri eksi) | 0 | - | - | 3 | −%11.39 |
| Maç başına en olası seçenek (bilgi, oynanmaz) | 124 | %27.4 | −%30.4 | 130 | −%20.59 |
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

40 maç önü eşleştirme; 36 doğrulanmış sonuç. Aynı erken fiyatla kadrolu/kadrosuz tahmin; en güncel tahminle kıyas değildir. Yalnız yeni zaman damgalı kayıtlar. Ana tahmin ve seçimler değiştirilmez.

| Pazar | Maç | Log-loss farkı |
| --- | ---: | ---: |
| MS (1X2) | 36 | -0.0011 ±0.0085 |
| 2.5 Alt/Üst | 36 | +0.0007 ±0.0076 |
| KG | 36 | -0.0004 ±0.0057 |
| İY (1X2) | 36 | -0.0037 ±0.0075 |
