# İleriye dönük kayıt: tüm dönem

Maçlar başlamadan önce kaydedilen tahminlerin gerçek sonuçlarla karşılaştırması. Kaynak: `data/ileri_kayit/`, üreten: `scripts/ileri_kayit.py` (`ileri-kayit` iş akışı). Haftalık dosyalar: `haftalik/`. Aynı anda kaydedilen oran kıyası: [PIYASA.md](PIYASA.md). [Günlük ilk 1, 3, 5 ve 10](GUNLUK_SIRALAMA.md). Pazar pazar kör test: [KOR_PAZAR.md](KOR_PAZAR.md). Yarı pazarlarında Nesine oranının kapanışa göre değeri: [YARI_KAPANIS.md](YARI_KAPANIS.md).

**Maç önü veri kanıtı:** ESPN ilk 11 446 maç (mevki bilgisi kullanılabilir 360 maç); Premier League FPL durum bilgisi 18 maç. Ham gözlemler `mac_onu.jsonl` dosyalarında; tahmin başarısı sayımına dahil değil.

Pro Motoru maç öncesi 1X2 kaydı: 281. Aynı karar penceresinde sonuçlanan ortak maç: 177. Ortak maçlarda log-loss (Pro / Kapanış): 0.9753 / 0.9674. Eşli fark: örneklem küçük (en az 500 eşli maç gerekir): üstünlük iddiası yok.

**Pro ek lig deneyi:** 4 zaman damgalı kayıt (ARG: 1, USA: 3). Yalnız önceki skorlar; ana performansa ve seçimlere dahil değildir. Ham kayıt: `pro_golge.jsonl`.

[Günlük karneler](gunluk/) · [Haftalık karneler](haftalik/) · [Aylık karneler](aylik/) · [Motor ve oran paneli](PANEL.md)

Kayıtlı maç: 1516, sonucu doğrulanan: 1408, sonuç bekleyen ya da doğrulanamayan: 108. Seçim: 1397.
LiveScore üzerinden doğrulanan sonuç: 682.
Nesine sonuç akışından (maç koduyla) doğrulanan sonuç: 97.
Depodaki football-data lig dosyalarından doğrulanan sonuç: 2.
İki kaynak bağlantısıyla elle doğrulanan sonuç: 28.
İlk yarı skoru doğrulanan: 1389/1408 (İY, İY/MS ve yarı seçimleri yalnız bunlarda sonuçlanır).
Çalışma: 415; Nesine erişilemeyen: 1; ESPN günü okunamayan: 0.
Son sonuç turu (2026-12-24T17:58:20+00:00): 88 arandı, 3 eklendi; 87 bitmiş ESPN maçına eşleşmedi, 1 skor teyidi yok, 0 özet erişim hatası.
Son tur saatine göre açık kayıtlar: 8 başlamamış, 10 ilk 90 dakikada, 85 arama penceresinde ama doğrulanmamış, 5 arama penceresinden eski.

## Pazar bazında isabet ve kalibrasyon

İlk kayıtlar kullanılır. Yarı Motoru, Kapanış Motoru’nun skor dağılımını kullanır. Son iki sütun yalnızca her iki tarafta da fiyat veya tahmin bulunan aynı maçları karşılaştırır. Brier ve log-loss için düşük değer daha iyidir. Taban: hep en sık sonucu söyleyen tahminin isabeti; nadir pazarlarda (5.5/6.5 Üst gibi) isabet bu tabandan ibaret olabilir. Beceri: dönemin gerçek frekanslarını sabit tahmin etmeye göre Brier beceri skoru (0 = tabandan iyi değil, pozitif = daha iyi).

| Motor | Pazar | Maç | İsabet | Taban | Beceri | Brier | Log-loss | Ortak maç | Ortak log-loss (motor / piyasa) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Kapanış | MS (1X2) | 1408 | %53.9 ±2.6 | %43.7 | +0.126 | 0.567 | 0.953 | 1395 | 0.952 / 0.947 |
| Kapanış | 1.5 Alt/Üst | 1066 | %77.5 ±2.5 | %77.5 | +0.024 | 0.340 | 0.522 | - | - |
| Kapanış | 2.5 Alt/Üst | 1066 | %59.7 ±2.9 | %53.2 | +0.049 | 0.474 | 0.666 | 977 | 0.666 / 0.666 |
| Kapanış | 3.5 Alt/Üst | 1066 | %66.8 ±2.8 | %65.7 | +0.053 | 0.427 | 0.617 | - | - |
| Kapanış | KG | 1066 | %56.8 ±3.0 | %55.2 | +0.017 | 0.486 | 0.680 | - | - |
| Kapanış | Ev 1.5 Üst | 1066 | %64.2 ±2.9 | %56.3 | +0.102 | 0.442 | 0.633 | - | - |
| Kapanış | Dep 1.5 Üst | 1066 | %68.1 ±2.8 | %63.4 | +0.099 | 0.418 | 0.606 | - | - |
| Yarı | İY (1X2) | 1389 | %46.8 ±2.6 | %38.0 | +0.072 | 0.613 | 1.013 | - | - |
| Yarı | 2Y (1X2) | 1177 | %46.7 ±2.9 | %38.4 | +0.069 | 0.617 | 1.025 | - | - |
| Yarı | İY/MS | 1389 | %34.4 ±2.5 | %26.2 | +0.061 | 0.786 | 1.838 | - | - |
| Yarı | İY 1.5 Üst | 1049 | %64.9 ±2.9 | %64.7 | +0.020 | 0.447 | 0.639 | - | - |
| Yarı | 2Y 1.5 Üst | 1049 | %56.6 ±3.0 | %53.1 | +0.017 | 0.490 | 0.683 | - | - |
| Yarı | İki Yarıda KG | 1049 | %94.2 ±1.4 | %94.2 | +0.003 | 0.109 | 0.220 | - | - |
| Yarı | 5.5 Alt/Üst | 982 | %92.5 ±1.7 | %92.5 | +0.047 | 0.133 | 0.247 | - | - |
| Yarı | 6.5 Alt/Üst | 982 | %97.3 ±1.0 | %97.3 | +0.028 | 0.052 | 0.117 | - | - |
| Yarı | İY 0.5 Üst | 444 | %71.2 ±4.2 | %71.2 | +0.022 | 0.401 | 0.591 | - | - |
| Yarı | İY KG | 444 | %79.5 ±3.8 | %79.5 | +0.009 | 0.323 | 0.502 | - | - |
| Yarı | 2Y KG | 444 | %71.6 ±4.2 | %71.6 | +0.006 | 0.404 | 0.593 | - | - |
| Yarı | İki Yarıda 1.5 Üst | 444 | %81.5 ±3.6 | %81.5 | +0.023 | 0.294 | 0.466 | - | - |
| Yarı | Gol aralığı | 449 | %43.0 ±4.6 | %43.7 | +0.015 | 0.673 | 1.216 | - | - |
| Yarı | İY skoru | 965 | %29.6 ±2.9 | %27.8 | +0.021 | 0.815 | 1.983 | - | - |
| Yarı | 2Y skoru | 965 | %19.9 ±2.5 | %20.6 | +0.008 | 0.871 | 2.272 | - | - |

Kalibrasyon tablolarında gerçekleşenin yanındaki aralık 95% Wilson aralığıdır; tahmin bu aralığın dışındaysa bant "dışında" diye işaretlenir (ortalama sapma düşük olasılık bantlarındaki hatayı gizleyebilir).

### Kalibrasyon: MS (her seçim ayrı) (ortalama sapma %1.0)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 221 | %6.5 | %4.1 (%2.2-7.6) | aralıkta |
| %10-20 | 584 | %16.1 | %15.2 (%12.6-18.4) | aralıkta |
| %20-30 | 1537 | %25.2 | %26.0 (%23.8-28.2) | aralıkta |
| %30-40 | 690 | %34.4 | %33.3 (%29.9-36.9) | aralıkta |
| %40-50 | 456 | %44.8 | %44.1 (%39.6-48.7) | aralıkta |
| %50-60 | 342 | %54.5 | %55.8 (%50.5-61.0) | aralıkta |
| %60-70 | 193 | %64.5 | %64.2 (%57.3-70.7) | aralıkta |
| %70-80 | 120 | %75.1 | %76.7 (%68.3-83.3) | aralıkta |
| %80-90 | 63 | %85.0 | %90.5 (%80.7-95.6) | aralıkta |
| %90-100 | 18 | %92.7 | %88.9 (%67.2-96.9) | aralıkta |

### Kalibrasyon: 2.5 Üst (ortalama sapma %2.5)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %20-30 | 8 | %29.1 | %12.5 (%2.2-47.1) | aralıkta |
| %30-40 | 58 | %36.2 | %36.2 (%25.1-49.1) | aralıkta |
| %40-50 | 229 | %46.1 | %39.7 (%33.6-46.2) | aralıkta |
| %50-60 | 446 | %54.7 | %53.4 (%48.7-57.9) | aralıkta |
| %60-70 | 238 | %64.3 | %64.7 (%58.4-70.5) | aralıkta |
| %70-80 | 75 | %73.9 | %69.3 (%58.2-78.6) | aralıkta |
| %80-90 | 12 | %82.6 | %83.3 (%55.2-95.3) | aralıkta |

### Kalibrasyon: KG Var (ortalama sapma %0.5)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %20-30 | 1 | %28.1 | %0.0 (%0.0-79.3) | aralıkta |
| %30-40 | 29 | %37.8 | %41.4 (%25.5-59.3) | aralıkta |
| %40-50 | 189 | %46.3 | %47.1 (%40.1-54.2) | aralıkta |
| %50-60 | 611 | %55.2 | %55.0 (%51.0-58.9) | aralıkta |
| %60-70 | 216 | %63.4 | %63.0 (%56.3-69.1) | aralıkta |
| %70-80 | 20 | %72.6 | %75.0 (%53.1-88.8) | aralıkta |

### Kalibrasyon: İY/MS (her seçim ayrı) (ortalama sapma %0.2)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 7110 | %4.4 | %4.4 (%3.9-4.9) | aralıkta |
| %10-20 | 3742 | %14.7 | %14.6 (%13.5-15.7) | aralıkta |
| %20-30 | 913 | %23.8 | %23.5 (%20.9-26.4) | aralıkta |
| %30-40 | 405 | %34.2 | %34.1 (%29.6-38.8) | aralıkta |
| %40-50 | 178 | %44.1 | %44.9 (%37.8-52.3) | aralıkta |
| %50-60 | 91 | %54.0 | %61.5 (%51.3-70.9) | aralıkta |
| %60-70 | 48 | %64.3 | %72.9 (%59.0-83.4) | aralıkta |
| %70-80 | 13 | %74.3 | %61.5 (%35.5-82.3) | aralıkta |
| %80-90 | 1 | %82.2 | %100.0 (%20.7-100.0) | aralıkta |

### Kalibrasyon: İki Yarıda KG Var (ortalama sapma %0.7)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 968 | %5.7 | %5.9 (%4.6-7.6) | aralıkta |
| %10-20 | 81 | %11.9 | %4.9 (%1.9-12.0) | aralıkta |

### Kalibrasyon: 5.5 Üst (ortalama sapma %0.8)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 752 | %5.8 | %5.1 (%3.7-6.9) | aralıkta |
| %10-20 | 201 | %13.3 | %13.9 (%9.8-19.4) | aralıkta |
| %20-30 | 26 | %23.4 | %26.9 (%13.7-46.1) | aralıkta |
| %30-40 | 3 | %32.0 | %33.3 (%6.1-79.2) | aralıkta |

## Seçimler: CLV ve sanal kâr/zarar (sabit 1 birim)

CLV: alınan oran × kapanış adil olasılığı − 1 (pozitif = kapanıştan iyi fiyat alındı). Uzun vadede kârı en iyi öngören ölçü budur; kâr/zarar çok daha gürültülüdür.

| Tür | Seçim | Sonuçlanan | Tutan | Ort. oran | Kâr (birim) | ROI | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 4 | 4 | 1 | 3.54 | -1.95 | −%48.8 ±100.4 | −%26.80 ±5.28 (n 2) |
| Düşük eşikli ayrı liste (EV ≥ -%8; değer değil, beklenen getiri eksi) | 19 | 19 | 4 | 5.45 | -8.67 | −%45.6 ±53.2 | −%20.05 ±6.22 (n 15) |
| Maç başına en olası seçenek (bilgi, oynanmaz) | 1368 | 1345 | 719 | 1.61 | -265.55 | −%19.7 ±4.3 | −%17.73 ±0.32 (n 1254) |
| Motor değerli seçimi (kayıt anındaki eşik) | 4 | 4 | 1 | 3.54 | -1.95 | −%48.8 ±100.4 | −%26.80 ±5.28 (n 2) |
| Anlık Nesine gecikme uyarısı (taze borsa fiyatına göre ≥ %4) | 1 | 1 | 0 | 2.55 | -1.00 | −%100.0 ±0.0 | - (n 0) |
| Yarı Motoru değerli seçimi (İY, İY/MS; kayıt anındaki eşik) | 1 | 1 | 0 | 6.55 | -1.00 | −%100.0 ±0.0 | −%21.20 (n 1) |

### 1,80 dahil, 5,00 hariç seçimler

Aynı seçim farklı türlerde yer alabilir. Satırlar toplanmaz. İsabet ve ROI yalnız sonuçlanan seçimleri, CLV ise sonraki fiyatı bulunan seçimleri kapsar. Az sayıda seçimden kalıcı avantaj çıkarılamaz.

| Tür | Sonuçlanan | İsabet | ROI | CLV sayısı | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 3 | %33.3 | −%31.7 | 1 | −%29.50 |
| Düşük eşikli ayrı liste (EV ≥ -%8; değer değil, beklenen getiri eksi) | 10 | %20.0 | −%29.7 | 10 | −%18.82 |
| Maç başına en olası seçenek (bilgi, oynanmaz) | 168 | %31.0 | −%26.5 | 159 | −%19.59 |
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

210 maç önü eşleştirme; 208 doğrulanmış sonuç. Aynı erken fiyatla kadrolu/kadrosuz tahmin; en güncel tahminle kıyas değildir. Yalnız yeni zaman damgalı kayıtlar. Ana tahmin ve seçimler değiştirilmez.

| Pazar | Maç | Log-loss farkı |
| --- | ---: | ---: |
| MS (1X2) | 208 | +0.0021 ±0.0034 |
| 2.5 Alt/Üst | 207 | +0.0004 ±0.0035 |
| KG | 207 | -0.0017 ±0.0021 |
| 2.5 Üst + KG Var | 23 | -0.0020 ±0.0061 |
| İY (1X2) | 208 | +0.0012 ±0.0028 |

Birleşik pazar yalnız ilk 11 öncesi gol fiyatı ve iki kayıtlı ortak olasılık varsa ölçülür. Eski kayıtlar tekil olasılıkların çarpımıyla tamamlanmaz.

### Düzenli kalecisi eksik takımların maçları

Aynı maçta başka eksikler de olabilir. Fark tüm kadro güncellemesini ölçer. Küçük örneklemlerden kaleci etkisi çıkarılamaz.

| Kayıt | Pazar | Maç | Log-loss farkı |
|---|---|---:|---:|
| Erken fiyat | 2.5 Alt/Üst | 47 | -0.0018 |
| Erken fiyat | KG | 47 | -0.0052 |
| Erken fiyat | 2.5 Üst + KG Var | 2 | +0.0070 |
