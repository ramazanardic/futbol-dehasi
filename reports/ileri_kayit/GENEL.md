# İleriye dönük kayıt: tüm dönem

Maçlar başlamadan önce kaydedilen tahminlerin gerçek sonuçlarla karşılaştırması. Kaynak: `data/ileri_kayit/`, üreten: `scripts/ileri_kayit.py` (`ileri-kayit` iş akışı). Haftalık dosyalar: `haftalik/`. Aynı anda kaydedilen oran kıyası: [PIYASA.md](PIYASA.md). Pazar pazar kör test: [KOR_PAZAR.md](KOR_PAZAR.md). Yarı pazarlarında Nesine oranının kapanışa göre değeri: [YARI_KAPANIS.md](YARI_KAPANIS.md).

**Maç önü veri kanıtı:** ESPN ilk 11 202 maç (mevki bilgisi kullanılabilir 157 maç); Premier League FPL durum bilgisi 9 maç. Ham gözlemler `mac_onu.jsonl` dosyalarında; tahmin başarısı sayımına dahil değil.

Pro Motoru maç öncesi 1X2 kaydı: 174. Aynı karar penceresinde sonuçlanan ortak maç: 67. Ortak maçlarda log-loss (Pro / Kapanış): 0.9068 / 0.9157. Eşli fark: örneklem küçük (en az 500 eşli maç gerekir): üstünlük iddiası yok.

**Pro ek lig deneyi:** 4 zaman damgalı kayıt (ARG: 1, USA: 3). Yalnız önceki skorlar; ana performansa ve seçimlere dahil değildir. Ham kayıt: `pro_golge.jsonl`.

[Günlük karneler](gunluk/) · [Haftalık karneler](haftalik/) · [Aylık karneler](aylik/) · [Motor ve oran paneli](PANEL.md)

Kayıtlı maç: 936, sonucu doğrulanan: 782, sonuç bekleyen ya da doğrulanamayan: 154. Seçim: 833.
LiveScore üzerinden doğrulanan sonuç: 380.
Nesine sonuç akışından (ev bilgisayarı, maç koduyla) doğrulanan sonuç: 37.
İki kaynak bağlantısıyla elle doğrulanan sonuç: 28.
İlk yarı skoru doğrulanan: 768/782 (İY, İY/MS ve yarı seçimleri yalnız bunlarda sonuçlanır).
Çalışma: 213; Nesine erişilemeyen: 0; ESPN günü okunamayan: 0.
Son sonuç turu (2026-12-18T17:34:48+00:00): 76 arandı, 0 eklendi; 75 bitmiş ESPN maçına eşleşmedi, 1 skor teyidi yok, 0 özet erişim hatası.
Son tur saatine göre açık kayıtlar: 67 başlamamış, 11 ilk 90 dakikada, 76 arama penceresinde ama doğrulanmamış, 0 arama penceresinden eski.

## Pazar bazında isabet ve kalibrasyon

İlk kayıtlar kullanılır. Yarı Motoru, Kapanış Motoru’nun skor dağılımını kullanır. Son iki sütun yalnızca her iki tarafta da fiyat veya tahmin bulunan aynı maçları karşılaştırır. Brier ve log-loss için düşük değer daha iyidir. Taban: hep en sık sonucu söyleyen tahminin isabeti; nadir pazarlarda (5.5/6.5 Üst gibi) isabet bu tabandan ibaret olabilir. Beceri: dönemin gerçek frekanslarını sabit tahmin etmeye göre Brier beceri skoru (0 = tabandan iyi değil, pozitif = daha iyi).

| Motor | Pazar | Maç | İsabet | Taban | Beceri | Brier | Log-loss | Ortak maç | Ortak log-loss (motor / piyasa) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Kapanış | MS (1X2) | 782 | %54.5 ±3.5 | %43.9 | +0.136 | 0.561 | 0.943 | 768 | 0.942 / 0.937 |
| Kapanış | 1.5 Alt/Üst | 612 | %76.8 ±3.3 | %76.8 | +0.025 | 0.347 | 0.530 | - | - |
| Kapanış | 2.5 Alt/Üst | 612 | %59.5 ±3.9 | %53.6 | +0.059 | 0.468 | 0.660 | 522 | 0.658 / 0.658 |
| Kapanış | 3.5 Alt/Üst | 612 | %68.3 ±3.7 | %66.3 | +0.060 | 0.420 | 0.610 | - | - |
| Kapanış | KG | 612 | %55.6 ±3.9 | %53.6 | +0.013 | 0.491 | 0.684 | - | - |
| Kapanış | Ev 1.5 Üst | 612 | %67.2 ±3.7 | %57.2 | +0.134 | 0.424 | 0.613 | - | - |
| Kapanış | Dep 1.5 Üst | 612 | %68.0 ±3.7 | %63.7 | +0.104 | 0.414 | 0.602 | - | - |
| Yarı | İY (1X2) | 768 | %46.1 ±3.5 | %37.5 | +0.063 | 0.619 | 1.023 | - | - |
| Yarı | 2Y (1X2) | 556 | %49.5 ±4.2 | %38.7 | +0.091 | 0.602 | 1.002 | - | - |
| Yarı | İY/MS | 768 | %34.2 ±3.4 | %27.2 | +0.060 | 0.786 | 1.832 | - | - |
| Yarı | İY 1.5 Üst | 600 | %65.8 ±3.8 | %65.3 | +0.024 | 0.442 | 0.634 | - | - |
| Yarı | 2Y 1.5 Üst | 600 | %55.8 ±4.0 | %53.3 | +0.014 | 0.491 | 0.684 | - | - |
| Yarı | İki Yarıda KG | 600 | %94.3 ±1.9 | %94.3 | +0.005 | 0.106 | 0.215 | - | - |
| Yarı | 5.5 Alt/Üst | 528 | %92.4 ±2.3 | %92.4 | +0.062 | 0.131 | 0.243 | - | - |
| Yarı | 6.5 Alt/Üst | 528 | %98.1 ±1.2 | %98.1 | +0.028 | 0.036 | 0.088 | - | - |
| Yarı | İY 0.5 Üst | 5 | %80.0 ±35.1 | %80.0 | -0.062 | 0.340 | 0.524 | - | - |
| Yarı | İY KG | 5 | %100.0 ±0.0 | %100.0 | - | 0.085 | 0.231 | - | - |
| Yarı | 2Y KG | 5 | %60.0 ±42.9 | %60.0 | -0.021 | 0.490 | 0.684 | - | - |
| Yarı | İki Yarıda 1.5 Üst | 5 | %80.0 ±35.1 | %80.0 | +0.180 | 0.262 | 0.410 | - | - |
| Yarı | Gol aralığı | 5 | %40.0 ±42.9 | %40.0 | +0.019 | 0.628 | 1.080 | - | - |
| Yarı | İY skoru | 516 | %28.7 ±3.9 | %27.3 | +0.021 | 0.814 | 1.965 | - | - |
| Yarı | 2Y skoru | 516 | %21.9 ±3.6 | %22.5 | +0.008 | 0.868 | 2.257 | - | - |

Kalibrasyon tablolarında gerçekleşenin yanındaki aralık 95% Wilson aralığıdır; tahmin bu aralığın dışındaysa bant "dışında" diye işaretlenir (ortalama sapma düşük olasılık bantlarındaki hatayı gizleyebilir).

### Kalibrasyon: MS (her seçim ayrı) (ortalama sapma %0.8)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 116 | %6.6 | %0.9 (%0.2-4.7) | dışında |
| %10-20 | 339 | %16.0 | %16.2 (%12.7-20.5) | aralıkta |
| %20-30 | 849 | %25.1 | %24.9 (%22.1-27.9) | aralıkta |
| %30-40 | 381 | %34.4 | %34.4 (%29.8-39.3) | aralıkta |
| %40-50 | 253 | %45.1 | %46.6 (%40.6-52.8) | aralıkta |
| %50-60 | 183 | %54.7 | %55.7 (%48.5-62.7) | aralıkta |
| %60-70 | 112 | %64.3 | %64.3 (%55.1-72.6) | aralıkta |
| %70-80 | 69 | %74.9 | %73.9 (%62.5-82.8) | aralıkta |
| %80-90 | 38 | %85.2 | %92.1 (%79.2-97.3) | aralıkta |
| %90-100 | 6 | %92.8 | %100.0 (%61.0-100.0) | aralıkta |

### Kalibrasyon: 2.5 Üst (ortalama sapma %2.4)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %20-30 | 5 | %29.1 | %0.0 (%0.0-43.4) | aralıkta |
| %30-40 | 35 | %36.3 | %37.1 (%23.2-53.7) | aralıkta |
| %40-50 | 134 | %46.2 | %41.8 (%33.8-50.3) | aralıkta |
| %50-60 | 250 | %54.7 | %52.4 (%46.2-58.5) | aralıkta |
| %60-70 | 130 | %64.3 | %64.6 (%56.1-72.3) | aralıkta |
| %70-80 | 49 | %74.1 | %73.5 (%59.7-83.8) | aralıkta |
| %80-90 | 9 | %82.5 | %88.9 (%56.5-98.0) | aralıkta |

### Kalibrasyon: KG Var (ortalama sapma %1.5)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %30-40 | 19 | %37.8 | %42.1 (%23.1-63.7) | aralıkta |
| %40-50 | 113 | %46.1 | %46.0 (%37.1-55.2) | aralıkta |
| %50-60 | 353 | %55.1 | %53.5 (%48.3-58.7) | aralıkta |
| %60-70 | 113 | %63.3 | %61.1 (%51.8-69.5) | aralıkta |
| %70-80 | 14 | %73.4 | %71.4 (%45.4-88.3) | aralıkta |

### Kalibrasyon: İY/MS (her seçim ayrı) (ortalama sapma %0.2)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 3945 | %4.4 | %4.4 (%3.8-5.0) | aralıkta |
| %10-20 | 2058 | %14.7 | %14.6 (%13.2-16.2) | aralıkta |
| %20-30 | 500 | %23.9 | %23.6 (%20.1-27.5) | aralıkta |
| %30-40 | 225 | %34.5 | %35.1 (%29.2-41.6) | aralıkta |
| %40-50 | 101 | %44.1 | %44.6 (%35.2-54.3) | aralıkta |
| %50-60 | 50 | %54.2 | %60.0 (%46.2-72.4) | aralıkta |
| %60-70 | 29 | %64.1 | %72.4 (%54.3-85.3) | aralıkta |
| %70-80 | 4 | %73.3 | %50.0 (%15.0-85.0) | aralıkta |

### Kalibrasyon: İki Yarıda KG Var (ortalama sapma %0.5)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 555 | %5.6 | %5.4 (%3.8-7.6) | aralıkta |
| %10-20 | 45 | %12.2 | %8.9 (%3.5-20.7) | aralıkta |

### Kalibrasyon: 5.5 Üst (ortalama sapma %1.5)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 403 | %5.7 | %4.5 (%2.8-6.9) | aralıkta |
| %10-20 | 104 | %13.4 | %15.4 (%9.7-23.5) | aralıkta |
| %20-30 | 19 | %23.1 | %26.3 (%11.8-48.8) | aralıkta |
| %30-40 | 2 | %32.5 | %50.0 (%9.5-90.5) | aralıkta |

## Seçimler: CLV ve sanal kâr/zarar (sabit 1 birim)

CLV: alınan oran × kapanış adil olasılığı − 1 (pozitif = kapanıştan iyi fiyat alındı). Uzun vadede kârı en iyi öngören ölçü budur; kâr/zarar çok daha gürültülüdür.

| Tür | Seçim | Sonuçlanan | Tutan | Ort. oran | Kâr (birim) | ROI | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 4 | 4 | 1 | 3.54 | -1.95 | −%48.8 ±100.4 | −%26.80 ±5.28 (n 2) |
| Maç başına en olası seçenek (bilgi, oynanmaz) | 823 | 743 | 363 | 1.74 | -172.40 | −%23.2 ±6.2 | −%18.14 ±0.45 (n 727) |
| Motor değerli seçimi (kayıt anındaki eşik) | 4 | 4 | 1 | 3.54 | -1.95 | −%48.8 ±100.4 | −%26.80 ±5.28 (n 2) |
| Anlık Nesine gecikme uyarısı (taze borsa fiyatına göre ≥ %4) | 1 | 1 | 0 | 2.55 | -1.00 | −%100.0 ±0.0 | - (n 0) |
| Yarı Motoru değerli seçimi (İY, İY/MS; kayıt anındaki eşik) | 1 | 1 | 0 | 6.55 | -1.00 | −%100.0 ±0.0 | −%21.20 (n 1) |

### 1,80 dahil, 5,00 hariç seçimler

Aynı seçim farklı türlerde yer alabilir. Satırlar toplanmaz. İsabet ve ROI yalnız sonuçlanan seçimleri, CLV ise sonraki fiyatı bulunan seçimleri kapsar. Az sayıda seçimden kalıcı avantaj çıkarılamaz.

| Tür | Sonuçlanan | İsabet | ROI | CLV sayısı | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 3 | %33.3 | −%31.7 | 1 | −%29.50 |
| Maç başına en olası seçenek (bilgi, oynanmaz) | 121 | %25.6 | −%33.6 | 119 | −%20.90 |
| Motor değerli seçimi (kayıt anındaki eşik) | 3 | %33.3 | −%31.7 | 1 | −%29.50 |
| Anlık Nesine gecikme uyarısı (taze borsa fiyatına göre ≥ %4) | 1 | %0.0 | −%100.0 | 0 | - |

> Sonuçlanan seçim 200'den az olan türlerde ROI tamamen şansa açık; ± aralığı sıfırı içeriyorsa kâr da zarar da kanıt değildir.

## İlk 11 güncellemesi

Geç veya zamanı doğrulanamayan 19 maç ölçüm dışında. Maç öncesi ilk 11 kaydı olan maç: 219; eksik etkisi uygulanan (fiyat ilk 11'den önce alınmış ve düzenli oyuncu eksiği var): 6. Fark: güncel tahminin log-loss'u − ilk tahminin (negatif = güncelleme iyileştirdi). Üreten: `scripts/ilk11_guncelle.py`.

- 203: kadro öncesi olduğu doğrulanmayan fiyat.
- 10: takım geçmişi yetersiz (en az 5 önceki ilk 11 gerekli).

75 dakikalık muhafazakâr sınırı geçmek, fiyatın kadroyu kesin içerdiğini kanıtlamaz.

| Pazar | Maç | Log-loss farkı |
| --- | ---: | ---: |
| MS (1X2) | 6 | +0.0017 ±0.0198 |
| 2.5 Alt/Üst | 2 | +0.0012 ±0.0095 |
| KG | 2 | -0.0030 ±0.0001 |
| İY (1X2) | 6 | -0.0038 ±0.0115 |

### Erken fiyatla kadro deneyi

9 maç önü eşleştirme; 5 doğrulanmış sonuç. Aynı erken fiyatla kadrolu/kadrosuz tahmin; en güncel tahminle kıyas değildir. Yalnız yeni zaman damgalı kayıtlar. Ana tahmin ve seçimler değiştirilmez.

| Pazar | Maç | Log-loss farkı |
| --- | ---: | ---: |
| MS (1X2) | 5 | -0.0057 ±0.0262 |
| 2.5 Alt/Üst | 5 | -0.0003 ±0.0185 |
| KG | 5 | -0.0005 ±0.0108 |
| İY (1X2) | 5 | -0.0015 ±0.0225 |
