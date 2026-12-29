# İleriye dönük kayıt: tüm dönem

Maçlar başlamadan önce kaydedilen tahminlerin gerçek sonuçlarla karşılaştırması. Kaynak: `data/ileri_kayit/`, üreten: `scripts/ileri_kayit.py` (`ileri-kayit` iş akışı). Haftalık dosyalar: `haftalik/`. Aynı anda kaydedilen oran kıyası: [PIYASA.md](PIYASA.md). [Günlük ilk 1, 3, 5 ve 10](GUNLUK_SIRALAMA.md). Pazar pazar kör test: [KOR_PAZAR.md](KOR_PAZAR.md). Yarı pazarlarında Nesine oranının kapanışa göre değeri: [YARI_KAPANIS.md](YARI_KAPANIS.md).

**Maç önü veri kanıtı:** ESPN ilk 11 550 maç (mevki bilgisi kullanılabilir 449 maç); Premier League FPL durum bilgisi 27 maç. Ham gözlemler `mac_onu.jsonl` dosyalarında; tahmin başarısı sayımına dahil değil.

Pro Motoru maç öncesi 1X2 kaydı: 375. Aynı karar penceresinde sonuçlanan ortak maç: 247. Ortak maçlarda log-loss (Pro / Kapanış): 0.9972 / 0.9914. Eşli fark: örneklem küçük (en az 500 eşli maç gerekir): üstünlük iddiası yok.

**Pro ek lig deneyi:** 4 zaman damgalı kayıt (ARG: 1, USA: 3). Yalnız önceki skorlar; ana performansa ve seçimlere dahil değildir. Ham kayıt: `pro_golge.jsonl`.

[Günlük karneler](gunluk/) · [Haftalık karneler](haftalik/) · [Aylık karneler](aylik/) · [Motor ve oran paneli](PANEL.md)

Kayıtlı maç: 1876, sonucu doğrulanan: 1694, sonuç bekleyen ya da doğrulanamayan: 182. Seçim: 1795.
LiveScore üzerinden doğrulanan sonuç: 717.
Nesine sonuç akışından (maç koduyla) doğrulanan sonuç: 249.
Depodaki football-data lig dosyalarından doğrulanan sonuç: 2.
İki kaynak bağlantısıyla elle doğrulanan sonuç: 28.
İlk yarı skoru doğrulanan: 1675/1694 (İY, İY/MS ve yarı seçimleri yalnız bunlarda sonuçlanır).
Çalışma: 565; Nesine erişilemeyen: 1; ESPN günü okunamayan: 0.
Son sonuç turu (2026-12-29T10:05:23+00:00): 67 arandı, 0 eklendi; 66 bitmiş ESPN maçına eşleşmedi, 1 skor teyidi yok, 0 özet erişim hatası.
Son tur saatine göre açık kayıtlar: 71 başlamamış, 1 ilk 90 dakikada, 67 arama penceresinde ama doğrulanmamış, 43 arama penceresinden eski.

## Pazar bazında isabet ve kalibrasyon

İlk kayıtlar kullanılır. Yarı Motoru, Kapanış Motoru’nun skor dağılımını kullanır. Son iki sütun yalnızca her iki tarafta da fiyat veya tahmin bulunan aynı maçları karşılaştırır. Brier ve log-loss için düşük değer daha iyidir. Taban: hep en sık sonucu söyleyen tahminin isabeti; nadir pazarlarda (5.5/6.5 Üst gibi) isabet bu tabandan ibaret olabilir. Beceri: dönemin gerçek frekanslarını sabit tahmin etmeye göre Brier beceri skoru (0 = tabandan iyi değil, pozitif = daha iyi).

| Motor | Pazar | Maç | İsabet | Taban | Beceri | Brier | Log-loss | Ortak maç | Ortak log-loss (motor / piyasa) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Kapanış | MS (1X2) | 1694 | %53.5 ±2.4 | %43.2 | +0.124 | 0.570 | 0.957 | 1681 | 0.956 / 0.952 |
| Kapanış | 1.5 Alt/Üst | 1254 | %77.9 ±2.3 | %77.9 | +0.028 | 0.335 | 0.515 | - | - |
| Kapanış | 2.5 Alt/Üst | 1254 | %59.6 ±2.7 | %53.4 | +0.049 | 0.473 | 0.666 | 1165 | 0.665 / 0.665 |
| Kapanış | 3.5 Alt/Üst | 1254 | %67.8 ±2.6 | %66.6 | +0.053 | 0.421 | 0.611 | - | - |
| Kapanış | KG | 1254 | %56.5 ±2.7 | %54.7 | +0.015 | 0.488 | 0.681 | - | - |
| Kapanış | Ev 1.5 Üst | 1254 | %63.7 ±2.7 | %55.8 | +0.101 | 0.443 | 0.634 | - | - |
| Kapanış | Dep 1.5 Üst | 1254 | %68.2 ±2.6 | %63.6 | +0.098 | 0.417 | 0.606 | - | - |
| Yarı | İY (1X2) | 1675 | %46.9 ±2.4 | %38.6 | +0.072 | 0.613 | 1.014 | - | - |
| Yarı | 2Y (1X2) | 1463 | %47.0 ±2.6 | %38.8 | +0.066 | 0.618 | 1.027 | - | - |
| Yarı | İY/MS | 1675 | %34.1 ±2.3 | %25.8 | +0.060 | 0.787 | 1.837 | - | - |
| Yarı | İY 1.5 Üst | 1237 | %64.7 ±2.7 | %64.4 | +0.017 | 0.450 | 0.642 | - | - |
| Yarı | 2Y 1.5 Üst | 1237 | %56.7 ±2.8 | %53.3 | +0.020 | 0.488 | 0.681 | - | - |
| Yarı | İki Yarıda KG | 1237 | %94.3 ±1.3 | %94.3 | +0.004 | 0.108 | 0.217 | - | - |
| Yarı | 5.5 Alt/Üst | 1170 | %92.7 ±1.5 | %92.7 | +0.041 | 0.129 | 0.244 | - | - |
| Yarı | 6.5 Alt/Üst | 1170 | %97.4 ±0.9 | %97.4 | +0.026 | 0.050 | 0.115 | - | - |
| Yarı | İY 0.5 Üst | 632 | %71.5 ±3.5 | %71.5 | +0.015 | 0.401 | 0.591 | - | - |
| Yarı | İY KG | 632 | %78.5 ±3.2 | %78.5 | +0.009 | 0.335 | 0.516 | - | - |
| Yarı | 2Y KG | 632 | %73.4 ±3.4 | %73.4 | +0.008 | 0.387 | 0.575 | - | - |
| Yarı | İki Yarıda 1.5 Üst | 632 | %82.6 ±3.0 | %82.6 | +0.015 | 0.283 | 0.454 | - | - |
| Yarı | Gol aralığı | 637 | %45.8 ±3.9 | %46.2 | +0.018 | 0.659 | 1.194 | - | - |
| Yarı | İY skoru | 1153 | %29.4 ±2.6 | %27.8 | +0.019 | 0.818 | 2.000 | - | - |
| Yarı | 2Y skoru | 1153 | %20.6 ±2.3 | %20.6 | +0.009 | 0.869 | 2.259 | - | - |

Kalibrasyon tablolarında gerçekleşenin yanındaki aralık 95% Wilson aralığıdır; tahmin bu aralığın dışındaysa bant "dışında" diye işaretlenir (ortalama sapma düşük olasılık bantlarındaki hatayı gizleyebilir).

### Kalibrasyon: MS (her seçim ayrı) (ortalama sapma %0.6)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 251 | %6.6 | %3.6 (%1.9-6.7) | aralıkta |
| %10-20 | 691 | %16.0 | %15.3 (%12.8-18.2) | aralıkta |
| %20-30 | 1868 | %25.1 | %25.6 (%23.7-27.6) | aralıkta |
| %30-40 | 840 | %34.4 | %34.4 (%31.3-37.7) | aralıkta |
| %40-50 | 545 | %44.7 | %44.0 (%39.9-48.2) | aralıkta |
| %50-60 | 425 | %54.6 | %55.3 (%50.5-60.0) | aralıkta |
| %60-70 | 228 | %64.5 | %64.9 (%58.5-70.8) | aralıkta |
| %70-80 | 146 | %74.9 | %75.3 (%67.8-81.6) | aralıkta |
| %80-90 | 68 | %85.0 | %89.7 (%80.2-94.9) | aralıkta |
| %90-100 | 20 | %92.7 | %90.0 (%69.9-97.2) | aralıkta |

### Kalibrasyon: 2.5 Üst (ortalama sapma %2.9)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %20-30 | 8 | %29.1 | %12.5 (%2.2-47.1) | aralıkta |
| %30-40 | 69 | %36.0 | %36.2 (%25.9-48.0) | aralıkta |
| %40-50 | 259 | %45.9 | %39.8 (%34.0-45.8) | dışında |
| %50-60 | 529 | %54.8 | %52.9 (%48.7-57.1) | aralıkta |
| %60-70 | 295 | %64.1 | %65.8 (%60.2-70.9) | aralıkta |
| %70-80 | 82 | %74.0 | %69.5 (%58.9-78.4) | aralıkta |
| %80-90 | 12 | %82.6 | %83.3 (%55.2-95.3) | aralıkta |

### Kalibrasyon: KG Var (ortalama sapma %0.7)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %20-30 | 1 | %28.1 | %0.0 (%0.0-79.3) | aralıkta |
| %30-40 | 30 | %37.8 | %40.0 (%24.6-57.7) | aralıkta |
| %40-50 | 219 | %46.3 | %46.6 (%40.1-53.2) | aralıkta |
| %50-60 | 723 | %55.2 | %54.5 (%50.9-58.1) | aralıkta |
| %60-70 | 260 | %63.3 | %62.7 (%56.7-68.3) | aralıkta |
| %70-80 | 21 | %72.6 | %71.4 (%50.0-86.2) | aralıkta |

### Kalibrasyon: İY/MS (her seçim ayrı) (ortalama sapma %0.2)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 8546 | %4.4 | %4.3 (%3.9-4.8) | aralıkta |
| %10-20 | 4532 | %14.7 | %14.7 (%13.7-15.8) | aralıkta |
| %20-30 | 1112 | %23.8 | %23.5 (%21.1-26.1) | aralıkta |
| %30-40 | 497 | %34.2 | %34.6 (%30.6-38.9) | aralıkta |
| %40-50 | 217 | %44.2 | %43.8 (%37.3-50.4) | aralıkta |
| %50-60 | 104 | %53.9 | %60.6 (%51.0-69.4) | aralıkta |
| %60-70 | 51 | %64.3 | %74.5 (%61.1-84.5) | aralıkta |
| %70-80 | 15 | %74.4 | %66.7 (%41.7-84.8) | aralıkta |
| %80-90 | 1 | %82.2 | %100.0 (%20.7-100.0) | aralıkta |

### Kalibrasyon: İki Yarıda KG Var (ortalama sapma %0.5)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 1151 | %5.8 | %5.7 (%4.5-7.2) | aralıkta |
| %10-20 | 86 | %11.9 | %5.8 (%2.5-12.9) | aralıkta |

### Kalibrasyon: 5.5 Üst (ortalama sapma %0.9)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 901 | %5.9 | %5.1 (%3.8-6.7) | aralıkta |
| %10-20 | 238 | %13.2 | %12.6 (%9.0-17.4) | aralıkta |
| %20-30 | 28 | %23.4 | %28.6 (%15.3-47.1) | aralıkta |
| %30-40 | 3 | %32.0 | %33.3 (%6.1-79.2) | aralıkta |

## Seçimler: CLV ve sanal kâr/zarar (sabit 1 birim)

CLV: alınan oran × kapanış adil olasılığı − 1 (pozitif = kapanıştan iyi fiyat alındı). Uzun vadede kârı en iyi öngören ölçü budur; kâr/zarar çok daha gürültülüdür.

| Tür | Seçim | Sonuçlanan | Tutan | Ort. oran | Kâr (birim) | ROI | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 5 | 5 | 1 | 3.65 | -2.95 | −%59.0 ±80.4 | −%24.43 ±5.56 (n 3) |
| Düşük eşikli ayrı liste (EV ≥ -%8; değer değil, beklenen getiri eksi) | 24 | 24 | 6 | 5.17 | -8.99 | −%37.5 ±47.8 | −%20.37 ±4.72 (n 20) |
| Maç başına en olası seçenek (bilgi, oynanmaz) | 1759 | 1673 | 915 | 1.59 | -309.81 | −%18.5 ±3.8 | −%17.62 ±0.27 (n 1626) |
| Motor değerli seçimi (kayıt anındaki eşik) | 5 | 5 | 1 | 3.65 | -2.95 | −%59.0 ±80.4 | −%24.43 ±5.56 (n 3) |
| Anlık Nesine gecikme uyarısı (taze borsa fiyatına göre ≥ %4) | 1 | 1 | 0 | 2.55 | -1.00 | −%100.0 ±0.0 | - (n 0) |
| Yarı Motoru değerli seçimi (İY, İY/MS; kayıt anındaki eşik) | 1 | 1 | 0 | 6.55 | -1.00 | −%100.0 ±0.0 | −%21.20 (n 1) |

### 1,80 dahil, 5,00 hariç seçimler

Aynı seçim farklı türlerde yer alabilir. Satırlar toplanmaz. İsabet ve ROI yalnız sonuçlanan seçimleri, CLV ise sonraki fiyatı bulunan seçimleri kapsar. Az sayıda seçimden kalıcı avantaj çıkarılamaz.

| Tür | Sonuçlanan | İsabet | ROI | CLV sayısı | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 4 | %25.0 | −%48.8 | 2 | −%24.59 |
| Düşük eşikli ayrı liste (EV ≥ -%8; değer değil, beklenen getiri eksi) | 14 | %28.6 | −%16.4 | 14 | −%19.17 |
| Maç başına en olası seçenek (bilgi, oynanmaz) | 208 | %33.2 | −%24.0 | 197 | −%19.28 |
| Motor değerli seçimi (kayıt anındaki eşik) | 4 | %25.0 | −%48.8 | 2 | −%24.59 |
| Anlık Nesine gecikme uyarısı (taze borsa fiyatına göre ≥ %4) | 1 | %0.0 | −%100.0 | 0 | - |

> Sonuçlanan seçim 200'den az olan türlerde ROI tamamen şansa açık; ± aralığı sıfırı içeriyorsa kâr da zarar da kanıt değildir.

## İlk 11 güncellemesi

Geç veya zamanı doğrulanamayan 24 maç ölçüm dışında. Maç öncesi ilk 11 kaydı olan maç: 568; eksik etkisi uygulanan (fiyat ilk 11'den önce alınmış ve düzenli oyuncu eksiği var): 12. Fark: güncel tahminin log-loss'u − ilk tahminin (negatif = güncelleme iyileştirdi). Üreten: `scripts/ilk11_guncelle.py`.

- 507: kadro öncesi olduğu doğrulanmayan fiyat.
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

308 maç önü eşleştirme; 305 doğrulanmış sonuç. Aynı erken fiyatla kadrolu/kadrosuz tahmin; en güncel tahminle kıyas değildir. Yalnız yeni zaman damgalı kayıtlar. Ana tahmin ve seçimler değiştirilmez.

| Pazar | Maç | Log-loss farkı |
| --- | ---: | ---: |
| MS (1X2) | 305 | +0.0026 ±0.0029 |
| 2.5 Alt/Üst | 304 | +0.0008 ±0.0029 |
| KG | 304 | -0.0010 ±0.0018 |
| 2.5 Üst + KG Var | 120 | +0.0009 ±0.0036 |
| İY (1X2) | 305 | +0.0013 ±0.0023 |

Birleşik pazar yalnız ilk 11 öncesi gol fiyatı ve iki kayıtlı ortak olasılık varsa ölçülür. Eski kayıtlar tekil olasılıkların çarpımıyla tamamlanmaz.

### Düzenli kalecisi eksik takımların maçları

Aynı maçta başka eksikler de olabilir. Fark tüm kadro güncellemesini ölçer. Küçük örneklemlerden kaleci etkisi çıkarılamaz.

| Kayıt | Pazar | Maç | Log-loss farkı |
|---|---|---:|---:|
| Erken fiyat | 2.5 Alt/Üst | 71 | +0.0008 |
| Erken fiyat | KG | 71 | -0.0027 |
| Erken fiyat | 2.5 Üst + KG Var | 26 | +0.0044 |
