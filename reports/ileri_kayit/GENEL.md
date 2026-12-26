# İleriye dönük kayıt: tüm dönem

Maçlar başlamadan önce kaydedilen tahminlerin gerçek sonuçlarla karşılaştırması. Kaynak: `data/ileri_kayit/`, üreten: `scripts/ileri_kayit.py` (`ileri-kayit` iş akışı). Haftalık dosyalar: `haftalik/`. Aynı anda kaydedilen oran kıyası: [PIYASA.md](PIYASA.md). [Günlük ilk 1, 3, 5 ve 10](GUNLUK_SIRALAMA.md). Pazar pazar kör test: [KOR_PAZAR.md](KOR_PAZAR.md). Yarı pazarlarında Nesine oranının kapanışa göre değeri: [YARI_KAPANIS.md](YARI_KAPANIS.md).

**Maç önü veri kanıtı:** ESPN ilk 11 512 maç (mevki bilgisi kullanılabilir 417 maç); Premier League FPL durum bilgisi 24 maç. Ham gözlemler `mac_onu.jsonl` dosyalarında; tahmin başarısı sayımına dahil değil.

Pro Motoru maç öncesi 1X2 kaydı: 331. Aynı karar penceresinde sonuçlanan ortak maç: 223. Ortak maçlarda log-loss (Pro / Kapanış): 1.0038 / 0.9969. Eşli fark: örneklem küçük (en az 500 eşli maç gerekir): üstünlük iddiası yok.

**Pro ek lig deneyi:** 4 zaman damgalı kayıt (ARG: 1, USA: 3). Yalnız önceki skorlar; ana performansa ve seçimlere dahil değildir. Ham kayıt: `pro_golge.jsonl`.

[Günlük karneler](gunluk/) · [Haftalık karneler](haftalik/) · [Aylık karneler](aylik/) · [Motor ve oran paneli](PANEL.md)

Kayıtlı maç: 1691, sonucu doğrulanan: 1569, sonuç bekleyen ya da doğrulanamayan: 122. Seçim: 1590.
LiveScore üzerinden doğrulanan sonuç: 702.
Nesine sonuç akışından (maç koduyla) doğrulanan sonuç: 182.
Depodaki football-data lig dosyalarından doğrulanan sonuç: 2.
İki kaynak bağlantısıyla elle doğrulanan sonuç: 28.
İlk yarı skoru doğrulanan: 1550/1569 (İY, İY/MS ve yarı seçimleri yalnız bunlarda sonuçlanır).
Çalışma: 478; Nesine erişilemeyen: 1; ESPN günü okunamayan: 0.
Son sonuç turu (2026-12-26T17:26:49+00:00): 105 arandı, 15 eklendi; 100 bitmiş ESPN maçına eşleşmedi, 1 skor teyidi yok, 0 özet erişim hatası.
Son tur saatine göre açık kayıtlar: 10 başlamamış, 4 ilk 90 dakikada, 90 arama penceresinde ama doğrulanmamış, 18 arama penceresinden eski.

## Pazar bazında isabet ve kalibrasyon

İlk kayıtlar kullanılır. Yarı Motoru, Kapanış Motoru’nun skor dağılımını kullanır. Son iki sütun yalnızca her iki tarafta da fiyat veya tahmin bulunan aynı maçları karşılaştırır. Brier ve log-loss için düşük değer daha iyidir. Taban: hep en sık sonucu söyleyen tahminin isabeti; nadir pazarlarda (5.5/6.5 Üst gibi) isabet bu tabandan ibaret olabilir. Beceri: dönemin gerçek frekanslarını sabit tahmin etmeye göre Brier beceri skoru (0 = tabandan iyi değil, pozitif = daha iyi).

| Motor | Pazar | Maç | İsabet | Taban | Beceri | Brier | Log-loss | Ortak maç | Ortak log-loss (motor / piyasa) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Kapanış | MS (1X2) | 1569 | %53.7 ±2.5 | %43.3 | +0.125 | 0.569 | 0.956 | 1556 | 0.955 / 0.950 |
| Kapanış | 1.5 Alt/Üst | 1167 | %78.1 ±2.4 | %78.1 | +0.024 | 0.334 | 0.515 | - | - |
| Kapanış | 2.5 Alt/Üst | 1167 | %60.0 ±2.8 | %53.8 | +0.048 | 0.473 | 0.666 | 1078 | 0.665 / 0.665 |
| Kapanış | 3.5 Alt/Üst | 1167 | %66.8 ±2.7 | %65.7 | +0.051 | 0.428 | 0.618 | - | - |
| Kapanış | KG | 1167 | %56.6 ±2.8 | %55.3 | +0.015 | 0.487 | 0.680 | - | - |
| Kapanış | Ev 1.5 Üst | 1167 | %64.3 ±2.7 | %55.8 | +0.103 | 0.443 | 0.633 | - | - |
| Kapanış | Dep 1.5 Üst | 1167 | %67.6 ±2.7 | %63.2 | +0.096 | 0.421 | 0.609 | - | - |
| Yarı | İY (1X2) | 1550 | %47.0 ±2.5 | %38.3 | +0.072 | 0.613 | 1.014 | - | - |
| Yarı | 2Y (1X2) | 1338 | %46.9 ±2.7 | %38.6 | +0.067 | 0.618 | 1.026 | - | - |
| Yarı | İY/MS | 1550 | %34.2 ±2.4 | %25.9 | +0.060 | 0.788 | 1.841 | - | - |
| Yarı | İY 1.5 Üst | 1150 | %64.2 ±2.8 | %63.9 | +0.019 | 0.452 | 0.644 | - | - |
| Yarı | 2Y 1.5 Üst | 1150 | %56.5 ±2.9 | %53.3 | +0.017 | 0.490 | 0.683 | - | - |
| Yarı | İki Yarıda KG | 1150 | %94.3 ±1.3 | %94.3 | +0.004 | 0.108 | 0.218 | - | - |
| Yarı | 5.5 Alt/Üst | 1083 | %92.7 ±1.5 | %92.7 | +0.041 | 0.130 | 0.244 | - | - |
| Yarı | 6.5 Alt/Üst | 1083 | %97.4 ±0.9 | %97.4 | +0.023 | 0.049 | 0.113 | - | - |
| Yarı | İY 0.5 Üst | 545 | %72.3 ±3.8 | %72.3 | +0.017 | 0.394 | 0.582 | - | - |
| Yarı | İY KG | 545 | %78.0 ±3.5 | %78.0 | +0.011 | 0.340 | 0.521 | - | - |
| Yarı | 2Y KG | 545 | %73.0 ±3.7 | %73.0 | +0.004 | 0.392 | 0.581 | - | - |
| Yarı | İki Yarıda 1.5 Üst | 545 | %81.8 ±3.2 | %81.8 | +0.017 | 0.292 | 0.465 | - | - |
| Yarı | Gol aralığı | 550 | %44.4 ±4.2 | %44.9 | +0.015 | 0.666 | 1.205 | - | - |
| Yarı | İY skoru | 1066 | %29.1 ±2.7 | %27.3 | +0.020 | 0.820 | 2.003 | - | - |
| Yarı | 2Y skoru | 1066 | %20.5 ±2.4 | %20.5 | +0.008 | 0.871 | 2.270 | - | - |

Kalibrasyon tablolarında gerçekleşenin yanındaki aralık 95% Wilson aralığıdır; tahmin bu aralığın dışındaysa bant "dışında" diye işaretlenir (ortalama sapma düşük olasılık bantlarındaki hatayı gizleyebilir).

### Kalibrasyon: MS (her seçim ayrı) (ortalama sapma %0.8)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 234 | %6.6 | %3.8 (%2.0-7.1) | aralıkta |
| %10-20 | 646 | %16.0 | %15.2 (%12.6-18.1) | aralıkta |
| %20-30 | 1733 | %25.1 | %25.7 (%23.7-27.8) | aralıkta |
| %30-40 | 763 | %34.4 | %33.9 (%30.7-37.4) | aralıkta |
| %40-50 | 506 | %44.7 | %44.1 (%39.8-48.4) | aralıkta |
| %50-60 | 395 | %54.5 | %55.7 (%50.8-60.5) | aralıkta |
| %60-70 | 211 | %64.5 | %64.5 (%57.8-70.6) | aralıkta |
| %70-80 | 135 | %75.0 | %76.3 (%68.5-82.7) | aralıkta |
| %80-90 | 65 | %84.9 | %89.2 (%79.4-94.7) | aralıkta |
| %90-100 | 19 | %92.7 | %89.5 (%68.6-97.1) | aralıkta |

### Kalibrasyon: 2.5 Üst (ortalama sapma %2.6)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %20-30 | 8 | %29.1 | %12.5 (%2.2-47.1) | aralıkta |
| %30-40 | 60 | %36.3 | %38.3 (%27.1-51.0) | aralıkta |
| %40-50 | 242 | %46.0 | %39.3 (%33.3-45.5) | dışında |
| %50-60 | 495 | %54.8 | %53.9 (%49.5-58.3) | aralıkta |
| %60-70 | 272 | %64.2 | %65.4 (%59.6-70.8) | aralıkta |
| %70-80 | 78 | %73.9 | %69.2 (%58.3-78.4) | aralıkta |
| %80-90 | 12 | %82.6 | %83.3 (%55.2-95.3) | aralıkta |

### Kalibrasyon: KG Var (ortalama sapma %0.6)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %20-30 | 1 | %28.1 | %0.0 (%0.0-79.3) | aralıkta |
| %30-40 | 29 | %37.8 | %41.4 (%25.5-59.3) | aralıkta |
| %40-50 | 202 | %46.4 | %47.5 (%40.7-54.4) | aralıkta |
| %50-60 | 675 | %55.2 | %54.8 (%51.0-58.5) | aralıkta |
| %60-70 | 240 | %63.4 | %63.3 (%57.1-69.2) | aralıkta |
| %70-80 | 20 | %72.6 | %75.0 (%53.1-88.8) | aralıkta |

### Kalibrasyon: İY/MS (her seçim ayrı) (ortalama sapma %0.2)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 7920 | %4.4 | %4.4 (%3.9-4.8) | aralıkta |
| %10-20 | 4183 | %14.7 | %14.6 (%13.6-15.7) | aralıkta |
| %20-30 | 1023 | %23.8 | %23.4 (%20.9-26.1) | aralıkta |
| %30-40 | 464 | %34.2 | %34.9 (%30.7-39.4) | aralıkta |
| %40-50 | 197 | %44.2 | %44.2 (%37.4-51.1) | aralıkta |
| %50-60 | 100 | %54.0 | %60.0 (%50.2-69.1) | aralıkta |
| %60-70 | 48 | %64.3 | %72.9 (%59.0-83.4) | aralıkta |
| %70-80 | 14 | %74.4 | %64.3 (%38.8-83.7) | aralıkta |
| %80-90 | 1 | %82.2 | %100.0 (%20.7-100.0) | aralıkta |

### Kalibrasyon: İki Yarıda KG Var (ortalama sapma %0.5)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 1065 | %5.8 | %5.7 (%4.5-7.3) | aralıkta |
| %10-20 | 85 | %11.9 | %5.9 (%2.5-13.0) | aralıkta |

### Kalibrasyon: 5.5 Üst (ortalama sapma %0.8)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 831 | %5.9 | %5.1 (%3.8-6.8) | aralıkta |
| %10-20 | 223 | %13.2 | %13.0 (%9.2-18.1) | aralıkta |
| %20-30 | 26 | %23.4 | %26.9 (%13.7-46.1) | aralıkta |
| %30-40 | 3 | %32.0 | %33.3 (%6.1-79.2) | aralıkta |

## Seçimler: CLV ve sanal kâr/zarar (sabit 1 birim)

CLV: alınan oran × kapanış adil olasılığı − 1 (pozitif = kapanıştan iyi fiyat alındı). Uzun vadede kârı en iyi öngören ölçü budur; kâr/zarar çok daha gürültülüdür.

| Tür | Seçim | Sonuçlanan | Tutan | Ort. oran | Kâr (birim) | ROI | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 4 | 4 | 1 | 3.54 | -1.95 | −%48.8 ±100.4 | −%26.80 ±5.28 (n 2) |
| Düşük eşikli ayrı liste (EV ≥ -%8; değer değil, beklenen getiri eksi) | 21 | 21 | 6 | 5.15 | -5.99 | −%28.5 ±53.7 | −%20.18 ±5.47 (n 17) |
| Maç başına en olası seçenek (bilgi, oynanmaz) | 1559 | 1533 | 835 | 1.60 | -285.29 | −%18.6 ±4.0 | −%17.67 ±0.29 (n 1434) |
| Motor değerli seçimi (kayıt anındaki eşik) | 4 | 4 | 1 | 3.54 | -1.95 | −%48.8 ±100.4 | −%26.80 ±5.28 (n 2) |
| Anlık Nesine gecikme uyarısı (taze borsa fiyatına göre ≥ %4) | 1 | 1 | 0 | 2.55 | -1.00 | −%100.0 ±0.0 | - (n 0) |
| Yarı Motoru değerli seçimi (İY, İY/MS; kayıt anındaki eşik) | 1 | 1 | 0 | 6.55 | -1.00 | −%100.0 ±0.0 | −%21.20 (n 1) |

### 1,80 dahil, 5,00 hariç seçimler

Aynı seçim farklı türlerde yer alabilir. Satırlar toplanmaz. İsabet ve ROI yalnız sonuçlanan seçimleri, CLV ise sonraki fiyatı bulunan seçimleri kapsar. Az sayıda seçimden kalıcı avantaj çıkarılamaz.

| Tür | Sonuçlanan | İsabet | ROI | CLV sayısı | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 3 | %33.3 | −%31.7 | 1 | −%29.50 |
| Düşük eşikli ayrı liste (EV ≥ -%8; değer değil, beklenen getiri eksi) | 12 | %33.3 | −%2.4 | 12 | −%19.20 |
| Maç başına en olası seçenek (bilgi, oynanmaz) | 188 | %32.4 | −%24.8 | 176 | −%19.57 |
| Motor değerli seçimi (kayıt anındaki eşik) | 3 | %33.3 | −%31.7 | 1 | −%29.50 |
| Anlık Nesine gecikme uyarısı (taze borsa fiyatına göre ≥ %4) | 1 | %0.0 | −%100.0 | 0 | - |

> Sonuçlanan seçim 200'den az olan türlerde ROI tamamen şansa açık; ± aralığı sıfırı içeriyorsa kâr da zarar da kanıt değildir.

## İlk 11 güncellemesi

Geç veya zamanı doğrulanamayan 24 maç ölçüm dışında. Maç öncesi ilk 11 kaydı olan maç: 530; eksik etkisi uygulanan (fiyat ilk 11'den önce alınmış ve düzenli oyuncu eksiği var): 8. Fark: güncel tahminin log-loss'u − ilk tahminin (negatif = güncelleme iyileştirdi). Üreten: `scripts/ilk11_guncelle.py`.

- 473: kadro öncesi olduğu doğrulanmayan fiyat.
- 49: takım geçmişi yetersiz (en az 5 önceki ilk 11 gerekli).

75 dakikalık muhafazakâr sınırı geçmek, fiyatın kadroyu kesin içerdiğini kanıtlamaz.

| Pazar | Maç | Log-loss farkı |
| --- | ---: | ---: |
| MS (1X2) | 7 | -0.0091 ±0.0271 |
| 2.5 Alt/Üst | 2 | +0.0012 ±0.0095 |
| KG | 2 | -0.0030 ±0.0001 |
| İY (1X2) | 7 | -0.0125 ±0.0196 |

### Erken fiyatla kadro deneyi

275 maç önü eşleştirme; 269 doğrulanmış sonuç. Aynı erken fiyatla kadrolu/kadrosuz tahmin; en güncel tahminle kıyas değildir. Yalnız yeni zaman damgalı kayıtlar. Ana tahmin ve seçimler değiştirilmez.

| Pazar | Maç | Log-loss farkı |
| --- | ---: | ---: |
| MS (1X2) | 269 | +0.0034 ±0.0030 |
| 2.5 Alt/Üst | 268 | +0.0002 ±0.0031 |
| KG | 268 | -0.0011 ±0.0019 |
| 2.5 Üst + KG Var | 84 | -0.0002 ±0.0043 |
| İY (1X2) | 269 | +0.0012 ±0.0024 |

Birleşik pazar yalnız ilk 11 öncesi gol fiyatı ve iki kayıtlı ortak olasılık varsa ölçülür. Eski kayıtlar tekil olasılıkların çarpımıyla tamamlanmaz.

### Düzenli kalecisi eksik takımların maçları

Aynı maçta başka eksikler de olabilir. Fark tüm kadro güncellemesini ölçer. Küçük örneklemlerden kaleci etkisi çıkarılamaz.

| Kayıt | Pazar | Maç | Log-loss farkı |
|---|---|---:|---:|
| Erken fiyat | 2.5 Alt/Üst | 60 | -0.0017 |
| Erken fiyat | KG | 60 | -0.0025 |
| Erken fiyat | 2.5 Üst + KG Var | 15 | +0.0044 |
