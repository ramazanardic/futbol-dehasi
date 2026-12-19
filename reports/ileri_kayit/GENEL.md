# İleriye dönük kayıt: tüm dönem

Maçlar başlamadan önce kaydedilen tahminlerin gerçek sonuçlarla karşılaştırması. Kaynak: `data/ileri_kayit/`, üreten: `scripts/ileri_kayit.py` (`ileri-kayit` iş akışı). Haftalık dosyalar: `haftalik/`. Aynı anda kaydedilen oran kıyası: [PIYASA.md](PIYASA.md). Pazar pazar kör test: [KOR_PAZAR.md](KOR_PAZAR.md). Yarı pazarlarında Nesine oranının kapanışa göre değeri: [YARI_KAPANIS.md](YARI_KAPANIS.md).

**Maç önü veri kanıtı:** ESPN ilk 11 315 maç (mevki bilgisi kullanılabilir 250 maç); Premier League FPL durum bilgisi 13 maç. Ham gözlemler `mac_onu.jsonl` dosyalarında; tahmin başarısı sayımına dahil değil.

Pro Motoru maç öncesi 1X2 kaydı: 234. Aynı karar penceresinde sonuçlanan ortak maç: 84. Ortak maçlarda log-loss (Pro / Kapanış): 0.9196 / 0.9274. Eşli fark: örneklem küçük (en az 500 eşli maç gerekir): üstünlük iddiası yok.

**Pro ek lig deneyi:** 4 zaman damgalı kayıt (ARG: 1, USA: 3). Yalnız önceki skorlar; ana performansa ve seçimlere dahil değildir. Ham kayıt: `pro_golge.jsonl`.

[Günlük karneler](gunluk/) · [Haftalık karneler](haftalik/) · [Aylık karneler](aylik/) · [Motor ve oran paneli](PANEL.md)

Kayıtlı maç: 1187, sonucu doğrulanan: 876, sonuç bekleyen ya da doğrulanamayan: 311. Seçim: 1074.
LiveScore üzerinden doğrulanan sonuç: 408.
Nesine sonuç akışından (ev bilgisayarı, maç koduyla) doğrulanan sonuç: 37.
İki kaynak bağlantısıyla elle doğrulanan sonuç: 28.
İlk yarı skoru doğrulanan: 862/876 (İY, İY/MS ve yarı seçimleri yalnız bunlarda sonuçlanır).
Çalışma: 247; Nesine erişilemeyen: 0; ESPN günü okunamayan: 0.
Son sonuç turu (2026-12-19T15:08:19+00:00): 148 arandı, 11 eklendi; 140 bitmiş ESPN maçına eşleşmedi, 4 skor teyidi yok, 0 özet erişim hatası.
Son tur saatine göre açık kayıtlar: 73 başlamamış, 101 ilk 90 dakikada, 137 arama penceresinde ama doğrulanmamış, 0 arama penceresinden eski.

## Pazar bazında isabet ve kalibrasyon

İlk kayıtlar kullanılır. Yarı Motoru, Kapanış Motoru’nun skor dağılımını kullanır. Son iki sütun yalnızca her iki tarafta da fiyat veya tahmin bulunan aynı maçları karşılaştırır. Brier ve log-loss için düşük değer daha iyidir. Taban: hep en sık sonucu söyleyen tahminin isabeti; nadir pazarlarda (5.5/6.5 Üst gibi) isabet bu tabandan ibaret olabilir. Beceri: dönemin gerçek frekanslarını sabit tahmin etmeye göre Brier beceri skoru (0 = tabandan iyi değil, pozitif = daha iyi).

| Motor | Pazar | Maç | İsabet | Taban | Beceri | Brier | Log-loss | Ortak maç | Ortak log-loss (motor / piyasa) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Kapanış | MS (1X2) | 876 | %54.3 ±3.3 | %43.5 | +0.129 | 0.567 | 0.951 | 862 | 0.950 / 0.944 |
| Kapanış | 1.5 Alt/Üst | 690 | %77.4 ±3.1 | %77.4 | +0.024 | 0.342 | 0.523 | - | - |
| Kapanış | 2.5 Alt/Üst | 690 | %58.7 ±3.7 | %53.8 | +0.050 | 0.472 | 0.664 | 600 | 0.663 / 0.663 |
| Kapanış | 3.5 Alt/Üst | 690 | %67.2 ±3.5 | %65.8 | +0.050 | 0.427 | 0.618 | - | - |
| Kapanış | KG | 690 | %56.2 ±3.7 | %54.8 | +0.012 | 0.489 | 0.682 | - | - |
| Kapanış | Ev 1.5 Üst | 690 | %65.9 ±3.5 | %57.2 | +0.119 | 0.431 | 0.620 | - | - |
| Kapanış | Dep 1.5 Üst | 690 | %67.8 ±3.5 | %63.6 | +0.103 | 0.415 | 0.602 | - | - |
| Yarı | İY (1X2) | 862 | %46.5 ±3.3 | %37.5 | +0.066 | 0.617 | 1.020 | - | - |
| Yarı | 2Y (1X2) | 650 | %47.4 ±3.8 | %38.2 | +0.077 | 0.611 | 1.014 | - | - |
| Yarı | İY/MS | 862 | %35.0 ±3.2 | %27.0 | +0.060 | 0.785 | 1.827 | - | - |
| Yarı | İY 1.5 Üst | 678 | %63.7 ±3.6 | %63.6 | +0.022 | 0.453 | 0.645 | - | - |
| Yarı | 2Y 1.5 Üst | 678 | %56.3 ±3.7 | %53.8 | +0.014 | 0.490 | 0.683 | - | - |
| Yarı | İki Yarıda KG | 678 | %94.2 ±1.8 | %94.2 | +0.006 | 0.108 | 0.217 | - | - |
| Yarı | 5.5 Alt/Üst | 606 | %91.7 ±2.2 | %91.7 | +0.054 | 0.143 | 0.261 | - | - |
| Yarı | 6.5 Alt/Üst | 606 | %97.2 ±1.3 | %97.2 | +0.029 | 0.053 | 0.118 | - | - |
| Yarı | İY 0.5 Üst | 83 | %80.7 ±8.5 | %80.7 | -0.025 | 0.319 | 0.499 | - | - |
| Yarı | İY KG | 83 | %71.1 ±9.8 | %71.1 | -0.029 | 0.423 | 0.617 | - | - |
| Yarı | 2Y KG | 83 | %69.9 ±9.9 | %69.9 | -0.016 | 0.428 | 0.621 | - | - |
| Yarı | İki Yarıda 1.5 Üst | 83 | %77.1 ±9.0 | %77.1 | +0.036 | 0.340 | 0.521 | - | - |
| Yarı | Gol aralığı | 83 | %42.2 ±10.6 | %43.4 | -0.003 | 0.698 | 1.287 | - | - |
| Yarı | İY skoru | 594 | %27.8 ±3.6 | %26.3 | +0.020 | 0.820 | 1.990 | - | - |
| Yarı | 2Y skoru | 594 | %20.9 ±3.3 | %22.6 | +0.005 | 0.869 | 2.266 | - | - |

Kalibrasyon tablolarında gerçekleşenin yanındaki aralık 95% Wilson aralığıdır; tahmin bu aralığın dışındaysa bant "dışında" diye işaretlenir (ortalama sapma düşük olasılık bantlarındaki hatayı gizleyebilir).

### Kalibrasyon: MS (her seçim ayrı) (ortalama sapma %0.8)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 131 | %6.6 | %2.3 (%0.8-6.5) | dışında |
| %10-20 | 370 | %16.0 | %15.9 (%12.6-20.0) | aralıkta |
| %20-30 | 961 | %25.1 | %25.5 (%22.8-28.3) | aralıkta |
| %30-40 | 423 | %34.4 | %33.8 (%29.5-38.4) | aralıkta |
| %40-50 | 290 | %45.0 | %46.6 (%40.9-52.3) | aralıkta |
| %50-60 | 205 | %54.7 | %54.6 (%47.8-61.3) | aralıkta |
| %60-70 | 123 | %64.4 | %63.4 (%54.6-71.4) | aralıkta |
| %70-80 | 77 | %74.9 | %74.0 (%63.3-82.5) | aralıkta |
| %80-90 | 40 | %85.2 | %92.5 (%80.1-97.4) | aralıkta |
| %90-100 | 8 | %92.7 | %87.5 (%52.9-97.8) | aralıkta |

### Kalibrasyon: 2.5 Üst (ortalama sapma %2.7)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %20-30 | 5 | %29.1 | %0.0 (%0.0-43.4) | aralıkta |
| %30-40 | 39 | %36.2 | %38.5 (%24.9-54.1) | aralıkta |
| %40-50 | 148 | %46.2 | %43.2 (%35.5-51.3) | aralıkta |
| %50-60 | 285 | %54.8 | %51.6 (%45.8-57.3) | aralıkta |
| %60-70 | 149 | %64.2 | %65.1 (%57.2-72.3) | aralıkta |
| %70-80 | 55 | %73.9 | %72.7 (%59.8-82.7) | aralıkta |
| %80-90 | 9 | %82.5 | %88.9 (%56.5-98.0) | aralıkta |

### Kalibrasyon: KG Var (ortalama sapma %1.1)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %30-40 | 21 | %37.9 | %47.6 (%28.3-67.6) | aralıkta |
| %40-50 | 123 | %46.1 | %46.3 (%37.8-55.1) | aralıkta |
| %50-60 | 392 | %55.1 | %54.6 (%49.6-59.5) | aralıkta |
| %60-70 | 137 | %63.3 | %61.3 (%53.0-69.1) | aralıkta |
| %70-80 | 17 | %72.9 | %76.5 (%52.7-90.4) | aralıkta |

### Kalibrasyon: İY/MS (her seçim ayrı) (ortalama sapma %0.2)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 4418 | %4.4 | %4.3 (%3.8-5.0) | aralıkta |
| %10-20 | 2316 | %14.7 | %14.6 (%13.2-16.0) | aralıkta |
| %20-30 | 567 | %23.9 | %23.8 (%20.5-27.5) | aralıkta |
| %30-40 | 250 | %34.3 | %34.4 (%28.8-40.5) | aralıkta |
| %40-50 | 115 | %44.0 | %46.1 (%37.3-55.2) | aralıkta |
| %50-60 | 55 | %54.0 | %60.0 (%46.8-71.9) | aralıkta |
| %60-70 | 31 | %64.1 | %74.2 (%56.8-86.3) | aralıkta |
| %70-80 | 6 | %73.9 | %50.0 (%18.8-81.2) | aralıkta |

### Kalibrasyon: İki Yarıda KG Var (ortalama sapma %0.4)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 623 | %5.7 | %5.6 (%4.1-7.7) | aralıkta |
| %10-20 | 55 | %12.1 | %7.3 (%2.9-17.3) | aralıkta |

### Kalibrasyon: 5.5 Üst (ortalama sapma %1.2)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 463 | %5.8 | %5.2 (%3.5-7.6) | aralıkta |
| %10-20 | 121 | %13.4 | %16.5 (%11.0-24.2) | aralıkta |
| %20-30 | 20 | %23.0 | %25.0 (%11.2-46.9) | aralıkta |
| %30-40 | 2 | %32.5 | %50.0 (%9.5-90.5) | aralıkta |

## Seçimler: CLV ve sanal kâr/zarar (sabit 1 birim)

CLV: alınan oran × kapanış adil olasılığı − 1 (pozitif = kapanıştan iyi fiyat alındı). Uzun vadede kârı en iyi öngören ölçü budur; kâr/zarar çok daha gürültülüdür.

| Tür | Seçim | Sonuçlanan | Tutan | Ort. oran | Kâr (birim) | ROI | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 4 | 4 | 1 | 3.54 | -1.95 | −%48.8 ±100.4 | −%26.80 ±5.28 (n 2) |
| Düşük eşikli ayrı liste (EV ≥ -%8; değer değil, beklenen getiri eksi) | 12 | 5 | 1 | 7.86 | -2.05 | −%41.0 ±115.6 | −%23.87 ±9.97 (n 8) |
| Maç başına en olası seçenek (bilgi, oynanmaz) | 1052 | 834 | 417 | 1.71 | -187.12 | −%22.4 ±5.7 | −%17.99 ±0.37 (n 955) |
| Motor değerli seçimi (kayıt anındaki eşik) | 4 | 4 | 1 | 3.54 | -1.95 | −%48.8 ±100.4 | −%26.80 ±5.28 (n 2) |
| Anlık Nesine gecikme uyarısı (taze borsa fiyatına göre ≥ %4) | 1 | 1 | 0 | 2.55 | -1.00 | −%100.0 ±0.0 | - (n 0) |
| Yarı Motoru değerli seçimi (İY, İY/MS; kayıt anındaki eşik) | 1 | 1 | 0 | 6.55 | -1.00 | −%100.0 ±0.0 | −%21.20 (n 1) |

### 1,80 dahil, 5,00 hariç seçimler

Aynı seçim farklı türlerde yer alabilir. Satırlar toplanmaz. İsabet ve ROI yalnız sonuçlanan seçimleri, CLV ise sonraki fiyatı bulunan seçimleri kapsar. Az sayıda seçimden kalıcı avantaj çıkarılamaz.

| Tür | Sonuçlanan | İsabet | ROI | CLV sayısı | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 3 | %33.3 | −%31.7 | 1 | −%29.50 |
| Düşük eşikli ayrı liste (EV ≥ -%8; değer değil, beklenen getiri eksi) | 2 | %50.0 | +%47.5 | 6 | −%21.53 |
| Maç başına en olası seçenek (bilgi, oynanmaz) | 125 | %28.0 | −%29.4 | 132 | −%20.49 |
| Motor değerli seçimi (kayıt anındaki eşik) | 3 | %33.3 | −%31.7 | 1 | −%29.50 |
| Anlık Nesine gecikme uyarısı (taze borsa fiyatına göre ≥ %4) | 1 | %0.0 | −%100.0 | 0 | - |

> Sonuçlanan seçim 200'den az olan türlerde ROI tamamen şansa açık; ± aralığı sıfırı içeriyorsa kâr da zarar da kanıt değildir.

## İlk 11 güncellemesi

Geç veya zamanı doğrulanamayan 21 maç ölçüm dışında. Maç öncesi ilk 11 kaydı olan maç: 335; eksik etkisi uygulanan (fiyat ilk 11'den önce alınmış ve düzenli oyuncu eksiği var): 6. Fark: güncel tahminin log-loss'u − ilk tahminin (negatif = güncelleme iyileştirdi). Üreten: `scripts/ilk11_guncelle.py`.

- 306: kadro öncesi olduğu doğrulanmayan fiyat.
- 23: takım geçmişi yetersiz (en az 5 önceki ilk 11 gerekli).

75 dakikalık muhafazakâr sınırı geçmek, fiyatın kadroyu kesin içerdiğini kanıtlamaz.

| Pazar | Maç | Log-loss farkı |
| --- | ---: | ---: |
| MS (1X2) | 6 | +0.0017 ±0.0198 |
| 2.5 Alt/Üst | 2 | +0.0012 ±0.0095 |
| KG | 2 | -0.0030 ±0.0001 |
| İY (1X2) | 6 | -0.0038 ±0.0115 |

### Erken fiyatla kadro deneyi

112 maç önü eşleştirme; 59 doğrulanmış sonuç. Aynı erken fiyatla kadrolu/kadrosuz tahmin; en güncel tahminle kıyas değildir. Yalnız yeni zaman damgalı kayıtlar. Ana tahmin ve seçimler değiştirilmez.

| Pazar | Maç | Log-loss farkı |
| --- | ---: | ---: |
| MS (1X2) | 59 | -0.0009 ±0.0062 |
| 2.5 Alt/Üst | 59 | -0.0026 ±0.0062 |
| KG | 59 | -0.0036 ±0.0043 |
| İY (1X2) | 59 | -0.0011 ±0.0052 |
