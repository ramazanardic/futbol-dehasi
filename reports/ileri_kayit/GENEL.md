# İleriye dönük kayıt: tüm dönem

Maçlar başlamadan önce kaydedilen tahminlerin gerçek sonuçlarla karşılaştırması. Kaynak: `data/ileri_kayit/`, üreten: `scripts/ileri_kayit.py` (`ileri-kayit` iş akışı). Haftalık dosyalar: `haftalik/`. Aynı anda kaydedilen oran kıyası: [PIYASA.md](PIYASA.md). [Günlük ilk 1, 3, 5 ve 10](GUNLUK_SIRALAMA.md). Pazar pazar kör test: [KOR_PAZAR.md](KOR_PAZAR.md). Yarı pazarlarında Nesine oranının kapanışa göre değeri: [YARI_KAPANIS.md](YARI_KAPANIS.md).

**Maç önü veri kanıtı:** ESPN ilk 11 515 maç (mevki bilgisi kullanılabilir 419 maç); Premier League FPL durum bilgisi 25 maç. Ham gözlemler `mac_onu.jsonl` dosyalarında; tahmin başarısı sayımına dahil değil.

Pro Motoru maç öncesi 1X2 kaydı: 331. Aynı karar penceresinde sonuçlanan ortak maç: 225. Ortak maçlarda log-loss (Pro / Kapanış): 1.0022 / 0.9967. Eşli fark: örneklem küçük (en az 500 eşli maç gerekir): üstünlük iddiası yok.

**Pro ek lig deneyi:** 4 zaman damgalı kayıt (ARG: 1, USA: 3). Yalnız önceki skorlar; ana performansa ve seçimlere dahil değildir. Ham kayıt: `pro_golge.jsonl`.

[Günlük karneler](gunluk/) · [Haftalık karneler](haftalik/) · [Aylık karneler](aylik/) · [Motor ve oran paneli](PANEL.md)

Kayıtlı maç: 1693, sonucu doğrulanan: 1576, sonuç bekleyen ya da doğrulanamayan: 117. Seçim: 1593.
LiveScore üzerinden doğrulanan sonuç: 703.
Nesine sonuç akışından (maç koduyla) doğrulanan sonuç: 183.
Depodaki football-data lig dosyalarından doğrulanan sonuç: 2.
İki kaynak bağlantısıyla elle doğrulanan sonuç: 28.
İlk yarı skoru doğrulanan: 1557/1576 (İY, İY/MS ve yarı seçimleri yalnız bunlarda sonuçlanır).
Çalışma: 481; Nesine erişilemeyen: 1; ESPN günü okunamayan: 0.
Son sonuç turu (2026-12-26T19:42:23+00:00): 90 arandı, 1 eklendi; 88 bitmiş ESPN maçına eşleşmedi, 1 skor teyidi yok, 0 özet erişim hatası.
Son tur saatine göre açık kayıtlar: 8 başlamamış, 0 ilk 90 dakikada, 89 arama penceresinde ama doğrulanmamış, 20 arama penceresinden eski.

## Pazar bazında isabet ve kalibrasyon

İlk kayıtlar kullanılır. Yarı Motoru, Kapanış Motoru’nun skor dağılımını kullanır. Son iki sütun yalnızca her iki tarafta da fiyat veya tahmin bulunan aynı maçları karşılaştırır. Brier ve log-loss için düşük değer daha iyidir. Taban: hep en sık sonucu söyleyen tahminin isabeti; nadir pazarlarda (5.5/6.5 Üst gibi) isabet bu tabandan ibaret olabilir. Beceri: dönemin gerçek frekanslarını sabit tahmin etmeye göre Brier beceri skoru (0 = tabandan iyi değil, pozitif = daha iyi).

| Motor | Pazar | Maç | İsabet | Taban | Beceri | Brier | Log-loss | Ortak maç | Ortak log-loss (motor / piyasa) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Kapanış | MS (1X2) | 1576 | %53.6 ±2.5 | %43.2 | +0.125 | 0.569 | 0.956 | 1563 | 0.955 / 0.950 |
| Kapanış | 1.5 Alt/Üst | 1173 | %78.0 ±2.4 | %78.0 | +0.025 | 0.335 | 0.515 | - | - |
| Kapanış | 2.5 Alt/Üst | 1173 | %60.0 ±2.8 | %53.8 | +0.048 | 0.473 | 0.666 | 1084 | 0.665 / 0.665 |
| Kapanış | 3.5 Alt/Üst | 1173 | %66.8 ±2.7 | %65.6 | +0.051 | 0.428 | 0.618 | - | - |
| Kapanış | KG | 1173 | %56.7 ±2.8 | %55.2 | +0.015 | 0.487 | 0.680 | - | - |
| Kapanış | Ev 1.5 Üst | 1173 | %64.4 ±2.7 | %55.8 | +0.104 | 0.442 | 0.633 | - | - |
| Kapanış | Dep 1.5 Üst | 1173 | %67.6 ±2.7 | %63.2 | +0.096 | 0.421 | 0.609 | - | - |
| Yarı | İY (1X2) | 1557 | %47.2 ±2.5 | %38.3 | +0.073 | 0.612 | 1.013 | - | - |
| Yarı | 2Y (1X2) | 1345 | %46.9 ±2.7 | %38.7 | +0.067 | 0.618 | 1.026 | - | - |
| Yarı | İY/MS | 1557 | %34.2 ±2.4 | %25.8 | +0.060 | 0.788 | 1.841 | - | - |
| Yarı | İY 1.5 Üst | 1156 | %64.1 ±2.8 | %63.8 | +0.019 | 0.453 | 0.644 | - | - |
| Yarı | 2Y 1.5 Üst | 1156 | %56.4 ±2.9 | %53.3 | +0.017 | 0.489 | 0.683 | - | - |
| Yarı | İki Yarıda KG | 1156 | %94.2 ±1.3 | %94.2 | +0.004 | 0.109 | 0.219 | - | - |
| Yarı | 5.5 Alt/Üst | 1089 | %92.7 ±1.5 | %92.7 | +0.041 | 0.131 | 0.246 | - | - |
| Yarı | 6.5 Alt/Üst | 1089 | %97.4 ±0.9 | %97.4 | +0.023 | 0.049 | 0.112 | - | - |
| Yarı | İY 0.5 Üst | 551 | %72.2 ±3.7 | %72.2 | +0.019 | 0.394 | 0.582 | - | - |
| Yarı | İY KG | 551 | %78.0 ±3.5 | %78.0 | +0.011 | 0.339 | 0.521 | - | - |
| Yarı | 2Y KG | 551 | %73.0 ±3.7 | %73.0 | +0.004 | 0.393 | 0.582 | - | - |
| Yarı | İki Yarıda 1.5 Üst | 551 | %81.5 ±3.2 | %81.5 | +0.018 | 0.296 | 0.470 | - | - |
| Yarı | Gol aralığı | 556 | %44.1 ±4.1 | %44.6 | +0.015 | 0.667 | 1.208 | - | - |
| Yarı | İY skoru | 1072 | %29.2 ±2.7 | %27.3 | +0.020 | 0.819 | 2.003 | - | - |
| Yarı | 2Y skoru | 1072 | %20.4 ±2.4 | %20.6 | +0.008 | 0.871 | 2.271 | - | - |

Kalibrasyon tablolarında gerçekleşenin yanındaki aralık 95% Wilson aralığıdır; tahmin bu aralığın dışındaysa bant "dışında" diye işaretlenir (ortalama sapma düşük olasılık bantlarındaki hatayı gizleyebilir).

### Kalibrasyon: MS (her seçim ayrı) (ortalama sapma %0.8)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 235 | %6.6 | %3.8 (%2.0-7.1) | aralıkta |
| %10-20 | 650 | %16.0 | %15.2 (%12.7-18.2) | aralıkta |
| %20-30 | 1741 | %25.2 | %25.7 (%23.7-27.8) | aralıkta |
| %30-40 | 765 | %34.4 | %34.0 (%30.7-37.4) | aralıkta |
| %40-50 | 508 | %44.8 | %43.9 (%39.6-48.2) | aralıkta |
| %50-60 | 396 | %54.5 | %55.8 (%50.9-60.6) | aralıkta |
| %60-70 | 213 | %64.4 | %64.3 (%57.7-70.4) | aralıkta |
| %70-80 | 136 | %75.0 | %76.5 (%68.7-82.8) | aralıkta |
| %80-90 | 65 | %84.9 | %89.2 (%79.4-94.7) | aralıkta |
| %90-100 | 19 | %92.7 | %89.5 (%68.6-97.1) | aralıkta |

### Kalibrasyon: 2.5 Üst (ortalama sapma %2.4)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %20-30 | 8 | %29.1 | %12.5 (%2.2-47.1) | aralıkta |
| %30-40 | 61 | %36.2 | %37.7 (%26.6-50.3) | aralıkta |
| %40-50 | 242 | %46.0 | %39.3 (%33.3-45.5) | dışında |
| %50-60 | 497 | %54.8 | %54.1 (%49.7-58.5) | aralıkta |
| %60-70 | 275 | %64.2 | %65.1 (%59.3-70.5) | aralıkta |
| %70-80 | 78 | %73.9 | %69.2 (%58.3-78.4) | aralıkta |
| %80-90 | 12 | %82.6 | %83.3 (%55.2-95.3) | aralıkta |

### Kalibrasyon: KG Var (ortalama sapma %0.6)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %20-30 | 1 | %28.1 | %0.0 (%0.0-79.3) | aralıkta |
| %30-40 | 29 | %37.8 | %41.4 (%25.5-59.3) | aralıkta |
| %40-50 | 203 | %46.4 | %47.3 (%40.5-54.1) | aralıkta |
| %50-60 | 678 | %55.3 | %54.9 (%51.1-58.6) | aralıkta |
| %60-70 | 242 | %63.3 | %63.2 (%57.0-69.0) | aralıkta |
| %70-80 | 20 | %72.6 | %75.0 (%53.1-88.8) | aralıkta |

### Kalibrasyon: İY/MS (her seçim ayrı) (ortalama sapma %0.2)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 7959 | %4.4 | %4.4 (%3.9-4.8) | aralıkta |
| %10-20 | 4196 | %14.7 | %14.6 (%13.5-15.7) | aralıkta |
| %20-30 | 1030 | %23.8 | %23.4 (%20.9-26.1) | aralıkta |
| %30-40 | 466 | %34.2 | %35.0 (%30.8-39.4) | aralıkta |
| %40-50 | 199 | %44.2 | %44.2 (%37.5-51.2) | aralıkta |
| %50-60 | 100 | %54.0 | %60.0 (%50.2-69.1) | aralıkta |
| %60-70 | 48 | %64.3 | %72.9 (%59.0-83.4) | aralıkta |
| %70-80 | 14 | %74.4 | %64.3 (%38.8-83.7) | aralıkta |
| %80-90 | 1 | %82.2 | %100.0 (%20.7-100.0) | aralıkta |

### Kalibrasyon: İki Yarıda KG Var (ortalama sapma %0.5)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 1071 | %5.8 | %5.8 (%4.5-7.4) | aralıkta |
| %10-20 | 85 | %11.9 | %5.9 (%2.5-13.0) | aralıkta |

### Kalibrasyon: 5.5 Üst (ortalama sapma %0.7)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 834 | %5.9 | %5.2 (%3.9-6.9) | aralıkta |
| %10-20 | 226 | %13.2 | %12.8 (%9.1-17.8) | aralıkta |
| %20-30 | 26 | %23.4 | %26.9 (%13.7-46.1) | aralıkta |
| %30-40 | 3 | %32.0 | %33.3 (%6.1-79.2) | aralıkta |

## Seçimler: CLV ve sanal kâr/zarar (sabit 1 birim)

CLV: alınan oran × kapanış adil olasılığı − 1 (pozitif = kapanıştan iyi fiyat alındı). Uzun vadede kârı en iyi öngören ölçü budur; kâr/zarar çok daha gürültülüdür.

| Tür | Seçim | Sonuçlanan | Tutan | Ort. oran | Kâr (birim) | ROI | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 4 | 4 | 1 | 3.54 | -1.95 | −%48.8 ±100.4 | −%26.80 ±5.28 (n 2) |
| Düşük eşikli ayrı liste (EV ≥ -%8; değer değil, beklenen getiri eksi) | 21 | 21 | 6 | 5.15 | -5.99 | −%28.5 ±53.7 | −%20.18 ±5.47 (n 17) |
| Maç başına en olası seçenek (bilgi, oynanmaz) | 1562 | 1541 | 840 | 1.60 | -286.09 | −%18.6 ±4.0 | −%17.67 ±0.29 (n 1436) |
| Motor değerli seçimi (kayıt anındaki eşik) | 4 | 4 | 1 | 3.54 | -1.95 | −%48.8 ±100.4 | −%26.80 ±5.28 (n 2) |
| Anlık Nesine gecikme uyarısı (taze borsa fiyatına göre ≥ %4) | 1 | 1 | 0 | 2.55 | -1.00 | −%100.0 ±0.0 | - (n 0) |
| Yarı Motoru değerli seçimi (İY, İY/MS; kayıt anındaki eşik) | 1 | 1 | 0 | 6.55 | -1.00 | −%100.0 ±0.0 | −%21.20 (n 1) |

### 1,80 dahil, 5,00 hariç seçimler

Aynı seçim farklı türlerde yer alabilir. Satırlar toplanmaz. İsabet ve ROI yalnız sonuçlanan seçimleri, CLV ise sonraki fiyatı bulunan seçimleri kapsar. Az sayıda seçimden kalıcı avantaj çıkarılamaz.

| Tür | Sonuçlanan | İsabet | ROI | CLV sayısı | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 3 | %33.3 | −%31.7 | 1 | −%29.50 |
| Düşük eşikli ayrı liste (EV ≥ -%8; değer değil, beklenen getiri eksi) | 12 | %33.3 | −%2.4 | 12 | −%19.20 |
| Maç başına en olası seçenek (bilgi, oynanmaz) | 188 | %32.4 | −%24.8 | 177 | −%19.57 |
| Motor değerli seçimi (kayıt anındaki eşik) | 3 | %33.3 | −%31.7 | 1 | −%29.50 |
| Anlık Nesine gecikme uyarısı (taze borsa fiyatına göre ≥ %4) | 1 | %0.0 | −%100.0 | 0 | - |

> Sonuçlanan seçim 200'den az olan türlerde ROI tamamen şansa açık; ± aralığı sıfırı içeriyorsa kâr da zarar da kanıt değildir.

## İlk 11 güncellemesi

Geç veya zamanı doğrulanamayan 24 maç ölçüm dışında. Maç öncesi ilk 11 kaydı olan maç: 533; eksik etkisi uygulanan (fiyat ilk 11'den önce alınmış ve düzenli oyuncu eksiği var): 10. Fark: güncel tahminin log-loss'u − ilk tahminin (negatif = güncelleme iyileştirdi). Üreten: `scripts/ilk11_guncelle.py`.

- 474: kadro öncesi olduğu doğrulanmayan fiyat.
- 49: takım geçmişi yetersiz (en az 5 önceki ilk 11 gerekli).

75 dakikalık muhafazakâr sınırı geçmek, fiyatın kadroyu kesin içerdiğini kanıtlamaz.

| Pazar | Maç | Log-loss farkı |
| --- | ---: | ---: |
| MS (1X2) | 8 | -0.0089 ±0.0234 |
| 2.5 Alt/Üst | 3 | -0.0045 ±0.0125 |
| KG | 3 | -0.0046 ±0.0031 |
| 2.5 Üst + KG Var | 1 | -0.0137 ±0.0000 |
| İY (1X2) | 8 | -0.0123 ±0.0169 |

### Erken fiyatla kadro deneyi

275 maç önü eşleştirme; 273 doğrulanmış sonuç. Aynı erken fiyatla kadrolu/kadrosuz tahmin; en güncel tahminle kıyas değildir. Yalnız yeni zaman damgalı kayıtlar. Ana tahmin ve seçimler değiştirilmez.

| Pazar | Maç | Log-loss farkı |
| --- | ---: | ---: |
| MS (1X2) | 273 | +0.0034 ±0.0030 |
| 2.5 Alt/Üst | 272 | +0.0003 ±0.0030 |
| KG | 272 | -0.0011 ±0.0019 |
| 2.5 Üst + KG Var | 88 | +0.0001 ±0.0042 |
| İY (1X2) | 273 | +0.0013 ±0.0023 |

Birleşik pazar yalnız ilk 11 öncesi gol fiyatı ve iki kayıtlı ortak olasılık varsa ölçülür. Eski kayıtlar tekil olasılıkların çarpımıyla tamamlanmaz.

### Düzenli kalecisi eksik takımların maçları

Aynı maçta başka eksikler de olabilir. Fark tüm kadro güncellemesini ölçer. Küçük örneklemlerden kaleci etkisi çıkarılamaz.

| Kayıt | Pazar | Maç | Log-loss farkı |
|---|---|---:|---:|
| Erken fiyat | 2.5 Alt/Üst | 60 | -0.0017 |
| Erken fiyat | KG | 60 | -0.0025 |
| Erken fiyat | 2.5 Üst + KG Var | 15 | +0.0044 |
