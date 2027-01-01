# İleriye dönük kayıt: tüm dönem

Maçlar başlamadan önce kaydedilen tahminlerin gerçek sonuçlarla karşılaştırması. Kaynak: `data/ileri_kayit/`, üreten: `scripts/ileri_kayit.py` (`ileri-kayit` iş akışı). Haftalık dosyalar: `haftalik/`. Aynı anda kaydedilen oran kıyası: [PIYASA.md](PIYASA.md). [Günlük ilk 1, 3, 5 ve 10](GUNLUK_SIRALAMA.md). Pazar pazar kör test: [KOR_PAZAR.md](KOR_PAZAR.md). Yarı pazarlarında Nesine oranının kapanışa göre değeri: [YARI_KAPANIS.md](YARI_KAPANIS.md).

**Maç önü veri kanıtı:** ESPN ilk 11 618 maç (mevki bilgisi kullanılabilir 515 maç); Premier League FPL durum bilgisi 37 maç. Ham gözlemler `mac_onu.jsonl` dosyalarında; tahmin başarısı sayımına dahil değil.

Pro Motoru maç öncesi 1X2 kaydı: 411. Aynı karar penceresinde sonuçlanan ortak maç: 283. Ortak maçlarda log-loss (Pro / Kapanış): 0.9967 / 0.9848. Eşli fark: örneklem küçük (en az 500 eşli maç gerekir): üstünlük iddiası yok.

**Pro ek lig deneyi:** 4 zaman damgalı kayıt (ARG: 1, USA: 3). Yalnız önceki skorlar; ana performansa ve seçimlere dahil değildir. Ham kayıt: `pro_golge.jsonl`.

[Günlük karneler](gunluk/) · [Haftalık karneler](haftalik/) · [Aylık karneler](aylik/) · [Motor ve oran paneli](PANEL.md)

Kayıtlı maç: 2005, sonucu doğrulanan: 1839, sonuç bekleyen ya da doğrulanamayan: 166. Seçim: 1943.
LiveScore üzerinden doğrulanan sonuç: 736.
Nesine sonuç akışından (maç koduyla) doğrulanan sonuç: 310.
Depodaki football-data lig dosyalarından doğrulanan sonuç: 2.
İki kaynak bağlantısıyla elle doğrulanan sonuç: 28.
İlk yarı skoru doğrulanan: 1819/1839 (İY, İY/MS ve yarı seçimleri yalnız bunlarda sonuçlanır).
Çalışma: 666; Nesine erişilemeyen: 1; ESPN günü okunamayan: 0.
Son sonuç turu (2027-01-01T13:59:22+00:00): 37 arandı, 0 eklendi; 37 bitmiş ESPN maçına eşleşmedi, 0 skor teyidi yok, 0 özet erişim hatası.
Son tur saatine göre açık kayıtlar: 39 başlamamış, 10 ilk 90 dakikada, 37 arama penceresinde ama doğrulanmamış, 80 arama penceresinden eski.

## Pazar bazında isabet ve kalibrasyon

İlk kayıtlar kullanılır. Yarı Motoru, Kapanış Motoru’nun skor dağılımını kullanır. Son iki sütun yalnızca her iki tarafta da fiyat veya tahmin bulunan aynı maçları karşılaştırır. Brier ve log-loss için düşük değer daha iyidir. Taban: hep en sık sonucu söyleyen tahminin isabeti; nadir pazarlarda (5.5/6.5 Üst gibi) isabet bu tabandan ibaret olabilir. Beceri: dönemin gerçek frekanslarını sabit tahmin etmeye göre Brier beceri skoru (0 = tabandan iyi değil, pozitif = daha iyi).

| Motor | Pazar | Maç | İsabet | Taban | Beceri | Brier | Log-loss | Ortak maç | Ortak log-loss (motor / piyasa) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Kapanış | MS (1X2) | 1839 | %53.0 ±2.3 | %42.9 | +0.120 | 0.573 | 0.961 | 1826 | 0.961 / 0.956 |
| Kapanış | 1.5 Alt/Üst | 1363 | %77.5 ±2.2 | %77.5 | +0.033 | 0.337 | 0.518 | - | - |
| Kapanış | 2.5 Alt/Üst | 1363 | %60.0 ±2.6 | %53.4 | +0.054 | 0.471 | 0.663 | 1274 | 0.663 / 0.661 |
| Kapanış | 3.5 Alt/Üst | 1363 | %67.8 ±2.5 | %66.7 | +0.052 | 0.421 | 0.610 | - | - |
| Kapanış | KG | 1363 | %56.7 ±2.6 | %54.5 | +0.019 | 0.487 | 0.680 | - | - |
| Kapanış | Ev 1.5 Üst | 1363 | %64.1 ±2.5 | %56.2 | +0.105 | 0.441 | 0.631 | - | - |
| Kapanış | Dep 1.5 Üst | 1363 | %67.9 ±2.5 | %63.5 | +0.094 | 0.420 | 0.609 | - | - |
| Yarı | İY (1X2) | 1819 | %47.6 ±2.3 | %39.3 | +0.073 | 0.611 | 1.011 | - | - |
| Yarı | 2Y (1X2) | 1607 | %46.4 ±2.4 | %38.3 | +0.064 | 0.621 | 1.030 | - | - |
| Yarı | İY/MS | 1819 | %34.0 ±2.2 | %25.6 | +0.060 | 0.788 | 1.839 | - | - |
| Yarı | İY 1.5 Üst | 1346 | %64.8 ±2.6 | %64.5 | +0.021 | 0.448 | 0.640 | - | - |
| Yarı | 2Y 1.5 Üst | 1346 | %56.7 ±2.6 | %53.4 | +0.020 | 0.488 | 0.681 | - | - |
| Yarı | İki Yarıda KG | 1346 | %94.3 ±1.2 | %94.3 | +0.004 | 0.107 | 0.217 | - | - |
| Yarı | 5.5 Alt/Üst | 1279 | %92.6 ±1.4 | %92.6 | +0.039 | 0.132 | 0.249 | - | - |
| Yarı | 6.5 Alt/Üst | 1279 | %97.3 ±0.9 | %97.3 | +0.029 | 0.052 | 0.116 | - | - |
| Yarı | İY 0.5 Üst | 741 | %70.7 ±3.3 | %70.7 | +0.020 | 0.406 | 0.595 | - | - |
| Yarı | İY KG | 741 | %78.9 ±2.9 | %78.9 | +0.014 | 0.328 | 0.507 | - | - |
| Yarı | 2Y KG | 741 | %73.8 ±3.2 | %73.8 | +0.007 | 0.384 | 0.571 | - | - |
| Yarı | İki Yarıda 1.5 Üst | 741 | %83.0 ±2.7 | %83.0 | +0.018 | 0.277 | 0.447 | - | - |
| Yarı | Gol aralığı | 746 | %45.4 ±3.6 | %45.4 | +0.021 | 0.662 | 1.200 | - | - |
| Yarı | İY skoru | 1262 | %30.0 ±2.5 | %28.3 | +0.020 | 0.816 | 1.989 | - | - |
| Yarı | 2Y skoru | 1262 | %20.8 ±2.2 | %20.6 | +0.009 | 0.869 | 2.268 | - | - |

Kalibrasyon tablolarında gerçekleşenin yanındaki aralık 95% Wilson aralığıdır; tahmin bu aralığın dışındaysa bant "dışında" diye işaretlenir (ortalama sapma düşük olasılık bantlarındaki hatayı gizleyebilir).

### Kalibrasyon: MS (her seçim ayrı) (ortalama sapma %0.8)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 260 | %6.7 | %3.8 (%2.1-6.9) | aralıkta |
| %10-20 | 750 | %16.0 | %15.6 (%13.2-18.4) | aralıkta |
| %20-30 | 2046 | %25.2 | %25.6 (%23.7-27.5) | aralıkta |
| %30-40 | 903 | %34.4 | %34.8 (%31.7-37.9) | aralıkta |
| %40-50 | 596 | %44.7 | %43.3 (%39.4-47.3) | aralıkta |
| %50-60 | 466 | %54.5 | %56.0 (%51.5-60.4) | aralıkta |
| %60-70 | 251 | %64.5 | %63.3 (%57.2-69.1) | aralıkta |
| %70-80 | 156 | %74.8 | %75.0 (%67.7-81.1) | aralıkta |
| %80-90 | 69 | %85.0 | %89.9 (%80.5-95.0) | aralıkta |
| %90-100 | 20 | %92.7 | %90.0 (%69.9-97.2) | aralıkta |

### Kalibrasyon: 2.5 Üst (ortalama sapma %3.2)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %20-30 | 10 | %28.7 | %10.0 (%1.8-40.4) | aralıkta |
| %30-40 | 78 | %36.0 | %34.6 (%25.0-45.7) | aralıkta |
| %40-50 | 282 | %45.9 | %39.7 (%34.2-45.5) | dışında |
| %50-60 | 582 | %54.8 | %52.9 (%48.9-56.9) | aralıkta |
| %60-70 | 314 | %64.1 | %66.9 (%61.5-71.9) | aralıkta |
| %70-80 | 85 | %73.9 | %70.6 (%60.2-79.2) | aralıkta |
| %80-90 | 12 | %82.6 | %83.3 (%55.2-95.3) | aralıkta |

### Kalibrasyon: KG Var (ortalama sapma %0.7)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %20-30 | 1 | %28.1 | %0.0 (%0.0-79.3) | aralıkta |
| %30-40 | 33 | %37.7 | %39.4 (%24.7-56.3) | aralıkta |
| %40-50 | 240 | %46.3 | %45.4 (%39.2-51.7) | aralıkta |
| %50-60 | 787 | %55.3 | %54.5 (%51.0-58.0) | aralıkta |
| %60-70 | 280 | %63.2 | %62.9 (%57.1-68.3) | aralıkta |
| %70-80 | 22 | %72.5 | %72.7 (%51.8-86.8) | aralıkta |

### Kalibrasyon: İY/MS (her seçim ayrı) (ortalama sapma %0.4)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 9264 | %4.4 | %4.3 (%3.9-4.7) | aralıkta |
| %10-20 | 4930 | %14.7 | %14.9 (%13.9-15.9) | aralıkta |
| %20-30 | 1220 | %23.8 | %22.5 (%20.2-24.9) | aralıkta |
| %30-40 | 541 | %34.2 | %35.9 (%31.9-40.0) | aralıkta |
| %40-50 | 241 | %44.2 | %43.2 (%37.1-49.5) | aralıkta |
| %50-60 | 107 | %53.9 | %61.7 (%52.2-70.3) | aralıkta |
| %60-70 | 52 | %64.3 | %75.0 (%61.8-84.8) | aralıkta |
| %70-80 | 15 | %74.4 | %66.7 (%41.7-84.8) | aralıkta |
| %80-90 | 1 | %82.2 | %100.0 (%20.7-100.0) | aralıkta |

### Kalibrasyon: İki Yarıda KG Var (ortalama sapma %0.5)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 1258 | %5.8 | %5.6 (%4.5-7.1) | aralıkta |
| %10-20 | 88 | %11.9 | %6.8 (%3.2-14.1) | aralıkta |

### Kalibrasyon: 5.5 Üst (ortalama sapma %0.7)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 996 | %5.9 | %5.2 (%4.0-6.8) | aralıkta |
| %10-20 | 252 | %13.2 | %13.5 (%9.8-18.3) | aralıkta |
| %20-30 | 28 | %23.4 | %28.6 (%15.3-47.1) | aralıkta |
| %30-40 | 3 | %32.0 | %33.3 (%6.1-79.2) | aralıkta |

## Seçimler: CLV ve sanal kâr/zarar (sabit 1 birim)

CLV: alınan oran × kapanış adil olasılığı − 1 (pozitif = kapanıştan iyi fiyat alındı). Uzun vadede kârı en iyi öngören ölçü budur; kâr/zarar çok daha gürültülüdür.

| Tür | Seçim | Sonuçlanan | Tutan | Ort. oran | Kâr (birim) | ROI | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 5 | 5 | 1 | 3.65 | -2.95 | −%59.0 ±80.4 | −%24.43 ±5.56 (n 3) |
| Düşük eşikli ayrı liste (EV ≥ -%8; değer değil, beklenen getiri eksi) | 27 | 27 | 8 | 4.89 | -8.42 | −%31.2 ±44.4 | −%17.00 ±6.22 (n 23) |
| Maç başına en olası seçenek (bilgi, oynanmaz) | 1904 | 1842 | 1017 | 1.58 | -331.09 | −%18.0 ±3.6 | −%17.64 ±0.25 (n 1772) |
| Motor değerli seçimi (kayıt anındaki eşik) | 5 | 5 | 1 | 3.65 | -2.95 | −%59.0 ±80.4 | −%24.43 ±5.56 (n 3) |
| Anlık Nesine gecikme uyarısı (taze borsa fiyatına göre ≥ %4) | 1 | 1 | 0 | 2.55 | -1.00 | −%100.0 ±0.0 | - (n 0) |
| Yarı Motoru değerli seçimi (İY, İY/MS; kayıt anındaki eşik) | 1 | 1 | 0 | 6.55 | -1.00 | −%100.0 ±0.0 | −%21.20 (n 1) |

### 1,80 dahil, 5,00 hariç seçimler

Aynı seçim farklı türlerde yer alabilir. Satırlar toplanmaz. İsabet ve ROI yalnız sonuçlanan seçimleri, CLV ise sonraki fiyatı bulunan seçimleri kapsar. Az sayıda seçimden kalıcı avantaj çıkarılamaz.

| Tür | Sonuçlanan | İsabet | ROI | CLV sayısı | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 4 | %25.0 | −%48.8 | 2 | −%24.59 |
| Düşük eşikli ayrı liste (EV ≥ -%8; değer değil, beklenen getiri eksi) | 16 | %31.2 | −%13.8 | 16 | −%16.65 |
| Maç başına en olası seçenek (bilgi, oynanmaz) | 219 | %33.8 | −%23.3 | 210 | −%19.31 |
| Motor değerli seçimi (kayıt anındaki eşik) | 4 | %25.0 | −%48.8 | 2 | −%24.59 |
| Anlık Nesine gecikme uyarısı (taze borsa fiyatına göre ≥ %4) | 1 | %0.0 | −%100.0 | 0 | - |

> Sonuçlanan seçim 200'den az olan türlerde ROI tamamen şansa açık; ± aralığı sıfırı içeriyorsa kâr da zarar da kanıt değildir.

## İlk 11 güncellemesi

Geç veya zamanı doğrulanamayan 24 maç ölçüm dışında. Maç öncesi ilk 11 kaydı olan maç: 636; eksik etkisi uygulanan (fiyat ilk 11'den önce alınmış ve düzenli oyuncu eksiği var): 12. Fark: güncel tahminin log-loss'u − ilk tahminin (negatif = güncelleme iyileştirdi). Üreten: `scripts/ilk11_guncelle.py`.

- 575: kadro öncesi olduğu doğrulanmayan fiyat.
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

376 maç önü eşleştirme; 371 doğrulanmış sonuç. Aynı erken fiyatla kadrolu/kadrosuz tahmin; en güncel tahminle kıyas değildir. Yalnız yeni zaman damgalı kayıtlar. Ana tahmin ve seçimler değiştirilmez.

| Pazar | Maç | Log-loss farkı |
| --- | ---: | ---: |
| MS (1X2) | 371 | +0.0027 ±0.0025 |
| 2.5 Alt/Üst | 370 | +0.0005 ±0.0026 |
| KG | 370 | -0.0010 ±0.0017 |
| 2.5 Üst + KG Var | 186 | -0.0002 ±0.0030 |
| İY (1X2) | 371 | +0.0014 ±0.0020 |

Birleşik pazar yalnız ilk 11 öncesi gol fiyatı ve iki kayıtlı ortak olasılık varsa ölçülür. Eski kayıtlar tekil olasılıkların çarpımıyla tamamlanmaz.

### Düzenli kalecisi eksik takımların maçları

Aynı maçta başka eksikler de olabilir. Fark tüm kadro güncellemesini ölçer. Küçük örneklemlerden kaleci etkisi çıkarılamaz.

| Kayıt | Pazar | Maç | Log-loss farkı |
|---|---|---:|---:|
| Erken fiyat | 2.5 Alt/Üst | 83 | -0.0013 |
| Erken fiyat | KG | 83 | -0.0046 |
| Erken fiyat | 2.5 Üst + KG Var | 38 | -0.0024 |
