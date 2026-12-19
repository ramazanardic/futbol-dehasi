# İleriye dönük kayıt: tüm dönem

Maçlar başlamadan önce kaydedilen tahminlerin gerçek sonuçlarla karşılaştırması. Kaynak: `data/ileri_kayit/`, üreten: `scripts/ileri_kayit.py` (`ileri-kayit` iş akışı). Haftalık dosyalar: `haftalik/`. Aynı anda kaydedilen oran kıyası: [PIYASA.md](PIYASA.md). Pazar pazar kör test: [KOR_PAZAR.md](KOR_PAZAR.md). Yarı pazarlarında Nesine oranının kapanışa göre değeri: [YARI_KAPANIS.md](YARI_KAPANIS.md).

**Maç önü veri kanıtı:** ESPN ilk 11 335 maç (mevki bilgisi kullanılabilir 267 maç); Premier League FPL durum bilgisi 14 maç. Ham gözlemler `mac_onu.jsonl` dosyalarında; tahmin başarısı sayımına dahil değil.

Pro Motoru maç öncesi 1X2 kaydı: 234. Aynı karar penceresinde sonuçlanan ortak maç: 109. Ortak maçlarda log-loss (Pro / Kapanış): 0.9298 / 0.9352. Eşli fark: örneklem küçük (en az 500 eşli maç gerekir): üstünlük iddiası yok.

**Pro ek lig deneyi:** 4 zaman damgalı kayıt (ARG: 1, USA: 3). Yalnız önceki skorlar; ana performansa ve seçimlere dahil değildir. Ham kayıt: `pro_golge.jsonl`.

[Günlük karneler](gunluk/) · [Haftalık karneler](haftalik/) · [Aylık karneler](aylik/) · [Motor ve oran paneli](PANEL.md)

Kayıtlı maç: 1189, sonucu doğrulanan: 954, sonuç bekleyen ya da doğrulanamayan: 235. Seçim: 1079.
LiveScore üzerinden doğrulanan sonuç: 440.
Nesine sonuç akışından (ev bilgisayarı, maç koduyla) doğrulanan sonuç: 37.
İki kaynak bağlantısıyla elle doğrulanan sonuç: 28.
İlk yarı skoru doğrulanan: 940/954 (İY, İY/MS ve yarı seçimleri yalnız bunlarda sonuçlanır).
Çalışma: 250; Nesine erişilemeyen: 0; ESPN günü okunamayan: 0.
Son sonuç turu (2026-12-19T17:07:14+00:00): 226 arandı, 61 eklendi; 184 bitmiş ESPN maçına eşleşmedi, 10 skor teyidi yok, 0 özet erişim hatası.
Son tur saatine göre açık kayıtlar: 39 başlamamış, 31 ilk 90 dakikada, 165 arama penceresinde ama doğrulanmamış, 0 arama penceresinden eski.

## Pazar bazında isabet ve kalibrasyon

İlk kayıtlar kullanılır. Yarı Motoru, Kapanış Motoru’nun skor dağılımını kullanır. Son iki sütun yalnızca her iki tarafta da fiyat veya tahmin bulunan aynı maçları karşılaştırır. Brier ve log-loss için düşük değer daha iyidir. Taban: hep en sık sonucu söyleyen tahminin isabeti; nadir pazarlarda (5.5/6.5 Üst gibi) isabet bu tabandan ibaret olabilir. Beceri: dönemin gerçek frekanslarını sabit tahmin etmeye göre Brier beceri skoru (0 = tabandan iyi değil, pozitif = daha iyi).

| Motor | Pazar | Maç | İsabet | Taban | Beceri | Brier | Log-loss | Ortak maç | Ortak log-loss (motor / piyasa) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Kapanış | MS (1X2) | 954 | %54.1 ±3.2 | %43.7 | +0.125 | 0.569 | 0.955 | 940 | 0.954 / 0.948 |
| Kapanış | 1.5 Alt/Üst | 744 | %77.0 ±3.0 | %77.0 | +0.022 | 0.346 | 0.528 | - | - |
| Kapanış | 2.5 Alt/Üst | 744 | %58.5 ±3.5 | %53.1 | +0.048 | 0.474 | 0.666 | 654 | 0.666 / 0.666 |
| Kapanış | 3.5 Alt/Üst | 744 | %67.2 ±3.4 | %65.7 | +0.052 | 0.427 | 0.618 | - | - |
| Kapanış | KG | 744 | %56.2 ±3.6 | %54.8 | +0.014 | 0.489 | 0.682 | - | - |
| Kapanış | Ev 1.5 Üst | 744 | %65.6 ±3.4 | %57.0 | +0.116 | 0.434 | 0.623 | - | - |
| Kapanış | Dep 1.5 Üst | 744 | %68.0 ±3.4 | %64.7 | +0.091 | 0.415 | 0.603 | - | - |
| Yarı | İY (1X2) | 940 | %46.3 ±3.2 | %37.7 | +0.064 | 0.619 | 1.022 | - | - |
| Yarı | 2Y (1X2) | 728 | %47.8 ±3.6 | %39.3 | +0.072 | 0.613 | 1.019 | - | - |
| Yarı | İY/MS | 940 | %34.4 ±3.0 | %26.5 | +0.057 | 0.789 | 1.842 | - | - |
| Yarı | İY 1.5 Üst | 732 | %64.1 ±3.5 | %64.1 | +0.017 | 0.452 | 0.644 | - | - |
| Yarı | 2Y 1.5 Üst | 732 | %56.4 ±3.6 | %54.0 | +0.016 | 0.489 | 0.682 | - | - |
| Yarı | İki Yarıda KG | 732 | %94.5 ±1.6 | %94.5 | +0.004 | 0.103 | 0.209 | - | - |
| Yarı | 5.5 Alt/Üst | 660 | %92.3 ±2.0 | %92.3 | +0.051 | 0.135 | 0.251 | - | - |
| Yarı | 6.5 Alt/Üst | 660 | %97.4 ±1.2 | %97.4 | +0.027 | 0.049 | 0.111 | - | - |
| Yarı | İY 0.5 Üst | 137 | %75.9 ±7.2 | %75.9 | +0.008 | 0.363 | 0.547 | - | - |
| Yarı | İY KG | 137 | %77.4 ±7.0 | %77.4 | -0.005 | 0.352 | 0.537 | - | - |
| Yarı | 2Y KG | 137 | %71.5 ±7.6 | %71.5 | +0.005 | 0.405 | 0.596 | - | - |
| Yarı | İki Yarıda 1.5 Üst | 137 | %78.1 ±6.9 | %78.1 | +0.017 | 0.336 | 0.517 | - | - |
| Yarı | Gol aralığı | 137 | %40.9 ±8.2 | %40.9 | +0.004 | 0.692 | 1.252 | - | - |
| Yarı | İY skoru | 648 | %28.1 ±3.5 | %26.7 | +0.020 | 0.819 | 1.987 | - | - |
| Yarı | 2Y skoru | 648 | %21.3 ±3.2 | %21.9 | +0.005 | 0.869 | 2.270 | - | - |

Kalibrasyon tablolarında gerçekleşenin yanındaki aralık 95% Wilson aralığıdır; tahmin bu aralığın dışındaysa bant "dışında" diye işaretlenir (ortalama sapma düşük olasılık bantlarındaki hatayı gizleyebilir).

### Kalibrasyon: MS (her seçim ayrı) (ortalama sapma %0.6)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 132 | %6.6 | %2.3 (%0.8-6.5) | dışında |
| %10-20 | 399 | %16.1 | %16.0 (%12.8-20.0) | aralıkta |
| %20-30 | 1058 | %25.1 | %25.2 (%22.7-27.9) | aralıkta |
| %30-40 | 466 | %34.4 | %34.1 (%30.0-38.5) | aralıkta |
| %40-50 | 315 | %45.0 | %46.0 (%40.6-51.6) | aralıkta |
| %50-60 | 229 | %54.7 | %55.0 (%48.5-61.3) | aralıkta |
| %60-70 | 136 | %64.4 | %64.7 (%56.4-72.2) | aralıkta |
| %70-80 | 78 | %74.8 | %73.1 (%62.3-81.7) | aralıkta |
| %80-90 | 41 | %85.1 | %92.7 (%80.6-97.5) | aralıkta |
| %90-100 | 8 | %92.7 | %87.5 (%52.9-97.8) | aralıkta |

### Kalibrasyon: 2.5 Üst (ortalama sapma %3.0)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %20-30 | 5 | %29.1 | %0.0 (%0.0-43.4) | aralıkta |
| %30-40 | 40 | %36.3 | %40.0 (%26.3-55.4) | aralıkta |
| %40-50 | 161 | %46.2 | %41.6 (%34.3-49.3) | aralıkta |
| %50-60 | 311 | %54.7 | %51.1 (%45.6-56.6) | aralıkta |
| %60-70 | 161 | %64.1 | %64.0 (%56.3-71.0) | aralıkta |
| %70-80 | 57 | %74.0 | %73.7 (%61.0-83.4) | aralıkta |
| %80-90 | 9 | %82.5 | %88.9 (%56.5-98.0) | aralıkta |

### Kalibrasyon: KG Var (ortalama sapma %1.1)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %30-40 | 21 | %37.9 | %47.6 (%28.3-67.6) | aralıkta |
| %40-50 | 127 | %46.2 | %46.5 (%38.0-55.1) | aralıkta |
| %50-60 | 431 | %55.1 | %54.3 (%49.6-58.9) | aralıkta |
| %60-70 | 148 | %63.3 | %62.2 (%54.1-69.6) | aralıkta |
| %70-80 | 17 | %72.9 | %76.5 (%52.7-90.4) | aralıkta |

### Kalibrasyon: İY/MS (her seçim ayrı) (ortalama sapma %0.2)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 4799 | %4.4 | %4.4 (%3.9-5.0) | aralıkta |
| %10-20 | 2548 | %14.7 | %14.6 (%13.2-16.0) | aralıkta |
| %20-30 | 617 | %23.9 | %23.7 (%20.5-27.2) | aralıkta |
| %30-40 | 277 | %34.3 | %34.3 (%29.0-40.1) | aralıkta |
| %40-50 | 126 | %43.9 | %45.2 (%36.8-53.9) | aralıkta |
| %50-60 | 56 | %54.1 | %58.9 (%45.9-70.8) | aralıkta |
| %60-70 | 31 | %64.1 | %74.2 (%56.8-86.3) | aralıkta |
| %70-80 | 6 | %73.9 | %50.0 (%18.8-81.2) | aralıkta |

### Kalibrasyon: İki Yarıda KG Var (ortalama sapma %0.7)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 675 | %5.7 | %5.3 (%3.9-7.3) | aralıkta |
| %10-20 | 57 | %12.1 | %7.0 (%2.8-16.7) | aralıkta |

### Kalibrasyon: 5.5 Üst (ortalama sapma %1.2)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 508 | %5.8 | %4.9 (%3.4-7.2) | aralıkta |
| %10-20 | 129 | %13.3 | %15.5 (%10.3-22.7) | aralıkta |
| %20-30 | 21 | %23.1 | %23.8 (%10.6-45.1) | aralıkta |
| %30-40 | 2 | %32.5 | %50.0 (%9.5-90.5) | aralıkta |

## Seçimler: CLV ve sanal kâr/zarar (sabit 1 birim)

CLV: alınan oran × kapanış adil olasılığı − 1 (pozitif = kapanıştan iyi fiyat alındı). Uzun vadede kârı en iyi öngören ölçü budur; kâr/zarar çok daha gürültülüdür.

| Tür | Seçim | Sonuçlanan | Tutan | Ort. oran | Kâr (birim) | ROI | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 4 | 4 | 1 | 3.54 | -1.95 | −%48.8 ±100.4 | −%26.80 ±5.28 (n 2) |
| Düşük eşikli ayrı liste (EV ≥ -%8; değer değil, beklenen getiri eksi) | 12 | 6 | 1 | 7.05 | -3.05 | −%50.8 ±96.4 | −%24.34 ±9.51 (n 8) |
| Maç başına en olası seçenek (bilgi, oynanmaz) | 1057 | 923 | 470 | 1.69 | -197.03 | −%21.3 ±5.4 | −%17.98 ±0.37 (n 958) |
| Motor değerli seçimi (kayıt anındaki eşik) | 4 | 4 | 1 | 3.54 | -1.95 | −%48.8 ±100.4 | −%26.80 ±5.28 (n 2) |
| Anlık Nesine gecikme uyarısı (taze borsa fiyatına göre ≥ %4) | 1 | 1 | 0 | 2.55 | -1.00 | −%100.0 ±0.0 | - (n 0) |
| Yarı Motoru değerli seçimi (İY, İY/MS; kayıt anındaki eşik) | 1 | 1 | 0 | 6.55 | -1.00 | −%100.0 ±0.0 | −%21.20 (n 1) |

### 1,80 dahil, 5,00 hariç seçimler

Aynı seçim farklı türlerde yer alabilir. Satırlar toplanmaz. İsabet ve ROI yalnız sonuçlanan seçimleri, CLV ise sonraki fiyatı bulunan seçimleri kapsar. Az sayıda seçimden kalıcı avantaj çıkarılamaz.

| Tür | Sonuçlanan | İsabet | ROI | CLV sayısı | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 3 | %33.3 | −%31.7 | 1 | −%29.50 |
| Düşük eşikli ayrı liste (EV ≥ -%8; değer değil, beklenen getiri eksi) | 3 | %33.3 | −%1.7 | 6 | −%22.31 |
| Maç başına en olası seçenek (bilgi, oynanmaz) | 134 | %29.9 | −%26.5 | 132 | −%20.49 |
| Motor değerli seçimi (kayıt anındaki eşik) | 3 | %33.3 | −%31.7 | 1 | −%29.50 |
| Anlık Nesine gecikme uyarısı (taze borsa fiyatına göre ≥ %4) | 1 | %0.0 | −%100.0 | 0 | - |

> Sonuçlanan seçim 200'den az olan türlerde ROI tamamen şansa açık; ± aralığı sıfırı içeriyorsa kâr da zarar da kanıt değildir.

## İlk 11 güncellemesi

Geç veya zamanı doğrulanamayan 21 maç ölçüm dışında. Maç öncesi ilk 11 kaydı olan maç: 355; eksik etkisi uygulanan (fiyat ilk 11'den önce alınmış ve düzenli oyuncu eksiği var): 6. Fark: güncel tahminin log-loss'u − ilk tahminin (negatif = güncelleme iyileştirdi). Üreten: `scripts/ilk11_guncelle.py`.

- 321: kadro öncesi olduğu doğrulanmayan fiyat.
- 28: takım geçmişi yetersiz (en az 5 önceki ilk 11 gerekli).

75 dakikalık muhafazakâr sınırı geçmek, fiyatın kadroyu kesin içerdiğini kanıtlamaz.

| Pazar | Maç | Log-loss farkı |
| --- | ---: | ---: |
| MS (1X2) | 6 | +0.0017 ±0.0198 |
| 2.5 Alt/Üst | 2 | +0.0012 ±0.0095 |
| KG | 2 | -0.0030 ±0.0001 |
| İY (1X2) | 6 | -0.0038 ±0.0115 |

### Erken fiyatla kadro deneyi

127 maç önü eşleştirme; 100 doğrulanmış sonuç. Aynı erken fiyatla kadrolu/kadrosuz tahmin; en güncel tahminle kıyas değildir. Yalnız yeni zaman damgalı kayıtlar. Ana tahmin ve seçimler değiştirilmez.

| Pazar | Maç | Log-loss farkı |
| --- | ---: | ---: |
| MS (1X2) | 100 | +0.0011 ±0.0048 |
| 2.5 Alt/Üst | 100 | +0.0025 ±0.0050 |
| KG | 100 | -0.0001 ±0.0033 |
| İY (1X2) | 100 | -0.0002 ±0.0040 |
