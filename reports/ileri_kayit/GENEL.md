# İleriye dönük kayıt: tüm dönem

Maçlar başlamadan önce kaydedilen tahminlerin gerçek sonuçlarla karşılaştırması. Kaynak: `data/ileri_kayit/`, üreten: `scripts/ileri_kayit.py` (`ileri-kayit` iş akışı). Haftalık dosyalar: `haftalik/`. Aynı anda kaydedilen oran kıyası: [PIYASA.md](PIYASA.md). [Günlük ilk 1, 3, 5 ve 10](GUNLUK_SIRALAMA.md). Pazar pazar kör test: [KOR_PAZAR.md](KOR_PAZAR.md). Yarı pazarlarında Nesine oranının kapanışa göre değeri: [YARI_KAPANIS.md](YARI_KAPANIS.md).

**Maç önü veri kanıtı:** ESPN ilk 11 520 maç (mevki bilgisi kullanılabilir 424 maç); Premier League FPL durum bilgisi 26 maç. Ham gözlemler `mac_onu.jsonl` dosyalarında; tahmin başarısı sayımına dahil değil.

Pro Motoru maç öncesi 1X2 kaydı: 345. Aynı karar penceresinde sonuçlanan ortak maç: 226. Ortak maçlarda log-loss (Pro / Kapanış): 1.0017 / 0.9955. Eşli fark: örneklem küçük (en az 500 eşli maç gerekir): üstünlük iddiası yok.

**Pro ek lig deneyi:** 4 zaman damgalı kayıt (ARG: 1, USA: 3). Yalnız önceki skorlar; ana performansa ve seçimlere dahil değildir. Ham kayıt: `pro_golge.jsonl`.

[Günlük karneler](gunluk/) · [Haftalık karneler](haftalik/) · [Aylık karneler](aylik/) · [Motor ve oran paneli](PANEL.md)

Kayıtlı maç: 1750, sonucu doğrulanan: 1593, sonuç bekleyen ya da doğrulanamayan: 157. Seçim: 1655.
LiveScore üzerinden doğrulanan sonuç: 706.
Nesine sonuç akışından (maç koduyla) doğrulanan sonuç: 191.
Depodaki football-data lig dosyalarından doğrulanan sonuç: 2.
İki kaynak bağlantısıyla elle doğrulanan sonuç: 28.
İlk yarı skoru doğrulanan: 1574/1593 (İY, İY/MS ve yarı seçimleri yalnız bunlarda sonuçlanır).
Çalışma: 505; Nesine erişilemeyen: 1; ESPN günü okunamayan: 0.
Son sonuç turu (2026-12-27T13:00:00+00:00): 93 arandı, 5 eklendi; 92 bitmiş ESPN maçına eşleşmedi, 1 skor teyidi yok, 0 özet erişim hatası.
Son tur saatine göre açık kayıtlar: 33 başlamamış, 14 ilk 90 dakikada, 88 arama penceresinde ama doğrulanmamış, 22 arama penceresinden eski.

## Pazar bazında isabet ve kalibrasyon

İlk kayıtlar kullanılır. Yarı Motoru, Kapanış Motoru’nun skor dağılımını kullanır. Son iki sütun yalnızca her iki tarafta da fiyat veya tahmin bulunan aynı maçları karşılaştırır. Brier ve log-loss için düşük değer daha iyidir. Taban: hep en sık sonucu söyleyen tahminin isabeti; nadir pazarlarda (5.5/6.5 Üst gibi) isabet bu tabandan ibaret olabilir. Beceri: dönemin gerçek frekanslarını sabit tahmin etmeye göre Brier beceri skoru (0 = tabandan iyi değil, pozitif = daha iyi).

| Motor | Pazar | Maç | İsabet | Taban | Beceri | Brier | Log-loss | Ortak maç | Ortak log-loss (motor / piyasa) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Kapanış | MS (1X2) | 1593 | %53.9 ±2.4 | %43.3 | +0.127 | 0.567 | 0.953 | 1580 | 0.953 / 0.947 |
| Kapanış | 1.5 Alt/Üst | 1185 | %78.1 ±2.4 | %78.1 | +0.026 | 0.334 | 0.514 | - | - |
| Kapanış | 2.5 Alt/Üst | 1185 | %60.1 ±2.8 | %53.8 | +0.049 | 0.473 | 0.665 | 1096 | 0.665 / 0.664 |
| Kapanış | 3.5 Alt/Üst | 1185 | %67.1 ±2.7 | %65.9 | +0.053 | 0.426 | 0.616 | - | - |
| Kapanış | KG | 1185 | %56.5 ±2.8 | %54.9 | +0.016 | 0.487 | 0.680 | - | - |
| Kapanış | Ev 1.5 Üst | 1185 | %64.5 ±2.7 | %55.8 | +0.107 | 0.441 | 0.631 | - | - |
| Kapanış | Dep 1.5 Üst | 1185 | %67.8 ±2.7 | %63.2 | +0.098 | 0.419 | 0.608 | - | - |
| Yarı | İY (1X2) | 1574 | %47.1 ±2.5 | %38.3 | +0.073 | 0.612 | 1.013 | - | - |
| Yarı | 2Y (1X2) | 1362 | %47.1 ±2.7 | %38.8 | +0.069 | 0.616 | 1.024 | - | - |
| Yarı | İY/MS | 1574 | %34.4 ±2.3 | %25.9 | +0.061 | 0.787 | 1.836 | - | - |
| Yarı | İY 1.5 Üst | 1168 | %64.3 ±2.7 | %64.1 | +0.020 | 0.451 | 0.643 | - | - |
| Yarı | 2Y 1.5 Üst | 1168 | %56.5 ±2.8 | %53.3 | +0.018 | 0.489 | 0.682 | - | - |
| Yarı | İki Yarıda KG | 1168 | %94.3 ±1.3 | %94.3 | +0.004 | 0.108 | 0.218 | - | - |
| Yarı | 5.5 Alt/Üst | 1101 | %92.7 ±1.5 | %92.7 | +0.040 | 0.129 | 0.244 | - | - |
| Yarı | 6.5 Alt/Üst | 1101 | %97.5 ±0.9 | %97.5 | +0.023 | 0.048 | 0.112 | - | - |
| Yarı | İY 0.5 Üst | 563 | %72.1 ±3.7 | %72.1 | +0.019 | 0.395 | 0.583 | - | - |
| Yarı | İY KG | 563 | %78.3 ±3.4 | %78.3 | +0.012 | 0.335 | 0.516 | - | - |
| Yarı | 2Y KG | 563 | %73.4 ±3.7 | %73.4 | +0.004 | 0.389 | 0.578 | - | - |
| Yarı | İki Yarıda 1.5 Üst | 563 | %81.9 ±3.2 | %81.9 | +0.017 | 0.292 | 0.464 | - | - |
| Yarı | Gol aralığı | 568 | %44.9 ±4.1 | %45.2 | +0.017 | 0.663 | 1.201 | - | - |
| Yarı | İY skoru | 1084 | %29.3 ±2.7 | %27.4 | +0.021 | 0.818 | 1.998 | - | - |
| Yarı | 2Y skoru | 1084 | %20.4 ±2.4 | %20.6 | +0.008 | 0.870 | 2.269 | - | - |

Kalibrasyon tablolarında gerçekleşenin yanındaki aralık 95% Wilson aralığıdır; tahmin bu aralığın dışındaysa bant "dışında" diye işaretlenir (ortalama sapma düşük olasılık bantlarındaki hatayı gizleyebilir).

### Kalibrasyon: MS (her seçim ayrı) (ortalama sapma %0.8)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 237 | %6.6 | %3.8 (%2.0-7.1) | aralıkta |
| %10-20 | 657 | %16.0 | %15.1 (%12.5-18.0) | aralıkta |
| %20-30 | 1761 | %25.2 | %25.5 (%23.5-27.6) | aralıkta |
| %30-40 | 773 | %34.4 | %34.2 (%30.9-37.6) | aralıkta |
| %40-50 | 514 | %44.8 | %44.2 (%39.9-48.5) | aralıkta |
| %50-60 | 399 | %54.6 | %56.1 (%51.2-60.9) | aralıkta |
| %60-70 | 217 | %64.4 | %65.0 (%58.4-71.0) | aralıkta |
| %70-80 | 136 | %75.0 | %76.5 (%68.7-82.8) | aralıkta |
| %80-90 | 66 | %84.9 | %89.4 (%79.7-94.8) | aralıkta |
| %90-100 | 19 | %92.7 | %89.5 (%68.6-97.1) | aralıkta |

### Kalibrasyon: 2.5 Üst (ortalama sapma %2.6)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %20-30 | 8 | %29.1 | %12.5 (%2.2-47.1) | aralıkta |
| %30-40 | 63 | %36.1 | %38.1 (%27.1-50.4) | aralıkta |
| %40-50 | 244 | %46.0 | %38.9 (%33.0-45.2) | dışında |
| %50-60 | 502 | %54.8 | %54.0 (%49.6-58.3) | aralıkta |
| %60-70 | 277 | %64.2 | %65.3 (%59.6-70.7) | aralıkta |
| %70-80 | 79 | %74.0 | %69.6 (%58.8-78.7) | aralıkta |
| %80-90 | 12 | %82.6 | %83.3 (%55.2-95.3) | aralıkta |

### Kalibrasyon: KG Var (ortalama sapma %0.7)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %20-30 | 1 | %28.1 | %0.0 (%0.0-79.3) | aralıkta |
| %30-40 | 30 | %37.8 | %40.0 (%24.6-57.7) | aralıkta |
| %40-50 | 205 | %46.3 | %46.8 (%40.1-53.7) | aralıkta |
| %50-60 | 685 | %55.3 | %54.5 (%50.7-58.1) | aralıkta |
| %60-70 | 244 | %63.3 | %63.1 (%56.9-68.9) | aralıkta |
| %70-80 | 20 | %72.6 | %75.0 (%53.1-88.8) | aralıkta |

### Kalibrasyon: İY/MS (her seçim ayrı) (ortalama sapma %0.2)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 8043 | %4.4 | %4.3 (%3.9-4.8) | aralıkta |
| %10-20 | 4246 | %14.7 | %14.6 (%13.6-15.7) | aralıkta |
| %20-30 | 1041 | %23.8 | %23.6 (%21.2-26.3) | aralıkta |
| %30-40 | 470 | %34.2 | %34.9 (%30.7-39.3) | aralıkta |
| %40-50 | 202 | %44.1 | %44.6 (%37.9-51.4) | aralıkta |
| %50-60 | 100 | %54.0 | %60.0 (%50.2-69.1) | aralıkta |
| %60-70 | 49 | %64.3 | %73.5 (%59.7-83.8) | aralıkta |
| %70-80 | 14 | %74.4 | %64.3 (%38.8-83.7) | aralıkta |
| %80-90 | 1 | %82.2 | %100.0 (%20.7-100.0) | aralıkta |

### Kalibrasyon: İki Yarıda KG Var (ortalama sapma %0.5)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 1083 | %5.8 | %5.7 (%4.5-7.3) | aralıkta |
| %10-20 | 85 | %11.9 | %5.9 (%2.5-13.0) | aralıkta |

### Kalibrasyon: 5.5 Üst (ortalama sapma %0.8)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 843 | %5.9 | %5.1 (%3.8-6.8) | aralıkta |
| %10-20 | 228 | %13.2 | %12.7 (%9.0-17.7) | aralıkta |
| %20-30 | 27 | %23.3 | %25.9 (%13.2-44.7) | aralıkta |
| %30-40 | 3 | %32.0 | %33.3 (%6.1-79.2) | aralıkta |

## Seçimler: CLV ve sanal kâr/zarar (sabit 1 birim)

CLV: alınan oran × kapanış adil olasılığı − 1 (pozitif = kapanıştan iyi fiyat alındı). Uzun vadede kârı en iyi öngören ölçü budur; kâr/zarar çok daha gürültülüdür.

| Tür | Seçim | Sonuçlanan | Tutan | Ort. oran | Kâr (birim) | ROI | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 5 | 5 | 1 | 3.65 | -2.95 | −%59.0 ±80.4 | −%24.43 ±5.56 (n 3) |
| Düşük eşikli ayrı liste (EV ≥ -%8; değer değil, beklenen getiri eksi) | 24 | 23 | 6 | 5.21 | -7.99 | −%34.7 ±49.6 | −%20.37 ±4.72 (n 20) |
| Maç başına en olası seçenek (bilgi, oynanmaz) | 1619 | 1560 | 853 | 1.60 | -286.51 | −%18.4 ±3.9 | −%17.61 ±0.28 (n 1495) |
| Motor değerli seçimi (kayıt anındaki eşik) | 5 | 5 | 1 | 3.65 | -2.95 | −%59.0 ±80.4 | −%24.43 ±5.56 (n 3) |
| Anlık Nesine gecikme uyarısı (taze borsa fiyatına göre ≥ %4) | 1 | 1 | 0 | 2.55 | -1.00 | −%100.0 ±0.0 | - (n 0) |
| Yarı Motoru değerli seçimi (İY, İY/MS; kayıt anındaki eşik) | 1 | 1 | 0 | 6.55 | -1.00 | −%100.0 ±0.0 | −%21.20 (n 1) |

### 1,80 dahil, 5,00 hariç seçimler

Aynı seçim farklı türlerde yer alabilir. Satırlar toplanmaz. İsabet ve ROI yalnız sonuçlanan seçimleri, CLV ise sonraki fiyatı bulunan seçimleri kapsar. Az sayıda seçimden kalıcı avantaj çıkarılamaz.

| Tür | Sonuçlanan | İsabet | ROI | CLV sayısı | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 4 | %25.0 | −%48.8 | 2 | −%24.59 |
| Düşük eşikli ayrı liste (EV ≥ -%8; değer değil, beklenen getiri eksi) | 13 | %30.8 | −%9.9 | 14 | −%19.17 |
| Maç başına en olası seçenek (bilgi, oynanmaz) | 190 | %32.6 | −%24.7 | 184 | −%19.42 |
| Motor değerli seçimi (kayıt anındaki eşik) | 4 | %25.0 | −%48.8 | 2 | −%24.59 |
| Anlık Nesine gecikme uyarısı (taze borsa fiyatına göre ≥ %4) | 1 | %0.0 | −%100.0 | 0 | - |

> Sonuçlanan seçim 200'den az olan türlerde ROI tamamen şansa açık; ± aralığı sıfırı içeriyorsa kâr da zarar da kanıt değildir.

## İlk 11 güncellemesi

Geç veya zamanı doğrulanamayan 24 maç ölçüm dışında. Maç öncesi ilk 11 kaydı olan maç: 538; eksik etkisi uygulanan (fiyat ilk 11'den önce alınmış ve düzenli oyuncu eksiği var): 11. Fark: güncel tahminin log-loss'u − ilk tahminin (negatif = güncelleme iyileştirdi). Üreten: `scripts/ilk11_guncelle.py`.

- 478: kadro öncesi olduğu doğrulanmayan fiyat.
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

279 maç önü eşleştirme; 274 doğrulanmış sonuç. Aynı erken fiyatla kadrolu/kadrosuz tahmin; en güncel tahminle kıyas değildir. Yalnız yeni zaman damgalı kayıtlar. Ana tahmin ve seçimler değiştirilmez.

| Pazar | Maç | Log-loss farkı |
| --- | ---: | ---: |
| MS (1X2) | 274 | +0.0032 ±0.0030 |
| 2.5 Alt/Üst | 273 | +0.0002 ±0.0030 |
| KG | 273 | -0.0011 ±0.0019 |
| 2.5 Üst + KG Var | 89 | +0.0003 ±0.0041 |
| İY (1X2) | 274 | +0.0011 ±0.0024 |

Birleşik pazar yalnız ilk 11 öncesi gol fiyatı ve iki kayıtlı ortak olasılık varsa ölçülür. Eski kayıtlar tekil olasılıkların çarpımıyla tamamlanmaz.

### Düzenli kalecisi eksik takımların maçları

Aynı maçta başka eksikler de olabilir. Fark tüm kadro güncellemesini ölçer. Küçük örneklemlerden kaleci etkisi çıkarılamaz.

| Kayıt | Pazar | Maç | Log-loss farkı |
|---|---|---:|---:|
| Erken fiyat | 2.5 Alt/Üst | 60 | -0.0017 |
| Erken fiyat | KG | 60 | -0.0025 |
| Erken fiyat | 2.5 Üst + KG Var | 15 | +0.0044 |
