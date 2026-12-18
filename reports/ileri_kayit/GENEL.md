# İleriye dönük kayıt: tüm dönem

Maçlar başlamadan önce kaydedilen tahminlerin gerçek sonuçlarla karşılaştırması. Kaynak: `data/ileri_kayit/`, üreten: `scripts/ileri_kayit.py` (`ileri-kayit` iş akışı). Haftalık dosyalar: `haftalik/`. Aynı anda kaydedilen oran kıyası: [PIYASA.md](PIYASA.md). Pazar pazar kör test: [KOR_PAZAR.md](KOR_PAZAR.md). Yarı pazarlarında Nesine oranının kapanışa göre değeri: [YARI_KAPANIS.md](YARI_KAPANIS.md).

**Maç önü veri kanıtı:** ESPN ilk 11 223 maç (mevki bilgisi kullanılabilir 173 maç); Premier League FPL durum bilgisi 9 maç. Ham gözlemler `mac_onu.jsonl` dosyalarında; tahmin başarısı sayımına dahil değil.

Pro Motoru maç öncesi 1X2 kaydı: 175. Aynı karar penceresinde sonuçlanan ortak maç: 69. Ortak maçlarda log-loss (Pro / Kapanış): 0.9135 / 0.9247. Eşli fark: örneklem küçük (en az 500 eşli maç gerekir): üstünlük iddiası yok.

**Pro ek lig deneyi:** 4 zaman damgalı kayıt (ARG: 1, USA: 3). Yalnız önceki skorlar; ana performansa ve seçimlere dahil değildir. Ham kayıt: `pro_golge.jsonl`.

[Günlük karneler](gunluk/) · [Haftalık karneler](haftalik/) · [Aylık karneler](aylik/) · [Motor ve oran paneli](PANEL.md)

Kayıtlı maç: 944, sonucu doğrulanan: 791, sonuç bekleyen ya da doğrulanamayan: 153. Seçim: 841.
LiveScore üzerinden doğrulanan sonuç: 384.
Nesine sonuç akışından (ev bilgisayarı, maç koduyla) doğrulanan sonuç: 37.
İki kaynak bağlantısıyla elle doğrulanan sonuç: 28.
İlk yarı skoru doğrulanan: 777/791 (İY, İY/MS ve yarı seçimleri yalnız bunlarda sonuçlanır).
Çalışma: 217; Nesine erişilemeyen: 0; ESPN günü okunamayan: 0.
Son sonuç turu (2026-12-18T19:22:09+00:00): 80 arandı, 2 eklendi; 77 bitmiş ESPN maçına eşleşmedi, 1 skor teyidi yok, 0 özet erişim hatası.
Son tur saatine göre açık kayıtlar: 48 başlamamış, 27 ilk 90 dakikada, 78 arama penceresinde ama doğrulanmamış, 0 arama penceresinden eski.

## Pazar bazında isabet ve kalibrasyon

İlk kayıtlar kullanılır. Yarı Motoru, Kapanış Motoru’nun skor dağılımını kullanır. Son iki sütun yalnızca her iki tarafta da fiyat veya tahmin bulunan aynı maçları karşılaştırır. Brier ve log-loss için düşük değer daha iyidir. Taban: hep en sık sonucu söyleyen tahminin isabeti; nadir pazarlarda (5.5/6.5 Üst gibi) isabet bu tabandan ibaret olabilir. Beceri: dönemin gerçek frekanslarını sabit tahmin etmeye göre Brier beceri skoru (0 = tabandan iyi değil, pozitif = daha iyi).

| Motor | Pazar | Maç | İsabet | Taban | Beceri | Brier | Log-loss | Ortak maç | Ortak log-loss (motor / piyasa) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Kapanış | MS (1X2) | 791 | %54.5 ±3.5 | %43.9 | +0.134 | 0.562 | 0.945 | 777 | 0.943 / 0.938 |
| Kapanış | 1.5 Alt/Üst | 621 | %76.8 ±3.3 | %76.8 | +0.025 | 0.347 | 0.530 | - | - |
| Kapanış | 2.5 Alt/Üst | 621 | %59.3 ±3.9 | %53.5 | +0.058 | 0.469 | 0.660 | 531 | 0.659 / 0.659 |
| Kapanış | 3.5 Alt/Üst | 621 | %68.3 ±3.7 | %66.2 | +0.058 | 0.422 | 0.612 | - | - |
| Kapanış | KG | 621 | %55.7 ±3.9 | %53.8 | +0.013 | 0.491 | 0.684 | - | - |
| Kapanış | Ev 1.5 Üst | 621 | %67.1 ±3.7 | %57.0 | +0.135 | 0.424 | 0.613 | - | - |
| Kapanış | Dep 1.5 Üst | 621 | %68.1 ±3.7 | %63.9 | +0.104 | 0.413 | 0.601 | - | - |
| Yarı | İY (1X2) | 777 | %45.8 ±3.5 | %37.3 | +0.061 | 0.620 | 1.024 | - | - |
| Yarı | 2Y (1X2) | 565 | %49.7 ±4.1 | %38.8 | +0.091 | 0.601 | 1.001 | - | - |
| Yarı | İY/MS | 777 | %34.5 ±3.3 | %27.4 | +0.059 | 0.786 | 1.831 | - | - |
| Yarı | İY 1.5 Üst | 609 | %65.8 ±3.8 | %65.4 | +0.023 | 0.442 | 0.634 | - | - |
| Yarı | 2Y 1.5 Üst | 609 | %55.7 ±3.9 | %53.4 | +0.013 | 0.491 | 0.684 | - | - |
| Yarı | İki Yarıda KG | 609 | %94.4 ±1.8 | %94.4 | +0.005 | 0.105 | 0.213 | - | - |
| Yarı | 5.5 Alt/Üst | 537 | %92.4 ±2.2 | %92.4 | +0.065 | 0.132 | 0.243 | - | - |
| Yarı | 6.5 Alt/Üst | 537 | %98.0 ±1.2 | %98.0 | +0.036 | 0.039 | 0.091 | - | - |
| Yarı | İY 0.5 Üst | 14 | %85.7 ±18.3 | %85.7 | -0.283 | 0.314 | 0.499 | - | - |
| Yarı | İY KG | 14 | %92.9 ±13.5 | %92.9 | -0.393 | 0.185 | 0.351 | - | - |
| Yarı | 2Y KG | 14 | %57.1 ±25.9 | %57.1 | -0.052 | 0.515 | 0.718 | - | - |
| Yarı | İki Yarıda 1.5 Üst | 14 | %78.6 ±21.5 | %78.6 | +0.069 | 0.314 | 0.508 | - | - |
| Yarı | Gol aralığı | 14 | %35.7 ±25.1 | %35.7 | +0.012 | 0.696 | 1.226 | - | - |
| Yarı | İY skoru | 525 | %28.4 ±3.9 | %27.0 | +0.020 | 0.814 | 1.964 | - | - |
| Yarı | 2Y skoru | 525 | %21.9 ±3.5 | %22.7 | +0.008 | 0.868 | 2.257 | - | - |

Kalibrasyon tablolarında gerçekleşenin yanındaki aralık 95% Wilson aralığıdır; tahmin bu aralığın dışındaysa bant "dışında" diye işaretlenir (ortalama sapma düşük olasılık bantlarındaki hatayı gizleyebilir).

### Kalibrasyon: MS (her seçim ayrı) (ortalama sapma %1.0)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 118 | %6.6 | %0.8 (%0.1-4.6) | dışında |
| %10-20 | 345 | %16.0 | %16.5 (%13.0-20.8) | aralıkta |
| %20-30 | 855 | %25.1 | %24.9 (%22.1-27.9) | aralıkta |
| %30-40 | 386 | %34.4 | %33.9 (%29.4-38.8) | aralıkta |
| %40-50 | 256 | %45.0 | %47.3 (%41.2-53.4) | aralıkta |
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
| %40-50 | 136 | %46.2 | %41.9 (%34.0-50.3) | aralıkta |
| %50-60 | 253 | %54.7 | %52.2 (%46.0-58.3) | aralıkta |
| %60-70 | 131 | %64.3 | %64.1 (%55.6-71.8) | aralıkta |
| %70-80 | 50 | %74.0 | %74.0 (%60.4-84.1) | aralıkta |
| %80-90 | 9 | %82.5 | %88.9 (%56.5-98.0) | aralıkta |

### Kalibrasyon: KG Var (ortalama sapma %1.7)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %30-40 | 21 | %37.9 | %47.6 (%28.3-67.6) | aralıkta |
| %40-50 | 115 | %46.1 | %45.2 (%36.4-54.3) | aralıkta |
| %50-60 | 356 | %55.1 | %53.7 (%48.5-58.8) | aralıkta |
| %60-70 | 114 | %63.2 | %61.4 (%52.2-69.8) | aralıkta |
| %70-80 | 15 | %73.2 | %73.3 (%48.0-89.1) | aralıkta |

### Kalibrasyon: İY/MS (her seçim ayrı) (ortalama sapma %0.2)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 3992 | %4.4 | %4.4 (%3.8-5.0) | aralıkta |
| %10-20 | 2078 | %14.7 | %14.6 (%13.1-16.2) | aralıkta |
| %20-30 | 509 | %23.9 | %23.8 (%20.3-27.7) | aralıkta |
| %30-40 | 227 | %34.5 | %35.2 (%29.3-41.7) | aralıkta |
| %40-50 | 103 | %44.2 | %44.7 (%35.4-54.3) | aralıkta |
| %50-60 | 51 | %54.1 | %58.8 (%45.2-71.2) | aralıkta |
| %60-70 | 29 | %64.1 | %72.4 (%54.3-85.3) | aralıkta |
| %70-80 | 4 | %73.3 | %50.0 (%15.0-85.0) | aralıkta |

### Kalibrasyon: İki Yarıda KG Var (ortalama sapma %0.5)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 563 | %5.6 | %5.3 (%3.8-7.5) | aralıkta |
| %10-20 | 46 | %12.2 | %8.7 (%3.4-20.3) | aralıkta |

### Kalibrasyon: 5.5 Üst (ortalama sapma %1.7)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 410 | %5.7 | %4.4 (%2.8-6.8) | aralıkta |
| %10-20 | 106 | %13.4 | %16.0 (%10.3-24.2) | aralıkta |
| %20-30 | 19 | %23.1 | %26.3 (%11.8-48.8) | aralıkta |
| %30-40 | 2 | %32.5 | %50.0 (%9.5-90.5) | aralıkta |

## Seçimler: CLV ve sanal kâr/zarar (sabit 1 birim)

CLV: alınan oran × kapanış adil olasılığı − 1 (pozitif = kapanıştan iyi fiyat alındı). Uzun vadede kârı en iyi öngören ölçü budur; kâr/zarar çok daha gürültülüdür.

| Tür | Seçim | Sonuçlanan | Tutan | Ort. oran | Kâr (birim) | ROI | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 4 | 4 | 1 | 3.54 | -1.95 | −%48.8 ±100.4 | −%26.80 ±5.28 (n 2) |
| Maç başına en olası seçenek (bilgi, oynanmaz) | 831 | 753 | 368 | 1.74 | -175.96 | −%23.4 ±6.1 | −%18.09 ±0.45 (n 737) |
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

Geç veya zamanı doğrulanamayan 19 maç ölçüm dışında. Maç öncesi ilk 11 kaydı olan maç: 242; eksik etkisi uygulanan (fiyat ilk 11'den önce alınmış ve düzenli oyuncu eksiği var): 6. Fark: güncel tahminin log-loss'u − ilk tahminin (negatif = güncelleme iyileştirdi). Üreten: `scripts/ilk11_guncelle.py`.

- 221: kadro öncesi olduğu doğrulanmayan fiyat.
- 15: takım geçmişi yetersiz (en az 5 önceki ilk 11 gerekli).

75 dakikalık muhafazakâr sınırı geçmek, fiyatın kadroyu kesin içerdiğini kanıtlamaz.

| Pazar | Maç | Log-loss farkı |
| --- | ---: | ---: |
| MS (1X2) | 6 | +0.0017 ±0.0198 |
| 2.5 Alt/Üst | 2 | +0.0012 ±0.0095 |
| KG | 2 | -0.0030 ±0.0001 |
| İY (1X2) | 6 | -0.0038 ±0.0115 |

### Erken fiyatla kadro deneyi

27 maç önü eşleştirme; 7 doğrulanmış sonuç. Aynı erken fiyatla kadrolu/kadrosuz tahmin; en güncel tahminle kıyas değildir. Yalnız yeni zaman damgalı kayıtlar. Ana tahmin ve seçimler değiştirilmez.

| Pazar | Maç | Log-loss farkı |
| --- | ---: | ---: |
| MS (1X2) | 7 | -0.0085 ±0.0187 |
| 2.5 Alt/Üst | 7 | +0.0011 ±0.0133 |
| KG | 7 | +0.0021 ±0.0089 |
| İY (1X2) | 7 | -0.0035 ±0.0163 |
