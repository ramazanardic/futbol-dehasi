# İleriye dönük kayıt: tüm dönem

Maçlar başlamadan önce kaydedilen tahminlerin gerçek sonuçlarla karşılaştırması. Kaynak: `data/ileri_kayit/`, üreten: `scripts/ileri_kayit.py` (`ileri-kayit` iş akışı). Haftalık dosyalar: `haftalik/`. Aynı anda kaydedilen oran kıyası: [PIYASA.md](PIYASA.md). [Günlük ilk 1, 3, 5 ve 10](GUNLUK_SIRALAMA.md). Pazar pazar kör test: [KOR_PAZAR.md](KOR_PAZAR.md). Yarı pazarlarında Nesine oranının kapanışa göre değeri: [YARI_KAPANIS.md](YARI_KAPANIS.md).

**Maç önü veri kanıtı:** ESPN ilk 11 416 maç (mevki bilgisi kullanılabilir 335 maç); Premier League FPL durum bilgisi 17 maç. Ham gözlemler `mac_onu.jsonl` dosyalarında; tahmin başarısı sayımına dahil değil.

Pro Motoru maç öncesi 1X2 kaydı: 267. Aynı karar penceresinde sonuçlanan ortak maç: 148. Ortak maçlarda log-loss (Pro / Kapanış): 0.9478 / 0.9449. Eşli fark: örneklem küçük (en az 500 eşli maç gerekir): üstünlük iddiası yok.

**Pro ek lig deneyi:** 4 zaman damgalı kayıt (ARG: 1, USA: 3). Yalnız önceki skorlar; ana performansa ve seçimlere dahil değildir. Ham kayıt: `pro_golge.jsonl`.

[Günlük karneler](gunluk/) · [Haftalık karneler](haftalik/) · [Aylık karneler](aylik/) · [Motor ve oran paneli](PANEL.md)

Kayıtlı maç: 1359, sonucu doğrulanan: 1091, sonuç bekleyen ya da doğrulanamayan: 268. Seçim: 1209.
LiveScore üzerinden doğrulanan sonuç: 474.
Nesine sonuç akışından (ev bilgisayarı, maç koduyla) doğrulanan sonuç: 37.
İki kaynak bağlantısıyla elle doğrulanan sonuç: 28.
İlk yarı skoru doğrulanan: 1077/1091 (İY, İY/MS ve yarı seçimleri yalnız bunlarda sonuçlanır).
Çalışma: 288; Nesine erişilemeyen: 1; ESPN günü okunamayan: 0.
Son sonuç turu (2026-12-20T18:25:01+00:00): 245 arandı, 18 eklendi; 225 bitmiş ESPN maçına eşleşmedi, 5 skor teyidi yok, 0 özet erişim hatası.
Son tur saatine göre açık kayıtlar: 19 başlamamış, 22 ilk 90 dakikada, 227 arama penceresinde ama doğrulanmamış, 0 arama penceresinden eski.

## Pazar bazında isabet ve kalibrasyon

İlk kayıtlar kullanılır. Yarı Motoru, Kapanış Motoru’nun skor dağılımını kullanır. Son iki sütun yalnızca her iki tarafta da fiyat veya tahmin bulunan aynı maçları karşılaştırır. Brier ve log-loss için düşük değer daha iyidir. Taban: hep en sık sonucu söyleyen tahminin isabeti; nadir pazarlarda (5.5/6.5 Üst gibi) isabet bu tabandan ibaret olabilir. Beceri: dönemin gerçek frekanslarını sabit tahmin etmeye göre Brier beceri skoru (0 = tabandan iyi değil, pozitif = daha iyi).

| Motor | Pazar | Maç | İsabet | Taban | Beceri | Brier | Log-loss | Ortak maç | Ortak log-loss (motor / piyasa) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Kapanış | MS (1X2) | 1091 | %54.8 ±3.0 | %43.4 | +0.135 | 0.562 | 0.946 | 1077 | 0.945 / 0.939 |
| Kapanış | 1.5 Alt/Üst | 856 | %77.9 ±2.8 | %77.9 | +0.025 | 0.336 | 0.516 | - | - |
| Kapanış | 2.5 Alt/Üst | 856 | %59.7 ±3.3 | %54.0 | +0.047 | 0.473 | 0.665 | 766 | 0.665 / 0.666 |
| Kapanış | 3.5 Alt/Üst | 856 | %66.1 ±3.2 | %65.0 | +0.041 | 0.436 | 0.628 | - | - |
| Kapanış | KG | 856 | %57.0 ±3.3 | %56.1 | +0.014 | 0.486 | 0.679 | - | - |
| Kapanış | Ev 1.5 Üst | 856 | %65.5 ±3.2 | %56.4 | +0.121 | 0.432 | 0.622 | - | - |
| Kapanış | Dep 1.5 Üst | 856 | %67.3 ±3.1 | %63.4 | +0.093 | 0.421 | 0.608 | - | - |
| Yarı | İY (1X2) | 1077 | %45.8 ±3.0 | %37.0 | +0.070 | 0.616 | 1.016 | - | - |
| Yarı | 2Y (1X2) | 865 | %48.3 ±3.3 | %38.6 | +0.080 | 0.610 | 1.014 | - | - |
| Yarı | İY/MS | 1077 | %35.0 ±2.8 | %26.4 | +0.062 | 0.786 | 1.837 | - | - |
| Yarı | İY 1.5 Üst | 844 | %63.9 ±3.2 | %64.0 | +0.013 | 0.455 | 0.647 | - | - |
| Yarı | 2Y 1.5 Üst | 844 | %56.6 ±3.3 | %53.2 | +0.019 | 0.489 | 0.682 | - | - |
| Yarı | İki Yarıda KG | 844 | %94.1 ±1.6 | %94.1 | +0.003 | 0.111 | 0.223 | - | - |
| Yarı | 5.5 Alt/Üst | 772 | %92.6 ±1.8 | %92.6 | +0.044 | 0.131 | 0.245 | - | - |
| Yarı | 6.5 Alt/Üst | 772 | %97.5 ±1.1 | %97.5 | +0.021 | 0.047 | 0.109 | - | - |
| Yarı | İY 0.5 Üst | 249 | %77.1 ±5.2 | %77.1 | -0.007 | 0.355 | 0.541 | - | - |
| Yarı | İY KG | 249 | %78.7 ±5.1 | %78.7 | -0.007 | 0.337 | 0.520 | - | - |
| Yarı | 2Y KG | 249 | %68.3 ±5.8 | %68.3 | +0.005 | 0.431 | 0.623 | - | - |
| Yarı | İki Yarıda 1.5 Üst | 249 | %78.7 ±5.1 | %78.7 | -0.006 | 0.337 | 0.520 | - | - |
| Yarı | Gol aralığı | 249 | %41.4 ±6.1 | %42.2 | -0.002 | 0.682 | 1.229 | - | - |
| Yarı | İY skoru | 760 | %28.0 ±3.2 | %25.9 | +0.020 | 0.820 | 1.989 | - | - |
| Yarı | 2Y skoru | 760 | %20.4 ±2.9 | %20.8 | +0.007 | 0.871 | 2.279 | - | - |

Kalibrasyon tablolarında gerçekleşenin yanındaki aralık 95% Wilson aralığıdır; tahmin bu aralığın dışındaysa bant "dışında" diye işaretlenir (ortalama sapma düşük olasılık bantlarındaki hatayı gizleyebilir).

### Kalibrasyon: MS (her seçim ayrı) (ortalama sapma %1.1)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 160 | %6.5 | %2.5 (%1.0-6.3) | dışında |
| %10-20 | 452 | %16.0 | %15.0 (%12.0-18.6) | aralıkta |
| %20-30 | 1205 | %25.2 | %25.4 (%23.0-27.9) | aralıkta |
| %30-40 | 534 | %34.4 | %33.0 (%29.1-37.1) | aralıkta |
| %40-50 | 358 | %44.9 | %46.1 (%41.0-51.3) | aralıkta |
| %50-60 | 262 | %54.7 | %56.5 (%50.4-62.4) | aralıkta |
| %60-70 | 152 | %64.4 | %67.1 (%59.3-74.1) | aralıkta |
| %70-80 | 91 | %74.8 | %75.8 (%66.1-83.5) | aralıkta |
| %80-90 | 46 | %85.0 | %89.1 (%77.0-95.3) | aralıkta |
| %90-100 | 13 | %92.9 | %92.3 (%66.7-98.6) | aralıkta |

### Kalibrasyon: 2.5 Üst (ortalama sapma %2.6)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %20-30 | 6 | %29.1 | %16.7 (%3.0-56.4) | aralıkta |
| %30-40 | 47 | %36.4 | %38.3 (%25.8-52.6) | aralıkta |
| %40-50 | 182 | %46.1 | %40.7 (%33.8-47.9) | aralıkta |
| %50-60 | 353 | %54.7 | %53.5 (%48.3-58.7) | aralıkta |
| %60-70 | 195 | %64.4 | %65.6 (%58.7-71.9) | aralıkta |
| %70-80 | 63 | %73.9 | %68.3 (%56.0-78.4) | aralıkta |
| %80-90 | 10 | %82.7 | %90.0 (%59.6-98.2) | aralıkta |

### Kalibrasyon: KG Var (ortalama sapma %0.9)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %20-30 | 1 | %28.1 | %0.0 (%0.0-79.3) | aralıkta |
| %30-40 | 23 | %37.6 | %43.5 (%25.6-63.2) | aralıkta |
| %40-50 | 144 | %46.2 | %48.6 (%40.6-56.7) | aralıkta |
| %50-60 | 491 | %55.2 | %55.6 (%51.2-59.9) | aralıkta |
| %60-70 | 178 | %63.4 | %63.5 (%56.2-70.2) | aralıkta |
| %70-80 | 19 | %72.7 | %73.7 (%51.2-88.2) | aralıkta |

### Kalibrasyon: İY/MS (her seçim ayrı) (ortalama sapma %0.3)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 5508 | %4.4 | %4.4 (%3.9-5.0) | aralıkta |
| %10-20 | 2909 | %14.7 | %14.3 (%13.1-15.6) | aralıkta |
| %20-30 | 707 | %23.8 | %24.2 (%21.2-27.5) | aralıkta |
| %30-40 | 316 | %34.3 | %35.4 (%30.4-40.9) | aralıkta |
| %40-50 | 142 | %44.0 | %45.8 (%37.8-54.0) | aralıkta |
| %50-60 | 66 | %54.0 | %59.1 (%47.0-70.1) | aralıkta |
| %60-70 | 35 | %64.2 | %74.3 (%57.9-85.8) | aralıkta |
| %70-80 | 9 | %74.0 | %55.6 (%26.7-81.1) | aralıkta |
| %80-90 | 1 | %82.2 | %100.0 (%20.7-100.0) | aralıkta |

### Kalibrasyon: İki Yarıda KG Var (ortalama sapma %0.8)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 772 | %5.7 | %6.0 (%4.5-7.9) | aralıkta |
| %10-20 | 72 | %12.0 | %5.6 (%2.2-13.4) | aralıkta |

### Kalibrasyon: 5.5 Üst (ortalama sapma %0.9)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 583 | %5.8 | %4.8 (%3.3-6.9) | aralıkta |
| %10-20 | 164 | %13.3 | %14.0 (%9.5-20.2) | aralıkta |
| %20-30 | 22 | %23.0 | %22.7 (%10.1-43.4) | aralıkta |
| %30-40 | 3 | %32.0 | %33.3 (%6.1-79.2) | aralıkta |

## Seçimler: CLV ve sanal kâr/zarar (sabit 1 birim)

CLV: alınan oran × kapanış adil olasılığı − 1 (pozitif = kapanıştan iyi fiyat alındı). Uzun vadede kârı en iyi öngören ölçü budur; kâr/zarar çok daha gürültülüdür.

| Tür | Seçim | Sonuçlanan | Tutan | Ort. oran | Kâr (birim) | ROI | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 4 | 4 | 1 | 3.54 | -1.95 | −%48.8 ±100.4 | −%26.80 ±5.28 (n 2) |
| Düşük eşikli ayrı liste (EV ≥ -%8; değer değil, beklenen getiri eksi) | 12 | 11 | 1 | 6.54 | -8.05 | −%73.2 ±52.6 | −%24.53 ±9.77 (n 8) |
| Maç başına en olası seçenek (bilgi, oynanmaz) | 1187 | 1052 | 558 | 1.65 | -203.36 | −%19.3 ±4.9 | −%17.85 ±0.34 (n 1084) |
| Motor değerli seçimi (kayıt anındaki eşik) | 4 | 4 | 1 | 3.54 | -1.95 | −%48.8 ±100.4 | −%26.80 ±5.28 (n 2) |
| Anlık Nesine gecikme uyarısı (taze borsa fiyatına göre ≥ %4) | 1 | 1 | 0 | 2.55 | -1.00 | −%100.0 ±0.0 | - (n 0) |
| Yarı Motoru değerli seçimi (İY, İY/MS; kayıt anındaki eşik) | 1 | 1 | 0 | 6.55 | -1.00 | −%100.0 ±0.0 | −%21.20 (n 1) |

### 1,80 dahil, 5,00 hariç seçimler

Aynı seçim farklı türlerde yer alabilir. Satırlar toplanmaz. İsabet ve ROI yalnız sonuçlanan seçimleri, CLV ise sonraki fiyatı bulunan seçimleri kapsar. Az sayıda seçimden kalıcı avantaj çıkarılamaz.

| Tür | Sonuçlanan | İsabet | ROI | CLV sayısı | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 3 | %33.3 | −%31.7 | 1 | −%29.50 |
| Düşük eşikli ayrı liste (EV ≥ -%8; değer değil, beklenen getiri eksi) | 6 | %16.7 | −%50.8 | 6 | −%22.37 |
| Maç başına en olası seçenek (bilgi, oynanmaz) | 137 | %30.7 | −%25.0 | 137 | −%20.31 |
| Motor değerli seçimi (kayıt anındaki eşik) | 3 | %33.3 | −%31.7 | 1 | −%29.50 |
| Anlık Nesine gecikme uyarısı (taze borsa fiyatına göre ≥ %4) | 1 | %0.0 | −%100.0 | 0 | - |

> Sonuçlanan seçim 200'den az olan türlerde ROI tamamen şansa açık; ± aralığı sıfırı içeriyorsa kâr da zarar da kanıt değildir.

## İlk 11 güncellemesi

Geç veya zamanı doğrulanamayan 24 maç ölçüm dışında. Maç öncesi ilk 11 kaydı olan maç: 438; eksik etkisi uygulanan (fiyat ilk 11'den önce alınmış ve düzenli oyuncu eksiği var): 7. Fark: güncel tahminin log-loss'u − ilk tahminin (negatif = güncelleme iyileştirdi). Üreten: `scripts/ilk11_guncelle.py`.

- 388: kadro öncesi olduğu doğrulanmayan fiyat.
- 43: takım geçmişi yetersiz (en az 5 önceki ilk 11 gerekli).

75 dakikalık muhafazakâr sınırı geçmek, fiyatın kadroyu kesin içerdiğini kanıtlamaz.

| Pazar | Maç | Log-loss farkı |
| --- | ---: | ---: |
| MS (1X2) | 7 | -0.0091 ±0.0271 |
| 2.5 Alt/Üst | 2 | +0.0012 ±0.0095 |
| KG | 2 | -0.0030 ±0.0001 |
| İY (1X2) | 7 | -0.0125 ±0.0196 |

### Erken fiyatla kadro deneyi

193 maç önü eşleştirme; 178 doğrulanmış sonuç. Aynı erken fiyatla kadrolu/kadrosuz tahmin; en güncel tahminle kıyas değildir. Yalnız yeni zaman damgalı kayıtlar. Ana tahmin ve seçimler değiştirilmez.

| Pazar | Maç | Log-loss farkı |
| --- | ---: | ---: |
| MS (1X2) | 178 | +0.0021 ±0.0038 |
| 2.5 Alt/Üst | 177 | +0.0009 ±0.0039 |
| KG | 177 | -0.0015 ±0.0024 |
| İY (1X2) | 178 | +0.0013 ±0.0031 |

Birleşik pazar yalnız ilk 11 öncesi gol fiyatı ve iki kayıtlı ortak olasılık varsa ölçülür. Eski kayıtlar tekil olasılıkların çarpımıyla tamamlanmaz.

### Düzenli kalecisi eksik takımların maçları

Aynı maçta başka eksikler de olabilir. Fark tüm kadro güncellemesini ölçer. Küçük örneklemlerden kaleci etkisi çıkarılamaz.

| Kayıt | Pazar | Maç | Log-loss farkı |
|---|---|---:|---:|
| Erken fiyat | 2.5 Alt/Üst | 44 | -0.0037 |
| Erken fiyat | KG | 44 | -0.0056 |
