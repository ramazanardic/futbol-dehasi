# İleriye dönük kayıt: tüm dönem

Maçlar başlamadan önce kaydedilen tahminlerin gerçek sonuçlarla karşılaştırması. Kaynak: `data/ileri_kayit/`, üreten: `scripts/ileri_kayit.py` (`ileri-kayit` iş akışı). Haftalık dosyalar: `haftalik/`. Aynı anda kaydedilen oran kıyası: [PIYASA.md](PIYASA.md). Pazar pazar kör test: [KOR_PAZAR.md](KOR_PAZAR.md). Yarı pazarlarında Nesine oranının kapanışa göre değeri: [YARI_KAPANIS.md](YARI_KAPANIS.md).

**Maç önü veri kanıtı:** ESPN ilk 11 288 maç (mevki bilgisi kullanılabilir 227 maç); Premier League FPL durum bilgisi 13 maç. Ham gözlemler `mac_onu.jsonl` dosyalarında; tahmin başarısı sayımına dahil değil.

Pro Motoru maç öncesi 1X2 kaydı: 234. Aynı karar penceresinde sonuçlanan ortak maç: 73. Ortak maçlarda log-loss (Pro / Kapanış): 0.9001 / 0.9086. Eşli fark: örneklem küçük (en az 500 eşli maç gerekir): üstünlük iddiası yok.

**Pro ek lig deneyi:** 4 zaman damgalı kayıt (ARG: 1, USA: 3). Yalnız önceki skorlar; ana performansa ve seçimlere dahil değildir. Ham kayıt: `pro_golge.jsonl`.

[Günlük karneler](gunluk/) · [Haftalık karneler](haftalik/) · [Aylık karneler](aylik/) · [Motor ve oran paneli](PANEL.md)

Kayıtlı maç: 1186, sonucu doğrulanan: 851, sonuç bekleyen ya da doğrulanamayan: 335. Seçim: 1070.
LiveScore üzerinden doğrulanan sonuç: 400.
Nesine sonuç akışından (ev bilgisayarı, maç koduyla) doğrulanan sonuç: 37.
İki kaynak bağlantısıyla elle doğrulanan sonuç: 28.
İlk yarı skoru doğrulanan: 837/851 (İY, İY/MS ve yarı seçimleri yalnız bunlarda sonuçlanır).
Çalışma: 244; Nesine erişilemeyen: 0; ESPN günü okunamayan: 0.
Son sonuç turu (2026-12-19T14:09:42+00:00): 134 arandı, 1 eklendi; 131 bitmiş ESPN maçına eşleşmedi, 3 skor teyidi yok, 0 özet erişim hatası.
Son tur saatine göre açık kayıtlar: 163 başlamamış, 39 ilk 90 dakikada, 133 arama penceresinde ama doğrulanmamış, 0 arama penceresinden eski.

## Pazar bazında isabet ve kalibrasyon

İlk kayıtlar kullanılır. Yarı Motoru, Kapanış Motoru’nun skor dağılımını kullanır. Son iki sütun yalnızca her iki tarafta da fiyat veya tahmin bulunan aynı maçları karşılaştırır. Brier ve log-loss için düşük değer daha iyidir. Taban: hep en sık sonucu söyleyen tahminin isabeti; nadir pazarlarda (5.5/6.5 Üst gibi) isabet bu tabandan ibaret olabilir. Beceri: dönemin gerçek frekanslarını sabit tahmin etmeye göre Brier beceri skoru (0 = tabandan iyi değil, pozitif = daha iyi).

| Motor | Pazar | Maç | İsabet | Taban | Beceri | Brier | Log-loss | Ortak maç | Ortak log-loss (motor / piyasa) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Kapanış | MS (1X2) | 851 | %54.6 ±3.3 | %43.9 | +0.134 | 0.562 | 0.945 | 837 | 0.944 / 0.938 |
| Kapanış | 1.5 Alt/Üst | 670 | %76.7 ±3.2 | %76.7 | +0.023 | 0.349 | 0.532 | - | - |
| Kapanış | 2.5 Alt/Üst | 670 | %58.8 ±3.7 | %53.3 | +0.053 | 0.471 | 0.663 | 580 | 0.662 / 0.663 |
| Kapanış | 3.5 Alt/Üst | 670 | %68.1 ±3.5 | %66.6 | +0.052 | 0.422 | 0.612 | - | - |
| Kapanış | KG | 670 | %55.7 ±3.8 | %53.9 | +0.011 | 0.491 | 0.684 | - | - |
| Kapanış | Ev 1.5 Üst | 670 | %66.6 ±3.6 | %57.3 | +0.127 | 0.427 | 0.616 | - | - |
| Kapanış | Dep 1.5 Üst | 670 | %68.2 ±3.5 | %64.2 | +0.101 | 0.413 | 0.601 | - | - |
| Yarı | İY (1X2) | 837 | %46.5 ±3.4 | %37.0 | +0.067 | 0.617 | 1.019 | - | - |
| Yarı | 2Y (1X2) | 625 | %48.3 ±3.9 | %38.7 | +0.081 | 0.607 | 1.009 | - | - |
| Yarı | İY/MS | 837 | %35.2 ±3.2 | %27.2 | +0.062 | 0.782 | 1.822 | - | - |
| Yarı | İY 1.5 Üst | 658 | %65.0 ±3.6 | %64.9 | +0.021 | 0.446 | 0.637 | - | - |
| Yarı | 2Y 1.5 Üst | 658 | %56.1 ±3.8 | %54.0 | +0.012 | 0.491 | 0.684 | - | - |
| Yarı | İki Yarıda KG | 658 | %94.5 ±1.7 | %94.5 | +0.004 | 0.103 | 0.210 | - | - |
| Yarı | 5.5 Alt/Üst | 586 | %92.0 ±2.2 | %92.0 | +0.056 | 0.139 | 0.255 | - | - |
| Yarı | 6.5 Alt/Üst | 586 | %97.4 ±1.3 | %97.4 | +0.031 | 0.048 | 0.110 | - | - |
| Yarı | İY 0.5 Üst | 63 | %77.8 ±10.3 | %77.8 | -0.002 | 0.346 | 0.529 | - | - |
| Yarı | İY KG | 63 | %82.5 ±9.4 | %82.5 | -0.019 | 0.294 | 0.469 | - | - |
| Yarı | 2Y KG | 63 | %69.8 ±11.3 | %69.8 | -0.024 | 0.431 | 0.626 | - | - |
| Yarı | İki Yarıda 1.5 Üst | 63 | %82.5 ±9.4 | %82.5 | +0.030 | 0.280 | 0.452 | - | - |
| Yarı | Gol aralığı | 63 | %42.9 ±12.2 | %44.4 | -0.009 | 0.696 | 1.281 | - | - |
| Yarı | İY skoru | 574 | %28.6 ±3.7 | %26.8 | +0.020 | 0.815 | 1.967 | - | - |
| Yarı | 2Y skoru | 574 | %21.3 ±3.3 | %22.8 | +0.005 | 0.869 | 2.261 | - | - |

Kalibrasyon tablolarında gerçekleşenin yanındaki aralık 95% Wilson aralığıdır; tahmin bu aralığın dışındaysa bant "dışında" diye işaretlenir (ortalama sapma düşük olasılık bantlarındaki hatayı gizleyebilir).

### Kalibrasyon: MS (her seçim ayrı) (ortalama sapma %0.8)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 129 | %6.6 | %1.6 (%0.4-5.5) | dışında |
| %10-20 | 360 | %16.0 | %15.8 (%12.4-20.0) | aralıkta |
| %20-30 | 932 | %25.1 | %25.2 (%22.5-28.1) | aralıkta |
| %30-40 | 411 | %34.4 | %33.8 (%29.4-38.5) | aralıkta |
| %40-50 | 282 | %45.0 | %47.2 (%41.4-53.0) | aralıkta |
| %50-60 | 197 | %54.7 | %54.8 (%47.8-61.6) | aralıkta |
| %60-70 | 118 | %64.4 | %64.4 (%55.4-72.5) | aralıkta |
| %70-80 | 77 | %74.9 | %74.0 (%63.3-82.5) | aralıkta |
| %80-90 | 40 | %85.2 | %92.5 (%80.1-97.4) | aralıkta |
| %90-100 | 7 | %93.1 | %100.0 (%64.6-100.0) | aralıkta |

### Kalibrasyon: 2.5 Üst (ortalama sapma %2.7)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %20-30 | 5 | %29.1 | %0.0 (%0.0-43.4) | aralıkta |
| %30-40 | 38 | %36.2 | %36.8 (%23.4-52.7) | aralıkta |
| %40-50 | 146 | %46.2 | %42.5 (%34.7-50.6) | aralıkta |
| %50-60 | 273 | %54.7 | %51.3 (%45.4-57.2) | aralıkta |
| %60-70 | 144 | %64.2 | %64.6 (%56.5-71.9) | aralıkta |
| %70-80 | 55 | %73.9 | %72.7 (%59.8-82.7) | aralıkta |
| %80-90 | 9 | %82.5 | %88.9 (%56.5-98.0) | aralıkta |

### Kalibrasyon: KG Var (ortalama sapma %1.9)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %30-40 | 21 | %37.9 | %47.6 (%28.3-67.6) | aralıkta |
| %40-50 | 121 | %46.1 | %45.5 (%36.9-54.3) | aralıkta |
| %50-60 | 381 | %55.1 | %53.8 (%48.8-58.7) | aralıkta |
| %60-70 | 130 | %63.3 | %60.0 (%51.4-68.0) | aralıkta |
| %70-80 | 17 | %72.9 | %76.5 (%52.7-90.4) | aralıkta |

### Kalibrasyon: İY/MS (her seçim ayrı) (ortalama sapma %0.3)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 4290 | %4.4 | %4.3 (%3.7-4.9) | aralıkta |
| %10-20 | 2251 | %14.7 | %14.5 (%13.1-16.0) | aralıkta |
| %20-30 | 549 | %23.9 | %23.9 (%20.5-27.6) | aralıkta |
| %30-40 | 242 | %34.4 | %35.1 (%29.4-41.3) | aralıkta |
| %40-50 | 110 | %44.1 | %46.4 (%37.3-55.6) | aralıkta |
| %50-60 | 55 | %54.0 | %60.0 (%46.8-71.9) | aralıkta |
| %60-70 | 31 | %64.1 | %74.2 (%56.8-86.3) | aralıkta |
| %70-80 | 5 | %74.5 | %60.0 (%23.1-88.2) | aralıkta |

### Kalibrasyon: İki Yarıda KG Var (ortalama sapma %0.7)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 604 | %5.6 | %5.3 (%3.8-7.4) | aralıkta |
| %10-20 | 54 | %12.1 | %7.4 (%2.9-17.6) | aralıkta |

### Kalibrasyon: 5.5 Üst (ortalama sapma %1.3)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 447 | %5.8 | %4.9 (%3.3-7.3) | aralıkta |
| %10-20 | 117 | %13.5 | %16.2 (%10.6-24.0) | aralıkta |
| %20-30 | 20 | %23.0 | %25.0 (%11.2-46.9) | aralıkta |
| %30-40 | 2 | %32.5 | %50.0 (%9.5-90.5) | aralıkta |

## Seçimler: CLV ve sanal kâr/zarar (sabit 1 birim)

CLV: alınan oran × kapanış adil olasılığı − 1 (pozitif = kapanıştan iyi fiyat alındı). Uzun vadede kârı en iyi öngören ölçü budur; kâr/zarar çok daha gürültülüdür.

| Tür | Seçim | Sonuçlanan | Tutan | Ort. oran | Kâr (birim) | ROI | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 4 | 4 | 1 | 3.54 | -1.95 | −%48.8 ±100.4 | −%26.80 ±5.28 (n 2) |
| Düşük eşikli ayrı liste (EV ≥ -%8; değer değil, beklenen getiri eksi) | 11 | 1 | 0 | 6.61 | -1.00 | −%100.0 ±0.0 | −%24.05 ±10.14 (n 8) |
| Maç başına en olası seçenek (bilgi, oynanmaz) | 1049 | 806 | 400 | 1.72 | -183.36 | −%22.7 ±5.8 | −%17.96 ±0.37 (n 954) |
| Motor değerli seçimi (kayıt anındaki eşik) | 4 | 4 | 1 | 3.54 | -1.95 | −%48.8 ±100.4 | −%26.80 ±5.28 (n 2) |
| Anlık Nesine gecikme uyarısı (taze borsa fiyatına göre ≥ %4) | 1 | 1 | 0 | 2.55 | -1.00 | −%100.0 ±0.0 | - (n 0) |
| Yarı Motoru değerli seçimi (İY, İY/MS; kayıt anındaki eşik) | 1 | 1 | 0 | 6.55 | -1.00 | −%100.0 ±0.0 | −%21.20 (n 1) |

### 1,80 dahil, 5,00 hariç seçimler

Aynı seçim farklı türlerde yer alabilir. Satırlar toplanmaz. İsabet ve ROI yalnız sonuçlanan seçimleri, CLV ise sonraki fiyatı bulunan seçimleri kapsar. Az sayıda seçimden kalıcı avantaj çıkarılamaz.

| Tür | Sonuçlanan | İsabet | ROI | CLV sayısı | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 3 | %33.3 | −%31.7 | 1 | −%29.50 |
| Düşük eşikli ayrı liste (EV ≥ -%8; değer değil, beklenen getiri eksi) | 0 | - | - | 6 | −%21.49 |
| Maç başına en olası seçenek (bilgi, oynanmaz) | 125 | %28.0 | −%29.4 | 132 | −%20.38 |
| Motor değerli seçimi (kayıt anındaki eşik) | 3 | %33.3 | −%31.7 | 1 | −%29.50 |
| Anlık Nesine gecikme uyarısı (taze borsa fiyatına göre ≥ %4) | 1 | %0.0 | −%100.0 | 0 | - |

> Sonuçlanan seçim 200'den az olan türlerde ROI tamamen şansa açık; ± aralığı sıfırı içeriyorsa kâr da zarar da kanıt değildir.

## İlk 11 güncellemesi

Geç veya zamanı doğrulanamayan 21 maç ölçüm dışında. Maç öncesi ilk 11 kaydı olan maç: 308; eksik etkisi uygulanan (fiyat ilk 11'den önce alınmış ve düzenli oyuncu eksiği var): 6. Fark: güncel tahminin log-loss'u − ilk tahminin (negatif = güncelleme iyileştirdi). Üreten: `scripts/ilk11_guncelle.py`.

- 281: kadro öncesi olduğu doğrulanmayan fiyat.
- 21: takım geçmişi yetersiz (en az 5 önceki ilk 11 gerekli).

75 dakikalık muhafazakâr sınırı geçmek, fiyatın kadroyu kesin içerdiğini kanıtlamaz.

| Pazar | Maç | Log-loss farkı |
| --- | ---: | ---: |
| MS (1X2) | 6 | +0.0017 ±0.0198 |
| 2.5 Alt/Üst | 2 | +0.0012 ±0.0095 |
| KG | 2 | -0.0030 ±0.0001 |
| İY (1X2) | 6 | -0.0038 ±0.0115 |

### Erken fiyatla kadro deneyi

87 maç önü eşleştirme; 43 doğrulanmış sonuç. Aynı erken fiyatla kadrolu/kadrosuz tahmin; en güncel tahminle kıyas değildir. Yalnız yeni zaman damgalı kayıtlar. Ana tahmin ve seçimler değiştirilmez.

| Pazar | Maç | Log-loss farkı |
| --- | ---: | ---: |
| MS (1X2) | 43 | -0.0004 ±0.0080 |
| 2.5 Alt/Üst | 43 | -0.0009 ±0.0065 |
| KG | 43 | -0.0012 ±0.0048 |
| İY (1X2) | 43 | -0.0035 ±0.0065 |
