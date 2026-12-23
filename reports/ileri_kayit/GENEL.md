# İleriye dönük kayıt: tüm dönem

Maçlar başlamadan önce kaydedilen tahminlerin gerçek sonuçlarla karşılaştırması. Kaynak: `data/ileri_kayit/`, üreten: `scripts/ileri_kayit.py` (`ileri-kayit` iş akışı). Haftalık dosyalar: `haftalik/`. Aynı anda kaydedilen oran kıyası: [PIYASA.md](PIYASA.md). [Günlük ilk 1, 3, 5 ve 10](GUNLUK_SIRALAMA.md). Pazar pazar kör test: [KOR_PAZAR.md](KOR_PAZAR.md). Yarı pazarlarında Nesine oranının kapanışa göre değeri: [YARI_KAPANIS.md](YARI_KAPANIS.md).

**Maç önü veri kanıtı:** ESPN ilk 11 443 maç (mevki bilgisi kullanılabilir 357 maç); Premier League FPL durum bilgisi 18 maç. Ham gözlemler `mac_onu.jsonl` dosyalarında; tahmin başarısı sayımına dahil değil.

Pro Motoru maç öncesi 1X2 kaydı: 281. Aynı karar penceresinde sonuçlanan ortak maç: 170. Ortak maçlarda log-loss (Pro / Kapanış): 0.9541 / 0.9455. Eşli fark: örneklem küçük (en az 500 eşli maç gerekir): üstünlük iddiası yok.

**Pro ek lig deneyi:** 4 zaman damgalı kayıt (ARG: 1, USA: 3). Yalnız önceki skorlar; ana performansa ve seçimlere dahil değildir. Ham kayıt: `pro_golge.jsonl`.

[Günlük karneler](gunluk/) · [Haftalık karneler](haftalik/) · [Aylık karneler](aylik/) · [Motor ve oran paneli](PANEL.md)

Kayıtlı maç: 1475, sonucu doğrulanan: 1295, sonuç bekleyen ya da doğrulanamayan: 180. Seçim: 1351.
LiveScore üzerinden doğrulanan sonuç: 638.
Nesine sonuç akışından (ev bilgisayarı, maç koduyla) doğrulanan sonuç: 37.
İki kaynak bağlantısıyla elle doğrulanan sonuç: 28.
İlk yarı skoru doğrulanan: 1280/1295 (İY, İY/MS ve yarı seçimleri yalnız bunlarda sonuçlanır).
Çalışma: 373; Nesine erişilemeyen: 1; ESPN günü okunamayan: 0.
Son sonuç turu (2026-12-23T09:31:33+00:00): 127 arandı, 0 eklendi; 125 bitmiş ESPN maçına eşleşmedi, 2 skor teyidi yok, 0 özet erişim hatası.
Son tur saatine göre açık kayıtlar: 48 başlamamış, 3 ilk 90 dakikada, 127 arama penceresinde ama doğrulanmamış, 2 arama penceresinden eski.

## Pazar bazında isabet ve kalibrasyon

İlk kayıtlar kullanılır. Yarı Motoru, Kapanış Motoru’nun skor dağılımını kullanır. Son iki sütun yalnızca her iki tarafta da fiyat veya tahmin bulunan aynı maçları karşılaştırır. Brier ve log-loss için düşük değer daha iyidir. Taban: hep en sık sonucu söyleyen tahminin isabeti; nadir pazarlarda (5.5/6.5 Üst gibi) isabet bu tabandan ibaret olabilir. Beceri: dönemin gerçek frekanslarını sabit tahmin etmeye göre Brier beceri skoru (0 = tabandan iyi değil, pozitif = daha iyi).

| Motor | Pazar | Maç | İsabet | Taban | Beceri | Brier | Log-loss | Ortak maç | Ortak log-loss (motor / piyasa) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Kapanış | MS (1X2) | 1295 | %54.1 ±2.7 | %43.7 | +0.130 | 0.564 | 0.949 | 1282 | 0.948 / 0.942 |
| Kapanış | 1.5 Alt/Üst | 1003 | %77.7 ±2.6 | %77.7 | +0.022 | 0.339 | 0.521 | - | - |
| Kapanış | 2.5 Alt/Üst | 1003 | %59.7 ±3.0 | %53.6 | +0.048 | 0.473 | 0.666 | 914 | 0.665 / 0.666 |
| Kapanış | 3.5 Alt/Üst | 1003 | %66.6 ±2.9 | %65.4 | +0.051 | 0.429 | 0.620 | - | - |
| Kapanış | KG | 1003 | %56.8 ±3.1 | %55.8 | +0.013 | 0.487 | 0.680 | - | - |
| Kapanış | Ev 1.5 Üst | 1003 | %64.0 ±3.0 | %56.2 | +0.102 | 0.442 | 0.633 | - | - |
| Kapanış | Dep 1.5 Üst | 1003 | %67.8 ±2.9 | %63.3 | +0.101 | 0.417 | 0.605 | - | - |
| Yarı | İY (1X2) | 1280 | %46.5 ±2.7 | %37.5 | +0.071 | 0.615 | 1.016 | - | - |
| Yarı | 2Y (1X2) | 1068 | %47.8 ±3.0 | %38.5 | +0.071 | 0.616 | 1.023 | - | - |
| Yarı | İY/MS | 1280 | %34.4 ±2.6 | %26.2 | +0.061 | 0.786 | 1.839 | - | - |
| Yarı | İY 1.5 Üst | 990 | %65.1 ±3.0 | %64.8 | +0.018 | 0.448 | 0.639 | - | - |
| Yarı | 2Y 1.5 Üst | 990 | %56.5 ±3.1 | %52.5 | +0.016 | 0.491 | 0.684 | - | - |
| Yarı | İki Yarıda KG | 990 | %94.0 ±1.5 | %94.0 | +0.002 | 0.112 | 0.225 | - | - |
| Yarı | 5.5 Alt/Üst | 919 | %92.4 ±1.7 | %92.4 | +0.044 | 0.135 | 0.250 | - | - |
| Yarı | 6.5 Alt/Üst | 919 | %97.2 ±1.1 | %97.2 | +0.021 | 0.054 | 0.120 | - | - |
| Yarı | İY 0.5 Üst | 384 | %72.1 ±4.5 | %72.1 | +0.022 | 0.393 | 0.581 | - | - |
| Yarı | İY KG | 384 | %80.2 ±4.0 | %80.2 | +0.005 | 0.316 | 0.495 | - | - |
| Yarı | 2Y KG | 384 | %69.3 ±4.6 | %69.3 | +0.000 | 0.426 | 0.617 | - | - |
| Yarı | İki Yarıda 1.5 Üst | 384 | %81.0 ±3.9 | %81.0 | +0.020 | 0.302 | 0.476 | - | - |
| Yarı | Gol aralığı | 385 | %43.1 ±4.9 | %43.6 | +0.011 | 0.675 | 1.219 | - | - |
| Yarı | İY skoru | 906 | %29.5 ±3.0 | %27.3 | +0.020 | 0.815 | 1.978 | - | - |
| Yarı | 2Y skoru | 906 | %19.6 ±2.6 | %19.9 | +0.008 | 0.873 | 2.284 | - | - |

Kalibrasyon tablolarında gerçekleşenin yanındaki aralık 95% Wilson aralığıdır; tahmin bu aralığın dışındaysa bant "dışında" diye işaretlenir (ortalama sapma düşük olasılık bantlarındaki hatayı gizleyebilir).

### Kalibrasyon: MS (her seçim ayrı) (ortalama sapma %1.0)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 198 | %6.5 | %3.5 (%1.7-7.1) | aralıkta |
| %10-20 | 534 | %16.1 | %14.8 (%12.0-18.1) | aralıkta |
| %20-30 | 1418 | %25.2 | %25.7 (%23.5-28.1) | aralıkta |
| %30-40 | 643 | %34.4 | %33.6 (%30.0-37.3) | aralıkta |
| %40-50 | 424 | %44.8 | %45.0 (%40.4-49.8) | aralıkta |
| %50-60 | 316 | %54.6 | %54.7 (%49.2-60.1) | aralıkta |
| %60-70 | 169 | %64.6 | %68.0 (%60.7-74.6) | aralıkta |
| %70-80 | 112 | %75.0 | %75.9 (%67.2-82.9) | aralıkta |
| %80-90 | 54 | %84.9 | %90.7 (%80.1-96.0) | aralıkta |
| %90-100 | 17 | %92.7 | %88.2 (%65.7-96.7) | aralıkta |

### Kalibrasyon: 2.5 Üst (ortalama sapma %2.7)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %20-30 | 7 | %29.1 | %14.3 (%2.6-51.3) | aralıkta |
| %30-40 | 52 | %36.2 | %38.5 (%26.5-52.0) | aralıkta |
| %40-50 | 216 | %46.1 | %39.8 (%33.5-46.5) | aralıkta |
| %50-60 | 422 | %54.8 | %53.3 (%48.5-58.0) | aralıkta |
| %60-70 | 224 | %64.4 | %65.6 (%59.2-71.5) | aralıkta |
| %70-80 | 71 | %73.8 | %70.4 (%59.0-79.8) | aralıkta |
| %80-90 | 11 | %82.6 | %81.8 (%52.3-94.9) | aralıkta |

### Kalibrasyon: KG Var (ortalama sapma %1.0)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %20-30 | 1 | %28.1 | %0.0 (%0.0-79.3) | aralıkta |
| %30-40 | 25 | %37.7 | %44.0 (%26.7-62.9) | aralıkta |
| %40-50 | 174 | %46.3 | %48.3 (%41.0-55.7) | aralıkta |
| %50-60 | 577 | %55.2 | %55.6 (%51.6-59.6) | aralıkta |
| %60-70 | 206 | %63.4 | %62.6 (%55.8-68.9) | aralıkta |
| %70-80 | 20 | %72.6 | %75.0 (%53.1-88.8) | aralıkta |

### Kalibrasyon: İY/MS (her seçim ayrı) (ortalama sapma %0.2)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 6536 | %4.4 | %4.4 (%3.9-4.9) | aralıkta |
| %10-20 | 3466 | %14.7 | %14.6 (%13.4-15.8) | aralıkta |
| %20-30 | 847 | %23.8 | %23.6 (%20.9-26.6) | aralıkta |
| %30-40 | 370 | %34.2 | %34.1 (%29.4-39.0) | aralıkta |
| %40-50 | 165 | %44.2 | %45.5 (%38.0-53.1) | aralıkta |
| %50-60 | 82 | %54.0 | %62.2 (%51.4-71.9) | aralıkta |
| %60-70 | 41 | %64.1 | %73.2 (%58.1-84.3) | aralıkta |
| %70-80 | 12 | %74.1 | %58.3 (%32.0-80.7) | aralıkta |
| %80-90 | 1 | %82.2 | %100.0 (%20.7-100.0) | aralıkta |

### Kalibrasyon: İki Yarıda KG Var (ortalama sapma %0.8)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 911 | %5.7 | %6.0 (%4.7-7.8) | aralıkta |
| %10-20 | 79 | %12.0 | %5.1 (%2.0-12.3) | aralıkta |

### Kalibrasyon: 5.5 Üst (ortalama sapma %0.8)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 702 | %5.8 | %5.1 (%3.7-7.0) | aralıkta |
| %10-20 | 190 | %13.3 | %14.2 (%10.0-19.9) | aralıkta |
| %20-30 | 24 | %23.2 | %25.0 (%12.0-44.9) | aralıkta |
| %30-40 | 3 | %32.0 | %33.3 (%6.1-79.2) | aralıkta |

## Seçimler: CLV ve sanal kâr/zarar (sabit 1 birim)

CLV: alınan oran × kapanış adil olasılığı − 1 (pozitif = kapanıştan iyi fiyat alındı). Uzun vadede kârı en iyi öngören ölçü budur; kâr/zarar çok daha gürültülüdür.

| Tür | Seçim | Sonuçlanan | Tutan | Ort. oran | Kâr (birim) | ROI | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 5 | 5 | 2 | 3.60 | +0.89 | +%17.8 ±151.9 | −%23.40 ±7.33 (n 3) |
| Düşük eşikli ayrı liste (EV ≥ -%8; değer değil, beklenen getiri eksi) | 19 | 17 | 3 | 5.80 | -8.41 | −%49.5 ±57.5 | −%20.21 ±6.23 (n 15) |
| Maç başına en olası seçenek (bilgi, oynanmaz) | 1321 | 1218 | 652 | 1.62 | -237.09 | −%19.5 ±4.5 | −%17.78 ±0.33 (n 1201) |
| Motor değerli seçimi (kayıt anındaki eşik) | 4 | 4 | 1 | 3.54 | -1.95 | −%48.8 ±100.4 | −%26.80 ±5.28 (n 2) |
| Anlık Nesine gecikme uyarısı (taze borsa fiyatına göre ≥ %4) | 1 | 1 | 0 | 2.55 | -1.00 | −%100.0 ±0.0 | - (n 0) |
| Yarı Motoru değerli seçimi (İY, İY/MS; kayıt anındaki eşik) | 1 | 1 | 0 | 6.55 | -1.00 | −%100.0 ±0.0 | −%21.20 (n 1) |

### 1,80 dahil, 5,00 hariç seçimler

Aynı seçim farklı türlerde yer alabilir. Satırlar toplanmaz. İsabet ve ROI yalnız sonuçlanan seçimleri, CLV ise sonraki fiyatı bulunan seçimleri kapsar. Az sayıda seçimden kalıcı avantaj çıkarılamaz.

| Tür | Sonuçlanan | İsabet | ROI | CLV sayısı | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 4 | %50.0 | +%47.2 | 2 | −%23.05 |
| Düşük eşikli ayrı liste (EV ≥ -%8; değer değil, beklenen getiri eksi) | 9 | %22.2 | −%21.9 | 10 | −%19.06 |
| Maç başına en olası seçenek (bilgi, oynanmaz) | 147 | %30.6 | −%26.0 | 150 | −%19.82 |
| Motor değerli seçimi (kayıt anındaki eşik) | 3 | %33.3 | −%31.7 | 1 | −%29.50 |
| Anlık Nesine gecikme uyarısı (taze borsa fiyatına göre ≥ %4) | 1 | %0.0 | −%100.0 | 0 | - |

> Sonuçlanan seçim 200'den az olan türlerde ROI tamamen şansa açık; ± aralığı sıfırı içeriyorsa kâr da zarar da kanıt değildir.

## İlk 11 güncellemesi

Geç veya zamanı doğrulanamayan 24 maç ölçüm dışında. Maç öncesi ilk 11 kaydı olan maç: 463; eksik etkisi uygulanan (fiyat ilk 11'den önce alınmış ve düzenli oyuncu eksiği var): 7. Fark: güncel tahminin log-loss'u − ilk tahminin (negatif = güncelleme iyileştirdi). Üreten: `scripts/ilk11_guncelle.py`.

- 407: kadro öncesi olduğu doğrulanmayan fiyat.
- 49: takım geçmişi yetersiz (en az 5 önceki ilk 11 gerekli).

75 dakikalık muhafazakâr sınırı geçmek, fiyatın kadroyu kesin içerdiğini kanıtlamaz.

| Pazar | Maç | Log-loss farkı |
| --- | ---: | ---: |
| MS (1X2) | 7 | -0.0091 ±0.0271 |
| 2.5 Alt/Üst | 2 | +0.0012 ±0.0095 |
| KG | 2 | -0.0030 ±0.0001 |
| İY (1X2) | 7 | -0.0125 ±0.0196 |

### Erken fiyatla kadro deneyi

209 maç önü eşleştirme; 205 doğrulanmış sonuç. Aynı erken fiyatla kadrolu/kadrosuz tahmin; en güncel tahminle kıyas değildir. Yalnız yeni zaman damgalı kayıtlar. Ana tahmin ve seçimler değiştirilmez.

| Pazar | Maç | Log-loss farkı |
| --- | ---: | ---: |
| MS (1X2) | 205 | +0.0023 ±0.0034 |
| 2.5 Alt/Üst | 204 | +0.0004 ±0.0036 |
| KG | 204 | -0.0018 ±0.0022 |
| 2.5 Üst + KG Var | 20 | -0.0021 ±0.0068 |
| İY (1X2) | 205 | +0.0012 ±0.0028 |

Birleşik pazar yalnız ilk 11 öncesi gol fiyatı ve iki kayıtlı ortak olasılık varsa ölçülür. Eski kayıtlar tekil olasılıkların çarpımıyla tamamlanmaz.

### Düzenli kalecisi eksik takımların maçları

Aynı maçta başka eksikler de olabilir. Fark tüm kadro güncellemesini ölçer. Küçük örneklemlerden kaleci etkisi çıkarılamaz.

| Kayıt | Pazar | Maç | Log-loss farkı |
|---|---|---:|---:|
| Erken fiyat | 2.5 Alt/Üst | 47 | -0.0018 |
| Erken fiyat | KG | 47 | -0.0052 |
| Erken fiyat | 2.5 Üst + KG Var | 2 | +0.0070 |
