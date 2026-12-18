# İleriye dönük kayıt: tüm dönem

Maçlar başlamadan önce kaydedilen tahminlerin gerçek sonuçlarla karşılaştırması. Kaynak: `data/ileri_kayit/`, üreten: `scripts/ileri_kayit.py` (`ileri-kayit` iş akışı). Haftalık dosyalar: `haftalik/`. Aynı anda kaydedilen oran kıyası: [PIYASA.md](PIYASA.md). Pazar pazar kör test: [KOR_PAZAR.md](KOR_PAZAR.md). Yarı pazarlarında Nesine oranının kapanışa göre değeri: [YARI_KAPANIS.md](YARI_KAPANIS.md).

**Maç önü veri kanıtı:** ESPN ilk 11 222 maç (mevki bilgisi kullanılabilir 172 maç); Premier League FPL durum bilgisi 9 maç. Ham gözlemler `mac_onu.jsonl` dosyalarında; tahmin başarısı sayımına dahil değil.

Pro Motoru maç öncesi 1X2 kaydı: 175. Aynı karar penceresinde sonuçlanan ortak maç: 68. Ortak maçlarda log-loss (Pro / Kapanış): 0.9143 / 0.9269. Eşli fark: örneklem küçük (en az 500 eşli maç gerekir): üstünlük iddiası yok.

**Pro ek lig deneyi:** 4 zaman damgalı kayıt (ARG: 1, USA: 3). Yalnız önceki skorlar; ana performansa ve seçimlere dahil değildir. Ham kayıt: `pro_golge.jsonl`.

[Günlük karneler](gunluk/) · [Haftalık karneler](haftalik/) · [Aylık karneler](aylik/) · [Motor ve oran paneli](PANEL.md)

Kayıtlı maç: 944, sonucu doğrulanan: 789, sonuç bekleyen ya da doğrulanamayan: 155. Seçim: 841.
LiveScore üzerinden doğrulanan sonuç: 384.
Nesine sonuç akışından (ev bilgisayarı, maç koduyla) doğrulanan sonuç: 37.
İki kaynak bağlantısıyla elle doğrulanan sonuç: 28.
İlk yarı skoru doğrulanan: 775/789 (İY, İY/MS ve yarı seçimleri yalnız bunlarda sonuçlanır).
Çalışma: 216; Nesine erişilemeyen: 0; ESPN günü okunamayan: 0.
Son sonuç turu (2026-12-18T19:20:02+00:00): 83 arandı, 3 eklendi; 80 bitmiş ESPN maçına eşleşmedi, 1 skor teyidi yok, 0 özet erişim hatası.
Son tur saatine göre açık kayıtlar: 48 başlamamış, 27 ilk 90 dakikada, 80 arama penceresinde ama doğrulanmamış, 0 arama penceresinden eski.

## Pazar bazında isabet ve kalibrasyon

İlk kayıtlar kullanılır. Yarı Motoru, Kapanış Motoru’nun skor dağılımını kullanır. Son iki sütun yalnızca her iki tarafta da fiyat veya tahmin bulunan aynı maçları karşılaştırır. Brier ve log-loss için düşük değer daha iyidir. Taban: hep en sık sonucu söyleyen tahminin isabeti; nadir pazarlarda (5.5/6.5 Üst gibi) isabet bu tabandan ibaret olabilir. Beceri: dönemin gerçek frekanslarını sabit tahmin etmeye göre Brier beceri skoru (0 = tabandan iyi değil, pozitif = daha iyi).

| Motor | Pazar | Maç | İsabet | Taban | Beceri | Brier | Log-loss | Ortak maç | Ortak log-loss (motor / piyasa) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Kapanış | MS (1X2) | 789 | %54.5 ±3.5 | %44.0 | +0.134 | 0.562 | 0.944 | 775 | 0.943 / 0.938 |
| Kapanış | 1.5 Alt/Üst | 619 | %76.7 ±3.3 | %76.7 | +0.025 | 0.348 | 0.531 | - | - |
| Kapanış | 2.5 Alt/Üst | 619 | %59.1 ±3.9 | %53.5 | +0.057 | 0.469 | 0.661 | 529 | 0.659 / 0.660 |
| Kapanış | 3.5 Alt/Üst | 619 | %68.2 ±3.7 | %66.2 | +0.057 | 0.422 | 0.612 | - | - |
| Kapanış | KG | 619 | %55.6 ±3.9 | %53.6 | +0.012 | 0.491 | 0.684 | - | - |
| Kapanış | Ev 1.5 Üst | 619 | %67.0 ±3.7 | %57.0 | +0.134 | 0.424 | 0.613 | - | - |
| Kapanış | Dep 1.5 Üst | 619 | %68.0 ±3.7 | %64.0 | +0.102 | 0.414 | 0.601 | - | - |
| Yarı | İY (1X2) | 775 | %45.8 ±3.5 | %37.4 | +0.061 | 0.620 | 1.023 | - | - |
| Yarı | 2Y (1X2) | 563 | %49.7 ±4.1 | %38.9 | +0.090 | 0.601 | 1.001 | - | - |
| Yarı | İY/MS | 775 | %34.5 ±3.3 | %27.5 | +0.059 | 0.786 | 1.831 | - | - |
| Yarı | İY 1.5 Üst | 607 | %65.9 ±3.8 | %65.4 | +0.022 | 0.443 | 0.634 | - | - |
| Yarı | 2Y 1.5 Üst | 607 | %55.5 ±4.0 | %53.4 | +0.012 | 0.492 | 0.685 | - | - |
| Yarı | İki Yarıda KG | 607 | %94.4 ±1.8 | %94.4 | +0.005 | 0.105 | 0.213 | - | - |
| Yarı | 5.5 Alt/Üst | 535 | %92.5 ±2.2 | %92.5 | +0.062 | 0.130 | 0.240 | - | - |
| Yarı | 6.5 Alt/Üst | 535 | %98.1 ±1.1 | %98.1 | +0.028 | 0.036 | 0.087 | - | - |
| Yarı | İY 0.5 Üst | 12 | %83.3 ±21.1 | %83.3 | -0.240 | 0.344 | 0.533 | - | - |
| Yarı | İY KG | 12 | %91.7 ±15.6 | %91.7 | -0.265 | 0.193 | 0.361 | - | - |
| Yarı | 2Y KG | 12 | %58.3 ±27.9 | %58.3 | -0.094 | 0.532 | 0.738 | - | - |
| Yarı | İki Yarıda 1.5 Üst | 12 | %83.3 ±21.1 | %83.3 | -0.022 | 0.284 | 0.483 | - | - |
| Yarı | Gol aralığı | 12 | %33.3 ±26.7 | %33.3 | -0.048 | 0.699 | 1.220 | - | - |
| Yarı | İY skoru | 523 | %28.5 ±3.9 | %27.2 | +0.020 | 0.814 | 1.964 | - | - |
| Yarı | 2Y skoru | 523 | %22.0 ±3.5 | %22.8 | +0.007 | 0.868 | 2.256 | - | - |

Kalibrasyon tablolarında gerçekleşenin yanındaki aralık 95% Wilson aralığıdır; tahmin bu aralığın dışındaysa bant "dışında" diye işaretlenir (ortalama sapma düşük olasılık bantlarındaki hatayı gizleyebilir).

### Kalibrasyon: MS (her seçim ayrı) (ortalama sapma %1.0)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 118 | %6.6 | %0.8 (%0.1-4.6) | dışında |
| %10-20 | 345 | %16.0 | %16.5 (%13.0-20.8) | aralıkta |
| %20-30 | 853 | %25.1 | %24.9 (%22.1-27.9) | aralıkta |
| %30-40 | 383 | %34.4 | %34.2 (%29.6-39.1) | aralıkta |
| %40-50 | 255 | %45.0 | %47.1 (%41.0-53.2) | aralıkta |
| %50-60 | 185 | %54.8 | %55.7 (%48.5-62.6) | aralıkta |
| %60-70 | 113 | %64.4 | %63.7 (%54.5-72.0) | aralıkta |
| %70-80 | 71 | %74.8 | %73.2 (%61.9-82.1) | aralıkta |
| %80-90 | 38 | %85.2 | %92.1 (%79.2-97.3) | aralıkta |
| %90-100 | 6 | %92.8 | %100.0 (%61.0-100.0) | aralıkta |

### Kalibrasyon: 2.5 Üst (ortalama sapma %2.4)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %20-30 | 5 | %29.1 | %0.0 (%0.0-43.4) | aralıkta |
| %30-40 | 37 | %36.1 | %37.8 (%24.1-53.9) | aralıkta |
| %40-50 | 135 | %46.2 | %42.2 (%34.2-50.7) | aralıkta |
| %50-60 | 253 | %54.7 | %52.2 (%46.0-58.3) | aralıkta |
| %60-70 | 131 | %64.3 | %64.1 (%55.6-71.8) | aralıkta |
| %70-80 | 49 | %74.1 | %73.5 (%59.7-83.8) | aralıkta |
| %80-90 | 9 | %82.5 | %88.9 (%56.5-98.0) | aralıkta |

### Kalibrasyon: KG Var (ortalama sapma %1.8)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %30-40 | 21 | %37.9 | %47.6 (%28.3-67.6) | aralıkta |
| %40-50 | 115 | %46.1 | %45.2 (%36.4-54.3) | aralıkta |
| %50-60 | 355 | %55.1 | %53.5 (%48.3-58.6) | aralıkta |
| %60-70 | 114 | %63.2 | %61.4 (%52.2-69.8) | aralıkta |
| %70-80 | 14 | %73.4 | %71.4 (%45.4-88.3) | aralıkta |

### Kalibrasyon: İY/MS (her seçim ayrı) (ortalama sapma %0.2)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 3983 | %4.4 | %4.3 (%3.8-5.0) | aralıkta |
| %10-20 | 2071 | %14.7 | %14.6 (%13.2-16.2) | aralıkta |
| %20-30 | 507 | %23.9 | %23.7 (%20.2-27.6) | aralıkta |
| %30-40 | 227 | %34.5 | %35.2 (%29.3-41.7) | aralıkta |
| %40-50 | 103 | %44.2 | %44.7 (%35.4-54.3) | aralıkta |
| %50-60 | 51 | %54.1 | %58.8 (%45.2-71.2) | aralıkta |
| %60-70 | 29 | %64.1 | %72.4 (%54.3-85.3) | aralıkta |
| %70-80 | 4 | %73.3 | %50.0 (%15.0-85.0) | aralıkta |

### Kalibrasyon: İki Yarıda KG Var (ortalama sapma %0.5)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 562 | %5.6 | %5.3 (%3.8-7.5) | aralıkta |
| %10-20 | 45 | %12.2 | %8.9 (%3.5-20.7) | aralıkta |

### Kalibrasyon: 5.5 Üst (ortalama sapma %1.6)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 409 | %5.7 | %4.4 (%2.8-6.8) | aralıkta |
| %10-20 | 105 | %13.4 | %15.2 (%9.6-23.3) | aralıkta |
| %20-30 | 19 | %23.1 | %26.3 (%11.8-48.8) | aralıkta |
| %30-40 | 2 | %32.5 | %50.0 (%9.5-90.5) | aralıkta |

## Seçimler: CLV ve sanal kâr/zarar (sabit 1 birim)

CLV: alınan oran × kapanış adil olasılığı − 1 (pozitif = kapanıştan iyi fiyat alındı). Uzun vadede kârı en iyi öngören ölçü budur; kâr/zarar çok daha gürültülüdür.

| Tür | Seçim | Sonuçlanan | Tutan | Ort. oran | Kâr (birim) | ROI | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 4 | 4 | 1 | 3.54 | -1.95 | −%48.8 ±100.4 | −%26.80 ±5.28 (n 2) |
| Maç başına en olası seçenek (bilgi, oynanmaz) | 831 | 751 | 366 | 1.74 | -176.65 | −%23.5 ±6.1 | −%18.09 ±0.45 (n 737) |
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

Geç veya zamanı doğrulanamayan 19 maç ölçüm dışında. Maç öncesi ilk 11 kaydı olan maç: 240; eksik etkisi uygulanan (fiyat ilk 11'den önce alınmış ve düzenli oyuncu eksiği var): 6. Fark: güncel tahminin log-loss'u − ilk tahminin (negatif = güncelleme iyileştirdi). Üreten: `scripts/ilk11_guncelle.py`.

- 221: kadro öncesi olduğu doğrulanmayan fiyat.
- 13: takım geçmişi yetersiz (en az 5 önceki ilk 11 gerekli).

75 dakikalık muhafazakâr sınırı geçmek, fiyatın kadroyu kesin içerdiğini kanıtlamaz.

| Pazar | Maç | Log-loss farkı |
| --- | ---: | ---: |
| MS (1X2) | 6 | +0.0017 ±0.0198 |
| 2.5 Alt/Üst | 2 | +0.0012 ±0.0095 |
| KG | 2 | -0.0030 ±0.0001 |
| İY (1X2) | 6 | -0.0038 ±0.0115 |

### Erken fiyatla kadro deneyi

27 maç önü eşleştirme; 6 doğrulanmış sonuç. Aynı erken fiyatla kadrolu/kadrosuz tahmin; en güncel tahminle kıyas değildir. Yalnız yeni zaman damgalı kayıtlar. Ana tahmin ve seçimler değiştirilmez.

| Pazar | Maç | Log-loss farkı |
| --- | ---: | ---: |
| MS (1X2) | 6 | -0.0060 ±0.0214 |
| 2.5 Alt/Üst | 6 | +0.0018 ±0.0157 |
| KG | 6 | +0.0024 ±0.0105 |
| İY (1X2) | 6 | -0.0010 ±0.0184 |
