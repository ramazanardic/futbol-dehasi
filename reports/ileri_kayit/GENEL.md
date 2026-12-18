# İleriye dönük kayıt: tüm dönem

Maçlar başlamadan önce kaydedilen tahminlerin gerçek sonuçlarla karşılaştırması. Kaynak: `data/ileri_kayit/`, üreten: `scripts/ileri_kayit.py` (`ileri-kayit` iş akışı). Haftalık dosyalar: `haftalik/`. Aynı anda kaydedilen oran kıyası: [PIYASA.md](PIYASA.md). Pazar pazar kör test: [KOR_PAZAR.md](KOR_PAZAR.md). Yarı pazarlarında Nesine oranının kapanışa göre değeri: [YARI_KAPANIS.md](YARI_KAPANIS.md).

**Maç önü veri kanıtı:** ESPN ilk 11 225 maç (mevki bilgisi kullanılabilir 174 maç); Premier League FPL durum bilgisi 9 maç. Ham gözlemler `mac_onu.jsonl` dosyalarında; tahmin başarısı sayımına dahil değil.

Pro Motoru maç öncesi 1X2 kaydı: 175. Aynı karar penceresinde sonuçlanan ortak maç: 69. Ortak maçlarda log-loss (Pro / Kapanış): 0.9135 / 0.9247. Eşli fark: örneklem küçük (en az 500 eşli maç gerekir): üstünlük iddiası yok.

**Pro ek lig deneyi:** 4 zaman damgalı kayıt (ARG: 1, USA: 3). Yalnız önceki skorlar; ana performansa ve seçimlere dahil değildir. Ham kayıt: `pro_golge.jsonl`.

[Günlük karneler](gunluk/) · [Haftalık karneler](haftalik/) · [Aylık karneler](aylik/) · [Motor ve oran paneli](PANEL.md)

Kayıtlı maç: 944, sonucu doğrulanan: 794, sonuç bekleyen ya da doğrulanamayan: 150. Seçim: 841.
LiveScore üzerinden doğrulanan sonuç: 385.
Nesine sonuç akışından (ev bilgisayarı, maç koduyla) doğrulanan sonuç: 37.
İki kaynak bağlantısıyla elle doğrulanan sonuç: 28.
İlk yarı skoru doğrulanan: 780/794 (İY, İY/MS ve yarı seçimleri yalnız bunlarda sonuçlanır).
Çalışma: 218; Nesine erişilemeyen: 0; ESPN günü okunamayan: 0.
Son sonuç turu (2026-12-18T20:19:56+00:00): 84 arandı, 3 eklendi; 81 bitmiş ESPN maçına eşleşmedi, 1 skor teyidi yok, 0 özet erişim hatası.
Son tur saatine göre açık kayıtlar: 13 başlamamış, 56 ilk 90 dakikada, 81 arama penceresinde ama doğrulanmamış, 0 arama penceresinden eski.

## Pazar bazında isabet ve kalibrasyon

İlk kayıtlar kullanılır. Yarı Motoru, Kapanış Motoru’nun skor dağılımını kullanır. Son iki sütun yalnızca her iki tarafta da fiyat veya tahmin bulunan aynı maçları karşılaştırır. Brier ve log-loss için düşük değer daha iyidir. Taban: hep en sık sonucu söyleyen tahminin isabeti; nadir pazarlarda (5.5/6.5 Üst gibi) isabet bu tabandan ibaret olabilir. Beceri: dönemin gerçek frekanslarını sabit tahmin etmeye göre Brier beceri skoru (0 = tabandan iyi değil, pozitif = daha iyi).

| Motor | Pazar | Maç | İsabet | Taban | Beceri | Brier | Log-loss | Ortak maç | Ortak log-loss (motor / piyasa) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Kapanış | MS (1X2) | 794 | %54.3 ±3.5 | %43.8 | +0.133 | 0.563 | 0.946 | 780 | 0.945 / 0.940 |
| Kapanış | 1.5 Alt/Üst | 624 | %76.8 ±3.3 | %76.8 | +0.024 | 0.348 | 0.531 | - | - |
| Kapanış | 2.5 Alt/Üst | 624 | %59.1 ±3.9 | %53.4 | +0.057 | 0.469 | 0.661 | 534 | 0.660 / 0.660 |
| Kapanış | 3.5 Alt/Üst | 624 | %68.3 ±3.7 | %66.2 | +0.058 | 0.422 | 0.612 | - | - |
| Kapanış | KG | 624 | %55.8 ±3.9 | %53.8 | +0.013 | 0.491 | 0.684 | - | - |
| Kapanış | Ev 1.5 Üst | 624 | %67.1 ±3.7 | %57.1 | +0.135 | 0.424 | 0.613 | - | - |
| Kapanış | Dep 1.5 Üst | 624 | %67.9 ±3.7 | %63.9 | +0.102 | 0.414 | 0.602 | - | - |
| Yarı | İY (1X2) | 780 | %45.9 ±3.5 | %37.4 | +0.061 | 0.619 | 1.023 | - | - |
| Yarı | 2Y (1X2) | 568 | %49.5 ±4.1 | %38.7 | +0.089 | 0.603 | 1.003 | - | - |
| Yarı | İY/MS | 780 | %34.4 ±3.3 | %27.3 | +0.059 | 0.787 | 1.834 | - | - |
| Yarı | İY 1.5 Üst | 612 | %65.8 ±3.8 | %65.4 | +0.023 | 0.443 | 0.634 | - | - |
| Yarı | 2Y 1.5 Üst | 612 | %55.7 ±3.9 | %53.4 | +0.013 | 0.491 | 0.684 | - | - |
| Yarı | İki Yarıda KG | 612 | %94.4 ±1.8 | %94.4 | +0.004 | 0.104 | 0.212 | - | - |
| Yarı | 5.5 Alt/Üst | 540 | %92.4 ±2.2 | %92.4 | +0.065 | 0.131 | 0.242 | - | - |
| Yarı | 6.5 Alt/Üst | 540 | %98.0 ±1.2 | %98.0 | +0.036 | 0.038 | 0.091 | - | - |
| Yarı | İY 0.5 Üst | 17 | %82.4 ±18.1 | %82.4 | -0.179 | 0.343 | 0.530 | - | - |
| Yarı | İY KG | 17 | %88.2 ±15.3 | %88.2 | -0.139 | 0.236 | 0.409 | - | - |
| Yarı | 2Y KG | 17 | %58.8 ±23.4 | %58.8 | -0.040 | 0.504 | 0.704 | - | - |
| Yarı | İki Yarıda 1.5 Üst | 17 | %82.4 ±18.1 | %82.4 | +0.056 | 0.274 | 0.460 | - | - |
| Yarı | Gol aralığı | 17 | %35.3 ±22.7 | %35.3 | -0.001 | 0.700 | 1.236 | - | - |
| Yarı | İY skoru | 528 | %28.4 ±3.8 | %27.1 | +0.019 | 0.814 | 1.963 | - | - |
| Yarı | 2Y skoru | 528 | %22.0 ±3.5 | %22.7 | +0.007 | 0.868 | 2.257 | - | - |

Kalibrasyon tablolarında gerçekleşenin yanındaki aralık 95% Wilson aralığıdır; tahmin bu aralığın dışındaysa bant "dışında" diye işaretlenir (ortalama sapma düşük olasılık bantlarındaki hatayı gizleyebilir).

### Kalibrasyon: MS (her seçim ayrı) (ortalama sapma %0.9)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 118 | %6.6 | %0.8 (%0.1-4.6) | dışında |
| %10-20 | 345 | %16.0 | %16.5 (%13.0-20.8) | aralıkta |
| %20-30 | 861 | %25.1 | %25.1 (%22.3-28.1) | aralıkta |
| %30-40 | 386 | %34.4 | %33.9 (%29.4-38.8) | aralıkta |
| %40-50 | 257 | %45.0 | %47.1 (%41.1-53.2) | aralıkta |
| %50-60 | 187 | %54.7 | %55.1 (%47.9-62.0) | aralıkta |
| %60-70 | 113 | %64.4 | %63.7 (%54.5-72.0) | aralıkta |
| %70-80 | 71 | %74.8 | %73.2 (%61.9-82.1) | aralıkta |
| %80-90 | 38 | %85.2 | %92.1 (%79.2-97.3) | aralıkta |
| %90-100 | 6 | %92.8 | %100.0 (%61.0-100.0) | aralıkta |

### Kalibrasyon: 2.5 Üst (ortalama sapma %2.5)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %20-30 | 5 | %29.1 | %0.0 (%0.0-43.4) | aralıkta |
| %30-40 | 37 | %36.1 | %37.8 (%24.1-53.9) | aralıkta |
| %40-50 | 136 | %46.2 | %41.9 (%34.0-50.3) | aralıkta |
| %50-60 | 254 | %54.7 | %52.0 (%45.8-58.0) | aralıkta |
| %60-70 | 133 | %64.2 | %63.9 (%55.5-71.6) | aralıkta |
| %70-80 | 50 | %74.0 | %74.0 (%60.4-84.1) | aralıkta |
| %80-90 | 9 | %82.5 | %88.9 (%56.5-98.0) | aralıkta |

### Kalibrasyon: KG Var (ortalama sapma %1.6)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %30-40 | 21 | %37.9 | %47.6 (%28.3-67.6) | aralıkta |
| %40-50 | 115 | %46.1 | %45.2 (%36.4-54.3) | aralıkta |
| %50-60 | 357 | %55.1 | %53.8 (%48.6-58.9) | aralıkta |
| %60-70 | 116 | %63.2 | %61.2 (%52.1-69.6) | aralıkta |
| %70-80 | 15 | %73.2 | %73.3 (%48.0-89.1) | aralıkta |

### Kalibrasyon: İY/MS (her seçim ayrı) (ortalama sapma %0.2)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 4007 | %4.4 | %4.4 (%3.8-5.1) | aralıkta |
| %10-20 | 2087 | %14.7 | %14.6 (%13.1-16.1) | aralıkta |
| %20-30 | 510 | %23.9 | %23.7 (%20.2-27.6) | aralıkta |
| %30-40 | 229 | %34.5 | %34.9 (%29.1-41.3) | aralıkta |
| %40-50 | 103 | %44.2 | %44.7 (%35.4-54.3) | aralıkta |
| %50-60 | 51 | %54.1 | %58.8 (%45.2-71.2) | aralıkta |
| %60-70 | 29 | %64.1 | %72.4 (%54.3-85.3) | aralıkta |
| %70-80 | 4 | %73.3 | %50.0 (%15.0-85.0) | aralıkta |

### Kalibrasyon: İki Yarıda KG Var (ortalama sapma %0.6)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 566 | %5.6 | %5.3 (%3.7-7.5) | aralıkta |
| %10-20 | 46 | %12.2 | %8.7 (%3.4-20.3) | aralıkta |

### Kalibrasyon: 5.5 Üst (ortalama sapma %1.7)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 412 | %5.7 | %4.4 (%2.8-6.8) | aralıkta |
| %10-20 | 107 | %13.4 | %15.9 (%10.2-24.0) | aralıkta |
| %20-30 | 19 | %23.1 | %26.3 (%11.8-48.8) | aralıkta |
| %30-40 | 2 | %32.5 | %50.0 (%9.5-90.5) | aralıkta |

## Seçimler: CLV ve sanal kâr/zarar (sabit 1 birim)

CLV: alınan oran × kapanış adil olasılığı − 1 (pozitif = kapanıştan iyi fiyat alındı). Uzun vadede kârı en iyi öngören ölçü budur; kâr/zarar çok daha gürültülüdür.

| Tür | Seçim | Sonuçlanan | Tutan | Ort. oran | Kâr (birim) | ROI | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 4 | 4 | 1 | 3.54 | -1.95 | −%48.8 ±100.4 | −%26.80 ±5.28 (n 2) |
| Maç başına en olası seçenek (bilgi, oynanmaz) | 831 | 755 | 369 | 1.74 | -176.56 | −%23.4 ±6.1 | −%18.08 ±0.45 (n 738) |
| Motor değerli seçimi (kayıt anındaki eşik) | 4 | 4 | 1 | 3.54 | -1.95 | −%48.8 ±100.4 | −%26.80 ±5.28 (n 2) |
| Anlık Nesine gecikme uyarısı (taze borsa fiyatına göre ≥ %4) | 1 | 1 | 0 | 2.55 | -1.00 | −%100.0 ±0.0 | - (n 0) |
| Yarı Motoru değerli seçimi (İY, İY/MS; kayıt anındaki eşik) | 1 | 1 | 0 | 6.55 | -1.00 | −%100.0 ±0.0 | −%21.20 (n 1) |

### 1,80 dahil, 5,00 hariç seçimler

Aynı seçim farklı türlerde yer alabilir. Satırlar toplanmaz. İsabet ve ROI yalnız sonuçlanan seçimleri, CLV ise sonraki fiyatı bulunan seçimleri kapsar. Az sayıda seçimden kalıcı avantaj çıkarılamaz.

| Tür | Sonuçlanan | İsabet | ROI | CLV sayısı | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 3 | %33.3 | −%31.7 | 1 | −%29.50 |
| Maç başına en olası seçenek (bilgi, oynanmaz) | 121 | %25.6 | −%33.6 | 120 | −%20.73 |
| Motor değerli seçimi (kayıt anındaki eşik) | 3 | %33.3 | −%31.7 | 1 | −%29.50 |
| Anlık Nesine gecikme uyarısı (taze borsa fiyatına göre ≥ %4) | 1 | %0.0 | −%100.0 | 0 | - |

> Sonuçlanan seçim 200'den az olan türlerde ROI tamamen şansa açık; ± aralığı sıfırı içeriyorsa kâr da zarar da kanıt değildir.

## İlk 11 güncellemesi

Geç veya zamanı doğrulanamayan 19 maç ölçüm dışında. Maç öncesi ilk 11 kaydı olan maç: 244; eksik etkisi uygulanan (fiyat ilk 11'den önce alınmış ve düzenli oyuncu eksiği var): 6. Fark: güncel tahminin log-loss'u − ilk tahminin (negatif = güncelleme iyileştirdi). Üreten: `scripts/ilk11_guncelle.py`.

- 221: kadro öncesi olduğu doğrulanmayan fiyat.
- 17: takım geçmişi yetersiz (en az 5 önceki ilk 11 gerekli).

75 dakikalık muhafazakâr sınırı geçmek, fiyatın kadroyu kesin içerdiğini kanıtlamaz.

| Pazar | Maç | Log-loss farkı |
| --- | ---: | ---: |
| MS (1X2) | 6 | +0.0017 ±0.0198 |
| 2.5 Alt/Üst | 2 | +0.0012 ±0.0095 |
| KG | 2 | -0.0030 ±0.0001 |
| İY (1X2) | 6 | -0.0038 ±0.0115 |

### Erken fiyatla kadro deneyi

27 maç önü eşleştirme; 9 doğrulanmış sonuç. Aynı erken fiyatla kadrolu/kadrosuz tahmin; en güncel tahminle kıyas değildir. Yalnız yeni zaman damgalı kayıtlar. Ana tahmin ve seçimler değiştirilmez.

| Pazar | Maç | Log-loss farkı |
| --- | ---: | ---: |
| MS (1X2) | 9 | -0.0058 ±0.0160 |
| 2.5 Alt/Üst | 9 | +0.0022 ±0.0106 |
| KG | 9 | +0.0014 ±0.0072 |
| İY (1X2) | 9 | -0.0003 ±0.0136 |
