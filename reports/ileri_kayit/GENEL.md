# İleriye dönük kayıt: tüm dönem

Maçlar başlamadan önce kaydedilen tahminlerin gerçek sonuçlarla karşılaştırması. Kaynak: `data/ileri_kayit/`, üreten: `scripts/ileri_kayit.py` (`ileri-kayit` iş akışı). Haftalık dosyalar: `haftalik/`. Aynı anda kaydedilen oran kıyası: [PIYASA.md](PIYASA.md). Pazar pazar kör test: [KOR_PAZAR.md](KOR_PAZAR.md). Yarı pazarlarında Nesine oranının kapanışa göre değeri: [YARI_KAPANIS.md](YARI_KAPANIS.md).

**Maç önü veri kanıtı:** ESPN ilk 11 310 maç (mevki bilgisi kullanılabilir 247 maç); Premier League FPL durum bilgisi 13 maç. Ham gözlemler `mac_onu.jsonl` dosyalarında; tahmin başarısı sayımına dahil değil.

Pro Motoru maç öncesi 1X2 kaydı: 234. Aynı karar penceresinde sonuçlanan ortak maç: 82. Ortak maçlarda log-loss (Pro / Kapanış): 0.9128 / 0.9224. Eşli fark: örneklem küçük (en az 500 eşli maç gerekir): üstünlük iddiası yok.

**Pro ek lig deneyi:** 4 zaman damgalı kayıt (ARG: 1, USA: 3). Yalnız önceki skorlar; ana performansa ve seçimlere dahil değildir. Ham kayıt: `pro_golge.jsonl`.

[Günlük karneler](gunluk/) · [Haftalık karneler](haftalik/) · [Aylık karneler](aylik/) · [Motor ve oran paneli](PANEL.md)

Kayıtlı maç: 1186, sonucu doğrulanan: 865, sonuç bekleyen ya da doğrulanamayan: 321. Seçim: 1072.
LiveScore üzerinden doğrulanan sonuç: 401.
Nesine sonuç akışından (ev bilgisayarı, maç koduyla) doğrulanan sonuç: 37.
İki kaynak bağlantısıyla elle doğrulanan sonuç: 28.
İlk yarı skoru doğrulanan: 851/865 (İY, İY/MS ve yarı seçimleri yalnız bunlarda sonuçlanır).
Çalışma: 245; Nesine erişilemeyen: 0; ESPN günü okunamayan: 0.
Son sonuç turu (2026-12-19T14:39:13+00:00): 152 arandı, 14 eklendi; 135 bitmiş ESPN maçına eşleşmedi, 4 skor teyidi yok, 0 özet erişim hatası.
Son tur saatine göre açık kayıtlar: 155 başlamamış, 28 ilk 90 dakikada, 138 arama penceresinde ama doğrulanmamış, 0 arama penceresinden eski.

## Pazar bazında isabet ve kalibrasyon

İlk kayıtlar kullanılır. Yarı Motoru, Kapanış Motoru’nun skor dağılımını kullanır. Son iki sütun yalnızca her iki tarafta da fiyat veya tahmin bulunan aynı maçları karşılaştırır. Brier ve log-loss için düşük değer daha iyidir. Taban: hep en sık sonucu söyleyen tahminin isabeti; nadir pazarlarda (5.5/6.5 Üst gibi) isabet bu tabandan ibaret olabilir. Beceri: dönemin gerçek frekanslarını sabit tahmin etmeye göre Brier beceri skoru (0 = tabandan iyi değil, pozitif = daha iyi).

| Motor | Pazar | Maç | İsabet | Taban | Beceri | Brier | Log-loss | Ortak maç | Ortak log-loss (motor / piyasa) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Kapanış | MS (1X2) | 865 | %54.6 ±3.3 | %43.6 | +0.133 | 0.564 | 0.947 | 851 | 0.946 / 0.940 |
| Kapanış | 1.5 Alt/Üst | 683 | %77.2 ±3.1 | %77.2 | +0.023 | 0.344 | 0.526 | - | - |
| Kapanış | 2.5 Alt/Üst | 683 | %58.7 ±3.7 | %53.6 | +0.051 | 0.472 | 0.664 | 593 | 0.663 / 0.663 |
| Kapanış | 3.5 Alt/Üst | 683 | %67.5 ±3.5 | %66.0 | +0.051 | 0.426 | 0.616 | - | - |
| Kapanış | KG | 683 | %56.1 ±3.7 | %54.5 | +0.013 | 0.490 | 0.683 | - | - |
| Kapanış | Ev 1.5 Üst | 683 | %66.2 ±3.5 | %57.4 | +0.121 | 0.430 | 0.619 | - | - |
| Kapanış | Dep 1.5 Üst | 683 | %67.8 ±3.5 | %63.5 | +0.102 | 0.416 | 0.604 | - | - |
| Yarı | İY (1X2) | 851 | %46.4 ±3.4 | %37.1 | +0.067 | 0.617 | 1.020 | - | - |
| Yarı | 2Y (1X2) | 639 | %47.7 ±3.9 | %38.2 | +0.080 | 0.609 | 1.011 | - | - |
| Yarı | İY/MS | 851 | %35.3 ±3.2 | %27.1 | +0.061 | 0.783 | 1.825 | - | - |
| Yarı | İY 1.5 Üst | 671 | %64.1 ±3.6 | %63.9 | +0.021 | 0.451 | 0.643 | - | - |
| Yarı | 2Y 1.5 Üst | 671 | %56.5 ±3.8 | %54.1 | +0.013 | 0.490 | 0.683 | - | - |
| Yarı | İki Yarıda KG | 671 | %94.3 ±1.7 | %94.3 | +0.005 | 0.106 | 0.215 | - | - |
| Yarı | 5.5 Alt/Üst | 599 | %92.0 ±2.2 | %92.0 | +0.057 | 0.139 | 0.255 | - | - |
| Yarı | 6.5 Alt/Üst | 599 | %97.3 ±1.3 | %97.3 | +0.032 | 0.050 | 0.113 | - | - |
| Yarı | İY 0.5 Üst | 76 | %81.6 ±8.7 | %81.6 | -0.042 | 0.313 | 0.494 | - | - |
| Yarı | İY KG | 76 | %73.7 ±9.9 | %73.7 | -0.015 | 0.394 | 0.584 | - | - |
| Yarı | 2Y KG | 76 | %71.1 ±10.2 | %71.1 | -0.013 | 0.417 | 0.610 | - | - |
| Yarı | İki Yarıda 1.5 Üst | 76 | %78.9 ±9.2 | %78.9 | +0.039 | 0.320 | 0.497 | - | - |
| Yarı | Gol aralığı | 76 | %42.1 ±11.1 | %43.4 | -0.001 | 0.694 | 1.271 | - | - |
| Yarı | İY skoru | 587 | %27.9 ±3.6 | %26.2 | +0.020 | 0.819 | 1.983 | - | - |
| Yarı | 2Y skoru | 587 | %21.1 ±3.3 | %22.7 | +0.005 | 0.869 | 2.263 | - | - |

Kalibrasyon tablolarında gerçekleşenin yanındaki aralık 95% Wilson aralığıdır; tahmin bu aralığın dışındaysa bant "dışında" diye işaretlenir (ortalama sapma düşük olasılık bantlarındaki hatayı gizleyebilir).

### Kalibrasyon: MS (her seçim ayrı) (ortalama sapma %0.8)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 129 | %6.6 | %1.6 (%0.4-5.5) | dışında |
| %10-20 | 362 | %16.0 | %15.7 (%12.4-19.9) | aralıkta |
| %20-30 | 952 | %25.1 | %25.3 (%22.7-28.2) | aralıkta |
| %30-40 | 420 | %34.4 | %34.0 (%29.7-38.7) | aralıkta |
| %40-50 | 287 | %45.0 | %46.7 (%41.0-52.5) | aralıkta |
| %50-60 | 202 | %54.7 | %55.0 (%48.1-61.7) | aralıkta |
| %60-70 | 119 | %64.3 | %63.9 (%54.9-71.9) | aralıkta |
| %70-80 | 77 | %74.9 | %74.0 (%63.3-82.5) | aralıkta |
| %80-90 | 40 | %85.2 | %92.5 (%80.1-97.4) | aralıkta |
| %90-100 | 7 | %93.1 | %100.0 (%64.6-100.0) | aralıkta |

### Kalibrasyon: 2.5 Üst (ortalama sapma %2.9)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %20-30 | 5 | %29.1 | %0.0 (%0.0-43.4) | aralıkta |
| %30-40 | 39 | %36.2 | %38.5 (%24.9-54.1) | aralıkta |
| %40-50 | 147 | %46.2 | %42.9 (%35.1-50.9) | aralıkta |
| %50-60 | 281 | %54.8 | %51.2 (%45.4-57.0) | aralıkta |
| %60-70 | 147 | %64.2 | %65.3 (%57.3-72.5) | aralıkta |
| %70-80 | 55 | %73.9 | %72.7 (%59.8-82.7) | aralıkta |
| %80-90 | 9 | %82.5 | %88.9 (%56.5-98.0) | aralıkta |

### Kalibrasyon: KG Var (ortalama sapma %1.3)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %30-40 | 21 | %37.9 | %47.6 (%28.3-67.6) | aralıkta |
| %40-50 | 122 | %46.1 | %45.9 (%37.3-54.7) | aralıkta |
| %50-60 | 388 | %55.1 | %54.1 (%49.1-59.0) | aralıkta |
| %60-70 | 135 | %63.3 | %61.5 (%53.1-69.3) | aralıkta |
| %70-80 | 17 | %72.9 | %76.5 (%52.7-90.4) | aralıkta |

### Kalibrasyon: İY/MS (her seçim ayrı) (ortalama sapma %0.3)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 4355 | %4.4 | %4.3 (%3.8-5.0) | aralıkta |
| %10-20 | 2295 | %14.7 | %14.4 (%13.0-15.9) | aralıkta |
| %20-30 | 560 | %23.9 | %24.1 (%20.7-27.8) | aralıkta |
| %30-40 | 247 | %34.3 | %34.8 (%29.2-41.0) | aralıkta |
| %40-50 | 111 | %44.1 | %45.9 (%37.0-55.2) | aralıkta |
| %50-60 | 55 | %54.0 | %60.0 (%46.8-71.9) | aralıkta |
| %60-70 | 31 | %64.1 | %74.2 (%56.8-86.3) | aralıkta |
| %70-80 | 5 | %74.5 | %60.0 (%23.1-88.2) | aralıkta |

### Kalibrasyon: İki Yarıda KG Var (ortalama sapma %0.5)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 616 | %5.7 | %5.5 (%4.0-7.6) | aralıkta |
| %10-20 | 55 | %12.1 | %7.3 (%2.9-17.3) | aralıkta |

### Kalibrasyon: 5.5 Üst (ortalama sapma %1.6)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 458 | %5.8 | %4.8 (%3.2-7.2) | aralıkta |
| %10-20 | 119 | %13.4 | %16.8 (%11.2-24.5) | aralıkta |
| %20-30 | 20 | %23.0 | %25.0 (%11.2-46.9) | aralıkta |
| %30-40 | 2 | %32.5 | %50.0 (%9.5-90.5) | aralıkta |

## Seçimler: CLV ve sanal kâr/zarar (sabit 1 birim)

CLV: alınan oran × kapanış adil olasılığı − 1 (pozitif = kapanıştan iyi fiyat alındı). Uzun vadede kârı en iyi öngören ölçü budur; kâr/zarar çok daha gürültülüdür.

| Tür | Seçim | Sonuçlanan | Tutan | Ort. oran | Kâr (birim) | ROI | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 4 | 4 | 1 | 3.54 | -1.95 | −%48.8 ±100.4 | −%26.80 ±5.28 (n 2) |
| Düşük eşikli ayrı liste (EV ≥ -%8; değer değil, beklenen getiri eksi) | 12 | 5 | 1 | 7.86 | -2.05 | −%41.0 ±115.6 | −%23.86 ±10.11 (n 8) |
| Maç başına en olası seçenek (bilgi, oynanmaz) | 1050 | 822 | 410 | 1.71 | -184.66 | −%22.5 ±5.8 | −%17.99 ±0.37 (n 954) |
| Motor değerli seçimi (kayıt anındaki eşik) | 4 | 4 | 1 | 3.54 | -1.95 | −%48.8 ±100.4 | −%26.80 ±5.28 (n 2) |
| Anlık Nesine gecikme uyarısı (taze borsa fiyatına göre ≥ %4) | 1 | 1 | 0 | 2.55 | -1.00 | −%100.0 ±0.0 | - (n 0) |
| Yarı Motoru değerli seçimi (İY, İY/MS; kayıt anındaki eşik) | 1 | 1 | 0 | 6.55 | -1.00 | −%100.0 ±0.0 | −%21.20 (n 1) |

### 1,80 dahil, 5,00 hariç seçimler

Aynı seçim farklı türlerde yer alabilir. Satırlar toplanmaz. İsabet ve ROI yalnız sonuçlanan seçimleri, CLV ise sonraki fiyatı bulunan seçimleri kapsar. Az sayıda seçimden kalıcı avantaj çıkarılamaz.

| Tür | Sonuçlanan | İsabet | ROI | CLV sayısı | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 3 | %33.3 | −%31.7 | 1 | −%29.50 |
| Düşük eşikli ayrı liste (EV ≥ -%8; değer değil, beklenen getiri eksi) | 2 | %50.0 | +%47.5 | 6 | −%21.39 |
| Maç başına en olası seçenek (bilgi, oynanmaz) | 125 | %28.0 | −%29.4 | 132 | −%20.49 |
| Motor değerli seçimi (kayıt anındaki eşik) | 3 | %33.3 | −%31.7 | 1 | −%29.50 |
| Anlık Nesine gecikme uyarısı (taze borsa fiyatına göre ≥ %4) | 1 | %0.0 | −%100.0 | 0 | - |

> Sonuçlanan seçim 200'den az olan türlerde ROI tamamen şansa açık; ± aralığı sıfırı içeriyorsa kâr da zarar da kanıt değildir.

## İlk 11 güncellemesi

Geç veya zamanı doğrulanamayan 21 maç ölçüm dışında. Maç öncesi ilk 11 kaydı olan maç: 330; eksik etkisi uygulanan (fiyat ilk 11'den önce alınmış ve düzenli oyuncu eksiği var): 6. Fark: güncel tahminin log-loss'u − ilk tahminin (negatif = güncelleme iyileştirdi). Üreten: `scripts/ilk11_guncelle.py`.

- 301: kadro öncesi olduğu doğrulanmayan fiyat.
- 23: takım geçmişi yetersiz (en az 5 önceki ilk 11 gerekli).

75 dakikalık muhafazakâr sınırı geçmek, fiyatın kadroyu kesin içerdiğini kanıtlamaz.

| Pazar | Maç | Log-loss farkı |
| --- | ---: | ---: |
| MS (1X2) | 6 | +0.0017 ±0.0198 |
| 2.5 Alt/Üst | 2 | +0.0012 ±0.0095 |
| KG | 2 | -0.0030 ±0.0001 |
| İY (1X2) | 6 | -0.0038 ±0.0115 |

### Erken fiyatla kadro deneyi

107 maç önü eşleştirme; 56 doğrulanmış sonuç. Aynı erken fiyatla kadrolu/kadrosuz tahmin; en güncel tahminle kıyas değildir. Yalnız yeni zaman damgalı kayıtlar. Ana tahmin ve seçimler değiştirilmez.

| Pazar | Maç | Log-loss farkı |
| --- | ---: | ---: |
| MS (1X2) | 56 | +0.0003 ±0.0063 |
| 2.5 Alt/Üst | 56 | -0.0021 ±0.0063 |
| KG | 56 | -0.0030 ±0.0045 |
| İY (1X2) | 56 | -0.0013 ±0.0053 |
