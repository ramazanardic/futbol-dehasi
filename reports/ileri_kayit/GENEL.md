# İleriye dönük kayıt: tüm dönem

Maçlar başlamadan önce kaydedilen tahminlerin gerçek sonuçlarla karşılaştırması. Kaynak: `data/ileri_kayit/`, üreten: `scripts/ileri_kayit.py` (`ileri-kayit` iş akışı). Haftalık dosyalar: `haftalik/`. Aynı anda kaydedilen oran kıyası: [PIYASA.md](PIYASA.md). Pazar pazar kör test: [KOR_PAZAR.md](KOR_PAZAR.md). Yarı pazarlarında Nesine oranının kapanışa göre değeri: [YARI_KAPANIS.md](YARI_KAPANIS.md).

**Maç önü veri kanıtı:** ESPN ilk 11 316 maç (mevki bilgisi kullanılabilir 251 maç); Premier League FPL durum bilgisi 13 maç. Ham gözlemler `mac_onu.jsonl` dosyalarında; tahmin başarısı sayımına dahil değil.

Pro Motoru maç öncesi 1X2 kaydı: 234. Aynı karar penceresinde sonuçlanan ortak maç: 84. Ortak maçlarda log-loss (Pro / Kapanış): 0.9196 / 0.9274. Eşli fark: örneklem küçük (en az 500 eşli maç gerekir): üstünlük iddiası yok.

**Pro ek lig deneyi:** 4 zaman damgalı kayıt (ARG: 1, USA: 3). Yalnız önceki skorlar; ana performansa ve seçimlere dahil değildir. Ham kayıt: `pro_golge.jsonl`.

[Günlük karneler](gunluk/) · [Haftalık karneler](haftalik/) · [Aylık karneler](aylik/) · [Motor ve oran paneli](PANEL.md)

Kayıtlı maç: 1187, sonucu doğrulanan: 880, sonuç bekleyen ya da doğrulanamayan: 307. Seçim: 1075.
LiveScore üzerinden doğrulanan sonuç: 410.
Nesine sonuç akışından (ev bilgisayarı, maç koduyla) doğrulanan sonuç: 37.
İki kaynak bağlantısıyla elle doğrulanan sonuç: 28.
İlk yarı skoru doğrulanan: 866/880 (İY, İY/MS ve yarı seçimleri yalnız bunlarda sonuçlanır).
Çalışma: 248; Nesine erişilemeyen: 0; ESPN günü okunamayan: 0.
Son sonuç turu (2026-12-19T15:38:02+00:00): 147 arandı, 4 eklendi; 141 bitmiş ESPN maçına eşleşmedi, 4 skor teyidi yok, 0 özet erişim hatası.
Son tur saatine göre açık kayıtlar: 68 başlamamış, 96 ilk 90 dakikada, 143 arama penceresinde ama doğrulanmamış, 0 arama penceresinden eski.

## Pazar bazında isabet ve kalibrasyon

İlk kayıtlar kullanılır. Yarı Motoru, Kapanış Motoru’nun skor dağılımını kullanır. Son iki sütun yalnızca her iki tarafta da fiyat veya tahmin bulunan aynı maçları karşılaştırır. Brier ve log-loss için düşük değer daha iyidir. Taban: hep en sık sonucu söyleyen tahminin isabeti; nadir pazarlarda (5.5/6.5 Üst gibi) isabet bu tabandan ibaret olabilir. Beceri: dönemin gerçek frekanslarını sabit tahmin etmeye göre Brier beceri skoru (0 = tabandan iyi değil, pozitif = daha iyi).

| Motor | Pazar | Maç | İsabet | Taban | Beceri | Brier | Log-loss | Ortak maç | Ortak log-loss (motor / piyasa) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Kapanış | MS (1X2) | 880 | %54.2 ±3.3 | %43.4 | +0.129 | 0.567 | 0.952 | 866 | 0.951 / 0.945 |
| Kapanış | 1.5 Alt/Üst | 692 | %77.5 ±3.1 | %77.5 | +0.023 | 0.341 | 0.523 | - | - |
| Kapanış | 2.5 Alt/Üst | 692 | %58.5 ±3.7 | %53.8 | +0.049 | 0.473 | 0.664 | 602 | 0.664 / 0.664 |
| Kapanış | 3.5 Alt/Üst | 692 | %67.3 ±3.5 | %65.9 | +0.051 | 0.426 | 0.617 | - | - |
| Kapanış | KG | 692 | %56.2 ±3.7 | %54.6 | +0.013 | 0.489 | 0.682 | - | - |
| Kapanış | Ev 1.5 Üst | 692 | %66.0 ±3.5 | %57.2 | +0.120 | 0.431 | 0.620 | - | - |
| Kapanış | Dep 1.5 Üst | 692 | %67.8 ±3.5 | %63.6 | +0.103 | 0.416 | 0.603 | - | - |
| Yarı | İY (1X2) | 866 | %46.5 ±3.3 | %37.4 | +0.066 | 0.618 | 1.020 | - | - |
| Yarı | 2Y (1X2) | 654 | %47.6 ±3.8 | %38.1 | +0.078 | 0.611 | 1.014 | - | - |
| Yarı | İY/MS | 866 | %35.0 ±3.2 | %27.0 | +0.060 | 0.784 | 1.827 | - | - |
| Yarı | İY 1.5 Üst | 680 | %63.7 ±3.6 | %63.5 | +0.021 | 0.454 | 0.645 | - | - |
| Yarı | 2Y 1.5 Üst | 680 | %56.5 ±3.7 | %54.0 | +0.014 | 0.490 | 0.683 | - | - |
| Yarı | İki Yarıda KG | 680 | %94.3 ±1.7 | %94.3 | +0.006 | 0.108 | 0.217 | - | - |
| Yarı | 5.5 Alt/Üst | 608 | %91.8 ±2.2 | %91.8 | +0.054 | 0.143 | 0.261 | - | - |
| Yarı | 6.5 Alt/Üst | 608 | %97.2 ±1.3 | %97.2 | +0.029 | 0.053 | 0.118 | - | - |
| Yarı | İY 0.5 Üst | 85 | %81.2 ±8.3 | %81.2 | -0.037 | 0.317 | 0.497 | - | - |
| Yarı | İY KG | 85 | %71.8 ±9.6 | %71.8 | -0.023 | 0.414 | 0.607 | - | - |
| Yarı | 2Y KG | 85 | %70.6 ±9.7 | %70.6 | -0.012 | 0.420 | 0.613 | - | - |
| Yarı | İki Yarıda 1.5 Üst | 85 | %77.6 ±8.9 | %77.6 | +0.040 | 0.333 | 0.512 | - | - |
| Yarı | Gol aralığı | 85 | %43.5 ±10.5 | %44.7 | -0.002 | 0.691 | 1.274 | - | - |
| Yarı | İY skoru | 596 | %27.7 ±3.6 | %26.2 | +0.020 | 0.820 | 1.994 | - | - |
| Yarı | 2Y skoru | 596 | %21.1 ±3.3 | %22.7 | +0.005 | 0.869 | 2.263 | - | - |

Kalibrasyon tablolarında gerçekleşenin yanındaki aralık 95% Wilson aralığıdır; tahmin bu aralığın dışındaysa bant "dışında" diye işaretlenir (ortalama sapma düşük olasılık bantlarındaki hatayı gizleyebilir).

### Kalibrasyon: MS (her seçim ayrı) (ortalama sapma %0.8)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 131 | %6.6 | %2.3 (%0.8-6.5) | dışında |
| %10-20 | 372 | %16.0 | %15.9 (%12.5-19.9) | aralıkta |
| %20-30 | 963 | %25.1 | %25.5 (%22.9-28.4) | aralıkta |
| %30-40 | 428 | %34.4 | %33.9 (%29.6-38.5) | aralıkta |
| %40-50 | 291 | %45.0 | %46.4 (%40.7-52.1) | aralıkta |
| %50-60 | 207 | %54.7 | %54.6 (%47.8-61.2) | aralıkta |
| %60-70 | 123 | %64.4 | %63.4 (%54.6-71.4) | aralıkta |
| %70-80 | 77 | %74.9 | %74.0 (%63.3-82.5) | aralıkta |
| %80-90 | 40 | %85.2 | %92.5 (%80.1-97.4) | aralıkta |
| %90-100 | 8 | %92.7 | %87.5 (%52.9-97.8) | aralıkta |

### Kalibrasyon: 2.5 Üst (ortalama sapma %2.8)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %20-30 | 5 | %29.1 | %0.0 (%0.0-43.4) | aralıkta |
| %30-40 | 40 | %36.3 | %40.0 (%26.3-55.4) | aralıkta |
| %40-50 | 148 | %46.2 | %43.2 (%35.5-51.3) | aralıkta |
| %50-60 | 286 | %54.7 | %51.4 (%45.6-57.1) | aralıkta |
| %60-70 | 149 | %64.2 | %65.1 (%57.2-72.3) | aralıkta |
| %70-80 | 55 | %73.9 | %72.7 (%59.8-82.7) | aralıkta |
| %80-90 | 9 | %82.5 | %88.9 (%56.5-98.0) | aralıkta |

### Kalibrasyon: KG Var (ortalama sapma %1.2)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %30-40 | 21 | %37.9 | %47.6 (%28.3-67.6) | aralıkta |
| %40-50 | 124 | %46.1 | %46.0 (%37.4-54.7) | aralıkta |
| %50-60 | 393 | %55.1 | %54.5 (%49.5-59.3) | aralıkta |
| %60-70 | 137 | %63.3 | %61.3 (%53.0-69.1) | aralıkta |
| %70-80 | 17 | %72.9 | %76.5 (%52.7-90.4) | aralıkta |

### Kalibrasyon: İY/MS (her seçim ayrı) (ortalama sapma %0.2)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 4438 | %4.4 | %4.3 (%3.8-5.0) | aralıkta |
| %10-20 | 2325 | %14.7 | %14.6 (%13.2-16.1) | aralıkta |
| %20-30 | 573 | %23.9 | %23.7 (%20.4-27.4) | aralıkta |
| %30-40 | 251 | %34.3 | %34.7 (%29.0-40.7) | aralıkta |
| %40-50 | 115 | %44.0 | %46.1 (%37.3-55.2) | aralıkta |
| %50-60 | 55 | %54.0 | %60.0 (%46.8-71.9) | aralıkta |
| %60-70 | 31 | %64.1 | %74.2 (%56.8-86.3) | aralıkta |
| %70-80 | 6 | %73.9 | %50.0 (%18.8-81.2) | aralıkta |

### Kalibrasyon: İki Yarıda KG Var (ortalama sapma %0.5)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 625 | %5.7 | %5.6 (%4.1-7.7) | aralıkta |
| %10-20 | 55 | %12.1 | %7.3 (%2.9-17.3) | aralıkta |

### Kalibrasyon: 5.5 Üst (ortalama sapma %1.2)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 465 | %5.8 | %5.2 (%3.5-7.6) | aralıkta |
| %10-20 | 121 | %13.4 | %16.5 (%11.0-24.2) | aralıkta |
| %20-30 | 20 | %23.0 | %25.0 (%11.2-46.9) | aralıkta |
| %30-40 | 2 | %32.5 | %50.0 (%9.5-90.5) | aralıkta |

## Seçimler: CLV ve sanal kâr/zarar (sabit 1 birim)

CLV: alınan oran × kapanış adil olasılığı − 1 (pozitif = kapanıştan iyi fiyat alındı). Uzun vadede kârı en iyi öngören ölçü budur; kâr/zarar çok daha gürültülüdür.

| Tür | Seçim | Sonuçlanan | Tutan | Ort. oran | Kâr (birim) | ROI | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 4 | 4 | 1 | 3.54 | -1.95 | −%48.8 ±100.4 | −%26.80 ±5.28 (n 2) |
| Düşük eşikli ayrı liste (EV ≥ -%8; değer değil, beklenen getiri eksi) | 12 | 5 | 1 | 7.86 | -2.05 | −%41.0 ±115.6 | −%23.55 ±9.32 (n 8) |
| Maç başına en olası seçenek (bilgi, oynanmaz) | 1053 | 840 | 420 | 1.71 | -189.21 | −%22.5 ±5.7 | −%17.99 ±0.37 (n 957) |
| Motor değerli seçimi (kayıt anındaki eşik) | 4 | 4 | 1 | 3.54 | -1.95 | −%48.8 ±100.4 | −%26.80 ±5.28 (n 2) |
| Anlık Nesine gecikme uyarısı (taze borsa fiyatına göre ≥ %4) | 1 | 1 | 0 | 2.55 | -1.00 | −%100.0 ±0.0 | - (n 0) |
| Yarı Motoru değerli seçimi (İY, İY/MS; kayıt anındaki eşik) | 1 | 1 | 0 | 6.55 | -1.00 | −%100.0 ±0.0 | −%21.20 (n 1) |

### 1,80 dahil, 5,00 hariç seçimler

Aynı seçim farklı türlerde yer alabilir. Satırlar toplanmaz. İsabet ve ROI yalnız sonuçlanan seçimleri, CLV ise sonraki fiyatı bulunan seçimleri kapsar. Az sayıda seçimden kalıcı avantaj çıkarılamaz.

| Tür | Sonuçlanan | İsabet | ROI | CLV sayısı | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 3 | %33.3 | −%31.7 | 1 | −%29.50 |
| Düşük eşikli ayrı liste (EV ≥ -%8; değer değil, beklenen getiri eksi) | 2 | %50.0 | +%47.5 | 6 | −%21.66 |
| Maç başına en olası seçenek (bilgi, oynanmaz) | 126 | %27.8 | −%30.0 | 132 | −%20.49 |
| Motor değerli seçimi (kayıt anındaki eşik) | 3 | %33.3 | −%31.7 | 1 | −%29.50 |
| Anlık Nesine gecikme uyarısı (taze borsa fiyatına göre ≥ %4) | 1 | %0.0 | −%100.0 | 0 | - |

> Sonuçlanan seçim 200'den az olan türlerde ROI tamamen şansa açık; ± aralığı sıfırı içeriyorsa kâr da zarar da kanıt değildir.

## İlk 11 güncellemesi

Geç veya zamanı doğrulanamayan 21 maç ölçüm dışında. Maç öncesi ilk 11 kaydı olan maç: 336; eksik etkisi uygulanan (fiyat ilk 11'den önce alınmış ve düzenli oyuncu eksiği var): 6. Fark: güncel tahminin log-loss'u − ilk tahminin (negatif = güncelleme iyileştirdi). Üreten: `scripts/ilk11_guncelle.py`.

- 307: kadro öncesi olduğu doğrulanmayan fiyat.
- 23: takım geçmişi yetersiz (en az 5 önceki ilk 11 gerekli).

75 dakikalık muhafazakâr sınırı geçmek, fiyatın kadroyu kesin içerdiğini kanıtlamaz.

| Pazar | Maç | Log-loss farkı |
| --- | ---: | ---: |
| MS (1X2) | 6 | +0.0017 ±0.0198 |
| 2.5 Alt/Üst | 2 | +0.0012 ±0.0095 |
| KG | 2 | -0.0030 ±0.0001 |
| İY (1X2) | 6 | -0.0038 ±0.0115 |

### Erken fiyatla kadro deneyi

113 maç önü eşleştirme; 61 doğrulanmış sonuç. Aynı erken fiyatla kadrolu/kadrosuz tahmin; en güncel tahminle kıyas değildir. Yalnız yeni zaman damgalı kayıtlar. Ana tahmin ve seçimler değiştirilmez.

| Pazar | Maç | Log-loss farkı |
| --- | ---: | ---: |
| MS (1X2) | 61 | -0.0015 ±0.0061 |
| 2.5 Alt/Üst | 61 | -0.0021 ±0.0060 |
| KG | 61 | -0.0029 ±0.0042 |
| İY (1X2) | 61 | -0.0016 ±0.0051 |
