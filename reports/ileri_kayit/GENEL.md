# İleriye dönük kayıt: tüm dönem

Maçlar başlamadan önce kaydedilen tahminlerin gerçek sonuçlarla karşılaştırması. Kaynak: `data/ileri_kayit/`, üreten: `scripts/ileri_kayit.py` (`ileri-kayit` iş akışı). Haftalık dosyalar: `haftalik/`. Aynı anda kaydedilen oran kıyası: [PIYASA.md](PIYASA.md). Pazar pazar kör test: [KOR_PAZAR.md](KOR_PAZAR.md). Yarı pazarlarında Nesine oranının kapanışa göre değeri: [YARI_KAPANIS.md](YARI_KAPANIS.md).

**Maç önü veri kanıtı:** ESPN ilk 11 336 maç (mevki bilgisi kullanılabilir 268 maç); Premier League FPL durum bilgisi 14 maç. Ham gözlemler `mac_onu.jsonl` dosyalarında; tahmin başarısı sayımına dahil değil.

Pro Motoru maç öncesi 1X2 kaydı: 234. Aynı karar penceresinde sonuçlanan ortak maç: 112. Ortak maçlarda log-loss (Pro / Kapanış): 0.9301 / 0.9320. Eşli fark: örneklem küçük (en az 500 eşli maç gerekir): üstünlük iddiası yok.

**Pro ek lig deneyi:** 4 zaman damgalı kayıt (ARG: 1, USA: 3). Yalnız önceki skorlar; ana performansa ve seçimlere dahil değildir. Ham kayıt: `pro_golge.jsonl`.

[Günlük karneler](gunluk/) · [Haftalık karneler](haftalik/) · [Aylık karneler](aylik/) · [Motor ve oran paneli](PANEL.md)

Kayıtlı maç: 1190, sonucu doğrulanan: 964, sonuç bekleyen ya da doğrulanamayan: 226. Seçim: 1079.
LiveScore üzerinden doğrulanan sonuç: 440.
Nesine sonuç akışından (ev bilgisayarı, maç koduyla) doğrulanan sonuç: 37.
İki kaynak bağlantısıyla elle doğrulanan sonuç: 28.
İlk yarı skoru doğrulanan: 950/964 (İY, İY/MS ve yarı seçimleri yalnız bunlarda sonuçlanır).
Çalışma: 251; Nesine erişilemeyen: 0; ESPN günü okunamayan: 0.
Son sonuç turu (2026-12-19T17:37:07+00:00): 177 arandı, 10 eklendi; 163 bitmiş ESPN maçına eşleşmedi, 4 skor teyidi yok, 0 özet erişim hatası.
Son tur saatine göre açık kayıtlar: 27 başlamamış, 32 ilk 90 dakikada, 167 arama penceresinde ama doğrulanmamış, 0 arama penceresinden eski.

## Pazar bazında isabet ve kalibrasyon

İlk kayıtlar kullanılır. Yarı Motoru, Kapanış Motoru’nun skor dağılımını kullanır. Son iki sütun yalnızca her iki tarafta da fiyat veya tahmin bulunan aynı maçları karşılaştırır. Brier ve log-loss için düşük değer daha iyidir. Taban: hep en sık sonucu söyleyen tahminin isabeti; nadir pazarlarda (5.5/6.5 Üst gibi) isabet bu tabandan ibaret olabilir. Beceri: dönemin gerçek frekanslarını sabit tahmin etmeye göre Brier beceri skoru (0 = tabandan iyi değil, pozitif = daha iyi).

| Motor | Pazar | Maç | İsabet | Taban | Beceri | Brier | Log-loss | Ortak maç | Ortak log-loss (motor / piyasa) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Kapanış | MS (1X2) | 964 | %53.9 ±3.1 | %43.5 | +0.124 | 0.570 | 0.956 | 950 | 0.955 / 0.949 |
| Kapanış | 1.5 Alt/Üst | 754 | %77.3 ±3.0 | %77.3 | +0.023 | 0.343 | 0.524 | - | - |
| Kapanış | 2.5 Alt/Üst | 754 | %58.8 ±3.5 | %53.2 | +0.049 | 0.473 | 0.665 | 664 | 0.665 / 0.665 |
| Kapanış | 3.5 Alt/Üst | 754 | %67.2 ±3.4 | %65.6 | +0.052 | 0.427 | 0.618 | - | - |
| Kapanış | KG | 754 | %56.4 ±3.5 | %55.0 | +0.015 | 0.488 | 0.681 | - | - |
| Kapanış | Ev 1.5 Üst | 754 | %65.6 ±3.4 | %56.9 | +0.118 | 0.433 | 0.622 | - | - |
| Kapanış | Dep 1.5 Üst | 754 | %67.6 ±3.3 | %64.2 | +0.092 | 0.417 | 0.605 | - | - |
| Yarı | İY (1X2) | 950 | %46.2 ±3.2 | %37.6 | +0.065 | 0.618 | 1.021 | - | - |
| Yarı | 2Y (1X2) | 738 | %47.8 ±3.6 | %39.0 | +0.070 | 0.615 | 1.021 | - | - |
| Yarı | İY/MS | 950 | %34.2 ±3.0 | %26.3 | +0.057 | 0.790 | 1.846 | - | - |
| Yarı | İY 1.5 Üst | 742 | %63.9 ±3.5 | %64.0 | +0.015 | 0.454 | 0.646 | - | - |
| Yarı | 2Y 1.5 Üst | 742 | %56.5 ±3.6 | %53.8 | +0.018 | 0.488 | 0.681 | - | - |
| Yarı | İki Yarıda KG | 742 | %94.6 ±1.6 | %94.6 | +0.004 | 0.102 | 0.208 | - | - |
| Yarı | 5.5 Alt/Üst | 670 | %92.4 ±2.0 | %92.4 | +0.050 | 0.134 | 0.248 | - | - |
| Yarı | 6.5 Alt/Üst | 670 | %97.5 ±1.2 | %97.5 | +0.027 | 0.048 | 0.110 | - | - |
| Yarı | İY 0.5 Üst | 147 | %76.2 ±6.9 | %76.2 | +0.007 | 0.360 | 0.544 | - | - |
| Yarı | İY KG | 147 | %77.6 ±6.7 | %77.6 | -0.005 | 0.350 | 0.534 | - | - |
| Yarı | 2Y KG | 147 | %71.4 ±7.3 | %71.4 | +0.009 | 0.404 | 0.595 | - | - |
| Yarı | İki Yarıda 1.5 Üst | 147 | %78.2 ±6.7 | %78.2 | +0.012 | 0.336 | 0.517 | - | - |
| Yarı | Gol aralığı | 147 | %42.2 ±8.0 | %42.2 | +0.006 | 0.682 | 1.234 | - | - |
| Yarı | İY skoru | 658 | %28.4 ±3.4 | %26.6 | +0.020 | 0.819 | 1.987 | - | - |
| Yarı | 2Y skoru | 658 | %21.1 ±3.1 | %21.7 | +0.006 | 0.870 | 2.273 | - | - |

Kalibrasyon tablolarında gerçekleşenin yanındaki aralık 95% Wilson aralığıdır; tahmin bu aralığın dışındaysa bant "dışında" diye işaretlenir (ortalama sapma düşük olasılık bantlarındaki hatayı gizleyebilir).

### Kalibrasyon: MS (her seçim ayrı) (ortalama sapma %0.6)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 133 | %6.6 | %2.3 (%0.8-6.4) | dışında |
| %10-20 | 403 | %16.1 | %16.1 (%12.9-20.0) | aralıkta |
| %20-30 | 1072 | %25.1 | %25.4 (%22.9-28.1) | aralıkta |
| %30-40 | 467 | %34.4 | %34.0 (%29.9-38.5) | aralıkta |
| %40-50 | 318 | %45.0 | %45.9 (%40.5-51.4) | aralıkta |
| %50-60 | 234 | %54.7 | %54.7 (%48.3-61.0) | aralıkta |
| %60-70 | 137 | %64.4 | %64.2 (%55.9-71.8) | aralıkta |
| %70-80 | 79 | %74.9 | %73.4 (%62.8-81.9) | aralıkta |
| %80-90 | 41 | %85.1 | %92.7 (%80.6-97.5) | aralıkta |
| %90-100 | 8 | %92.7 | %87.5 (%52.9-97.8) | aralıkta |

### Kalibrasyon: 2.5 Üst (ortalama sapma %3.0)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %20-30 | 5 | %29.1 | %0.0 (%0.0-43.4) | aralıkta |
| %30-40 | 40 | %36.3 | %40.0 (%26.3-55.4) | aralıkta |
| %40-50 | 163 | %46.2 | %41.1 (%33.8-48.8) | aralıkta |
| %50-60 | 316 | %54.7 | %51.6 (%46.1-57.0) | aralıkta |
| %60-70 | 163 | %64.1 | %63.8 (%56.2-70.8) | aralıkta |
| %70-80 | 58 | %74.0 | %74.1 (%61.6-83.7) | aralıkta |
| %80-90 | 9 | %82.5 | %88.9 (%56.5-98.0) | aralıkta |

### Kalibrasyon: KG Var (ortalama sapma %0.9)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %30-40 | 21 | %37.9 | %47.6 (%28.3-67.6) | aralıkta |
| %40-50 | 127 | %46.2 | %46.5 (%38.0-55.1) | aralıkta |
| %50-60 | 440 | %55.2 | %54.5 (%49.9-59.1) | aralıkta |
| %60-70 | 149 | %63.3 | %62.4 (%54.4-69.8) | aralıkta |
| %70-80 | 17 | %72.9 | %76.5 (%52.7-90.4) | aralıkta |

### Kalibrasyon: İY/MS (her seçim ayrı) (ortalama sapma %0.2)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 4850 | %4.4 | %4.5 (%3.9-5.1) | aralıkta |
| %10-20 | 2577 | %14.7 | %14.5 (%13.2-15.9) | aralıkta |
| %20-30 | 620 | %23.9 | %23.7 (%20.5-27.2) | aralıkta |
| %30-40 | 282 | %34.3 | %33.7 (%28.4-39.4) | aralıkta |
| %40-50 | 127 | %43.9 | %44.9 (%36.5-53.6) | aralıkta |
| %50-60 | 57 | %54.1 | %59.6 (%46.7-71.4) | aralıkta |
| %60-70 | 31 | %64.1 | %74.2 (%56.8-86.3) | aralıkta |
| %70-80 | 6 | %73.9 | %50.0 (%18.8-81.2) | aralıkta |

### Kalibrasyon: İki Yarıda KG Var (ortalama sapma %0.8)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 684 | %5.7 | %5.3 (%3.8-7.2) | aralıkta |
| %10-20 | 58 | %12.1 | %6.9 (%2.7-16.4) | aralıkta |

### Kalibrasyon: 5.5 Üst (ortalama sapma %1.2)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 515 | %5.9 | %4.9 (%3.3-7.1) | aralıkta |
| %10-20 | 132 | %13.3 | %15.2 (%10.0-22.2) | aralıkta |
| %20-30 | 21 | %23.1 | %23.8 (%10.6-45.1) | aralıkta |
| %30-40 | 2 | %32.5 | %50.0 (%9.5-90.5) | aralıkta |

## Seçimler: CLV ve sanal kâr/zarar (sabit 1 birim)

CLV: alınan oran × kapanış adil olasılığı − 1 (pozitif = kapanıştan iyi fiyat alındı). Uzun vadede kârı en iyi öngören ölçü budur; kâr/zarar çok daha gürültülüdür.

| Tür | Seçim | Sonuçlanan | Tutan | Ort. oran | Kâr (birim) | ROI | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 4 | 4 | 1 | 3.54 | -1.95 | −%48.8 ±100.4 | −%26.80 ±5.28 (n 2) |
| Düşük eşikli ayrı liste (EV ≥ -%8; değer değil, beklenen getiri eksi) | 12 | 6 | 1 | 7.05 | -3.05 | −%50.8 ±96.4 | −%24.57 ±9.81 (n 8) |
| Maç başına en olası seçenek (bilgi, oynanmaz) | 1057 | 934 | 479 | 1.68 | -195.77 | −%21.0 ±5.3 | −%17.98 ±0.37 (n 959) |
| Motor değerli seçimi (kayıt anındaki eşik) | 4 | 4 | 1 | 3.54 | -1.95 | −%48.8 ±100.4 | −%26.80 ±5.28 (n 2) |
| Anlık Nesine gecikme uyarısı (taze borsa fiyatına göre ≥ %4) | 1 | 1 | 0 | 2.55 | -1.00 | −%100.0 ±0.0 | - (n 0) |
| Yarı Motoru değerli seçimi (İY, İY/MS; kayıt anındaki eşik) | 1 | 1 | 0 | 6.55 | -1.00 | −%100.0 ±0.0 | −%21.20 (n 1) |

### 1,80 dahil, 5,00 hariç seçimler

Aynı seçim farklı türlerde yer alabilir. Satırlar toplanmaz. İsabet ve ROI yalnız sonuçlanan seçimleri, CLV ise sonraki fiyatı bulunan seçimleri kapsar. Az sayıda seçimden kalıcı avantaj çıkarılamaz.

| Tür | Sonuçlanan | İsabet | ROI | CLV sayısı | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 3 | %33.3 | −%31.7 | 1 | −%29.50 |
| Düşük eşikli ayrı liste (EV ≥ -%8; değer değil, beklenen getiri eksi) | 3 | %33.3 | −%1.7 | 6 | −%22.39 |
| Maç başına en olası seçenek (bilgi, oynanmaz) | 134 | %29.9 | −%26.5 | 132 | −%20.49 |
| Motor değerli seçimi (kayıt anındaki eşik) | 3 | %33.3 | −%31.7 | 1 | −%29.50 |
| Anlık Nesine gecikme uyarısı (taze borsa fiyatına göre ≥ %4) | 1 | %0.0 | −%100.0 | 0 | - |

> Sonuçlanan seçim 200'den az olan türlerde ROI tamamen şansa açık; ± aralığı sıfırı içeriyorsa kâr da zarar da kanıt değildir.

## İlk 11 güncellemesi

Geç veya zamanı doğrulanamayan 21 maç ölçüm dışında. Maç öncesi ilk 11 kaydı olan maç: 356; eksik etkisi uygulanan (fiyat ilk 11'den önce alınmış ve düzenli oyuncu eksiği var): 6. Fark: güncel tahminin log-loss'u − ilk tahminin (negatif = güncelleme iyileştirdi). Üreten: `scripts/ilk11_guncelle.py`.

- 322: kadro öncesi olduğu doğrulanmayan fiyat.
- 28: takım geçmişi yetersiz (en az 5 önceki ilk 11 gerekli).

75 dakikalık muhafazakâr sınırı geçmek, fiyatın kadroyu kesin içerdiğini kanıtlamaz.

| Pazar | Maç | Log-loss farkı |
| --- | ---: | ---: |
| MS (1X2) | 6 | +0.0017 ±0.0198 |
| 2.5 Alt/Üst | 2 | +0.0012 ±0.0095 |
| KG | 2 | -0.0030 ±0.0001 |
| İY (1X2) | 6 | -0.0038 ±0.0115 |

### Erken fiyatla kadro deneyi

128 maç önü eşleştirme; 110 doğrulanmış sonuç. Aynı erken fiyatla kadrolu/kadrosuz tahmin; en güncel tahminle kıyas değildir. Yalnız yeni zaman damgalı kayıtlar. Ana tahmin ve seçimler değiştirilmez.

| Pazar | Maç | Log-loss farkı |
| --- | ---: | ---: |
| MS (1X2) | 110 | +0.0017 ±0.0046 |
| 2.5 Alt/Üst | 110 | +0.0021 ±0.0047 |
| KG | 110 | +0.0000 ±0.0031 |
| İY (1X2) | 110 | -0.0007 ±0.0037 |
