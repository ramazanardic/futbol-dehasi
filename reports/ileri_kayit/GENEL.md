# İleriye dönük kayıt: tüm dönem

Maçlar başlamadan önce kaydedilen tahminlerin gerçek sonuçlarla karşılaştırması. Kaynak: `data/ileri_kayit/`, üreten: `scripts/ileri_kayit.py` (`ileri-kayit` iş akışı). Haftalık dosyalar: `haftalik/`. Aynı anda kaydedilen oran kıyası: [PIYASA.md](PIYASA.md). Pazar pazar kör test: [KOR_PAZAR.md](KOR_PAZAR.md). Yarı pazarlarında Nesine oranının kapanışa göre değeri: [YARI_KAPANIS.md](YARI_KAPANIS.md).

**Maç önü veri kanıtı:** ESPN ilk 11 215 maç (mevki bilgisi kullanılabilir 166 maç); Premier League FPL durum bilgisi 9 maç. Ham gözlemler `mac_onu.jsonl` dosyalarında; tahmin başarısı sayımına dahil değil.

Pro Motoru maç öncesi 1X2 kaydı: 175. Aynı karar penceresinde sonuçlanan ortak maç: 67. Ortak maçlarda log-loss (Pro / Kapanış): 0.9068 / 0.9157. Eşli fark: örneklem küçük (en az 500 eşli maç gerekir): üstünlük iddiası yok.

**Pro ek lig deneyi:** 4 zaman damgalı kayıt (ARG: 1, USA: 3). Yalnız önceki skorlar; ana performansa ve seçimlere dahil değildir. Ham kayıt: `pro_golge.jsonl`.

[Günlük karneler](gunluk/) · [Haftalık karneler](haftalik/) · [Aylık karneler](aylik/) · [Motor ve oran paneli](PANEL.md)

Kayıtlı maç: 941, sonucu doğrulanan: 786, sonuç bekleyen ya da doğrulanamayan: 155. Seçim: 837.
LiveScore üzerinden doğrulanan sonuç: 383.
Nesine sonuç akışından (ev bilgisayarı, maç koduyla) doğrulanan sonuç: 37.
İki kaynak bağlantısıyla elle doğrulanan sonuç: 28.
İlk yarı skoru doğrulanan: 772/786 (İY, İY/MS ve yarı seçimleri yalnız bunlarda sonuçlanır).
Çalışma: 215; Nesine erişilemeyen: 0; ESPN günü okunamayan: 0.
Son sonuç turu (2026-12-18T18:50:48+00:00): 81 arandı, 1 eklendi; 80 bitmiş ESPN maçına eşleşmedi, 1 skor teyidi yok, 0 özet erişim hatası.
Son tur saatine göre açık kayıtlar: 66 başlamamış, 9 ilk 90 dakikada, 80 arama penceresinde ama doğrulanmamış, 0 arama penceresinden eski.

## Pazar bazında isabet ve kalibrasyon

İlk kayıtlar kullanılır. Yarı Motoru, Kapanış Motoru’nun skor dağılımını kullanır. Son iki sütun yalnızca her iki tarafta da fiyat veya tahmin bulunan aynı maçları karşılaştırır. Brier ve log-loss için düşük değer daha iyidir. Taban: hep en sık sonucu söyleyen tahminin isabeti; nadir pazarlarda (5.5/6.5 Üst gibi) isabet bu tabandan ibaret olabilir. Beceri: dönemin gerçek frekanslarını sabit tahmin etmeye göre Brier beceri skoru (0 = tabandan iyi değil, pozitif = daha iyi).

| Motor | Pazar | Maç | İsabet | Taban | Beceri | Brier | Log-loss | Ortak maç | Ortak log-loss (motor / piyasa) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Kapanış | MS (1X2) | 786 | %54.6 ±3.5 | %44.0 | +0.135 | 0.561 | 0.944 | 772 | 0.942 / 0.937 |
| Kapanış | 1.5 Alt/Üst | 616 | %76.8 ±3.3 | %76.8 | +0.026 | 0.347 | 0.529 | - | - |
| Kapanış | 2.5 Alt/Üst | 616 | %59.4 ±3.9 | %53.6 | +0.059 | 0.468 | 0.660 | 526 | 0.658 / 0.658 |
| Kapanış | 3.5 Alt/Üst | 616 | %68.2 ±3.7 | %66.2 | +0.058 | 0.421 | 0.611 | - | - |
| Kapanış | KG | 616 | %55.5 ±3.9 | %53.7 | +0.012 | 0.491 | 0.684 | - | - |
| Kapanış | Ev 1.5 Üst | 616 | %66.9 ±3.7 | %57.1 | +0.132 | 0.425 | 0.614 | - | - |
| Kapanış | Dep 1.5 Üst | 616 | %68.2 ±3.7 | %64.0 | +0.106 | 0.412 | 0.600 | - | - |
| Yarı | İY (1X2) | 772 | %45.9 ±3.5 | %37.4 | +0.062 | 0.619 | 1.023 | - | - |
| Yarı | 2Y (1X2) | 560 | %49.6 ±4.1 | %38.8 | +0.090 | 0.602 | 1.002 | - | - |
| Yarı | İY/MS | 772 | %34.5 ±3.4 | %27.5 | +0.059 | 0.786 | 1.830 | - | - |
| Yarı | İY 1.5 Üst | 604 | %65.7 ±3.8 | %65.2 | +0.022 | 0.443 | 0.635 | - | - |
| Yarı | 2Y 1.5 Üst | 604 | %55.8 ±4.0 | %53.3 | +0.013 | 0.491 | 0.684 | - | - |
| Yarı | İki Yarıda KG | 604 | %94.4 ±1.8 | %94.4 | +0.005 | 0.106 | 0.214 | - | - |
| Yarı | 5.5 Alt/Üst | 532 | %92.5 ±2.2 | %92.5 | +0.062 | 0.130 | 0.241 | - | - |
| Yarı | 6.5 Alt/Üst | 532 | %98.1 ±1.2 | %98.1 | +0.028 | 0.036 | 0.087 | - | - |
| Yarı | İY 0.5 Üst | 9 | %88.9 ±20.5 | %88.9 | -0.488 | 0.294 | 0.477 | - | - |
| Yarı | İY KG | 9 | %88.9 ±20.5 | %88.9 | -0.175 | 0.232 | 0.409 | - | - |
| Yarı | 2Y KG | 9 | %55.6 ±32.5 | %55.6 | -0.110 | 0.548 | 0.755 | - | - |
| Yarı | İki Yarıda 1.5 Üst | 9 | %77.8 ±27.2 | %77.8 | -0.018 | 0.352 | 0.571 | - | - |
| Yarı | Gol aralığı | 9 | %33.3 ±30.8 | %33.3 | -0.010 | 0.673 | 1.163 | - | - |
| Yarı | İY skoru | 520 | %28.5 ±3.9 | %27.1 | +0.020 | 0.814 | 1.966 | - | - |
| Yarı | 2Y skoru | 520 | %21.9 ±3.6 | %22.7 | +0.007 | 0.868 | 2.257 | - | - |

Kalibrasyon tablolarında gerçekleşenin yanındaki aralık 95% Wilson aralığıdır; tahmin bu aralığın dışındaysa bant "dışında" diye işaretlenir (ortalama sapma düşük olasılık bantlarındaki hatayı gizleyebilir).

### Kalibrasyon: MS (her seçim ayrı) (ortalama sapma %1.0)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 117 | %6.6 | %0.9 (%0.2-4.7) | dışında |
| %10-20 | 341 | %16.0 | %16.4 (%12.9-20.7) | aralıkta |
| %20-30 | 852 | %25.1 | %24.8 (%22.0-27.8) | aralıkta |
| %30-40 | 383 | %34.4 | %34.2 (%29.6-39.1) | aralıkta |
| %40-50 | 255 | %45.0 | %47.1 (%41.0-53.2) | aralıkta |
| %50-60 | 184 | %54.7 | %56.0 (%48.8-63.0) | aralıkta |
| %60-70 | 112 | %64.3 | %64.3 (%55.1-72.6) | aralıkta |
| %70-80 | 70 | %74.9 | %72.9 (%61.5-81.9) | aralıkta |
| %80-90 | 38 | %85.2 | %92.1 (%79.2-97.3) | aralıkta |
| %90-100 | 6 | %92.8 | %100.0 (%61.0-100.0) | aralıkta |

### Kalibrasyon: 2.5 Üst (ortalama sapma %2.4)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %20-30 | 5 | %29.1 | %0.0 (%0.0-43.4) | aralıkta |
| %30-40 | 37 | %36.1 | %37.8 (%24.1-53.9) | aralıkta |
| %40-50 | 134 | %46.2 | %41.8 (%33.8-50.3) | aralıkta |
| %50-60 | 252 | %54.7 | %52.4 (%46.2-58.5) | aralıkta |
| %60-70 | 130 | %64.3 | %64.6 (%56.1-72.3) | aralıkta |
| %70-80 | 49 | %74.1 | %73.5 (%59.7-83.8) | aralıkta |
| %80-90 | 9 | %82.5 | %88.9 (%56.5-98.0) | aralıkta |

### Kalibrasyon: KG Var (ortalama sapma %1.7)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %30-40 | 21 | %37.9 | %47.6 (%28.3-67.6) | aralıkta |
| %40-50 | 114 | %46.1 | %45.6 (%36.8-54.8) | aralıkta |
| %50-60 | 353 | %55.1 | %53.5 (%48.3-58.7) | aralıkta |
| %60-70 | 114 | %63.2 | %61.4 (%52.2-69.8) | aralıkta |
| %70-80 | 14 | %73.4 | %71.4 (%45.4-88.3) | aralıkta |

### Kalibrasyon: İY/MS (her seçim ayrı) (ortalama sapma %0.2)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 3965 | %4.4 | %4.3 (%3.7-5.0) | aralıkta |
| %10-20 | 2066 | %14.7 | %14.6 (%13.2-16.2) | aralıkta |
| %20-30 | 506 | %23.9 | %23.7 (%20.2-27.6) | aralıkta |
| %30-40 | 226 | %34.5 | %35.4 (%29.5-41.8) | aralıkta |
| %40-50 | 101 | %44.1 | %44.6 (%35.2-54.3) | aralıkta |
| %50-60 | 51 | %54.1 | %58.8 (%45.2-71.2) | aralıkta |
| %60-70 | 29 | %64.1 | %72.4 (%54.3-85.3) | aralıkta |
| %70-80 | 4 | %73.3 | %50.0 (%15.0-85.0) | aralıkta |

### Kalibrasyon: İki Yarıda KG Var (ortalama sapma %0.5)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 559 | %5.6 | %5.4 (%3.8-7.6) | aralıkta |
| %10-20 | 45 | %12.2 | %8.9 (%3.5-20.7) | aralıkta |

### Kalibrasyon: 5.5 Üst (ortalama sapma %1.6)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 407 | %5.7 | %4.4 (%2.8-6.9) | aralıkta |
| %10-20 | 104 | %13.4 | %15.4 (%9.7-23.5) | aralıkta |
| %20-30 | 19 | %23.1 | %26.3 (%11.8-48.8) | aralıkta |
| %30-40 | 2 | %32.5 | %50.0 (%9.5-90.5) | aralıkta |

## Seçimler: CLV ve sanal kâr/zarar (sabit 1 birim)

CLV: alınan oran × kapanış adil olasılığı − 1 (pozitif = kapanıştan iyi fiyat alındı). Uzun vadede kârı en iyi öngören ölçü budur; kâr/zarar çok daha gürültülüdür.

| Tür | Seçim | Sonuçlanan | Tutan | Ort. oran | Kâr (birim) | ROI | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 4 | 4 | 1 | 3.54 | -1.95 | −%48.8 ±100.4 | −%26.80 ±5.28 (n 2) |
| Maç başına en olası seçenek (bilgi, oynanmaz) | 827 | 748 | 365 | 1.74 | -174.79 | −%23.4 ±6.1 | −%18.08 ±0.45 (n 736) |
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

Geç veya zamanı doğrulanamayan 19 maç ölçüm dışında. Maç öncesi ilk 11 kaydı olan maç: 232; eksik etkisi uygulanan (fiyat ilk 11'den önce alınmış ve düzenli oyuncu eksiği var): 6. Fark: güncel tahminin log-loss'u − ilk tahminin (negatif = güncelleme iyileştirdi). Üreten: `scripts/ilk11_guncelle.py`.

- 215: kadro öncesi olduğu doğrulanmayan fiyat.
- 11: takım geçmişi yetersiz (en az 5 önceki ilk 11 gerekli).

75 dakikalık muhafazakâr sınırı geçmek, fiyatın kadroyu kesin içerdiğini kanıtlamaz.

| Pazar | Maç | Log-loss farkı |
| --- | ---: | ---: |
| MS (1X2) | 6 | +0.0017 ±0.0198 |
| 2.5 Alt/Üst | 2 | +0.0012 ±0.0095 |
| KG | 2 | -0.0030 ±0.0001 |
| İY (1X2) | 6 | -0.0038 ±0.0115 |

### Erken fiyatla kadro deneyi

21 maç önü eşleştirme; 5 doğrulanmış sonuç. Aynı erken fiyatla kadrolu/kadrosuz tahmin; en güncel tahminle kıyas değildir. Yalnız yeni zaman damgalı kayıtlar. Ana tahmin ve seçimler değiştirilmez.

| Pazar | Maç | Log-loss farkı |
| --- | ---: | ---: |
| MS (1X2) | 5 | -0.0057 ±0.0262 |
| 2.5 Alt/Üst | 5 | -0.0003 ±0.0185 |
| KG | 5 | -0.0005 ±0.0108 |
| İY (1X2) | 5 | -0.0015 ±0.0225 |
