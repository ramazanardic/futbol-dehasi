# İleriye dönük kayıt: tüm dönem

Maçlar başlamadan önce kaydedilen tahminlerin gerçek sonuçlarla karşılaştırması. Kaynak: `data/ileri_kayit/`, üreten: `scripts/ileri_kayit.py` (`ileri-kayit` iş akışı). Haftalık dosyalar: `haftalik/`. Aynı anda kaydedilen oran kıyası: [PIYASA.md](PIYASA.md). Pazar pazar kör test: [KOR_PAZAR.md](KOR_PAZAR.md). Yarı pazarlarında Nesine oranının kapanışa göre değeri: [YARI_KAPANIS.md](YARI_KAPANIS.md).

**Maç önü veri kanıtı:** ESPN ilk 11 344 maç (mevki bilgisi kullanılabilir 274 maç); Premier League FPL durum bilgisi 14 maç. Ham gözlemler `mac_onu.jsonl` dosyalarında; tahmin başarısı sayımına dahil değil.

Pro Motoru maç öncesi 1X2 kaydı: 234. Aynı karar penceresinde sonuçlanan ortak maç: 114. Ortak maçlarda log-loss (Pro / Kapanış): 0.9425 / 0.9467. Eşli fark: örneklem küçük (en az 500 eşli maç gerekir): üstünlük iddiası yok.

**Pro ek lig deneyi:** 4 zaman damgalı kayıt (ARG: 1, USA: 3). Yalnız önceki skorlar; ana performansa ve seçimlere dahil değildir. Ham kayıt: `pro_golge.jsonl`.

[Günlük karneler](gunluk/) · [Haftalık karneler](haftalik/) · [Aylık karneler](aylik/) · [Motor ve oran paneli](PANEL.md)

Kayıtlı maç: 1192, sonucu doğrulanan: 976, sonuç bekleyen ya da doğrulanamayan: 216. Seçim: 1081.
LiveScore üzerinden doğrulanan sonuç: 444.
Nesine sonuç akışından (ev bilgisayarı, maç koduyla) doğrulanan sonuç: 37.
İki kaynak bağlantısıyla elle doğrulanan sonuç: 28.
İlk yarı skoru doğrulanan: 962/976 (İY, İY/MS ve yarı seçimleri yalnız bunlarda sonuçlanır).
Çalışma: 254; Nesine erişilemeyen: 0; ESPN günü okunamayan: 0.
Son sonuç turu (2026-12-19T19:07:14+00:00): 189 arandı, 2 eklendi; 183 bitmiş ESPN maçına eşleşmedi, 4 skor teyidi yok, 0 özet erişim hatası.
Son tur saatine göre açık kayıtlar: 16 başlamamış, 13 ilk 90 dakikada, 187 arama penceresinde ama doğrulanmamış, 0 arama penceresinden eski.

## Pazar bazında isabet ve kalibrasyon

İlk kayıtlar kullanılır. Yarı Motoru, Kapanış Motoru’nun skor dağılımını kullanır. Son iki sütun yalnızca her iki tarafta da fiyat veya tahmin bulunan aynı maçları karşılaştırır. Brier ve log-loss için düşük değer daha iyidir. Taban: hep en sık sonucu söyleyen tahminin isabeti; nadir pazarlarda (5.5/6.5 Üst gibi) isabet bu tabandan ibaret olabilir. Beceri: dönemin gerçek frekanslarını sabit tahmin etmeye göre Brier beceri skoru (0 = tabandan iyi değil, pozitif = daha iyi).

| Motor | Pazar | Maç | İsabet | Taban | Beceri | Brier | Log-loss | Ortak maç | Ortak log-loss (motor / piyasa) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Kapanış | MS (1X2) | 976 | %54.0 ±3.1 | %43.3 | +0.125 | 0.569 | 0.955 | 962 | 0.955 / 0.949 |
| Kapanış | 1.5 Alt/Üst | 763 | %77.5 ±3.0 | %77.5 | +0.021 | 0.342 | 0.523 | - | - |
| Kapanış | 2.5 Alt/Üst | 763 | %58.6 ±3.5 | %52.9 | +0.047 | 0.475 | 0.666 | 673 | 0.666 / 0.667 |
| Kapanış | 3.5 Alt/Üst | 763 | %67.4 ±3.3 | %65.8 | +0.050 | 0.427 | 0.618 | - | - |
| Kapanış | KG | 763 | %56.1 ±3.5 | %55.2 | +0.013 | 0.488 | 0.681 | - | - |
| Kapanış | Ev 1.5 Üst | 763 | %65.5 ±3.4 | %57.0 | +0.115 | 0.434 | 0.623 | - | - |
| Kapanış | Dep 1.5 Üst | 763 | %67.8 ±3.3 | %64.4 | +0.093 | 0.416 | 0.604 | - | - |
| Yarı | İY (1X2) | 962 | %45.7 ±3.1 | %37.6 | +0.063 | 0.619 | 1.022 | - | - |
| Yarı | 2Y (1X2) | 750 | %47.6 ±3.6 | %38.7 | +0.071 | 0.615 | 1.022 | - | - |
| Yarı | İY/MS | 962 | %34.1 ±3.0 | %26.3 | +0.056 | 0.792 | 1.848 | - | - |
| Yarı | İY 1.5 Üst | 751 | %64.0 ±3.4 | %64.2 | +0.014 | 0.453 | 0.645 | - | - |
| Yarı | 2Y 1.5 Üst | 751 | %56.5 ±3.5 | %54.1 | +0.018 | 0.488 | 0.681 | - | - |
| Yarı | İki Yarıda KG | 751 | %94.7 ±1.6 | %94.7 | +0.004 | 0.100 | 0.206 | - | - |
| Yarı | 5.5 Alt/Üst | 679 | %92.5 ±2.0 | %92.5 | +0.050 | 0.132 | 0.246 | - | - |
| Yarı | 6.5 Alt/Üst | 679 | %97.5 ±1.2 | %97.5 | +0.026 | 0.048 | 0.109 | - | - |
| Yarı | İY 0.5 Üst | 156 | %76.3 ±6.7 | %76.3 | -0.001 | 0.362 | 0.547 | - | - |
| Yarı | İY KG | 156 | %78.2 ±6.5 | %78.2 | -0.007 | 0.343 | 0.528 | - | - |
| Yarı | 2Y KG | 156 | %71.8 ±7.1 | %71.8 | +0.011 | 0.401 | 0.590 | - | - |
| Yarı | İki Yarıda 1.5 Üst | 156 | %78.8 ±6.4 | %78.8 | +0.012 | 0.329 | 0.509 | - | - |
| Yarı | Gol aralığı | 156 | %43.6 ±7.8 | %43.6 | +0.004 | 0.677 | 1.225 | - | - |
| Yarı | İY skoru | 667 | %28.5 ±3.4 | %26.5 | +0.019 | 0.819 | 1.988 | - | - |
| Yarı | 2Y skoru | 667 | %21.0 ±3.1 | %21.7 | +0.006 | 0.869 | 2.269 | - | - |

Kalibrasyon tablolarında gerçekleşenin yanındaki aralık 95% Wilson aralığıdır; tahmin bu aralığın dışındaysa bant "dışında" diye işaretlenir (ortalama sapma düşük olasılık bantlarındaki hatayı gizleyebilir).

### Kalibrasyon: MS (her seçim ayrı) (ortalama sapma %0.7)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 138 | %6.6 | %2.2 (%0.7-6.2) | dışında |
| %10-20 | 407 | %16.1 | %16.2 (%13.0-20.1) | aralıkta |
| %20-30 | 1082 | %25.1 | %25.4 (%22.9-28.1) | aralıkta |
| %30-40 | 475 | %34.4 | %33.9 (%29.8-38.3) | aralıkta |
| %40-50 | 319 | %45.0 | %45.8 (%40.4-51.3) | aralıkta |
| %50-60 | 238 | %54.7 | %55.0 (%48.7-61.2) | aralıkta |
| %60-70 | 138 | %64.4 | %64.5 (%56.2-72.0) | aralıkta |
| %70-80 | 80 | %74.9 | %73.8 (%63.2-82.1) | aralıkta |
| %80-90 | 42 | %85.1 | %90.5 (%77.9-96.2) | aralıkta |
| %90-100 | 9 | %92.8 | %88.9 (%56.5-98.0) | aralıkta |

### Kalibrasyon: 2.5 Üst (ortalama sapma %3.2)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %20-30 | 5 | %29.1 | %0.0 (%0.0-43.4) | aralıkta |
| %30-40 | 42 | %36.4 | %40.5 (%27.0-55.5) | aralıkta |
| %40-50 | 164 | %46.2 | %40.9 (%33.6-48.5) | aralıkta |
| %50-60 | 320 | %54.7 | %51.6 (%46.1-57.0) | aralıkta |
| %60-70 | 165 | %64.1 | %63.0 (%55.4-70.0) | aralıkta |
| %70-80 | 58 | %74.0 | %74.1 (%61.6-83.7) | aralıkta |
| %80-90 | 9 | %82.5 | %88.9 (%56.5-98.0) | aralıkta |

### Kalibrasyon: KG Var (ortalama sapma %1.2)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %30-40 | 21 | %37.9 | %47.6 (%28.3-67.6) | aralıkta |
| %40-50 | 130 | %46.2 | %47.7 (%39.3-56.2) | aralıkta |
| %50-60 | 446 | %55.2 | %54.5 (%49.8-59.0) | aralıkta |
| %60-70 | 149 | %63.3 | %62.4 (%54.4-69.8) | aralıkta |
| %70-80 | 17 | %72.9 | %76.5 (%52.7-90.4) | aralıkta |

### Kalibrasyon: İY/MS (her seçim ayrı) (ortalama sapma %0.2)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 4914 | %4.4 | %4.5 (%3.9-5.1) | aralıkta |
| %10-20 | 2605 | %14.7 | %14.5 (%13.2-15.9) | aralıkta |
| %20-30 | 628 | %23.9 | %23.9 (%20.7-27.4) | aralıkta |
| %30-40 | 286 | %34.3 | %33.9 (%28.7-39.6) | aralıkta |
| %40-50 | 128 | %43.9 | %44.5 (%36.2-53.2) | aralıkta |
| %50-60 | 59 | %54.1 | %57.6 (%44.9-69.4) | aralıkta |
| %60-70 | 31 | %64.1 | %74.2 (%56.8-86.3) | aralıkta |
| %70-80 | 7 | %74.1 | %42.9 (%15.8-75.0) | aralıkta |

### Kalibrasyon: İki Yarıda KG Var (ortalama sapma %0.9)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 693 | %5.7 | %5.2 (%3.8-7.1) | aralıkta |
| %10-20 | 58 | %12.1 | %6.9 (%2.7-16.4) | aralıkta |

### Kalibrasyon: 5.5 Üst (ortalama sapma %1.2)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 523 | %5.8 | %4.8 (%3.3-7.0) | aralıkta |
| %10-20 | 133 | %13.3 | %15.0 (%10.0-22.1) | aralıkta |
| %20-30 | 21 | %23.1 | %23.8 (%10.6-45.1) | aralıkta |
| %30-40 | 2 | %32.5 | %50.0 (%9.5-90.5) | aralıkta |

## Seçimler: CLV ve sanal kâr/zarar (sabit 1 birim)

CLV: alınan oran × kapanış adil olasılığı − 1 (pozitif = kapanıştan iyi fiyat alındı). Uzun vadede kârı en iyi öngören ölçü budur; kâr/zarar çok daha gürültülüdür.

| Tür | Seçim | Sonuçlanan | Tutan | Ort. oran | Kâr (birim) | ROI | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 4 | 4 | 1 | 3.54 | -1.95 | −%48.8 ±100.4 | −%26.80 ±5.28 (n 2) |
| Düşük eşikli ayrı liste (EV ≥ -%8; değer değil, beklenen getiri eksi) | 12 | 6 | 1 | 7.05 | -3.05 | −%50.8 ±96.4 | −%24.53 ±9.77 (n 8) |
| Maç başına en olası seçenek (bilgi, oynanmaz) | 1059 | 948 | 486 | 1.68 | -199.92 | −%21.1 ±5.3 | −%17.99 ±0.37 (n 960) |
| Motor değerli seçimi (kayıt anındaki eşik) | 4 | 4 | 1 | 3.54 | -1.95 | −%48.8 ±100.4 | −%26.80 ±5.28 (n 2) |
| Anlık Nesine gecikme uyarısı (taze borsa fiyatına göre ≥ %4) | 1 | 1 | 0 | 2.55 | -1.00 | −%100.0 ±0.0 | - (n 0) |
| Yarı Motoru değerli seçimi (İY, İY/MS; kayıt anındaki eşik) | 1 | 1 | 0 | 6.55 | -1.00 | −%100.0 ±0.0 | −%21.20 (n 1) |

### 1,80 dahil, 5,00 hariç seçimler

Aynı seçim farklı türlerde yer alabilir. Satırlar toplanmaz. İsabet ve ROI yalnız sonuçlanan seçimleri, CLV ise sonraki fiyatı bulunan seçimleri kapsar. Az sayıda seçimden kalıcı avantaj çıkarılamaz.

| Tür | Sonuçlanan | İsabet | ROI | CLV sayısı | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 3 | %33.3 | −%31.7 | 1 | −%29.50 |
| Düşük eşikli ayrı liste (EV ≥ -%8; değer değil, beklenen getiri eksi) | 3 | %33.3 | −%1.7 | 6 | −%22.37 |
| Maç başına en olası seçenek (bilgi, oynanmaz) | 134 | %29.9 | −%26.5 | 132 | −%20.49 |
| Motor değerli seçimi (kayıt anındaki eşik) | 3 | %33.3 | −%31.7 | 1 | −%29.50 |
| Anlık Nesine gecikme uyarısı (taze borsa fiyatına göre ≥ %4) | 1 | %0.0 | −%100.0 | 0 | - |

> Sonuçlanan seçim 200'den az olan türlerde ROI tamamen şansa açık; ± aralığı sıfırı içeriyorsa kâr da zarar da kanıt değildir.

## İlk 11 güncellemesi

Geç veya zamanı doğrulanamayan 21 maç ölçüm dışında. Maç öncesi ilk 11 kaydı olan maç: 364; eksik etkisi uygulanan (fiyat ilk 11'den önce alınmış ve düzenli oyuncu eksiği var): 6. Fark: güncel tahminin log-loss'u − ilk tahminin (negatif = güncelleme iyileştirdi). Üreten: `scripts/ilk11_guncelle.py`.

- 327: kadro öncesi olduğu doğrulanmayan fiyat.
- 31: takım geçmişi yetersiz (en az 5 önceki ilk 11 gerekli).

75 dakikalık muhafazakâr sınırı geçmek, fiyatın kadroyu kesin içerdiğini kanıtlamaz.

| Pazar | Maç | Log-loss farkı |
| --- | ---: | ---: |
| MS (1X2) | 6 | +0.0017 ±0.0198 |
| 2.5 Alt/Üst | 2 | +0.0012 ±0.0095 |
| KG | 2 | -0.0030 ±0.0001 |
| İY (1X2) | 6 | -0.0038 ±0.0115 |

### Erken fiyatla kadro deneyi

133 maç önü eşleştirme; 113 doğrulanmış sonuç. Aynı erken fiyatla kadrolu/kadrosuz tahmin; en güncel tahminle kıyas değildir. Yalnız yeni zaman damgalı kayıtlar. Ana tahmin ve seçimler değiştirilmez.

| Pazar | Maç | Log-loss farkı |
| --- | ---: | ---: |
| MS (1X2) | 113 | +0.0023 ±0.0047 |
| 2.5 Alt/Üst | 113 | +0.0024 ±0.0046 |
| KG | 113 | +0.0002 ±0.0030 |
| İY (1X2) | 113 | -0.0004 ±0.0037 |
