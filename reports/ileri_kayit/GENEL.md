# İleriye dönük kayıt: tüm dönem

Maçlar başlamadan önce kaydedilen tahminlerin gerçek sonuçlarla karşılaştırması. Kaynak: `data/ileri_kayit/`, üreten: `scripts/ileri_kayit.py` (`ileri-kayit` iş akışı). Haftalık dosyalar: `haftalik/`. Aynı anda kaydedilen oran kıyası: [PIYASA.md](PIYASA.md). [Günlük ilk 1, 3, 5 ve 10](GUNLUK_SIRALAMA.md). Pazar pazar kör test: [KOR_PAZAR.md](KOR_PAZAR.md). Yarı pazarlarında Nesine oranının kapanışa göre değeri: [YARI_KAPANIS.md](YARI_KAPANIS.md).

**Maç önü veri kanıtı:** ESPN ilk 11 443 maç (mevki bilgisi kullanılabilir 357 maç); Premier League FPL durum bilgisi 18 maç. Ham gözlemler `mac_onu.jsonl` dosyalarında; tahmin başarısı sayımına dahil değil.

Pro Motoru maç öncesi 1X2 kaydı: 275. Aynı karar penceresinde sonuçlanan ortak maç: 167. Ortak maçlarda log-loss (Pro / Kapanış): 0.9515 / 0.9430. Eşli fark: örneklem küçük (en az 500 eşli maç gerekir): üstünlük iddiası yok.

**Pro ek lig deneyi:** 4 zaman damgalı kayıt (ARG: 1, USA: 3). Yalnız önceki skorlar; ana performansa ve seçimlere dahil değildir. Ham kayıt: `pro_golge.jsonl`.

[Günlük karneler](gunluk/) · [Haftalık karneler](haftalik/) · [Aylık karneler](aylik/) · [Motor ve oran paneli](PANEL.md)

Kayıtlı maç: 1464, sonucu doğrulanan: 1160, sonuç bekleyen ya da doğrulanamayan: 304. Seçim: 1311.
LiveScore üzerinden doğrulanan sonuç: 506.
Nesine sonuç akışından (ev bilgisayarı, maç koduyla) doğrulanan sonuç: 37.
İki kaynak bağlantısıyla elle doğrulanan sonuç: 28.
İlk yarı skoru doğrulanan: 1145/1160 (İY, İY/MS ve yarı seçimleri yalnız bunlarda sonuçlanır).
Çalışma: 356; Nesine erişilemeyen: 1; ESPN günü okunamayan: 0.
Son sonuç turu (2026-12-22T21:00:07+00:00): 297 arandı, 5 eklendi; 285 bitmiş ESPN maçına eşleşmedi, 8 skor teyidi yok, 0 özet erişim hatası.
Son tur saatine göre açık kayıtlar: 1 başlamamış, 7 ilk 90 dakikada, 292 arama penceresinde ama doğrulanmamış, 4 arama penceresinden eski.

## Pazar bazında isabet ve kalibrasyon

İlk kayıtlar kullanılır. Yarı Motoru, Kapanış Motoru’nun skor dağılımını kullanır. Son iki sütun yalnızca her iki tarafta da fiyat veya tahmin bulunan aynı maçları karşılaştırır. Brier ve log-loss için düşük değer daha iyidir. Taban: hep en sık sonucu söyleyen tahminin isabeti; nadir pazarlarda (5.5/6.5 Üst gibi) isabet bu tabandan ibaret olabilir. Beceri: dönemin gerçek frekanslarını sabit tahmin etmeye göre Brier beceri skoru (0 = tabandan iyi değil, pozitif = daha iyi).

| Motor | Pazar | Maç | İsabet | Taban | Beceri | Brier | Log-loss | Ortak maç | Ortak log-loss (motor / piyasa) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Kapanış | MS (1X2) | 1160 | %54.7 ±2.9 | %43.4 | +0.138 | 0.560 | 0.942 | 1146 | 0.941 / 0.935 |
| Kapanış | 1.5 Alt/Üst | 908 | %77.9 ±2.7 | %77.9 | +0.021 | 0.337 | 0.519 | - | - |
| Kapanış | 2.5 Alt/Üst | 908 | %59.9 ±3.2 | %53.9 | +0.048 | 0.473 | 0.665 | 818 | 0.665 / 0.666 |
| Kapanış | 3.5 Alt/Üst | 908 | %66.2 ±3.1 | %65.1 | +0.046 | 0.434 | 0.624 | - | - |
| Kapanış | KG | 908 | %57.2 ±3.2 | %55.9 | +0.016 | 0.485 | 0.678 | - | - |
| Kapanış | Ev 1.5 Üst | 908 | %65.1 ±3.1 | %56.3 | +0.112 | 0.437 | 0.627 | - | - |
| Kapanış | Dep 1.5 Üst | 908 | %67.5 ±3.0 | %63.2 | +0.101 | 0.418 | 0.606 | - | - |
| Yarı | İY (1X2) | 1145 | %46.4 ±2.9 | %37.1 | +0.075 | 0.613 | 1.012 | - | - |
| Yarı | 2Y (1X2) | 933 | %48.2 ±3.2 | %38.7 | +0.077 | 0.612 | 1.017 | - | - |
| Yarı | İY/MS | 1145 | %34.8 ±2.8 | %26.2 | +0.065 | 0.784 | 1.834 | - | - |
| Yarı | İY 1.5 Üst | 895 | %64.0 ±3.1 | %64.0 | +0.016 | 0.453 | 0.645 | - | - |
| Yarı | 2Y 1.5 Üst | 895 | %56.6 ±3.2 | %53.0 | +0.016 | 0.490 | 0.683 | - | - |
| Yarı | İki Yarıda KG | 895 | %94.1 ±1.5 | %94.1 | +0.002 | 0.111 | 0.223 | - | - |
| Yarı | 5.5 Alt/Üst | 824 | %92.2 ±1.8 | %92.2 | +0.047 | 0.137 | 0.253 | - | - |
| Yarı | 6.5 Alt/Üst | 824 | %97.2 ±1.1 | %97.2 | +0.024 | 0.053 | 0.119 | - | - |
| Yarı | İY 0.5 Üst | 300 | %75.3 ±4.9 | %75.3 | +0.014 | 0.366 | 0.552 | - | - |
| Yarı | İY KG | 300 | %79.0 ±4.6 | %79.0 | -0.000 | 0.332 | 0.513 | - | - |
| Yarı | 2Y KG | 300 | %68.3 ±5.3 | %68.3 | +0.004 | 0.431 | 0.623 | - | - |
| Yarı | İki Yarıda 1.5 Üst | 300 | %79.7 ±4.6 | %79.7 | +0.009 | 0.321 | 0.500 | - | - |
| Yarı | Gol aralığı | 301 | %41.9 ±5.6 | %42.5 | +0.006 | 0.682 | 1.235 | - | - |
| Yarı | İY skoru | 811 | %28.9 ±3.1 | %26.4 | +0.022 | 0.818 | 1.989 | - | - |
| Yarı | 2Y skoru | 811 | %20.1 ±2.8 | %20.3 | +0.007 | 0.872 | 2.281 | - | - |

Kalibrasyon tablolarında gerçekleşenin yanındaki aralık 95% Wilson aralığıdır; tahmin bu aralığın dışındaysa bant "dışında" diye işaretlenir (ortalama sapma düşük olasılık bantlarındaki hatayı gizleyebilir).

### Kalibrasyon: MS (her seçim ayrı) (ortalama sapma %1.2)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 176 | %6.5 | %2.3 (%0.9-5.7) | dışında |
| %10-20 | 483 | %16.1 | %14.7 (%11.8-18.1) | aralıkta |
| %20-30 | 1273 | %25.1 | %25.6 (%23.3-28.1) | aralıkta |
| %30-40 | 568 | %34.4 | %33.1 (%29.4-37.1) | aralıkta |
| %40-50 | 375 | %44.9 | %45.6 (%40.6-50.7) | aralıkta |
| %50-60 | 282 | %54.7 | %56.0 (%50.2-61.7) | aralıkta |
| %60-70 | 161 | %64.5 | %67.1 (%59.5-73.9) | aralıkta |
| %70-80 | 96 | %74.8 | %77.1 (%67.7-84.4) | aralıkta |
| %80-90 | 51 | %84.9 | %90.2 (%79.0-95.7) | aralıkta |
| %90-100 | 15 | %92.9 | %93.3 (%70.2-98.8) | aralıkta |

### Kalibrasyon: 2.5 Üst (ortalama sapma %2.7)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %20-30 | 6 | %29.1 | %16.7 (%3.0-56.4) | aralıkta |
| %30-40 | 48 | %36.4 | %39.6 (%27.0-53.7) | aralıkta |
| %40-50 | 195 | %46.1 | %39.5 (%32.9-46.5) | aralıkta |
| %50-60 | 375 | %54.7 | %53.6 (%48.5-58.6) | aralıkta |
| %60-70 | 206 | %64.4 | %65.5 (%58.8-71.7) | aralıkta |
| %70-80 | 67 | %73.9 | %70.1 (%58.3-79.8) | aralıkta |
| %80-90 | 11 | %82.6 | %81.8 (%52.3-94.9) | aralıkta |

### Kalibrasyon: KG Var (ortalama sapma %0.8)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %20-30 | 1 | %28.1 | %0.0 (%0.0-79.3) | aralıkta |
| %30-40 | 24 | %37.7 | %41.7 (%24.5-61.2) | aralıkta |
| %40-50 | 156 | %46.3 | %48.1 (%40.4-55.9) | aralıkta |
| %50-60 | 519 | %55.2 | %55.5 (%51.2-59.7) | aralıkta |
| %60-70 | 189 | %63.4 | %64.0 (%57.0-70.5) | aralıkta |
| %70-80 | 19 | %72.7 | %73.7 (%51.2-88.2) | aralıkta |

### Kalibrasyon: İY/MS (her seçim ayrı) (ortalama sapma %0.3)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 5862 | %4.4 | %4.4 (%3.9-4.9) | aralıkta |
| %10-20 | 3086 | %14.7 | %14.4 (%13.2-15.7) | aralıkta |
| %20-30 | 746 | %23.8 | %23.7 (%20.8-26.9) | aralıkta |
| %30-40 | 338 | %34.2 | %34.9 (%30.0-40.1) | aralıkta |
| %40-50 | 152 | %44.1 | %45.4 (%37.7-53.3) | aralıkta |
| %50-60 | 71 | %54.0 | %62.0 (%50.3-72.4) | aralıkta |
| %60-70 | 39 | %64.2 | %74.4 (%58.9-85.4) | aralıkta |
| %70-80 | 10 | %74.6 | %60.0 (%31.3-83.2) | aralıkta |
| %80-90 | 1 | %82.2 | %100.0 (%20.7-100.0) | aralıkta |

### Kalibrasyon: İki Yarıda KG Var (ortalama sapma %0.8)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 820 | %5.7 | %6.0 (%4.5-7.8) | aralıkta |
| %10-20 | 75 | %12.0 | %5.3 (%2.1-12.9) | aralıkta |

### Kalibrasyon: 5.5 Üst (ortalama sapma %1.0)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 621 | %5.8 | %5.0 (%3.5-7.0) | aralıkta |
| %10-20 | 176 | %13.3 | %14.8 (%10.3-20.8) | aralıkta |
| %20-30 | 24 | %23.2 | %25.0 (%12.0-44.9) | aralıkta |
| %30-40 | 3 | %32.0 | %33.3 (%6.1-79.2) | aralıkta |

## Seçimler: CLV ve sanal kâr/zarar (sabit 1 birim)

CLV: alınan oran × kapanış adil olasılığı − 1 (pozitif = kapanıştan iyi fiyat alındı). Uzun vadede kârı en iyi öngören ölçü budur; kâr/zarar çok daha gürültülüdür.

| Tür | Seçim | Sonuçlanan | Tutan | Ort. oran | Kâr (birim) | ROI | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 5 | 5 | 2 | 3.60 | +0.89 | +%17.8 ±151.9 | −%23.40 ±7.33 (n 3) |
| Düşük eşikli ayrı liste (EV ≥ -%8; değer değil, beklenen getiri eksi) | 18 | 13 | 1 | 6.37 | -10.05 | −%77.3 ±44.5 | −%19.99 ±6.70 (n 14) |
| Maç başına en olası seçenek (bilgi, oynanmaz) | 1282 | 1124 | 603 | 1.64 | -214.05 | −%19.0 ±4.7 | −%17.76 ±0.33 (n 1173) |
| Motor değerli seçimi (kayıt anındaki eşik) | 4 | 4 | 1 | 3.54 | -1.95 | −%48.8 ±100.4 | −%26.80 ±5.28 (n 2) |
| Anlık Nesine gecikme uyarısı (taze borsa fiyatına göre ≥ %4) | 1 | 1 | 0 | 2.55 | -1.00 | −%100.0 ±0.0 | - (n 0) |
| Yarı Motoru değerli seçimi (İY, İY/MS; kayıt anındaki eşik) | 1 | 1 | 0 | 6.55 | -1.00 | −%100.0 ±0.0 | −%21.20 (n 1) |

### 1,80 dahil, 5,00 hariç seçimler

Aynı seçim farklı türlerde yer alabilir. Satırlar toplanmaz. İsabet ve ROI yalnız sonuçlanan seçimleri, CLV ise sonraki fiyatı bulunan seçimleri kapsar. Az sayıda seçimden kalıcı avantaj çıkarılamaz.

| Tür | Sonuçlanan | İsabet | ROI | CLV sayısı | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 4 | %50.0 | +%47.2 | 2 | −%23.05 |
| Düşük eşikli ayrı liste (EV ≥ -%8; değer değil, beklenen getiri eksi) | 7 | %14.3 | −%57.9 | 9 | −%18.58 |
| Maç başına en olası seçenek (bilgi, oynanmaz) | 140 | %30.0 | −%26.6 | 147 | −%19.85 |
| Motor değerli seçimi (kayıt anındaki eşik) | 3 | %33.3 | −%31.7 | 1 | −%29.50 |
| Anlık Nesine gecikme uyarısı (taze borsa fiyatına göre ≥ %4) | 1 | %0.0 | −%100.0 | 0 | - |

> Sonuçlanan seçim 200'den az olan türlerde ROI tamamen şansa açık; ± aralığı sıfırı içeriyorsa kâr da zarar da kanıt değildir.

## İlk 11 güncellemesi

Geç veya zamanı doğrulanamayan 24 maç ölçüm dışında. Maç öncesi ilk 11 kaydı olan maç: 469; eksik etkisi uygulanan (fiyat ilk 11'den önce alınmış ve düzenli oyuncu eksiği var): 7. Fark: güncel tahminin log-loss'u − ilk tahminin (negatif = güncelleme iyileştirdi). Üreten: `scripts/ilk11_guncelle.py`.

- 410: kadro öncesi olduğu doğrulanmayan fiyat.
- 52: takım geçmişi yetersiz (en az 5 önceki ilk 11 gerekli).

75 dakikalık muhafazakâr sınırı geçmek, fiyatın kadroyu kesin içerdiğini kanıtlamaz.

| Pazar | Maç | Log-loss farkı |
| --- | ---: | ---: |
| MS (1X2) | 7 | -0.0091 ±0.0271 |
| 2.5 Alt/Üst | 2 | +0.0012 ±0.0095 |
| KG | 2 | -0.0030 ±0.0001 |
| İY (1X2) | 7 | -0.0125 ±0.0196 |

### Erken fiyatla kadro deneyi

212 maç önü eşleştirme; 203 doğrulanmış sonuç. Aynı erken fiyatla kadrolu/kadrosuz tahmin; en güncel tahminle kıyas değildir. Yalnız yeni zaman damgalı kayıtlar. Ana tahmin ve seçimler değiştirilmez.

| Pazar | Maç | Log-loss farkı |
| --- | ---: | ---: |
| MS (1X2) | 203 | +0.0023 ±0.0035 |
| 2.5 Alt/Üst | 202 | +0.0003 ±0.0036 |
| KG | 202 | -0.0017 ±0.0022 |
| 2.5 Üst + KG Var | 18 | -0.0024 ±0.0075 |
| İY (1X2) | 203 | +0.0014 ±0.0028 |

Birleşik pazar yalnız ilk 11 öncesi gol fiyatı ve iki kayıtlı ortak olasılık varsa ölçülür. Eski kayıtlar tekil olasılıkların çarpımıyla tamamlanmaz.

### Düzenli kalecisi eksik takımların maçları

Aynı maçta başka eksikler de olabilir. Fark tüm kadro güncellemesini ölçer. Küçük örneklemlerden kaleci etkisi çıkarılamaz.

| Kayıt | Pazar | Maç | Log-loss farkı |
|---|---|---:|---:|
| Erken fiyat | 2.5 Alt/Üst | 47 | -0.0018 |
| Erken fiyat | KG | 47 | -0.0052 |
| Erken fiyat | 2.5 Üst + KG Var | 2 | +0.0070 |
