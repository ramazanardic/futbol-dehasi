# İleriye dönük kayıt: tüm dönem

Maçlar başlamadan önce kaydedilen tahminlerin gerçek sonuçlarla karşılaştırması. Kaynak: `data/ileri_kayit/`, üreten: `scripts/ileri_kayit.py` (`ileri-kayit` iş akışı). Haftalık dosyalar: `haftalik/`. Aynı anda kaydedilen oran kıyası: [PIYASA.md](PIYASA.md). [Günlük ilk 1, 3, 5 ve 10](GUNLUK_SIRALAMA.md). Pazar pazar kör test: [KOR_PAZAR.md](KOR_PAZAR.md). Yarı pazarlarında Nesine oranının kapanışa göre değeri: [YARI_KAPANIS.md](YARI_KAPANIS.md).

**Maç önü veri kanıtı:** ESPN ilk 11 444 maç (mevki bilgisi kullanılabilir 358 maç); Premier League FPL durum bilgisi 18 maç. Ham gözlemler `mac_onu.jsonl` dosyalarında; tahmin başarısı sayımına dahil değil.

Pro Motoru maç öncesi 1X2 kaydı: 281. Aynı karar penceresinde sonuçlanan ortak maç: 170. Ortak maçlarda log-loss (Pro / Kapanış): 0.9541 / 0.9455. Eşli fark: örneklem küçük (en az 500 eşli maç gerekir): üstünlük iddiası yok.

**Pro ek lig deneyi:** 4 zaman damgalı kayıt (ARG: 1, USA: 3). Yalnız önceki skorlar; ana performansa ve seçimlere dahil değildir. Ham kayıt: `pro_golge.jsonl`.

[Günlük karneler](gunluk/) · [Haftalık karneler](haftalik/) · [Aylık karneler](aylik/) · [Motor ve oran paneli](PANEL.md)

Kayıtlı maç: 1484, sonucu doğrulanan: 1320, sonuç bekleyen ya da doğrulanamayan: 164. Seçim: 1362.
LiveScore üzerinden doğrulanan sonuç: 663.
Nesine sonuç akışından (ev bilgisayarı, maç koduyla) doğrulanan sonuç: 37.
İki kaynak bağlantısıyla elle doğrulanan sonuç: 28.
İlk yarı skoru doğrulanan: 1305/1320 (İY, İY/MS ve yarı seçimleri yalnız bunlarda sonuçlanır).
Çalışma: 384; Nesine erişilemeyen: 1; ESPN günü okunamayan: 0.
Son sonuç turu (2026-12-23T18:03:19+00:00): 143 arandı, 4 eklendi; 141 bitmiş ESPN maçına eşleşmedi, 2 skor teyidi yok, 0 özet erişim hatası.
Son tur saatine göre açık kayıtlar: 14 başlamamış, 8 ilk 90 dakikada, 139 arama penceresinde ama doğrulanmamış, 3 arama penceresinden eski.

## Pazar bazında isabet ve kalibrasyon

İlk kayıtlar kullanılır. Yarı Motoru, Kapanış Motoru’nun skor dağılımını kullanır. Son iki sütun yalnızca her iki tarafta da fiyat veya tahmin bulunan aynı maçları karşılaştırır. Brier ve log-loss için düşük değer daha iyidir. Taban: hep en sık sonucu söyleyen tahminin isabeti; nadir pazarlarda (5.5/6.5 Üst gibi) isabet bu tabandan ibaret olabilir. Beceri: dönemin gerçek frekanslarını sabit tahmin etmeye göre Brier beceri skoru (0 = tabandan iyi değil, pozitif = daha iyi).

| Motor | Pazar | Maç | İsabet | Taban | Beceri | Brier | Log-loss | Ortak maç | Ortak log-loss (motor / piyasa) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Kapanış | MS (1X2) | 1320 | %54.0 ±2.7 | %43.6 | +0.129 | 0.565 | 0.950 | 1307 | 0.949 / 0.942 |
| Kapanış | 1.5 Alt/Üst | 1021 | %77.9 ±2.5 | %77.9 | +0.022 | 0.337 | 0.519 | - | - |
| Kapanış | 2.5 Alt/Üst | 1021 | %59.3 ±3.0 | %53.4 | +0.045 | 0.475 | 0.668 | 932 | 0.667 / 0.668 |
| Kapanış | 3.5 Alt/Üst | 1021 | %66.6 ±2.9 | %65.5 | +0.050 | 0.429 | 0.619 | - | - |
| Kapanış | KG | 1021 | %56.7 ±3.0 | %55.8 | +0.013 | 0.487 | 0.680 | - | - |
| Kapanış | Ev 1.5 Üst | 1021 | %63.9 ±2.9 | %56.3 | +0.101 | 0.443 | 0.633 | - | - |
| Kapanış | Dep 1.5 Üst | 1021 | %67.8 ±2.9 | %63.1 | +0.099 | 0.420 | 0.608 | - | - |
| Yarı | İY (1X2) | 1305 | %46.4 ±2.7 | %37.6 | +0.070 | 0.615 | 1.016 | - | - |
| Yarı | 2Y (1X2) | 1093 | %47.6 ±3.0 | %38.4 | +0.071 | 0.616 | 1.023 | - | - |
| Yarı | İY/MS | 1305 | %34.2 ±2.6 | %26.0 | +0.061 | 0.788 | 1.843 | - | - |
| Yarı | İY 1.5 Üst | 1008 | %65.0 ±2.9 | %64.9 | +0.016 | 0.448 | 0.640 | - | - |
| Yarı | 2Y 1.5 Üst | 1008 | %56.3 ±3.1 | %52.4 | +0.016 | 0.491 | 0.684 | - | - |
| Yarı | İki Yarıda KG | 1008 | %94.1 ±1.4 | %94.1 | +0.002 | 0.110 | 0.222 | - | - |
| Yarı | 5.5 Alt/Üst | 937 | %92.3 ±1.7 | %92.3 | +0.041 | 0.136 | 0.253 | - | - |
| Yarı | 6.5 Alt/Üst | 937 | %97.1 ±1.1 | %97.1 | +0.018 | 0.055 | 0.124 | - | - |
| Yarı | İY 0.5 Üst | 402 | %71.9 ±4.4 | %71.9 | +0.017 | 0.397 | 0.586 | - | - |
| Yarı | İY KG | 402 | %80.1 ±3.9 | %80.1 | +0.005 | 0.317 | 0.496 | - | - |
| Yarı | 2Y KG | 402 | %69.7 ±4.5 | %69.7 | +0.002 | 0.422 | 0.613 | - | - |
| Yarı | İki Yarıda 1.5 Üst | 402 | %81.6 ±3.8 | %81.6 | +0.014 | 0.296 | 0.470 | - | - |
| Yarı | Gol aralığı | 403 | %43.7 ±4.8 | %44.4 | +0.011 | 0.672 | 1.217 | - | - |
| Yarı | İY skoru | 924 | %29.3 ±2.9 | %27.4 | +0.019 | 0.816 | 1.979 | - | - |
| Yarı | 2Y skoru | 924 | %19.7 ±2.6 | %20.1 | +0.008 | 0.873 | 2.287 | - | - |

Kalibrasyon tablolarında gerçekleşenin yanındaki aralık 95% Wilson aralığıdır; tahmin bu aralığın dışındaysa bant "dışında" diye işaretlenir (ortalama sapma düşük olasılık bantlarındaki hatayı gizleyebilir).

### Kalibrasyon: MS (her seçim ayrı) (ortalama sapma %1.0)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 206 | %6.5 | %3.9 (%2.0-7.5) | aralıkta |
| %10-20 | 549 | %16.1 | %14.8 (%12.0-18.0) | aralıkta |
| %20-30 | 1441 | %25.2 | %26.0 (%23.8-28.3) | aralıkta |
| %30-40 | 650 | %34.4 | %33.5 (%30.0-37.3) | aralıkta |
| %40-50 | 429 | %44.8 | %44.8 (%40.1-49.5) | aralıkta |
| %50-60 | 319 | %54.6 | %54.9 (%49.4-60.2) | aralıkta |
| %60-70 | 176 | %64.6 | %66.5 (%59.2-73.0) | aralıkta |
| %70-80 | 117 | %75.1 | %76.1 (%67.6-82.9) | aralıkta |
| %80-90 | 56 | %85.0 | %91.1 (%80.7-96.1) | aralıkta |
| %90-100 | 17 | %92.7 | %88.2 (%65.7-96.7) | aralıkta |

### Kalibrasyon: 2.5 Üst (ortalama sapma %2.5)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %20-30 | 7 | %29.1 | %14.3 (%2.6-51.3) | aralıkta |
| %30-40 | 52 | %36.2 | %38.5 (%26.5-52.0) | aralıkta |
| %40-50 | 219 | %46.0 | %40.2 (%33.9-46.8) | aralıkta |
| %50-60 | 428 | %54.7 | %53.0 (%48.3-57.7) | aralıkta |
| %60-70 | 231 | %64.3 | %64.5 (%58.1-70.4) | aralıkta |
| %70-80 | 73 | %73.9 | %69.9 (%58.6-79.2) | aralıkta |
| %80-90 | 11 | %82.6 | %81.8 (%52.3-94.9) | aralıkta |

### Kalibrasyon: KG Var (ortalama sapma %0.9)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %20-30 | 1 | %28.1 | %0.0 (%0.0-79.3) | aralıkta |
| %30-40 | 27 | %37.6 | %44.4 (%27.6-62.7) | aralıkta |
| %40-50 | 179 | %46.3 | %48.6 (%41.4-55.9) | aralıkta |
| %50-60 | 586 | %55.2 | %55.5 (%51.4-59.4) | aralıkta |
| %60-70 | 208 | %63.4 | %63.0 (%56.2-69.3) | aralıkta |
| %70-80 | 20 | %72.6 | %75.0 (%53.1-88.8) | aralıkta |

### Kalibrasyon: İY/MS (her seçim ayrı) (ortalama sapma %0.2)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 6675 | %4.4 | %4.4 (%3.9-4.9) | aralıkta |
| %10-20 | 3520 | %14.7 | %14.7 (%13.6-15.9) | aralıkta |
| %20-30 | 862 | %23.8 | %23.4 (%20.7-26.4) | aralıkta |
| %30-40 | 375 | %34.2 | %33.9 (%29.3-38.8) | aralıkta |
| %40-50 | 170 | %44.1 | %44.7 (%37.4-52.2) | aralıkta |
| %50-60 | 87 | %53.9 | %60.9 (%50.4-70.5) | aralıkta |
| %60-70 | 43 | %64.1 | %72.1 (%57.3-83.3) | aralıkta |
| %70-80 | 12 | %74.1 | %58.3 (%32.0-80.7) | aralıkta |
| %80-90 | 1 | %82.2 | %100.0 (%20.7-100.0) | aralıkta |

### Kalibrasyon: İki Yarıda KG Var (ortalama sapma %0.7)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 928 | %5.7 | %5.9 (%4.6-7.6) | aralıkta |
| %10-20 | 80 | %12.0 | %5.0 (%2.0-12.2) | aralıkta |

### Kalibrasyon: 5.5 Üst (ortalama sapma %0.8)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 715 | %5.9 | %5.2 (%3.8-7.1) | aralıkta |
| %10-20 | 194 | %13.2 | %14.4 (%10.2-20.1) | aralıkta |
| %20-30 | 25 | %23.2 | %24.0 (%11.5-43.4) | aralıkta |
| %30-40 | 3 | %32.0 | %33.3 (%6.1-79.2) | aralıkta |

## Seçimler: CLV ve sanal kâr/zarar (sabit 1 birim)

CLV: alınan oran × kapanış adil olasılığı − 1 (pozitif = kapanıştan iyi fiyat alındı). Uzun vadede kârı en iyi öngören ölçü budur; kâr/zarar çok daha gürültülüdür.

| Tür | Seçim | Sonuçlanan | Tutan | Ort. oran | Kâr (birim) | ROI | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 5 | 5 | 2 | 3.60 | +0.89 | +%17.8 ±151.9 | −%23.40 ±7.33 (n 3) |
| Düşük eşikli ayrı liste (EV ≥ -%8; değer değil, beklenen getiri eksi) | 19 | 17 | 3 | 5.80 | -8.41 | −%49.5 ±57.5 | −%20.05 ±6.22 (n 15) |
| Maç başına en olası seçenek (bilgi, oynanmaz) | 1332 | 1243 | 664 | 1.62 | -246.01 | −%19.8 ±4.5 | −%17.75 ±0.33 (n 1221) |
| Motor değerli seçimi (kayıt anındaki eşik) | 4 | 4 | 1 | 3.54 | -1.95 | −%48.8 ±100.4 | −%26.80 ±5.28 (n 2) |
| Anlık Nesine gecikme uyarısı (taze borsa fiyatına göre ≥ %4) | 1 | 1 | 0 | 2.55 | -1.00 | −%100.0 ±0.0 | - (n 0) |
| Yarı Motoru değerli seçimi (İY, İY/MS; kayıt anındaki eşik) | 1 | 1 | 0 | 6.55 | -1.00 | −%100.0 ±0.0 | −%21.20 (n 1) |

### 1,80 dahil, 5,00 hariç seçimler

Aynı seçim farklı türlerde yer alabilir. Satırlar toplanmaz. İsabet ve ROI yalnız sonuçlanan seçimleri, CLV ise sonraki fiyatı bulunan seçimleri kapsar. Az sayıda seçimden kalıcı avantaj çıkarılamaz.

| Tür | Sonuçlanan | İsabet | ROI | CLV sayısı | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 4 | %50.0 | +%47.2 | 2 | −%23.05 |
| Düşük eşikli ayrı liste (EV ≥ -%8; değer değil, beklenen getiri eksi) | 9 | %22.2 | −%21.9 | 10 | −%18.82 |
| Maç başına en olası seçenek (bilgi, oynanmaz) | 149 | %30.9 | −%25.6 | 151 | −%19.74 |
| Motor değerli seçimi (kayıt anındaki eşik) | 3 | %33.3 | −%31.7 | 1 | −%29.50 |
| Anlık Nesine gecikme uyarısı (taze borsa fiyatına göre ≥ %4) | 1 | %0.0 | −%100.0 | 0 | - |

> Sonuçlanan seçim 200'den az olan türlerde ROI tamamen şansa açık; ± aralığı sıfırı içeriyorsa kâr da zarar da kanıt değildir.

## İlk 11 güncellemesi

Geç veya zamanı doğrulanamayan 24 maç ölçüm dışında. Maç öncesi ilk 11 kaydı olan maç: 464; eksik etkisi uygulanan (fiyat ilk 11'den önce alınmış ve düzenli oyuncu eksiği var): 7. Fark: güncel tahminin log-loss'u − ilk tahminin (negatif = güncelleme iyileştirdi). Üreten: `scripts/ilk11_guncelle.py`.

- 408: kadro öncesi olduğu doğrulanmayan fiyat.
- 49: takım geçmişi yetersiz (en az 5 önceki ilk 11 gerekli).

75 dakikalık muhafazakâr sınırı geçmek, fiyatın kadroyu kesin içerdiğini kanıtlamaz.

| Pazar | Maç | Log-loss farkı |
| --- | ---: | ---: |
| MS (1X2) | 7 | -0.0091 ±0.0271 |
| 2.5 Alt/Üst | 2 | +0.0012 ±0.0095 |
| KG | 2 | -0.0030 ±0.0001 |
| İY (1X2) | 7 | -0.0125 ±0.0196 |

### Erken fiyatla kadro deneyi

210 maç önü eşleştirme; 205 doğrulanmış sonuç. Aynı erken fiyatla kadrolu/kadrosuz tahmin; en güncel tahminle kıyas değildir. Yalnız yeni zaman damgalı kayıtlar. Ana tahmin ve seçimler değiştirilmez.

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
