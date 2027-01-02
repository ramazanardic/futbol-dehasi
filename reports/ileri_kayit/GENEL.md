# İleriye dönük kayıt: tüm dönem

Maçlar başlamadan önce kaydedilen tahminlerin gerçek sonuçlarla karşılaştırması. Kaynak: `data/ileri_kayit/`, üreten: `scripts/ileri_kayit.py` (`ileri-kayit` iş akışı). Haftalık dosyalar: `haftalik/`. Aynı anda kaydedilen oran kıyası: [PIYASA.md](PIYASA.md). [Günlük ilk 1, 3, 5 ve 10](GUNLUK_SIRALAMA.md). Pazar pazar kör test: [KOR_PAZAR.md](KOR_PAZAR.md). Yarı pazarlarında Nesine oranının kapanışa göre değeri: [YARI_KAPANIS.md](YARI_KAPANIS.md).

**Maç önü veri kanıtı:** ESPN ilk 11 686 maç (mevki bilgisi kullanılabilir 573 maç); Premier League FPL durum bilgisi 44 maç. Ham gözlemler `mac_onu.jsonl` dosyalarında; tahmin başarısı sayımına dahil değil.

Pro Motoru maç öncesi 1X2 kaydı: 456. Aynı karar penceresinde sonuçlanan ortak maç: 306. Ortak maçlarda log-loss (Pro / Kapanış): 0.9891 / 0.9780. Eşli fark: örneklem küçük (en az 500 eşli maç gerekir): üstünlük iddiası yok.

**Pro ek lig deneyi:** 4 zaman damgalı kayıt (ARG: 1, USA: 3). Yalnız önceki skorlar; ana performansa ve seçimlere dahil değildir. Ham kayıt: `pro_golge.jsonl`.

[Günlük karneler](gunluk/) · [Haftalık karneler](haftalik/) · [Aylık karneler](aylik/) · [Motor ve oran paneli](PANEL.md)

Kayıtlı maç: 2157, sonucu doğrulanan: 1896, sonuç bekleyen ya da doğrulanamayan: 261. Seçim: 2127.
LiveScore üzerinden doğrulanan sonuç: 741.
Nesine sonuç akışından (maç koduyla) doğrulanan sonuç: 324.
Depodaki football-data lig dosyalarından doğrulanan sonuç: 2.
İki kaynak bağlantısıyla elle doğrulanan sonuç: 28.
İlk yarı skoru doğrulanan: 1876/1896 (İY, İY/MS ve yarı seçimleri yalnız bunlarda sonuçlanır).
Çalışma: 697; Nesine erişilemeyen: 1; ESPN günü okunamayan: 0.
Son sonuç turu (2027-01-02T14:33:21+00:00): 61 arandı, 5 eklendi; 59 bitmiş ESPN maçına eşleşmedi, 0 skor teyidi yok, 0 özet erişim hatası.
Son tur saatine göre açık kayıtlar: 113 başlamamış, 10 ilk 90 dakikada, 56 arama penceresinde ama doğrulanmamış, 82 arama penceresinden eski.

## Pazar bazında isabet ve kalibrasyon

İlk kayıtlar kullanılır. Yarı Motoru, Kapanış Motoru’nun skor dağılımını kullanır. Son iki sütun yalnızca her iki tarafta da fiyat veya tahmin bulunan aynı maçları karşılaştırır. Brier ve log-loss için düşük değer daha iyidir. Taban: hep en sık sonucu söyleyen tahminin isabeti; nadir pazarlarda (5.5/6.5 Üst gibi) isabet bu tabandan ibaret olabilir. Beceri: dönemin gerçek frekanslarını sabit tahmin etmeye göre Brier beceri skoru (0 = tabandan iyi değil, pozitif = daha iyi).

| Motor | Pazar | Maç | İsabet | Taban | Beceri | Brier | Log-loss | Ortak maç | Ortak log-loss (motor / piyasa) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Kapanış | MS (1X2) | 1896 | %53.1 ±2.2 | %43.0 | +0.119 | 0.573 | 0.962 | 1883 | 0.961 / 0.956 |
| Kapanış | 1.5 Alt/Üst | 1407 | %77.7 ±2.2 | %77.7 | +0.032 | 0.336 | 0.516 | - | - |
| Kapanış | 2.5 Alt/Üst | 1407 | %59.8 ±2.6 | %53.7 | +0.053 | 0.471 | 0.663 | 1318 | 0.663 / 0.662 |
| Kapanış | 3.5 Alt/Üst | 1407 | %67.8 ±2.4 | %66.8 | +0.053 | 0.420 | 0.609 | - | - |
| Kapanış | KG | 1407 | %56.8 ±2.6 | %54.8 | +0.018 | 0.486 | 0.679 | - | - |
| Kapanış | Ev 1.5 Üst | 1407 | %64.0 ±2.5 | %56.0 | +0.104 | 0.442 | 0.632 | - | - |
| Kapanış | Dep 1.5 Üst | 1407 | %67.8 ±2.4 | %63.4 | +0.096 | 0.420 | 0.608 | - | - |
| Yarı | İY (1X2) | 1876 | %47.4 ±2.3 | %39.1 | +0.072 | 0.612 | 1.013 | - | - |
| Yarı | 2Y (1X2) | 1664 | %46.0 ±2.4 | %38.4 | +0.063 | 0.621 | 1.031 | - | - |
| Yarı | İY/MS | 1876 | %34.0 ±2.1 | %25.6 | +0.060 | 0.789 | 1.843 | - | - |
| Yarı | İY 1.5 Üst | 1390 | %64.4 ±2.5 | %64.2 | +0.021 | 0.450 | 0.642 | - | - |
| Yarı | 2Y 1.5 Üst | 1390 | %57.0 ±2.6 | %53.5 | +0.021 | 0.487 | 0.680 | - | - |
| Yarı | İki Yarıda KG | 1390 | %94.2 ±1.2 | %94.2 | +0.006 | 0.108 | 0.217 | - | - |
| Yarı | 5.5 Alt/Üst | 1323 | %92.6 ±1.4 | %92.6 | +0.039 | 0.132 | 0.248 | - | - |
| Yarı | 6.5 Alt/Üst | 1323 | %97.3 ±0.9 | %97.3 | +0.029 | 0.051 | 0.116 | - | - |
| Yarı | İY 0.5 Üst | 785 | %71.6 ±3.2 | %71.6 | +0.021 | 0.398 | 0.587 | - | - |
| Yarı | İY KG | 785 | %79.0 ±2.9 | %79.0 | +0.014 | 0.327 | 0.507 | - | - |
| Yarı | 2Y KG | 785 | %73.9 ±3.1 | %73.9 | +0.009 | 0.382 | 0.570 | - | - |
| Yarı | İki Yarıda 1.5 Üst | 785 | %82.9 ±2.6 | %82.9 | +0.021 | 0.277 | 0.446 | - | - |
| Yarı | Gol aralığı | 790 | %45.8 ±3.5 | %45.8 | +0.020 | 0.661 | 1.197 | - | - |
| Yarı | İY skoru | 1306 | %29.5 ±2.5 | %27.8 | +0.020 | 0.818 | 1.998 | - | - |
| Yarı | 2Y skoru | 1306 | %20.5 ±2.2 | %20.6 | +0.009 | 0.869 | 2.264 | - | - |

Kalibrasyon tablolarında gerçekleşenin yanındaki aralık 95% Wilson aralığıdır; tahmin bu aralığın dışındaysa bant "dışında" diye işaretlenir (ortalama sapma düşük olasılık bantlarındaki hatayı gizleyebilir).

### Kalibrasyon: MS (her seçim ayrı) (ortalama sapma %0.8)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 265 | %6.7 | %3.8 (%2.1-6.8) | aralıkta |
| %10-20 | 761 | %16.1 | %15.5 (%13.1-18.3) | aralıkta |
| %20-30 | 2121 | %25.2 | %25.6 (%23.7-27.5) | aralıkta |
| %30-40 | 937 | %34.4 | %34.7 (%31.7-37.8) | aralıkta |
| %40-50 | 624 | %44.7 | %43.4 (%39.6-47.3) | aralıkta |
| %50-60 | 478 | %54.5 | %56.3 (%51.8-60.7) | aralıkta |
| %60-70 | 253 | %64.5 | %63.6 (%57.5-69.3) | aralıkta |
| %70-80 | 159 | %74.8 | %74.8 (%67.6-80.9) | aralıkta |
| %80-90 | 70 | %85.1 | %90.0 (%80.8-95.1) | aralıkta |
| %90-100 | 20 | %92.7 | %90.0 (%69.9-97.2) | aralıkta |

### Kalibrasyon: 2.5 Üst (ortalama sapma %3.0)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %20-30 | 10 | %28.7 | %10.0 (%1.8-40.4) | aralıkta |
| %30-40 | 79 | %36.0 | %35.4 (%25.8-46.4) | aralıkta |
| %40-50 | 295 | %45.9 | %40.7 (%35.2-46.4) | aralıkta |
| %50-60 | 602 | %54.8 | %52.8 (%48.8-56.8) | aralıkta |
| %60-70 | 322 | %64.0 | %67.1 (%61.8-72.0) | aralıkta |
| %70-80 | 87 | %73.9 | %71.3 (%61.0-79.7) | aralıkta |
| %80-90 | 12 | %82.6 | %83.3 (%55.2-95.3) | aralıkta |

### Kalibrasyon: KG Var (ortalama sapma %0.5)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %20-30 | 1 | %28.1 | %0.0 (%0.0-79.3) | aralıkta |
| %30-40 | 33 | %37.7 | %39.4 (%24.7-56.3) | aralıkta |
| %40-50 | 244 | %46.4 | %45.9 (%39.8-52.2) | aralıkta |
| %50-60 | 818 | %55.3 | %54.6 (%51.2-58.0) | aralıkta |
| %60-70 | 288 | %63.2 | %63.2 (%57.5-68.6) | aralıkta |
| %70-80 | 23 | %72.4 | %73.9 (%53.5-87.5) | aralıkta |

### Kalibrasyon: İY/MS (her seçim ayrı) (ortalama sapma %0.4)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 9528 | %4.4 | %4.3 (%3.9-4.8) | aralıkta |
| %10-20 | 5118 | %14.7 | %14.8 (%13.8-15.7) | aralıkta |
| %20-30 | 1260 | %23.8 | %22.5 (%20.2-24.8) | aralıkta |
| %30-40 | 557 | %34.1 | %36.1 (%32.2-40.2) | aralıkta |
| %40-50 | 243 | %44.2 | %43.2 (%37.1-49.5) | aralıkta |
| %50-60 | 109 | %53.9 | %62.4 (%53.0-70.9) | aralıkta |
| %60-70 | 53 | %64.4 | %75.5 (%62.4-85.1) | aralıkta |
| %70-80 | 15 | %74.4 | %66.7 (%41.7-84.8) | aralıkta |
| %80-90 | 1 | %82.2 | %100.0 (%20.7-100.0) | aralıkta |

### Kalibrasyon: İki Yarıda KG Var (ortalama sapma %0.4)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 1299 | %5.8 | %5.6 (%4.5-7.0) | aralıkta |
| %10-20 | 91 | %12.0 | %7.7 (%3.8-15.0) | aralıkta |

### Kalibrasyon: 5.5 Üst (ortalama sapma %0.9)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 1034 | %5.9 | %5.1 (%3.9-6.6) | aralıkta |
| %10-20 | 258 | %13.2 | %14.0 (%10.3-18.7) | aralıkta |
| %20-30 | 28 | %23.4 | %28.6 (%15.3-47.1) | aralıkta |
| %30-40 | 3 | %32.0 | %33.3 (%6.1-79.2) | aralıkta |

## Seçimler: CLV ve sanal kâr/zarar (sabit 1 birim)

CLV: alınan oran × kapanış adil olasılığı − 1 (pozitif = kapanıştan iyi fiyat alındı). Uzun vadede kârı en iyi öngören ölçü budur; kâr/zarar çok daha gürültülüdür.

| Tür | Seçim | Sonuçlanan | Tutan | Ort. oran | Kâr (birim) | ROI | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 5 | 5 | 1 | 3.65 | -2.95 | −%59.0 ±80.4 | −%24.43 ±5.56 (n 3) |
| Düşük eşikli ayrı liste (EV ≥ -%8; değer değil, beklenen getiri eksi) | 28 | 27 | 8 | 4.89 | -8.42 | −%31.2 ±44.4 | −%17.00 ±6.22 (n 23) |
| Maç başına en olası seçenek (bilgi, oynanmaz) | 2087 | 1905 | 1055 | 1.58 | -337.31 | −%17.7 ±3.5 | −%17.68 ±0.24 (n 1954) |
| Motor değerli seçimi (kayıt anındaki eşik) | 5 | 5 | 1 | 3.65 | -2.95 | −%59.0 ±80.4 | −%24.43 ±5.56 (n 3) |
| Anlık Nesine gecikme uyarısı (taze borsa fiyatına göre ≥ %4) | 1 | 1 | 0 | 2.55 | -1.00 | −%100.0 ±0.0 | - (n 0) |
| Yarı Motoru değerli seçimi (İY, İY/MS; kayıt anındaki eşik) | 1 | 1 | 0 | 6.55 | -1.00 | −%100.0 ±0.0 | −%21.20 (n 1) |

### 1,80 dahil, 5,00 hariç seçimler

Aynı seçim farklı türlerde yer alabilir. Satırlar toplanmaz. İsabet ve ROI yalnız sonuçlanan seçimleri, CLV ise sonraki fiyatı bulunan seçimleri kapsar. Az sayıda seçimden kalıcı avantaj çıkarılamaz.

| Tür | Sonuçlanan | İsabet | ROI | CLV sayısı | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 4 | %25.0 | −%48.8 | 2 | −%24.59 |
| Düşük eşikli ayrı liste (EV ≥ -%8; değer değil, beklenen getiri eksi) | 16 | %31.2 | −%13.8 | 16 | −%16.65 |
| Maç başına en olası seçenek (bilgi, oynanmaz) | 224 | %34.4 | −%22.1 | 232 | −%19.44 |
| Motor değerli seçimi (kayıt anındaki eşik) | 4 | %25.0 | −%48.8 | 2 | −%24.59 |
| Anlık Nesine gecikme uyarısı (taze borsa fiyatına göre ≥ %4) | 1 | %0.0 | −%100.0 | 0 | - |

> Sonuçlanan seçim 200'den az olan türlerde ROI tamamen şansa açık; ± aralığı sıfırı içeriyorsa kâr da zarar da kanıt değildir.

## İlk 11 güncellemesi

Geç veya zamanı doğrulanamayan 25 maç ölçüm dışında. Maç öncesi ilk 11 kaydı olan maç: 704; eksik etkisi uygulanan (fiyat ilk 11'den önce alınmış ve düzenli oyuncu eksiği var): 12. Fark: güncel tahminin log-loss'u − ilk tahminin (negatif = güncelleme iyileştirdi). Üreten: `scripts/ilk11_guncelle.py`.

- 643: kadro öncesi olduğu doğrulanmayan fiyat.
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

444 maç önü eşleştirme; 409 doğrulanmış sonuç. Aynı erken fiyatla kadrolu/kadrosuz tahmin; en güncel tahminle kıyas değildir. Yalnız yeni zaman damgalı kayıtlar. Ana tahmin ve seçimler değiştirilmez.

| Pazar | Maç | Log-loss farkı |
| --- | ---: | ---: |
| MS (1X2) | 409 | +0.0027 ±0.0025 |
| 2.5 Alt/Üst | 408 | +0.0004 ±0.0025 |
| KG | 408 | -0.0011 ±0.0016 |
| 2.5 Üst + KG Var | 224 | -0.0005 ±0.0027 |
| İY (1X2) | 409 | +0.0005 ±0.0020 |

Birleşik pazar yalnız ilk 11 öncesi gol fiyatı ve iki kayıtlı ortak olasılık varsa ölçülür. Eski kayıtlar tekil olasılıkların çarpımıyla tamamlanmaz.

### Düzenli kalecisi eksik takımların maçları

Aynı maçta başka eksikler de olabilir. Fark tüm kadro güncellemesini ölçer. Küçük örneklemlerden kaleci etkisi çıkarılamaz.

| Kayıt | Pazar | Maç | Log-loss farkı |
|---|---|---:|---:|
| Erken fiyat | 2.5 Alt/Üst | 93 | -0.0022 |
| Erken fiyat | KG | 93 | -0.0050 |
| Erken fiyat | 2.5 Üst + KG Var | 48 | -0.0038 |
