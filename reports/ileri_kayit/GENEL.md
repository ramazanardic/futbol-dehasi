# İleriye dönük kayıt: tüm dönem

Maçlar başlamadan önce kaydedilen tahminlerin gerçek sonuçlarla karşılaştırması. Kaynak: `data/ileri_kayit/`, üreten: `scripts/ileri_kayit.py` (`ileri-kayit` iş akışı). Haftalık dosyalar: `haftalik/`. Aynı anda kaydedilen oran kıyası: [PIYASA.md](PIYASA.md). [Günlük ilk 1, 3, 5 ve 10](GUNLUK_SIRALAMA.md). Pazar pazar kör test: [KOR_PAZAR.md](KOR_PAZAR.md). Yarı pazarlarında Nesine oranının kapanışa göre değeri: [YARI_KAPANIS.md](YARI_KAPANIS.md).

**Maç önü veri kanıtı:** ESPN ilk 11 533 maç (mevki bilgisi kullanılabilir 436 maç); Premier League FPL durum bilgisi 26 maç. Ham gözlemler `mac_onu.jsonl` dosyalarında; tahmin başarısı sayımına dahil değil.

Pro Motoru maç öncesi 1X2 kaydı: 345. Aynı karar penceresinde sonuçlanan ortak maç: 233. Ortak maçlarda log-loss (Pro / Kapanış): 1.0016 / 0.9938. Eşli fark: örneklem küçük (en az 500 eşli maç gerekir): üstünlük iddiası yok.

**Pro ek lig deneyi:** 4 zaman damgalı kayıt (ARG: 1, USA: 3). Yalnız önceki skorlar; ana performansa ve seçimlere dahil değildir. Ham kayıt: `pro_golge.jsonl`.

[Günlük karneler](gunluk/) · [Haftalık karneler](haftalik/) · [Aylık karneler](aylik/) · [Motor ve oran paneli](PANEL.md)

Kayıtlı maç: 1752, sonucu doğrulanan: 1617, sonuç bekleyen ya da doğrulanamayan: 135. Seçim: 1656.
LiveScore üzerinden doğrulanan sonuç: 707.
Nesine sonuç akışından (maç koduyla) doğrulanan sonuç: 204.
Depodaki football-data lig dosyalarından doğrulanan sonuç: 2.
İki kaynak bağlantısıyla elle doğrulanan sonuç: 28.
İlk yarı skoru doğrulanan: 1598/1617 (İY, İY/MS ve yarı seçimleri yalnız bunlarda sonuçlanır).
Çalışma: 511; Nesine erişilemeyen: 1; ESPN günü okunamayan: 0.
Son sonuç turu (2026-12-27T16:45:26+00:00): 88 arandı, 1 eklendi; 87 bitmiş ESPN maçına eşleşmedi, 1 skor teyidi yok, 0 özet erişim hatası.
Son tur saatine göre açık kayıtlar: 17 başlamamış, 7 ilk 90 dakikada, 87 arama penceresinde ama doğrulanmamış, 24 arama penceresinden eski.

## Pazar bazında isabet ve kalibrasyon

İlk kayıtlar kullanılır. Yarı Motoru, Kapanış Motoru’nun skor dağılımını kullanır. Son iki sütun yalnızca her iki tarafta da fiyat veya tahmin bulunan aynı maçları karşılaştırır. Brier ve log-loss için düşük değer daha iyidir. Taban: hep en sık sonucu söyleyen tahminin isabeti; nadir pazarlarda (5.5/6.5 Üst gibi) isabet bu tabandan ibaret olabilir. Beceri: dönemin gerçek frekanslarını sabit tahmin etmeye göre Brier beceri skoru (0 = tabandan iyi değil, pozitif = daha iyi).

| Motor | Pazar | Maç | İsabet | Taban | Beceri | Brier | Log-loss | Ortak maç | Ortak log-loss (motor / piyasa) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Kapanış | MS (1X2) | 1617 | %53.7 ±2.4 | %43.1 | +0.127 | 0.568 | 0.954 | 1604 | 0.954 / 0.948 |
| Kapanış | 1.5 Alt/Üst | 1199 | %77.8 ±2.4 | %77.8 | +0.024 | 0.337 | 0.518 | - | - |
| Kapanış | 2.5 Alt/Üst | 1199 | %59.8 ±2.8 | %53.5 | +0.049 | 0.473 | 0.666 | 1110 | 0.665 / 0.665 |
| Kapanış | 3.5 Alt/Üst | 1199 | %67.2 ±2.7 | %66.1 | +0.053 | 0.425 | 0.614 | - | - |
| Kapanış | KG | 1199 | %56.4 ±2.8 | %54.7 | +0.017 | 0.487 | 0.680 | - | - |
| Kapanış | Ev 1.5 Üst | 1199 | %64.2 ±2.7 | %56.1 | +0.104 | 0.441 | 0.632 | - | - |
| Kapanış | Dep 1.5 Üst | 1199 | %67.9 ±2.6 | %63.2 | +0.099 | 0.419 | 0.607 | - | - |
| Yarı | İY (1X2) | 1598 | %47.1 ±2.4 | %38.5 | +0.072 | 0.613 | 1.014 | - | - |
| Yarı | 2Y (1X2) | 1386 | %47.2 ±2.6 | %38.7 | +0.069 | 0.616 | 1.025 | - | - |
| Yarı | İY/MS | 1598 | %34.2 ±2.3 | %25.7 | +0.061 | 0.787 | 1.837 | - | - |
| Yarı | İY 1.5 Üst | 1182 | %64.4 ±2.7 | %64.2 | +0.018 | 0.451 | 0.643 | - | - |
| Yarı | 2Y 1.5 Üst | 1182 | %56.5 ±2.8 | %53.6 | +0.018 | 0.489 | 0.682 | - | - |
| Yarı | İki Yarıda KG | 1182 | %94.2 ±1.3 | %94.2 | +0.004 | 0.108 | 0.218 | - | - |
| Yarı | 5.5 Alt/Üst | 1115 | %92.8 ±1.5 | %92.8 | +0.040 | 0.128 | 0.242 | - | - |
| Yarı | 6.5 Alt/Üst | 1115 | %97.5 ±0.9 | %97.5 | +0.023 | 0.048 | 0.111 | - | - |
| Yarı | İY 0.5 Üst | 577 | %71.8 ±3.7 | %71.8 | +0.016 | 0.399 | 0.588 | - | - |
| Yarı | İY KG | 577 | %78.3 ±3.4 | %78.3 | +0.012 | 0.335 | 0.516 | - | - |
| Yarı | 2Y KG | 577 | %73.5 ±3.6 | %73.5 | +0.005 | 0.388 | 0.576 | - | - |
| Yarı | İki Yarıda 1.5 Üst | 577 | %82.1 ±3.1 | %82.1 | +0.017 | 0.288 | 0.460 | - | - |
| Yarı | Gol aralığı | 582 | %44.7 ±4.0 | %45.0 | +0.017 | 0.664 | 1.201 | - | - |
| Yarı | İY skoru | 1098 | %29.4 ±2.7 | %27.6 | +0.020 | 0.818 | 1.996 | - | - |
| Yarı | 2Y skoru | 1098 | %20.5 ±2.4 | %20.8 | +0.008 | 0.870 | 2.264 | - | - |

Kalibrasyon tablolarında gerçekleşenin yanındaki aralık 95% Wilson aralığıdır; tahmin bu aralığın dışındaysa bant "dışında" diye işaretlenir (ortalama sapma düşük olasılık bantlarındaki hatayı gizleyebilir).

### Kalibrasyon: MS (her seçim ayrı) (ortalama sapma %0.8)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 240 | %6.6 | %3.8 (%2.0-7.0) | aralıkta |
| %10-20 | 667 | %16.0 | %15.1 (%12.6-18.1) | aralıkta |
| %20-30 | 1786 | %25.1 | %25.5 (%23.6-27.6) | aralıkta |
| %30-40 | 787 | %34.4 | %34.3 (%31.1-37.7) | aralıkta |
| %40-50 | 520 | %44.8 | %43.8 (%39.6-48.1) | aralıkta |
| %50-60 | 404 | %54.6 | %55.9 (%51.1-60.7) | aralıkta |
| %60-70 | 224 | %64.4 | %65.6 (%59.2-71.5) | aralıkta |
| %70-80 | 138 | %74.9 | %75.4 (%67.6-81.8) | aralıkta |
| %80-90 | 66 | %84.9 | %89.4 (%79.7-94.8) | aralıkta |
| %90-100 | 19 | %92.7 | %89.5 (%68.6-97.1) | aralıkta |

### Kalibrasyon: 2.5 Üst (ortalama sapma %3.0)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %20-30 | 8 | %29.1 | %12.5 (%2.2-47.1) | aralıkta |
| %30-40 | 63 | %36.1 | %38.1 (%27.1-50.4) | aralıkta |
| %40-50 | 247 | %45.9 | %38.9 (%33.0-45.1) | dışında |
| %50-60 | 511 | %54.8 | %53.2 (%48.9-57.5) | aralıkta |
| %60-70 | 279 | %64.2 | %65.6 (%59.8-70.9) | aralıkta |
| %70-80 | 79 | %74.0 | %69.6 (%58.8-78.7) | aralıkta |
| %80-90 | 12 | %82.6 | %83.3 (%55.2-95.3) | aralıkta |

### Kalibrasyon: KG Var (ortalama sapma %0.9)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %20-30 | 1 | %28.1 | %0.0 (%0.0-79.3) | aralıkta |
| %30-40 | 30 | %37.8 | %40.0 (%24.6-57.7) | aralıkta |
| %40-50 | 207 | %46.4 | %46.9 (%40.2-53.7) | aralıkta |
| %50-60 | 696 | %55.3 | %54.2 (%50.5-57.8) | aralıkta |
| %60-70 | 245 | %63.3 | %63.3 (%57.1-69.1) | aralıkta |
| %70-80 | 20 | %72.6 | %75.0 (%53.1-88.8) | aralıkta |

### Kalibrasyon: İY/MS (her seçim ayrı) (ortalama sapma %0.2)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 8164 | %4.4 | %4.3 (%3.9-4.8) | aralıkta |
| %10-20 | 4311 | %14.7 | %14.7 (%13.7-15.8) | aralıkta |
| %20-30 | 1057 | %23.8 | %23.5 (%21.0-26.1) | aralıkta |
| %30-40 | 477 | %34.2 | %34.8 (%30.7-39.2) | aralıkta |
| %40-50 | 209 | %44.1 | %44.0 (%37.5-50.8) | aralıkta |
| %50-60 | 100 | %54.0 | %60.0 (%50.2-69.1) | aralıkta |
| %60-70 | 49 | %64.3 | %73.5 (%59.7-83.8) | aralıkta |
| %70-80 | 14 | %74.4 | %64.3 (%38.8-83.7) | aralıkta |
| %80-90 | 1 | %82.2 | %100.0 (%20.7-100.0) | aralıkta |

### Kalibrasyon: İki Yarıda KG Var (ortalama sapma %0.5)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 1097 | %5.8 | %5.7 (%4.5-7.3) | aralıkta |
| %10-20 | 85 | %11.9 | %5.9 (%2.5-13.0) | aralıkta |

### Kalibrasyon: 5.5 Üst (ortalama sapma %0.8)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 856 | %5.9 | %5.0 (%3.8-6.7) | aralıkta |
| %10-20 | 229 | %13.2 | %12.7 (%9.0-17.6) | aralıkta |
| %20-30 | 27 | %23.3 | %25.9 (%13.2-44.7) | aralıkta |
| %30-40 | 3 | %32.0 | %33.3 (%6.1-79.2) | aralıkta |

## Seçimler: CLV ve sanal kâr/zarar (sabit 1 birim)

CLV: alınan oran × kapanış adil olasılığı − 1 (pozitif = kapanıştan iyi fiyat alındı). Uzun vadede kârı en iyi öngören ölçü budur; kâr/zarar çok daha gürültülüdür.

| Tür | Seçim | Sonuçlanan | Tutan | Ort. oran | Kâr (birim) | ROI | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 5 | 5 | 1 | 3.65 | -2.95 | −%59.0 ±80.4 | −%24.43 ±5.56 (n 3) |
| Düşük eşikli ayrı liste (EV ≥ -%8; değer değil, beklenen getiri eksi) | 24 | 24 | 6 | 5.17 | -8.99 | −%37.5 ±47.8 | −%20.37 ±4.72 (n 20) |
| Maç başına en olası seçenek (bilgi, oynanmaz) | 1620 | 1586 | 868 | 1.59 | -290.53 | −%18.3 ±3.9 | −%17.61 ±0.28 (n 1495) |
| Motor değerli seçimi (kayıt anındaki eşik) | 5 | 5 | 1 | 3.65 | -2.95 | −%59.0 ±80.4 | −%24.43 ±5.56 (n 3) |
| Anlık Nesine gecikme uyarısı (taze borsa fiyatına göre ≥ %4) | 1 | 1 | 0 | 2.55 | -1.00 | −%100.0 ±0.0 | - (n 0) |
| Yarı Motoru değerli seçimi (İY, İY/MS; kayıt anındaki eşik) | 1 | 1 | 0 | 6.55 | -1.00 | −%100.0 ±0.0 | −%21.20 (n 1) |

### 1,80 dahil, 5,00 hariç seçimler

Aynı seçim farklı türlerde yer alabilir. Satırlar toplanmaz. İsabet ve ROI yalnız sonuçlanan seçimleri, CLV ise sonraki fiyatı bulunan seçimleri kapsar. Az sayıda seçimden kalıcı avantaj çıkarılamaz.

| Tür | Sonuçlanan | İsabet | ROI | CLV sayısı | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 4 | %25.0 | −%48.8 | 2 | −%24.59 |
| Düşük eşikli ayrı liste (EV ≥ -%8; değer değil, beklenen getiri eksi) | 14 | %28.6 | −%16.4 | 14 | −%19.17 |
| Maç başına en olası seçenek (bilgi, oynanmaz) | 194 | %32.5 | −%25.0 | 184 | −%19.38 |
| Motor değerli seçimi (kayıt anındaki eşik) | 4 | %25.0 | −%48.8 | 2 | −%24.59 |
| Anlık Nesine gecikme uyarısı (taze borsa fiyatına göre ≥ %4) | 1 | %0.0 | −%100.0 | 0 | - |

> Sonuçlanan seçim 200'den az olan türlerde ROI tamamen şansa açık; ± aralığı sıfırı içeriyorsa kâr da zarar da kanıt değildir.

## İlk 11 güncellemesi

Geç veya zamanı doğrulanamayan 24 maç ölçüm dışında. Maç öncesi ilk 11 kaydı olan maç: 551; eksik etkisi uygulanan (fiyat ilk 11'den önce alınmış ve düzenli oyuncu eksiği var): 11. Fark: güncel tahminin log-loss'u − ilk tahminin (negatif = güncelleme iyileştirdi). Üreten: `scripts/ilk11_guncelle.py`.

- 491: kadro öncesi olduğu doğrulanmayan fiyat.
- 49: takım geçmişi yetersiz (en az 5 önceki ilk 11 gerekli).

75 dakikalık muhafazakâr sınırı geçmek, fiyatın kadroyu kesin içerdiğini kanıtlamaz.

| Pazar | Maç | Log-loss farkı |
| --- | ---: | ---: |
| MS (1X2) | 11 | -0.0073 ±0.0171 |
| 2.5 Alt/Üst | 6 | -0.0002 ±0.0093 |
| KG | 6 | -0.0042 ±0.0056 |
| 2.5 Üst + KG Var | 4 | -0.0038 ±0.0123 |
| İY (1X2) | 11 | -0.0068 ±0.0133 |

### Erken fiyatla kadro deneyi

292 maç önü eşleştirme; 284 doğrulanmış sonuç. Aynı erken fiyatla kadrolu/kadrosuz tahmin; en güncel tahminle kıyas değildir. Yalnız yeni zaman damgalı kayıtlar. Ana tahmin ve seçimler değiştirilmez.

| Pazar | Maç | Log-loss farkı |
| --- | ---: | ---: |
| MS (1X2) | 284 | +0.0035 ±0.0029 |
| 2.5 Alt/Üst | 283 | +0.0010 ±0.0030 |
| KG | 283 | -0.0010 ±0.0019 |
| 2.5 Üst + KG Var | 99 | +0.0012 ±0.0039 |
| İY (1X2) | 284 | +0.0016 ±0.0023 |

Birleşik pazar yalnız ilk 11 öncesi gol fiyatı ve iki kayıtlı ortak olasılık varsa ölçülür. Eski kayıtlar tekil olasılıkların çarpımıyla tamamlanmaz.

### Düzenli kalecisi eksik takımların maçları

Aynı maçta başka eksikler de olabilir. Fark tüm kadro güncellemesini ölçer. Küçük örneklemlerden kaleci etkisi çıkarılamaz.

| Kayıt | Pazar | Maç | Log-loss farkı |
|---|---|---:|---:|
| Erken fiyat | 2.5 Alt/Üst | 63 | +0.0003 |
| Erken fiyat | KG | 63 | -0.0023 |
| Erken fiyat | 2.5 Üst + KG Var | 18 | +0.0079 |
