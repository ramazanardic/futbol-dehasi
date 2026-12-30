# İleriye dönük kayıt: tüm dönem

Maçlar başlamadan önce kaydedilen tahminlerin gerçek sonuçlarla karşılaştırması. Kaynak: `data/ileri_kayit/`, üreten: `scripts/ileri_kayit.py` (`ileri-kayit` iş akışı). Haftalık dosyalar: `haftalik/`. Aynı anda kaydedilen oran kıyası: [PIYASA.md](PIYASA.md). [Günlük ilk 1, 3, 5 ve 10](GUNLUK_SIRALAMA.md). Pazar pazar kör test: [KOR_PAZAR.md](KOR_PAZAR.md). Yarı pazarlarında Nesine oranının kapanışa göre değeri: [YARI_KAPANIS.md](YARI_KAPANIS.md).

**Maç önü veri kanıtı:** ESPN ilk 11 595 maç (mevki bilgisi kullanılabilir 492 maç); Premier League FPL durum bilgisi 35 maç. Ham gözlemler `mac_onu.jsonl` dosyalarında; tahmin başarısı sayımına dahil değil.

Pro Motoru maç öncesi 1X2 kaydı: 389. Aynı karar penceresinde sonuçlanan ortak maç: 270. Ortak maçlarda log-loss (Pro / Kapanış): 1.0012 / 0.9954. Eşli fark: örneklem küçük (en az 500 eşli maç gerekir): üstünlük iddiası yok.

**Pro ek lig deneyi:** 4 zaman damgalı kayıt (ARG: 1, USA: 3). Yalnız önceki skorlar; ana performansa ve seçimlere dahil değildir. Ham kayıt: `pro_golge.jsonl`.

[Günlük karneler](gunluk/) · [Haftalık karneler](haftalik/) · [Aylık karneler](aylik/) · [Motor ve oran paneli](PANEL.md)

Kayıtlı maç: 1933, sonucu doğrulanan: 1787, sonuç bekleyen ya da doğrulanamayan: 146. Seçim: 1861.
LiveScore üzerinden doğrulanan sonuç: 726.
Nesine sonuç akışından (maç koduyla) doğrulanan sonuç: 290.
Depodaki football-data lig dosyalarından doğrulanan sonuç: 2.
İki kaynak bağlantısıyla elle doğrulanan sonuç: 28.
İlk yarı skoru doğrulanan: 1767/1787 (İY, İY/MS ve yarı seçimleri yalnız bunlarda sonuçlanır).
Çalışma: 607; Nesine erişilemeyen: 1; ESPN günü okunamayan: 0.
Son sonuç turu (2026-12-30T18:13:00+00:00): 50 arandı, 0 eklendi; 49 bitmiş ESPN maçına eşleşmedi, 1 skor teyidi yok, 0 özet erişim hatası.
Son tur saatine göre açık kayıtlar: 25 başlamamış, 6 ilk 90 dakikada, 50 arama penceresinde ama doğrulanmamış, 65 arama penceresinden eski.

## Pazar bazında isabet ve kalibrasyon

İlk kayıtlar kullanılır. Yarı Motoru, Kapanış Motoru’nun skor dağılımını kullanır. Son iki sütun yalnızca her iki tarafta da fiyat veya tahmin bulunan aynı maçları karşılaştırır. Brier ve log-loss için düşük değer daha iyidir. Taban: hep en sık sonucu söyleyen tahminin isabeti; nadir pazarlarda (5.5/6.5 Üst gibi) isabet bu tabandan ibaret olabilir. Beceri: dönemin gerçek frekanslarını sabit tahmin etmeye göre Brier beceri skoru (0 = tabandan iyi değil, pozitif = daha iyi).

| Motor | Pazar | Maç | İsabet | Taban | Beceri | Brier | Log-loss | Ortak maç | Ortak log-loss (motor / piyasa) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Kapanış | MS (1X2) | 1787 | %53.0 ±2.3 | %43.2 | +0.119 | 0.573 | 0.962 | 1774 | 0.961 / 0.956 |
| Kapanış | 1.5 Alt/Üst | 1330 | %77.6 ±2.2 | %77.6 | +0.031 | 0.337 | 0.518 | - | - |
| Kapanış | 2.5 Alt/Üst | 1330 | %59.7 ±2.6 | %53.3 | +0.051 | 0.473 | 0.665 | 1241 | 0.664 / 0.663 |
| Kapanış | 3.5 Alt/Üst | 1330 | %67.8 ±2.5 | %66.7 | +0.051 | 0.422 | 0.611 | - | - |
| Kapanış | KG | 1330 | %56.5 ±2.7 | %54.4 | +0.016 | 0.488 | 0.681 | - | - |
| Kapanış | Ev 1.5 Üst | 1330 | %63.9 ±2.6 | %56.2 | +0.102 | 0.442 | 0.633 | - | - |
| Kapanış | Dep 1.5 Üst | 1330 | %67.8 ±2.5 | %63.7 | +0.092 | 0.420 | 0.609 | - | - |
| Yarı | İY (1X2) | 1767 | %47.4 ±2.3 | %39.3 | +0.072 | 0.611 | 1.012 | - | - |
| Yarı | 2Y (1X2) | 1555 | %46.4 ±2.5 | %38.8 | +0.062 | 0.621 | 1.031 | - | - |
| Yarı | İY/MS | 1767 | %33.8 ±2.2 | %25.6 | +0.059 | 0.789 | 1.842 | - | - |
| Yarı | İY 1.5 Üst | 1313 | %64.7 ±2.6 | %64.5 | +0.018 | 0.449 | 0.641 | - | - |
| Yarı | 2Y 1.5 Üst | 1313 | %56.6 ±2.7 | %53.2 | +0.020 | 0.488 | 0.681 | - | - |
| Yarı | İki Yarıda KG | 1313 | %94.1 ±1.3 | %94.1 | +0.005 | 0.110 | 0.221 | - | - |
| Yarı | 5.5 Alt/Üst | 1246 | %92.6 ±1.5 | %92.6 | +0.039 | 0.131 | 0.248 | - | - |
| Yarı | 6.5 Alt/Üst | 1246 | %97.4 ±0.9 | %97.4 | +0.027 | 0.050 | 0.114 | - | - |
| Yarı | İY 0.5 Üst | 708 | %70.3 ±3.4 | %70.3 | +0.019 | 0.410 | 0.599 | - | - |
| Yarı | İY KG | 708 | %79.1 ±3.0 | %79.1 | +0.011 | 0.327 | 0.507 | - | - |
| Yarı | 2Y KG | 708 | %73.4 ±3.3 | %73.4 | +0.006 | 0.388 | 0.576 | - | - |
| Yarı | İki Yarıda 1.5 Üst | 708 | %82.6 ±2.8 | %82.6 | +0.018 | 0.282 | 0.453 | - | - |
| Yarı | Gol aralığı | 713 | %45.6 ±3.7 | %45.6 | +0.019 | 0.662 | 1.201 | - | - |
| Yarı | İY skoru | 1229 | %30.2 ±2.6 | %28.5 | +0.020 | 0.816 | 1.991 | - | - |
| Yarı | 2Y skoru | 1229 | %20.3 ±2.2 | %20.3 | +0.008 | 0.870 | 2.269 | - | - |

Kalibrasyon tablolarında gerçekleşenin yanındaki aralık 95% Wilson aralığıdır; tahmin bu aralığın dışındaysa bant "dışında" diye işaretlenir (ortalama sapma düşük olasılık bantlarındaki hatayı gizleyebilir).

### Kalibrasyon: MS (her seçim ayrı) (ortalama sapma %0.7)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 255 | %6.6 | %3.9 (%2.1-7.1) | aralıkta |
| %10-20 | 730 | %16.0 | %15.5 (%13.0-18.3) | aralıkta |
| %20-30 | 1984 | %25.2 | %25.7 (%23.8-27.6) | aralıkta |
| %30-40 | 879 | %34.4 | %34.7 (%31.6-37.9) | aralıkta |
| %40-50 | 582 | %44.7 | %43.8 (%39.8-47.9) | aralıkta |
| %50-60 | 448 | %54.5 | %54.9 (%50.3-59.5) | aralıkta |
| %60-70 | 242 | %64.5 | %64.0 (%57.8-69.8) | aralıkta |
| %70-80 | 153 | %74.8 | %75.2 (%67.8-81.3) | aralıkta |
| %80-90 | 68 | %85.0 | %89.7 (%80.2-94.9) | aralıkta |
| %90-100 | 20 | %92.7 | %90.0 (%69.9-97.2) | aralıkta |

### Kalibrasyon: 2.5 Üst (ortalama sapma %3.1)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %20-30 | 10 | %28.7 | %10.0 (%1.8-40.4) | aralıkta |
| %30-40 | 74 | %35.9 | %36.5 (%26.4-47.9) | aralıkta |
| %40-50 | 279 | %45.9 | %39.8 (%34.2-45.6) | dışında |
| %50-60 | 566 | %54.8 | %52.8 (%48.7-56.9) | aralıkta |
| %60-70 | 306 | %64.1 | %66.3 (%60.9-71.4) | aralıkta |
| %70-80 | 83 | %74.0 | %69.9 (%59.3-78.7) | aralıkta |
| %80-90 | 12 | %82.6 | %83.3 (%55.2-95.3) | aralıkta |

### Kalibrasyon: KG Var (ortalama sapma %0.8)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %20-30 | 1 | %28.1 | %0.0 (%0.0-79.3) | aralıkta |
| %30-40 | 33 | %37.7 | %39.4 (%24.7-56.3) | aralıkta |
| %40-50 | 233 | %46.4 | %45.9 (%39.6-52.3) | aralıkta |
| %50-60 | 770 | %55.2 | %54.5 (%51.0-58.0) | aralıkta |
| %60-70 | 272 | %63.2 | %62.1 (%56.2-67.7) | aralıkta |
| %70-80 | 21 | %72.6 | %71.4 (%50.0-86.2) | aralıkta |

### Kalibrasyon: İY/MS (her seçim ayrı) (ortalama sapma %0.3)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 9000 | %4.4 | %4.3 (%3.9-4.8) | aralıkta |
| %10-20 | 4789 | %14.7 | %14.8 (%13.9-15.9) | aralıkta |
| %20-30 | 1186 | %23.8 | %22.8 (%20.6-25.3) | aralıkta |
| %30-40 | 522 | %34.2 | %34.7 (%30.7-38.9) | aralıkta |
| %40-50 | 233 | %44.2 | %43.8 (%37.6-50.2) | aralıkta |
| %50-60 | 106 | %53.9 | %61.3 (%51.8-70.0) | aralıkta |
| %60-70 | 51 | %64.3 | %74.5 (%61.1-84.5) | aralıkta |
| %70-80 | 15 | %74.4 | %66.7 (%41.7-84.8) | aralıkta |
| %80-90 | 1 | %82.2 | %100.0 (%20.7-100.0) | aralıkta |

### Kalibrasyon: İki Yarıda KG Var (ortalama sapma %0.4)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 1226 | %5.8 | %5.8 (%4.6-7.2) | aralıkta |
| %10-20 | 87 | %11.9 | %6.9 (%3.2-14.2) | aralıkta |

### Kalibrasyon: 5.5 Üst (ortalama sapma %0.6)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 971 | %5.9 | %5.3 (%4.0-6.8) | aralıkta |
| %10-20 | 244 | %13.2 | %13.1 (%9.4-17.9) | aralıkta |
| %20-30 | 28 | %23.4 | %28.6 (%15.3-47.1) | aralıkta |
| %30-40 | 3 | %32.0 | %33.3 (%6.1-79.2) | aralıkta |

## Seçimler: CLV ve sanal kâr/zarar (sabit 1 birim)

CLV: alınan oran × kapanış adil olasılığı − 1 (pozitif = kapanıştan iyi fiyat alındı). Uzun vadede kârı en iyi öngören ölçü budur; kâr/zarar çok daha gürültülüdür.

| Tür | Seçim | Sonuçlanan | Tutan | Ort. oran | Kâr (birim) | ROI | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 5 | 5 | 1 | 3.65 | -2.95 | −%59.0 ±80.4 | −%24.43 ±5.56 (n 3) |
| Düşük eşikli ayrı liste (EV ≥ -%8; değer değil, beklenen getiri eksi) | 24 | 24 | 6 | 5.17 | -8.99 | −%37.5 ±47.8 | −%20.37 ±4.72 (n 20) |
| Maç başına en olası seçenek (bilgi, oynanmaz) | 1825 | 1787 | 984 | 1.58 | -323.51 | −%18.1 ±3.6 | −%17.60 ±0.26 (n 1696) |
| Motor değerli seçimi (kayıt anındaki eşik) | 5 | 5 | 1 | 3.65 | -2.95 | −%59.0 ±80.4 | −%24.43 ±5.56 (n 3) |
| Anlık Nesine gecikme uyarısı (taze borsa fiyatına göre ≥ %4) | 1 | 1 | 0 | 2.55 | -1.00 | −%100.0 ±0.0 | - (n 0) |
| Yarı Motoru değerli seçimi (İY, İY/MS; kayıt anındaki eşik) | 1 | 1 | 0 | 6.55 | -1.00 | −%100.0 ±0.0 | −%21.20 (n 1) |

### 1,80 dahil, 5,00 hariç seçimler

Aynı seçim farklı türlerde yer alabilir. Satırlar toplanmaz. İsabet ve ROI yalnız sonuçlanan seçimleri, CLV ise sonraki fiyatı bulunan seçimleri kapsar. Az sayıda seçimden kalıcı avantaj çıkarılamaz.

| Tür | Sonuçlanan | İsabet | ROI | CLV sayısı | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 4 | %25.0 | −%48.8 | 2 | −%24.59 |
| Düşük eşikli ayrı liste (EV ≥ -%8; değer değil, beklenen getiri eksi) | 14 | %28.6 | −%16.4 | 14 | −%19.17 |
| Maç başına en olası seçenek (bilgi, oynanmaz) | 214 | %33.6 | −%23.4 | 203 | −%19.21 |
| Motor değerli seçimi (kayıt anındaki eşik) | 4 | %25.0 | −%48.8 | 2 | −%24.59 |
| Anlık Nesine gecikme uyarısı (taze borsa fiyatına göre ≥ %4) | 1 | %0.0 | −%100.0 | 0 | - |

> Sonuçlanan seçim 200'den az olan türlerde ROI tamamen şansa açık; ± aralığı sıfırı içeriyorsa kâr da zarar da kanıt değildir.

## İlk 11 güncellemesi

Geç veya zamanı doğrulanamayan 24 maç ölçüm dışında. Maç öncesi ilk 11 kaydı olan maç: 613; eksik etkisi uygulanan (fiyat ilk 11'den önce alınmış ve düzenli oyuncu eksiği var): 12. Fark: güncel tahminin log-loss'u − ilk tahminin (negatif = güncelleme iyileştirdi). Üreten: `scripts/ilk11_guncelle.py`.

- 552: kadro öncesi olduğu doğrulanmayan fiyat.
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

353 maç önü eşleştirme; 351 doğrulanmış sonuç. Aynı erken fiyatla kadrolu/kadrosuz tahmin; en güncel tahminle kıyas değildir. Yalnız yeni zaman damgalı kayıtlar. Ana tahmin ve seçimler değiştirilmez.

| Pazar | Maç | Log-loss farkı |
| --- | ---: | ---: |
| MS (1X2) | 351 | +0.0023 ±0.0026 |
| 2.5 Alt/Üst | 350 | +0.0008 ±0.0027 |
| KG | 350 | -0.0009 ±0.0017 |
| 2.5 Üst + KG Var | 166 | +0.0005 ±0.0032 |
| İY (1X2) | 351 | +0.0013 ±0.0021 |

Birleşik pazar yalnız ilk 11 öncesi gol fiyatı ve iki kayıtlı ortak olasılık varsa ölçülür. Eski kayıtlar tekil olasılıkların çarpımıyla tamamlanmaz.

### Düzenli kalecisi eksik takımların maçları

Aynı maçta başka eksikler de olabilir. Fark tüm kadro güncellemesini ölçer. Küçük örneklemlerden kaleci etkisi çıkarılamaz.

| Kayıt | Pazar | Maç | Log-loss farkı |
|---|---|---:|---:|
| Erken fiyat | 2.5 Alt/Üst | 80 | -0.0004 |
| Erken fiyat | KG | 80 | -0.0038 |
| Erken fiyat | 2.5 Üst + KG Var | 35 | +0.0004 |
