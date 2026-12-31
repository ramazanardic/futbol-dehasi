# İleriye dönük kayıt: tüm dönem

Maçlar başlamadan önce kaydedilen tahminlerin gerçek sonuçlarla karşılaştırması. Kaynak: `data/ileri_kayit/`, üreten: `scripts/ileri_kayit.py` (`ileri-kayit` iş akışı). Haftalık dosyalar: `haftalik/`. Aynı anda kaydedilen oran kıyası: [PIYASA.md](PIYASA.md). [Günlük ilk 1, 3, 5 ve 10](GUNLUK_SIRALAMA.md). Pazar pazar kör test: [KOR_PAZAR.md](KOR_PAZAR.md). Yarı pazarlarında Nesine oranının kapanışa göre değeri: [YARI_KAPANIS.md](YARI_KAPANIS.md).

**Maç önü veri kanıtı:** ESPN ilk 11 610 maç (mevki bilgisi kullanılabilir 507 maç); Premier League FPL durum bilgisi 37 maç. Ham gözlemler `mac_onu.jsonl` dosyalarında; tahmin başarısı sayımına dahil değil.

Pro Motoru maç öncesi 1X2 kaydı: 389. Aynı karar penceresinde sonuçlanan ortak maç: 283. Ortak maçlarda log-loss (Pro / Kapanış): 0.9967 / 0.9848. Eşli fark: örneklem küçük (en az 500 eşli maç gerekir): üstünlük iddiası yok.

**Pro ek lig deneyi:** 4 zaman damgalı kayıt (ARG: 1, USA: 3). Yalnız önceki skorlar; ana performansa ve seçimlere dahil değildir. Ham kayıt: `pro_golge.jsonl`.

[Günlük karneler](gunluk/) · [Haftalık karneler](haftalik/) · [Aylık karneler](aylik/) · [Motor ve oran paneli](PANEL.md)

Kayıtlı maç: 1949, sonucu doğrulanan: 1817, sonuç bekleyen ya da doğrulanamayan: 132. Seçim: 1886.
LiveScore üzerinden doğrulanan sonuç: 731.
Nesine sonuç akışından (maç koduyla) doğrulanan sonuç: 299.
Depodaki football-data lig dosyalarından doğrulanan sonuç: 2.
İki kaynak bağlantısıyla elle doğrulanan sonuç: 28.
İlk yarı skoru doğrulanan: 1797/1817 (İY, İY/MS ve yarı seçimleri yalnız bunlarda sonuçlanır).
Çalışma: 629; Nesine erişilemeyen: 1; ESPN günü okunamayan: 0.
Son sonuç turu (2026-12-31T10:11:28+00:00): 49 arandı, 1 eklendi; 47 bitmiş ESPN maçına eşleşmedi, 1 skor teyidi yok, 0 özet erişim hatası.
Son tur saatine göre açık kayıtlar: 17 başlamamış, 0 ilk 90 dakikada, 48 arama penceresinde ama doğrulanmamış, 67 arama penceresinden eski.

## Pazar bazında isabet ve kalibrasyon

İlk kayıtlar kullanılır. Yarı Motoru, Kapanış Motoru’nun skor dağılımını kullanır. Son iki sütun yalnızca her iki tarafta da fiyat veya tahmin bulunan aynı maçları karşılaştırır. Brier ve log-loss için düşük değer daha iyidir. Taban: hep en sık sonucu söyleyen tahminin isabeti; nadir pazarlarda (5.5/6.5 Üst gibi) isabet bu tabandan ibaret olabilir. Beceri: dönemin gerçek frekanslarını sabit tahmin etmeye göre Brier beceri skoru (0 = tabandan iyi değil, pozitif = daha iyi).

| Motor | Pazar | Maç | İsabet | Taban | Beceri | Brier | Log-loss | Ortak maç | Ortak log-loss (motor / piyasa) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Kapanış | MS (1X2) | 1817 | %53.0 ±2.3 | %42.9 | +0.121 | 0.573 | 0.961 | 1804 | 0.961 / 0.956 |
| Kapanış | 1.5 Alt/Üst | 1354 | %77.5 ±2.2 | %77.5 | +0.033 | 0.338 | 0.519 | - | - |
| Kapanış | 2.5 Alt/Üst | 1354 | %59.8 ±2.6 | %53.2 | +0.053 | 0.472 | 0.664 | 1265 | 0.663 / 0.662 |
| Kapanış | 3.5 Alt/Üst | 1354 | %67.8 ±2.5 | %66.7 | +0.051 | 0.421 | 0.611 | - | - |
| Kapanış | KG | 1354 | %56.6 ±2.6 | %54.4 | +0.018 | 0.487 | 0.680 | - | - |
| Kapanış | Ev 1.5 Üst | 1354 | %64.2 ±2.6 | %56.3 | +0.106 | 0.440 | 0.630 | - | - |
| Kapanış | Dep 1.5 Üst | 1354 | %67.9 ±2.5 | %63.6 | +0.094 | 0.419 | 0.608 | - | - |
| Yarı | İY (1X2) | 1797 | %47.5 ±2.3 | %39.2 | +0.073 | 0.611 | 1.012 | - | - |
| Yarı | 2Y (1X2) | 1585 | %46.6 ±2.5 | %38.5 | +0.064 | 0.620 | 1.030 | - | - |
| Yarı | İY/MS | 1797 | %33.9 ±2.2 | %25.6 | +0.060 | 0.788 | 1.840 | - | - |
| Yarı | İY 1.5 Üst | 1337 | %64.6 ±2.6 | %64.3 | +0.021 | 0.449 | 0.641 | - | - |
| Yarı | 2Y 1.5 Üst | 1337 | %56.7 ±2.7 | %53.6 | +0.020 | 0.487 | 0.680 | - | - |
| Yarı | İki Yarıda KG | 1337 | %94.2 ±1.2 | %94.2 | +0.005 | 0.108 | 0.218 | - | - |
| Yarı | 5.5 Alt/Üst | 1270 | %92.5 ±1.4 | %92.5 | +0.039 | 0.133 | 0.250 | - | - |
| Yarı | 6.5 Alt/Üst | 1270 | %97.2 ±0.9 | %97.2 | +0.029 | 0.052 | 0.117 | - | - |
| Yarı | İY 0.5 Üst | 732 | %70.6 ±3.3 | %70.6 | +0.019 | 0.407 | 0.596 | - | - |
| Yarı | İY KG | 732 | %78.8 ±3.0 | %78.8 | +0.013 | 0.329 | 0.509 | - | - |
| Yarı | 2Y KG | 732 | %74.0 ±3.2 | %74.0 | +0.006 | 0.382 | 0.570 | - | - |
| Yarı | İki Yarıda 1.5 Üst | 732 | %82.8 ±2.7 | %82.8 | +0.018 | 0.280 | 0.450 | - | - |
| Yarı | Gol aralığı | 737 | %45.3 ±3.6 | %45.3 | +0.020 | 0.663 | 1.203 | - | - |
| Yarı | İY skoru | 1253 | %30.0 ±2.5 | %28.3 | +0.020 | 0.816 | 1.992 | - | - |
| Yarı | 2Y skoru | 1253 | %20.8 ±2.2 | %20.7 | +0.009 | 0.869 | 2.266 | - | - |

Kalibrasyon tablolarında gerçekleşenin yanındaki aralık 95% Wilson aralığıdır; tahmin bu aralığın dışındaysa bant "dışında" diye işaretlenir (ortalama sapma düşük olasılık bantlarındaki hatayı gizleyebilir).

### Kalibrasyon: MS (her seçim ayrı) (ortalama sapma %0.8)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 259 | %6.7 | %3.9 (%2.1-7.0) | aralıkta |
| %10-20 | 742 | %16.0 | %15.5 (%13.1-18.3) | aralıkta |
| %20-30 | 2017 | %25.2 | %25.6 (%23.8-27.6) | aralıkta |
| %30-40 | 894 | %34.4 | %34.7 (%31.6-37.9) | aralıkta |
| %40-50 | 592 | %44.7 | %43.6 (%39.6-47.6) | aralıkta |
| %50-60 | 455 | %54.5 | %55.6 (%51.0-60.1) | aralıkta |
| %60-70 | 249 | %64.5 | %63.5 (%57.3-69.2) | aralıkta |
| %70-80 | 154 | %74.8 | %75.3 (%68.0-81.5) | aralıkta |
| %80-90 | 69 | %85.0 | %89.9 (%80.5-95.0) | aralıkta |
| %90-100 | 20 | %92.7 | %90.0 (%69.9-97.2) | aralıkta |

### Kalibrasyon: 2.5 Üst (ortalama sapma %3.2)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %20-30 | 10 | %28.7 | %10.0 (%1.8-40.4) | aralıkta |
| %30-40 | 78 | %36.0 | %34.6 (%25.0-45.7) | aralıkta |
| %40-50 | 279 | %45.9 | %39.8 (%34.2-45.6) | dışında |
| %50-60 | 579 | %54.8 | %52.7 (%48.6-56.7) | aralıkta |
| %60-70 | 311 | %64.1 | %66.6 (%61.1-71.6) | aralıkta |
| %70-80 | 85 | %73.9 | %70.6 (%60.2-79.2) | aralıkta |
| %80-90 | 12 | %82.6 | %83.3 (%55.2-95.3) | aralıkta |

### Kalibrasyon: KG Var (ortalama sapma %0.8)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %20-30 | 1 | %28.1 | %0.0 (%0.0-79.3) | aralıkta |
| %30-40 | 33 | %37.7 | %39.4 (%24.7-56.3) | aralıkta |
| %40-50 | 240 | %46.3 | %45.4 (%39.2-51.7) | aralıkta |
| %50-60 | 781 | %55.3 | %54.5 (%51.0-58.0) | aralıkta |
| %60-70 | 277 | %63.2 | %62.5 (%56.6-68.0) | aralıkta |
| %70-80 | 22 | %72.5 | %72.7 (%51.8-86.8) | aralıkta |

### Kalibrasyon: İY/MS (her seçim ayrı) (ortalama sapma %0.3)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 9153 | %4.4 | %4.3 (%3.9-4.8) | aralıkta |
| %10-20 | 4867 | %14.7 | %14.8 (%13.9-15.9) | aralıkta |
| %20-30 | 1211 | %23.8 | %22.6 (%20.4-25.1) | aralıkta |
| %30-40 | 529 | %34.2 | %35.3 (%31.4-39.5) | aralıkta |
| %40-50 | 238 | %44.2 | %43.3 (%37.1-49.6) | aralıkta |
| %50-60 | 107 | %53.9 | %61.7 (%52.2-70.3) | aralıkta |
| %60-70 | 52 | %64.3 | %75.0 (%61.8-84.8) | aralıkta |
| %70-80 | 15 | %74.4 | %66.7 (%41.7-84.8) | aralıkta |
| %80-90 | 1 | %82.2 | %100.0 (%20.7-100.0) | aralıkta |

### Kalibrasyon: İki Yarıda KG Var (ortalama sapma %0.4)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 1249 | %5.8 | %5.7 (%4.5-7.1) | aralıkta |
| %10-20 | 88 | %11.9 | %6.8 (%3.2-14.1) | aralıkta |

### Kalibrasyon: 5.5 Üst (ortalama sapma %0.7)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 989 | %5.9 | %5.3 (%4.0-6.8) | aralıkta |
| %10-20 | 250 | %13.2 | %13.6 (%9.9-18.4) | aralıkta |
| %20-30 | 28 | %23.4 | %28.6 (%15.3-47.1) | aralıkta |
| %30-40 | 3 | %32.0 | %33.3 (%6.1-79.2) | aralıkta |

## Seçimler: CLV ve sanal kâr/zarar (sabit 1 birim)

CLV: alınan oran × kapanış adil olasılığı − 1 (pozitif = kapanıştan iyi fiyat alındı). Uzun vadede kârı en iyi öngören ölçü budur; kâr/zarar çok daha gürültülüdür.

| Tür | Seçim | Sonuçlanan | Tutan | Ort. oran | Kâr (birim) | ROI | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 5 | 5 | 1 | 3.65 | -2.95 | −%59.0 ±80.4 | −%24.43 ±5.56 (n 3) |
| Düşük eşikli ayrı liste (EV ≥ -%8; değer değil, beklenen getiri eksi) | 27 | 27 | 8 | 4.89 | -8.42 | −%31.2 ±44.4 | −%17.00 ±6.22 (n 23) |
| Maç başına en olası seçenek (bilgi, oynanmaz) | 1847 | 1816 | 1002 | 1.58 | -327.93 | −%18.1 ±3.6 | −%17.62 ±0.26 (n 1714) |
| Motor değerli seçimi (kayıt anındaki eşik) | 5 | 5 | 1 | 3.65 | -2.95 | −%59.0 ±80.4 | −%24.43 ±5.56 (n 3) |
| Anlık Nesine gecikme uyarısı (taze borsa fiyatına göre ≥ %4) | 1 | 1 | 0 | 2.55 | -1.00 | −%100.0 ±0.0 | - (n 0) |
| Yarı Motoru değerli seçimi (İY, İY/MS; kayıt anındaki eşik) | 1 | 1 | 0 | 6.55 | -1.00 | −%100.0 ±0.0 | −%21.20 (n 1) |

### 1,80 dahil, 5,00 hariç seçimler

Aynı seçim farklı türlerde yer alabilir. Satırlar toplanmaz. İsabet ve ROI yalnız sonuçlanan seçimleri, CLV ise sonraki fiyatı bulunan seçimleri kapsar. Az sayıda seçimden kalıcı avantaj çıkarılamaz.

| Tür | Sonuçlanan | İsabet | ROI | CLV sayısı | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 4 | %25.0 | −%48.8 | 2 | −%24.59 |
| Düşük eşikli ayrı liste (EV ≥ -%8; değer değil, beklenen getiri eksi) | 16 | %31.2 | −%13.8 | 16 | −%16.65 |
| Maç başına en olası seçenek (bilgi, oynanmaz) | 216 | %33.3 | −%24.1 | 207 | −%19.26 |
| Motor değerli seçimi (kayıt anındaki eşik) | 4 | %25.0 | −%48.8 | 2 | −%24.59 |
| Anlık Nesine gecikme uyarısı (taze borsa fiyatına göre ≥ %4) | 1 | %0.0 | −%100.0 | 0 | - |

> Sonuçlanan seçim 200'den az olan türlerde ROI tamamen şansa açık; ± aralığı sıfırı içeriyorsa kâr da zarar da kanıt değildir.

## İlk 11 güncellemesi

Geç veya zamanı doğrulanamayan 24 maç ölçüm dışında. Maç öncesi ilk 11 kaydı olan maç: 628; eksik etkisi uygulanan (fiyat ilk 11'den önce alınmış ve düzenli oyuncu eksiği var): 12. Fark: güncel tahminin log-loss'u − ilk tahminin (negatif = güncelleme iyileştirdi). Üreten: `scripts/ilk11_guncelle.py`.

- 567: kadro öncesi olduğu doğrulanmayan fiyat.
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

368 maç önü eşleştirme; 366 doğrulanmış sonuç. Aynı erken fiyatla kadrolu/kadrosuz tahmin; en güncel tahminle kıyas değildir. Yalnız yeni zaman damgalı kayıtlar. Ana tahmin ve seçimler değiştirilmez.

| Pazar | Maç | Log-loss farkı |
| --- | ---: | ---: |
| MS (1X2) | 366 | +0.0028 ±0.0025 |
| 2.5 Alt/Üst | 365 | +0.0007 ±0.0026 |
| KG | 365 | -0.0008 ±0.0017 |
| 2.5 Üst + KG Var | 181 | +0.0003 ±0.0030 |
| İY (1X2) | 366 | +0.0014 ±0.0020 |

Birleşik pazar yalnız ilk 11 öncesi gol fiyatı ve iki kayıtlı ortak olasılık varsa ölçülür. Eski kayıtlar tekil olasılıkların çarpımıyla tamamlanmaz.

### Düzenli kalecisi eksik takımların maçları

Aynı maçta başka eksikler de olabilir. Fark tüm kadro güncellemesini ölçer. Küçük örneklemlerden kaleci etkisi çıkarılamaz.

| Kayıt | Pazar | Maç | Log-loss farkı |
|---|---|---:|---:|
| Erken fiyat | 2.5 Alt/Üst | 81 | -0.0005 |
| Erken fiyat | KG | 81 | -0.0041 |
| Erken fiyat | 2.5 Üst + KG Var | 36 | -0.0003 |
