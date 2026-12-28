# İleriye dönük kayıt: tüm dönem

Maçlar başlamadan önce kaydedilen tahminlerin gerçek sonuçlarla karşılaştırması. Kaynak: `data/ileri_kayit/`, üreten: `scripts/ileri_kayit.py` (`ileri-kayit` iş akışı). Haftalık dosyalar: `haftalik/`. Aynı anda kaydedilen oran kıyası: [PIYASA.md](PIYASA.md). [Günlük ilk 1, 3, 5 ve 10](GUNLUK_SIRALAMA.md). Pazar pazar kör test: [KOR_PAZAR.md](KOR_PAZAR.md). Yarı pazarlarında Nesine oranının kapanışa göre değeri: [YARI_KAPANIS.md](YARI_KAPANIS.md).

**Maç önü veri kanıtı:** ESPN ilk 11 547 maç (mevki bilgisi kullanılabilir 446 maç); Premier League FPL durum bilgisi 27 maç. Ham gözlemler `mac_onu.jsonl` dosyalarında; tahmin başarısı sayımına dahil değil.

Pro Motoru maç öncesi 1X2 kaydı: 352. Aynı karar penceresinde sonuçlanan ortak maç: 245. Ortak maçlarda log-loss (Pro / Kapanış): 1.0014 / 0.9968. Eşli fark: örneklem küçük (en az 500 eşli maç gerekir): üstünlük iddiası yok.

**Pro ek lig deneyi:** 4 zaman damgalı kayıt (ARG: 1, USA: 3). Yalnız önceki skorlar; ana performansa ve seçimlere dahil değildir. Ham kayıt: `pro_golge.jsonl`.

[Günlük karneler](gunluk/) · [Haftalık karneler](haftalik/) · [Aylık karneler](aylik/) · [Motor ve oran paneli](PANEL.md)

Kayıtlı maç: 1803, sonucu doğrulanan: 1686, sonuç bekleyen ya da doğrulanamayan: 117. Seçim: 1719.
LiveScore üzerinden doğrulanan sonuç: 716.
Nesine sonuç akışından (maç koduyla) doğrulanan sonuç: 245.
Depodaki football-data lig dosyalarından doğrulanan sonuç: 2.
İki kaynak bağlantısıyla elle doğrulanan sonuç: 28.
İlk yarı skoru doğrulanan: 1667/1686 (İY, İY/MS ve yarı seçimleri yalnız bunlarda sonuçlanır).
Çalışma: 544; Nesine erişilemeyen: 1; ESPN günü okunamayan: 0.
Son sonuç turu (2026-12-28T17:18:28+00:00): 107 arandı, 34 eklendi; 97 bitmiş ESPN maçına eşleşmedi, 1 skor teyidi yok, 0 özet erişim hatası.
Son tur saatine göre açık kayıtlar: 7 başlamamış, 0 ilk 90 dakikada, 73 arama penceresinde ama doğrulanmamış, 37 arama penceresinden eski.

## Pazar bazında isabet ve kalibrasyon

İlk kayıtlar kullanılır. Yarı Motoru, Kapanış Motoru’nun skor dağılımını kullanır. Son iki sütun yalnızca her iki tarafta da fiyat veya tahmin bulunan aynı maçları karşılaştırır. Brier ve log-loss için düşük değer daha iyidir. Taban: hep en sık sonucu söyleyen tahminin isabeti; nadir pazarlarda (5.5/6.5 Üst gibi) isabet bu tabandan ibaret olabilir. Beceri: dönemin gerçek frekanslarını sabit tahmin etmeye göre Brier beceri skoru (0 = tabandan iyi değil, pozitif = daha iyi).

| Motor | Pazar | Maç | İsabet | Taban | Beceri | Brier | Log-loss | Ortak maç | Ortak log-loss (motor / piyasa) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Kapanış | MS (1X2) | 1686 | %53.6 ±2.4 | %43.2 | +0.123 | 0.570 | 0.957 | 1673 | 0.957 / 0.953 |
| Kapanış | 1.5 Alt/Üst | 1249 | %77.9 ±2.3 | %77.9 | +0.027 | 0.335 | 0.516 | - | - |
| Kapanış | 2.5 Alt/Üst | 1249 | %59.6 ±2.7 | %53.5 | +0.048 | 0.474 | 0.666 | 1160 | 0.666 / 0.665 |
| Kapanış | 3.5 Alt/Üst | 1249 | %67.7 ±2.6 | %66.5 | +0.052 | 0.422 | 0.612 | - | - |
| Kapanış | KG | 1249 | %56.4 ±2.7 | %54.8 | +0.015 | 0.488 | 0.681 | - | - |
| Kapanış | Ev 1.5 Üst | 1249 | %63.6 ±2.7 | %55.8 | +0.099 | 0.444 | 0.635 | - | - |
| Kapanış | Dep 1.5 Üst | 1249 | %68.1 ±2.6 | %63.6 | +0.097 | 0.418 | 0.607 | - | - |
| Yarı | İY (1X2) | 1667 | %46.8 ±2.4 | %38.6 | +0.071 | 0.614 | 1.015 | - | - |
| Yarı | 2Y (1X2) | 1455 | %46.8 ±2.6 | %38.8 | +0.065 | 0.619 | 1.028 | - | - |
| Yarı | İY/MS | 1667 | %34.1 ±2.3 | %25.7 | +0.060 | 0.788 | 1.839 | - | - |
| Yarı | İY 1.5 Üst | 1232 | %64.6 ±2.7 | %64.4 | +0.017 | 0.451 | 0.642 | - | - |
| Yarı | 2Y 1.5 Üst | 1232 | %56.7 ±2.8 | %53.2 | +0.020 | 0.488 | 0.681 | - | - |
| Yarı | İki Yarıda KG | 1232 | %94.2 ±1.3 | %94.2 | +0.004 | 0.108 | 0.218 | - | - |
| Yarı | 5.5 Alt/Üst | 1165 | %92.7 ±1.5 | %92.7 | +0.041 | 0.130 | 0.244 | - | - |
| Yarı | 6.5 Alt/Üst | 1165 | %97.3 ±0.9 | %97.3 | +0.026 | 0.050 | 0.115 | - | - |
| Yarı | İY 0.5 Üst | 627 | %71.6 ±3.5 | %71.6 | +0.014 | 0.401 | 0.590 | - | - |
| Yarı | İY KG | 627 | %78.6 ±3.2 | %78.6 | +0.010 | 0.333 | 0.513 | - | - |
| Yarı | 2Y KG | 627 | %73.2 ±3.5 | %73.2 | +0.007 | 0.390 | 0.578 | - | - |
| Yarı | İki Yarıda 1.5 Üst | 627 | %82.5 ±3.0 | %82.5 | +0.016 | 0.285 | 0.456 | - | - |
| Yarı | Gol aralığı | 632 | %45.7 ±3.9 | %46.0 | +0.017 | 0.661 | 1.196 | - | - |
| Yarı | İY skoru | 1148 | %29.4 ±2.6 | %27.7 | +0.019 | 0.819 | 2.001 | - | - |
| Yarı | 2Y skoru | 1148 | %20.5 ±2.3 | %20.6 | +0.009 | 0.869 | 2.262 | - | - |

Kalibrasyon tablolarında gerçekleşenin yanındaki aralık 95% Wilson aralığıdır; tahmin bu aralığın dışındaysa bant "dışında" diye işaretlenir (ortalama sapma düşük olasılık bantlarındaki hatayı gizleyebilir).

### Kalibrasyon: MS (her seçim ayrı) (ortalama sapma %0.6)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 248 | %6.6 | %3.6 (%1.9-6.8) | aralıkta |
| %10-20 | 686 | %16.0 | %15.3 (%12.8-18.2) | aralıkta |
| %20-30 | 1862 | %25.1 | %25.6 (%23.6-27.6) | aralıkta |
| %30-40 | 837 | %34.4 | %34.4 (%31.3-37.7) | aralıkta |
| %40-50 | 544 | %44.7 | %44.1 (%40.0-48.3) | aralıkta |
| %50-60 | 423 | %54.6 | %55.3 (%50.6-60.0) | aralıkta |
| %60-70 | 227 | %64.5 | %64.8 (%58.3-70.7) | aralıkta |
| %70-80 | 144 | %75.0 | %75.7 (%68.1-82.0) | aralıkta |
| %80-90 | 67 | %84.9 | %89.6 (%80.0-94.8) | aralıkta |
| %90-100 | 20 | %92.7 | %90.0 (%69.9-97.2) | aralıkta |

### Kalibrasyon: 2.5 Üst (ortalama sapma %2.8)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %20-30 | 8 | %29.1 | %12.5 (%2.2-47.1) | aralıkta |
| %30-40 | 69 | %36.0 | %36.2 (%25.9-48.0) | aralıkta |
| %40-50 | 256 | %45.9 | %39.8 (%34.0-45.9) | aralıkta |
| %50-60 | 528 | %54.8 | %53.0 (%48.8-57.3) | aralıkta |
| %60-70 | 295 | %64.1 | %65.8 (%60.2-70.9) | aralıkta |
| %70-80 | 81 | %74.0 | %69.1 (%58.4-78.1) | aralıkta |
| %80-90 | 12 | %82.6 | %83.3 (%55.2-95.3) | aralıkta |

### Kalibrasyon: KG Var (ortalama sapma %0.7)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %20-30 | 1 | %28.1 | %0.0 (%0.0-79.3) | aralıkta |
| %30-40 | 30 | %37.8 | %40.0 (%24.6-57.7) | aralıkta |
| %40-50 | 216 | %46.3 | %46.8 (%40.2-53.4) | aralıkta |
| %50-60 | 721 | %55.3 | %54.5 (%50.9-58.1) | aralıkta |
| %60-70 | 260 | %63.3 | %62.7 (%56.7-68.3) | aralıkta |
| %70-80 | 21 | %72.6 | %71.4 (%50.0-86.2) | aralıkta |

### Kalibrasyon: İY/MS (her seçim ayrı) (ortalama sapma %0.2)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 8500 | %4.4 | %4.3 (%3.9-4.8) | aralıkta |
| %10-20 | 4516 | %14.7 | %14.7 (%13.7-15.8) | aralıkta |
| %20-30 | 1108 | %23.8 | %23.5 (%21.1-26.1) | aralıkta |
| %30-40 | 495 | %34.2 | %34.7 (%30.7-39.0) | aralıkta |
| %40-50 | 214 | %44.2 | %43.5 (%37.0-50.2) | aralıkta |
| %50-60 | 104 | %53.9 | %60.6 (%51.0-69.4) | aralıkta |
| %60-70 | 50 | %64.3 | %74.0 (%60.4-84.1) | aralıkta |
| %70-80 | 15 | %74.4 | %66.7 (%41.7-84.8) | aralıkta |
| %80-90 | 1 | %82.2 | %100.0 (%20.7-100.0) | aralıkta |

### Kalibrasyon: İki Yarıda KG Var (ortalama sapma %0.5)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 1146 | %5.8 | %5.8 (%4.6-7.3) | aralıkta |
| %10-20 | 86 | %11.9 | %5.8 (%2.5-12.9) | aralıkta |

### Kalibrasyon: 5.5 Üst (ortalama sapma %0.8)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 897 | %5.9 | %5.1 (%3.9-6.8) | aralıkta |
| %10-20 | 237 | %13.2 | %12.7 (%9.0-17.5) | aralıkta |
| %20-30 | 28 | %23.4 | %28.6 (%15.3-47.1) | aralıkta |
| %30-40 | 3 | %32.0 | %33.3 (%6.1-79.2) | aralıkta |

## Seçimler: CLV ve sanal kâr/zarar (sabit 1 birim)

CLV: alınan oran × kapanış adil olasılığı − 1 (pozitif = kapanıştan iyi fiyat alındı). Uzun vadede kârı en iyi öngören ölçü budur; kâr/zarar çok daha gürültülüdür.

| Tür | Seçim | Sonuçlanan | Tutan | Ort. oran | Kâr (birim) | ROI | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 5 | 5 | 1 | 3.65 | -2.95 | −%59.0 ±80.4 | −%24.43 ±5.56 (n 3) |
| Düşük eşikli ayrı liste (EV ≥ -%8; değer değil, beklenen getiri eksi) | 24 | 24 | 6 | 5.17 | -8.99 | −%37.5 ±47.8 | −%20.37 ±4.72 (n 20) |
| Maç başına en olası seçenek (bilgi, oynanmaz) | 1683 | 1665 | 910 | 1.59 | -308.53 | −%18.5 ±3.8 | −%17.60 ±0.28 (n 1558) |
| Motor değerli seçimi (kayıt anındaki eşik) | 5 | 5 | 1 | 3.65 | -2.95 | −%59.0 ±80.4 | −%24.43 ±5.56 (n 3) |
| Anlık Nesine gecikme uyarısı (taze borsa fiyatına göre ≥ %4) | 1 | 1 | 0 | 2.55 | -1.00 | −%100.0 ±0.0 | - (n 0) |
| Yarı Motoru değerli seçimi (İY, İY/MS; kayıt anındaki eşik) | 1 | 1 | 0 | 6.55 | -1.00 | −%100.0 ±0.0 | −%21.20 (n 1) |

### 1,80 dahil, 5,00 hariç seçimler

Aynı seçim farklı türlerde yer alabilir. Satırlar toplanmaz. İsabet ve ROI yalnız sonuçlanan seçimleri, CLV ise sonraki fiyatı bulunan seçimleri kapsar. Az sayıda seçimden kalıcı avantaj çıkarılamaz.

| Tür | Sonuçlanan | İsabet | ROI | CLV sayısı | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 4 | %25.0 | −%48.8 | 2 | −%24.59 |
| Düşük eşikli ayrı liste (EV ≥ -%8; değer değil, beklenen getiri eksi) | 14 | %28.6 | −%16.4 | 14 | −%19.17 |
| Maç başına en olası seçenek (bilgi, oynanmaz) | 208 | %33.2 | −%24.0 | 196 | −%19.32 |
| Motor değerli seçimi (kayıt anındaki eşik) | 4 | %25.0 | −%48.8 | 2 | −%24.59 |
| Anlık Nesine gecikme uyarısı (taze borsa fiyatına göre ≥ %4) | 1 | %0.0 | −%100.0 | 0 | - |

> Sonuçlanan seçim 200'den az olan türlerde ROI tamamen şansa açık; ± aralığı sıfırı içeriyorsa kâr da zarar da kanıt değildir.

## İlk 11 güncellemesi

Geç veya zamanı doğrulanamayan 24 maç ölçüm dışında. Maç öncesi ilk 11 kaydı olan maç: 565; eksik etkisi uygulanan (fiyat ilk 11'den önce alınmış ve düzenli oyuncu eksiği var): 12. Fark: güncel tahminin log-loss'u − ilk tahminin (negatif = güncelleme iyileştirdi). Üreten: `scripts/ilk11_guncelle.py`.

- 504: kadro öncesi olduğu doğrulanmayan fiyat.
- 49: takım geçmişi yetersiz (en az 5 önceki ilk 11 gerekli).

75 dakikalık muhafazakâr sınırı geçmek, fiyatın kadroyu kesin içerdiğini kanıtlamaz.

| Pazar | Maç | Log-loss farkı |
| --- | ---: | ---: |
| MS (1X2) | 12 | -0.0075 ±0.0156 |
| 2.5 Alt/Üst | 7 | -0.0023 ±0.0089 |
| KG | 7 | -0.0030 ±0.0053 |
| 2.5 Üst + KG Var | 5 | -0.0047 ±0.0097 |
| İY (1X2) | 12 | -0.0072 ±0.0122 |

### Erken fiyatla kadro deneyi

305 maç önü eşleştirme; 302 doğrulanmış sonuç. Aynı erken fiyatla kadrolu/kadrosuz tahmin; en güncel tahminle kıyas değildir. Yalnız yeni zaman damgalı kayıtlar. Ana tahmin ve seçimler değiştirilmez.

| Pazar | Maç | Log-loss farkı |
| --- | ---: | ---: |
| MS (1X2) | 302 | +0.0028 ±0.0029 |
| 2.5 Alt/Üst | 301 | +0.0006 ±0.0029 |
| KG | 301 | -0.0010 ±0.0018 |
| 2.5 Üst + KG Var | 117 | +0.0007 ±0.0037 |
| İY (1X2) | 302 | +0.0013 ±0.0023 |

Birleşik pazar yalnız ilk 11 öncesi gol fiyatı ve iki kayıtlı ortak olasılık varsa ölçülür. Eski kayıtlar tekil olasılıkların çarpımıyla tamamlanmaz.

### Düzenli kalecisi eksik takımların maçları

Aynı maçta başka eksikler de olabilir. Fark tüm kadro güncellemesini ölçer. Küçük örneklemlerden kaleci etkisi çıkarılamaz.

| Kayıt | Pazar | Maç | Log-loss farkı |
|---|---|---:|---:|
| Erken fiyat | 2.5 Alt/Üst | 70 | -0.0000 |
| Erken fiyat | KG | 70 | -0.0030 |
| Erken fiyat | 2.5 Üst + KG Var | 25 | +0.0036 |
