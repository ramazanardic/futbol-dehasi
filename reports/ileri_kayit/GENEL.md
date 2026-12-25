# İleriye dönük kayıt: tüm dönem

Maçlar başlamadan önce kaydedilen tahminlerin gerçek sonuçlarla karşılaştırması. Kaynak: `data/ileri_kayit/`, üreten: `scripts/ileri_kayit.py` (`ileri-kayit` iş akışı). Haftalık dosyalar: `haftalik/`. Aynı anda kaydedilen oran kıyası: [PIYASA.md](PIYASA.md). [Günlük ilk 1, 3, 5 ve 10](GUNLUK_SIRALAMA.md). Pazar pazar kör test: [KOR_PAZAR.md](KOR_PAZAR.md). Yarı pazarlarında Nesine oranının kapanışa göre değeri: [YARI_KAPANIS.md](YARI_KAPANIS.md).

**Maç önü veri kanıtı:** ESPN ilk 11 446 maç (mevki bilgisi kullanılabilir 360 maç); Premier League FPL durum bilgisi 18 maç. Ham gözlemler `mac_onu.jsonl` dosyalarında; tahmin başarısı sayımına dahil değil.

Pro Motoru maç öncesi 1X2 kaydı: 281. Aynı karar penceresinde sonuçlanan ortak maç: 177. Ortak maçlarda log-loss (Pro / Kapanış): 0.9753 / 0.9674. Eşli fark: örneklem küçük (en az 500 eşli maç gerekir): üstünlük iddiası yok.

**Pro ek lig deneyi:** 4 zaman damgalı kayıt (ARG: 1, USA: 3). Yalnız önceki skorlar; ana performansa ve seçimlere dahil değildir. Ham kayıt: `pro_golge.jsonl`.

[Günlük karneler](gunluk/) · [Haftalık karneler](haftalik/) · [Aylık karneler](aylik/) · [Motor ve oran paneli](PANEL.md)

Kayıtlı maç: 1546, sonucu doğrulanan: 1425, sonuç bekleyen ya da doğrulanamayan: 121. Seçim: 1417.
LiveScore üzerinden doğrulanan sonuç: 689.
Nesine sonuç akışından (maç koduyla) doğrulanan sonuç: 107.
Depodaki football-data lig dosyalarından doğrulanan sonuç: 2.
İki kaynak bağlantısıyla elle doğrulanan sonuç: 28.
İlk yarı skoru doğrulanan: 1406/1425 (İY, İY/MS ve yarı seçimleri yalnız bunlarda sonuçlanır).
Çalışma: 441; Nesine erişilemeyen: 1; ESPN günü okunamayan: 0.
Son sonuç turu (2026-12-25T13:09:22+00:00): 84 arandı, 0 eklendi; 83 bitmiş ESPN maçına eşleşmedi, 1 skor teyidi yok, 0 özet erişim hatası.
Son tur saatine göre açık kayıtlar: 8 başlamamış, 18 ilk 90 dakikada, 84 arama penceresinde ama doğrulanmamış, 11 arama penceresinden eski.

## Pazar bazında isabet ve kalibrasyon

İlk kayıtlar kullanılır. Yarı Motoru, Kapanış Motoru’nun skor dağılımını kullanır. Son iki sütun yalnızca her iki tarafta da fiyat veya tahmin bulunan aynı maçları karşılaştırır. Brier ve log-loss için düşük değer daha iyidir. Taban: hep en sık sonucu söyleyen tahminin isabeti; nadir pazarlarda (5.5/6.5 Üst gibi) isabet bu tabandan ibaret olabilir. Beceri: dönemin gerçek frekanslarını sabit tahmin etmeye göre Brier beceri skoru (0 = tabandan iyi değil, pozitif = daha iyi).

| Motor | Pazar | Maç | İsabet | Taban | Beceri | Brier | Log-loss | Ortak maç | Ortak log-loss (motor / piyasa) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Kapanış | MS (1X2) | 1425 | %53.9 ±2.6 | %43.6 | +0.126 | 0.567 | 0.953 | 1412 | 0.952 / 0.947 |
| Kapanış | 1.5 Alt/Üst | 1071 | %77.5 ±2.5 | %77.5 | +0.024 | 0.340 | 0.522 | - | - |
| Kapanış | 2.5 Alt/Üst | 1071 | %59.7 ±2.9 | %53.3 | +0.048 | 0.474 | 0.666 | 982 | 0.666 / 0.666 |
| Kapanış | 3.5 Alt/Üst | 1071 | %66.7 ±2.8 | %65.5 | +0.052 | 0.428 | 0.618 | - | - |
| Kapanış | KG | 1071 | %56.6 ±3.0 | %55.2 | +0.017 | 0.486 | 0.679 | - | - |
| Kapanış | Ev 1.5 Üst | 1071 | %64.1 ±2.9 | %56.2 | +0.100 | 0.443 | 0.633 | - | - |
| Kapanış | Dep 1.5 Üst | 1071 | %68.0 ±2.8 | %63.2 | +0.100 | 0.419 | 0.607 | - | - |
| Yarı | İY (1X2) | 1406 | %46.9 ±2.6 | %38.0 | +0.073 | 0.612 | 1.012 | - | - |
| Yarı | 2Y (1X2) | 1194 | %46.6 ±2.8 | %38.4 | +0.069 | 0.617 | 1.024 | - | - |
| Yarı | İY/MS | 1406 | %34.4 ±2.5 | %26.2 | +0.061 | 0.786 | 1.838 | - | - |
| Yarı | İY 1.5 Üst | 1054 | %64.8 ±2.9 | %64.6 | +0.020 | 0.448 | 0.640 | - | - |
| Yarı | 2Y 1.5 Üst | 1054 | %56.6 ±3.0 | %53.0 | +0.018 | 0.489 | 0.682 | - | - |
| Yarı | İki Yarıda KG | 1054 | %94.2 ±1.4 | %94.2 | +0.003 | 0.109 | 0.219 | - | - |
| Yarı | 5.5 Alt/Üst | 987 | %92.5 ±1.6 | %92.5 | +0.047 | 0.132 | 0.246 | - | - |
| Yarı | 6.5 Alt/Üst | 987 | %97.3 ±1.0 | %97.3 | +0.028 | 0.052 | 0.116 | - | - |
| Yarı | İY 0.5 Üst | 449 | %71.5 ±4.2 | %71.5 | +0.021 | 0.399 | 0.588 | - | - |
| Yarı | İY KG | 449 | %79.5 ±3.7 | %79.5 | +0.007 | 0.323 | 0.503 | - | - |
| Yarı | 2Y KG | 449 | %71.9 ±4.2 | %71.9 | +0.007 | 0.401 | 0.590 | - | - |
| Yarı | İki Yarıda 1.5 Üst | 449 | %81.3 ±3.6 | %81.3 | +0.024 | 0.297 | 0.470 | - | - |
| Yarı | Gol aralığı | 454 | %42.7 ±4.6 | %43.4 | +0.014 | 0.674 | 1.217 | - | - |
| Yarı | İY skoru | 970 | %29.5 ±2.9 | %27.6 | +0.021 | 0.816 | 1.988 | - | - |
| Yarı | 2Y skoru | 970 | %19.9 ±2.5 | %20.6 | +0.008 | 0.871 | 2.272 | - | - |

Kalibrasyon tablolarında gerçekleşenin yanındaki aralık 95% Wilson aralığıdır; tahmin bu aralığın dışındaysa bant "dışında" diye işaretlenir (ortalama sapma düşük olasılık bantlarındaki hatayı gizleyebilir).

### Kalibrasyon: MS (her seçim ayrı) (ortalama sapma %1.0)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 224 | %6.5 | %4.0 (%2.1-7.5) | aralıkta |
| %10-20 | 590 | %16.1 | %15.1 (%12.4-18.2) | aralıkta |
| %20-30 | 1553 | %25.2 | %26.0 (%23.9-28.3) | aralıkta |
| %30-40 | 701 | %34.3 | %33.4 (%30.0-37.0) | aralıkta |
| %40-50 | 461 | %44.8 | %44.3 (%39.8-48.8) | aralıkta |
| %50-60 | 348 | %54.5 | %55.5 (%50.2-60.6) | aralıkta |
| %60-70 | 195 | %64.4 | %64.1 (%57.2-70.5) | aralıkta |
| %70-80 | 121 | %75.1 | %76.9 (%68.6-83.5) | aralıkta |
| %80-90 | 63 | %85.0 | %90.5 (%80.7-95.6) | aralıkta |
| %90-100 | 19 | %92.7 | %89.5 (%68.6-97.1) | aralıkta |

### Kalibrasyon: 2.5 Üst (ortalama sapma %2.5)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %20-30 | 8 | %29.1 | %12.5 (%2.2-47.1) | aralıkta |
| %30-40 | 59 | %36.2 | %37.3 (%26.1-50.0) | aralıkta |
| %40-50 | 231 | %46.1 | %39.8 (%33.7-46.3) | aralıkta |
| %50-60 | 447 | %54.7 | %53.5 (%48.8-58.0) | aralıkta |
| %60-70 | 239 | %64.3 | %64.9 (%58.6-70.6) | aralıkta |
| %70-80 | 75 | %73.9 | %69.3 (%58.2-78.6) | aralıkta |
| %80-90 | 12 | %82.6 | %83.3 (%55.2-95.3) | aralıkta |

### Kalibrasyon: KG Var (ortalama sapma %0.7)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %20-30 | 1 | %28.1 | %0.0 (%0.0-79.3) | aralıkta |
| %30-40 | 29 | %37.8 | %41.4 (%25.5-59.3) | aralıkta |
| %40-50 | 191 | %46.3 | %47.6 (%40.7-54.7) | aralıkta |
| %50-60 | 613 | %55.2 | %54.8 (%50.9-58.7) | aralıkta |
| %60-70 | 217 | %63.4 | %63.1 (%56.5-69.3) | aralıkta |
| %70-80 | 20 | %72.6 | %75.0 (%53.1-88.8) | aralıkta |

### Kalibrasyon: İY/MS (her seçim ayrı) (ortalama sapma %0.2)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 7196 | %4.4 | %4.4 (%3.9-4.9) | aralıkta |
| %10-20 | 3790 | %14.7 | %14.6 (%13.5-15.8) | aralıkta |
| %20-30 | 923 | %23.8 | %23.4 (%20.8-26.2) | aralıkta |
| %30-40 | 412 | %34.2 | %34.0 (%29.6-38.7) | aralıkta |
| %40-50 | 179 | %44.1 | %45.3 (%38.1-52.6) | aralıkta |
| %50-60 | 91 | %54.0 | %61.5 (%51.3-70.9) | aralıkta |
| %60-70 | 48 | %64.3 | %72.9 (%59.0-83.4) | aralıkta |
| %70-80 | 14 | %74.4 | %64.3 (%38.8-83.7) | aralıkta |
| %80-90 | 1 | %82.2 | %100.0 (%20.7-100.0) | aralıkta |

### Kalibrasyon: İki Yarıda KG Var (ortalama sapma %0.7)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 973 | %5.7 | %5.9 (%4.5-7.5) | aralıkta |
| %10-20 | 81 | %11.9 | %4.9 (%1.9-12.0) | aralıkta |

### Kalibrasyon: 5.5 Üst (ortalama sapma %0.8)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 756 | %5.8 | %5.0 (%3.7-6.8) | aralıkta |
| %10-20 | 202 | %13.3 | %13.9 (%9.8-19.3) | aralıkta |
| %20-30 | 26 | %23.4 | %26.9 (%13.7-46.1) | aralıkta |
| %30-40 | 3 | %32.0 | %33.3 (%6.1-79.2) | aralıkta |

## Seçimler: CLV ve sanal kâr/zarar (sabit 1 birim)

CLV: alınan oran × kapanış adil olasılığı − 1 (pozitif = kapanıştan iyi fiyat alındı). Uzun vadede kârı en iyi öngören ölçü budur; kâr/zarar çok daha gürültülüdür.

| Tür | Seçim | Sonuçlanan | Tutan | Ort. oran | Kâr (birim) | ROI | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 4 | 4 | 1 | 3.54 | -1.95 | −%48.8 ±100.4 | −%26.80 ±5.28 (n 2) |
| Düşük eşikli ayrı liste (EV ≥ -%8; değer değil, beklenen getiri eksi) | 19 | 19 | 4 | 5.45 | -8.67 | −%45.6 ±53.2 | −%20.05 ±6.22 (n 15) |
| Maç başına en olası seçenek (bilgi, oynanmaz) | 1388 | 1359 | 727 | 1.61 | -267.32 | −%19.7 ±4.3 | −%17.72 ±0.32 (n 1273) |
| Motor değerli seçimi (kayıt anındaki eşik) | 4 | 4 | 1 | 3.54 | -1.95 | −%48.8 ±100.4 | −%26.80 ±5.28 (n 2) |
| Anlık Nesine gecikme uyarısı (taze borsa fiyatına göre ≥ %4) | 1 | 1 | 0 | 2.55 | -1.00 | −%100.0 ±0.0 | - (n 0) |
| Yarı Motoru değerli seçimi (İY, İY/MS; kayıt anındaki eşik) | 1 | 1 | 0 | 6.55 | -1.00 | −%100.0 ±0.0 | −%21.20 (n 1) |

### 1,80 dahil, 5,00 hariç seçimler

Aynı seçim farklı türlerde yer alabilir. Satırlar toplanmaz. İsabet ve ROI yalnız sonuçlanan seçimleri, CLV ise sonraki fiyatı bulunan seçimleri kapsar. Az sayıda seçimden kalıcı avantaj çıkarılamaz.

| Tür | Sonuçlanan | İsabet | ROI | CLV sayısı | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 3 | %33.3 | −%31.7 | 1 | −%29.50 |
| Düşük eşikli ayrı liste (EV ≥ -%8; değer değil, beklenen getiri eksi) | 10 | %20.0 | −%29.7 | 10 | −%18.82 |
| Maç başına en olası seçenek (bilgi, oynanmaz) | 170 | %31.8 | −%25.1 | 164 | −%19.55 |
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
