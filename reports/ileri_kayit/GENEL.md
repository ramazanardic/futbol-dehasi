# İleriye dönük kayıt: tüm dönem

Maçlar başlamadan önce kaydedilen tahminlerin gerçek sonuçlarla karşılaştırması. Kaynak: `data/ileri_kayit/`, üreten: `scripts/ileri_kayit.py` (`ileri-kayit` iş akışı). Haftalık dosyalar: `haftalik/`. Aynı anda kaydedilen oran kıyası: [PIYASA.md](PIYASA.md). [Günlük ilk 1, 3, 5 ve 10](GUNLUK_SIRALAMA.md). Pazar pazar kör test: [KOR_PAZAR.md](KOR_PAZAR.md). Yarı pazarlarında Nesine oranının kapanışa göre değeri: [YARI_KAPANIS.md](YARI_KAPANIS.md).

**Maç önü veri kanıtı:** ESPN ilk 11 687 maç (mevki bilgisi kullanılabilir 573 maç); Premier League FPL durum bilgisi 44 maç. Ham gözlemler `mac_onu.jsonl` dosyalarında; tahmin başarısı sayımına dahil değil.

Pro Motoru maç öncesi 1X2 kaydı: 456. Aynı karar penceresinde sonuçlanan ortak maç: 306. Ortak maçlarda log-loss (Pro / Kapanış): 0.9891 / 0.9780. Eşli fark: örneklem küçük (en az 500 eşli maç gerekir): üstünlük iddiası yok.

**Pro ek lig deneyi:** 4 zaman damgalı kayıt (ARG: 1, USA: 3). Yalnız önceki skorlar; ana performansa ve seçimlere dahil değildir. Ham kayıt: `pro_golge.jsonl`.

[Günlük karneler](gunluk/) · [Haftalık karneler](haftalik/) · [Aylık karneler](aylik/) · [Motor ve oran paneli](PANEL.md)

Kayıtlı maç: 2157, sonucu doğrulanan: 1911, sonuç bekleyen ya da doğrulanamayan: 246. Seçim: 2129.
LiveScore üzerinden doğrulanan sonuç: 742.
Nesine sonuç akışından (maç koduyla) doğrulanan sonuç: 334.
Depodaki football-data lig dosyalarından doğrulanan sonuç: 2.
İki kaynak bağlantısıyla elle doğrulanan sonuç: 28.
İlk yarı skoru doğrulanan: 1891/1911 (İY, İY/MS ve yarı seçimleri yalnız bunlarda sonuçlanır).
Çalışma: 699; Nesine erişilemeyen: 1; ESPN günü okunamayan: 0.
Son sonuç turu (2027-01-02T15:17:46+00:00): 63 arandı, 15 eklendi; 59 bitmiş ESPN maçına eşleşmedi, 0 skor teyidi yok, 0 özet erişim hatası.
Son tur saatine göre açık kayıtlar: 43 başlamamış, 72 ilk 90 dakikada, 48 arama penceresinde ama doğrulanmamış, 83 arama penceresinden eski.

## Pazar bazında isabet ve kalibrasyon

İlk kayıtlar kullanılır. Yarı Motoru, Kapanış Motoru’nun skor dağılımını kullanır. Son iki sütun yalnızca her iki tarafta da fiyat veya tahmin bulunan aynı maçları karşılaştırır. Brier ve log-loss için düşük değer daha iyidir. Taban: hep en sık sonucu söyleyen tahminin isabeti; nadir pazarlarda (5.5/6.5 Üst gibi) isabet bu tabandan ibaret olabilir. Beceri: dönemin gerçek frekanslarını sabit tahmin etmeye göre Brier beceri skoru (0 = tabandan iyi değil, pozitif = daha iyi).

| Motor | Pazar | Maç | İsabet | Taban | Beceri | Brier | Log-loss | Ortak maç | Ortak log-loss (motor / piyasa) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Kapanış | MS (1X2) | 1911 | %53.1 ±2.2 | %42.9 | +0.119 | 0.573 | 0.962 | 1898 | 0.962 / 0.957 |
| Kapanış | 1.5 Alt/Üst | 1415 | %77.7 ±2.2 | %77.7 | +0.031 | 0.336 | 0.517 | - | - |
| Kapanış | 2.5 Alt/Üst | 1415 | %59.8 ±2.6 | %53.8 | +0.053 | 0.471 | 0.663 | 1326 | 0.663 / 0.661 |
| Kapanış | 3.5 Alt/Üst | 1415 | %67.7 ±2.4 | %66.6 | +0.054 | 0.421 | 0.610 | - | - |
| Kapanış | KG | 1415 | %56.7 ±2.6 | %54.8 | +0.017 | 0.487 | 0.680 | - | - |
| Kapanış | Ev 1.5 Üst | 1415 | %64.0 ±2.5 | %56.0 | +0.104 | 0.442 | 0.632 | - | - |
| Kapanış | Dep 1.5 Üst | 1415 | %67.9 ±2.4 | %63.3 | +0.098 | 0.419 | 0.608 | - | - |
| Yarı | İY (1X2) | 1891 | %47.4 ±2.3 | %39.2 | +0.072 | 0.612 | 1.013 | - | - |
| Yarı | 2Y (1X2) | 1679 | %46.0 ±2.4 | %38.3 | +0.063 | 0.621 | 1.031 | - | - |
| Yarı | İY/MS | 1891 | %33.8 ±2.1 | %25.6 | +0.059 | 0.789 | 1.842 | - | - |
| Yarı | İY 1.5 Üst | 1398 | %64.4 ±2.5 | %64.1 | +0.022 | 0.450 | 0.642 | - | - |
| Yarı | 2Y 1.5 Üst | 1398 | %57.1 ±2.6 | %53.4 | +0.022 | 0.487 | 0.680 | - | - |
| Yarı | İki Yarıda KG | 1398 | %94.2 ±1.2 | %94.2 | +0.006 | 0.109 | 0.218 | - | - |
| Yarı | 5.5 Alt/Üst | 1331 | %92.6 ±1.4 | %92.6 | +0.045 | 0.131 | 0.247 | - | - |
| Yarı | 6.5 Alt/Üst | 1331 | %97.2 ±0.9 | %97.2 | +0.043 | 0.052 | 0.116 | - | - |
| Yarı | İY 0.5 Üst | 793 | %71.5 ±3.1 | %71.5 | +0.022 | 0.399 | 0.587 | - | - |
| Yarı | İY KG | 793 | %78.8 ±2.8 | %78.8 | +0.014 | 0.329 | 0.509 | - | - |
| Yarı | 2Y KG | 793 | %73.9 ±3.1 | %73.9 | +0.007 | 0.383 | 0.571 | - | - |
| Yarı | İki Yarıda 1.5 Üst | 793 | %82.8 ±2.6 | %82.7 | +0.027 | 0.278 | 0.447 | - | - |
| Yarı | Gol aralığı | 798 | %45.6 ±3.5 | %45.5 | +0.021 | 0.661 | 1.198 | - | - |
| Yarı | İY skoru | 1314 | %29.5 ±2.5 | %27.9 | +0.020 | 0.818 | 1.997 | - | - |
| Yarı | 2Y skoru | 1314 | %20.5 ±2.2 | %20.5 | +0.009 | 0.869 | 2.265 | - | - |

Kalibrasyon tablolarında gerçekleşenin yanındaki aralık 95% Wilson aralığıdır; tahmin bu aralığın dışındaysa bant "dışında" diye işaretlenir (ortalama sapma düşük olasılık bantlarındaki hatayı gizleyebilir).

### Kalibrasyon: MS (her seçim ayrı) (ortalama sapma %0.8)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 267 | %6.6 | %3.7 (%2.0-6.8) | aralıkta |
| %10-20 | 767 | %16.1 | %15.6 (%13.2-18.4) | aralıkta |
| %20-30 | 2133 | %25.2 | %25.5 (%23.7-27.4) | aralıkta |
| %30-40 | 953 | %34.4 | %34.6 (%31.7-37.7) | aralıkta |
| %40-50 | 625 | %44.7 | %43.5 (%39.7-47.4) | aralıkta |
| %50-60 | 483 | %54.6 | %56.5 (%52.1-60.9) | aralıkta |
| %60-70 | 254 | %64.5 | %63.4 (%57.3-69.1) | aralıkta |
| %70-80 | 160 | %74.8 | %74.4 (%67.1-80.5) | aralıkta |
| %80-90 | 70 | %85.1 | %90.0 (%80.8-95.1) | aralıkta |
| %90-100 | 21 | %92.8 | %90.5 (%71.1-97.3) | aralıkta |

### Kalibrasyon: 2.5 Üst (ortalama sapma %3.0)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %20-30 | 10 | %28.7 | %10.0 (%1.8-40.4) | aralıkta |
| %30-40 | 80 | %36.0 | %36.2 (%26.6-47.2) | aralıkta |
| %40-50 | 295 | %45.9 | %40.7 (%35.2-46.4) | aralıkta |
| %50-60 | 606 | %54.8 | %52.8 (%48.8-56.7) | aralıkta |
| %60-70 | 324 | %64.0 | %67.3 (%62.0-72.2) | aralıkta |
| %70-80 | 87 | %73.9 | %71.3 (%61.0-79.7) | aralıkta |
| %80-90 | 12 | %82.6 | %83.3 (%55.2-95.3) | aralıkta |
| %90-100 | 1 | %93.0 | %100.0 (%20.7-100.0) | aralıkta |

### Kalibrasyon: KG Var (ortalama sapma %0.6)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %20-30 | 1 | %28.1 | %0.0 (%0.0-79.3) | aralıkta |
| %30-40 | 33 | %37.7 | %39.4 (%24.7-56.3) | aralıkta |
| %40-50 | 245 | %46.3 | %46.1 (%40.0-52.4) | aralıkta |
| %50-60 | 824 | %55.3 | %54.5 (%51.1-57.9) | aralıkta |
| %60-70 | 289 | %63.2 | %63.3 (%57.6-68.7) | aralıkta |
| %70-80 | 23 | %72.4 | %73.9 (%53.5-87.5) | aralıkta |

### Kalibrasyon: İY/MS (her seçim ayrı) (ortalama sapma %0.4)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 9605 | %4.4 | %4.3 (%3.9-4.7) | aralıkta |
| %10-20 | 5157 | %14.7 | %14.8 (%13.9-15.8) | aralıkta |
| %20-30 | 1271 | %23.8 | %22.4 (%20.2-24.8) | aralıkta |
| %30-40 | 563 | %34.2 | %35.9 (%32.0-39.9) | aralıkta |
| %40-50 | 244 | %44.2 | %43.0 (%37.0-49.3) | aralıkta |
| %50-60 | 109 | %53.9 | %62.4 (%53.0-70.9) | aralıkta |
| %60-70 | 53 | %64.4 | %75.5 (%62.4-85.1) | aralıkta |
| %70-80 | 16 | %74.6 | %68.8 (%44.4-85.8) | aralıkta |
| %80-90 | 1 | %82.2 | %100.0 (%20.7-100.0) | aralıkta |

### Kalibrasyon: İki Yarıda KG Var (ortalama sapma %0.4)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 1306 | %5.8 | %5.7 (%4.5-7.1) | aralıkta |
| %10-20 | 92 | %11.9 | %7.6 (%3.7-14.9) | aralıkta |

### Kalibrasyon: 5.5 Üst (ortalama sapma %0.9)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 1039 | %5.9 | %5.1 (%3.9-6.6) | aralıkta |
| %10-20 | 260 | %13.1 | %13.8 (%10.2-18.6) | aralıkta |
| %20-30 | 28 | %23.4 | %28.6 (%15.3-47.1) | aralıkta |
| %30-40 | 3 | %32.0 | %33.3 (%6.1-79.2) | aralıkta |
| %50-60 | 1 | %51.4 | %100.0 (%20.7-100.0) | aralıkta |

## Seçimler: CLV ve sanal kâr/zarar (sabit 1 birim)

CLV: alınan oran × kapanış adil olasılığı − 1 (pozitif = kapanıştan iyi fiyat alındı). Uzun vadede kârı en iyi öngören ölçü budur; kâr/zarar çok daha gürültülüdür.

| Tür | Seçim | Sonuçlanan | Tutan | Ort. oran | Kâr (birim) | ROI | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 5 | 5 | 1 | 3.65 | -2.95 | −%59.0 ±80.4 | −%24.43 ±5.56 (n 3) |
| Düşük eşikli ayrı liste (EV ≥ -%8; değer değil, beklenen getiri eksi) | 28 | 27 | 8 | 4.89 | -8.42 | −%31.2 ±44.4 | −%17.00 ±6.22 (n 23) |
| Maç başına en olası seçenek (bilgi, oynanmaz) | 2089 | 1924 | 1065 | 1.58 | -340.99 | −%17.7 ±3.5 | −%17.68 ±0.24 (n 1955) |
| Motor değerli seçimi (kayıt anındaki eşik) | 5 | 5 | 1 | 3.65 | -2.95 | −%59.0 ±80.4 | −%24.43 ±5.56 (n 3) |
| Anlık Nesine gecikme uyarısı (taze borsa fiyatına göre ≥ %4) | 1 | 1 | 0 | 2.55 | -1.00 | −%100.0 ±0.0 | - (n 0) |
| Yarı Motoru değerli seçimi (İY, İY/MS; kayıt anındaki eşik) | 1 | 1 | 0 | 6.55 | -1.00 | −%100.0 ±0.0 | −%21.20 (n 1) |

### 1,80 dahil, 5,00 hariç seçimler

Aynı seçim farklı türlerde yer alabilir. Satırlar toplanmaz. İsabet ve ROI yalnız sonuçlanan seçimleri, CLV ise sonraki fiyatı bulunan seçimleri kapsar. Az sayıda seçimden kalıcı avantaj çıkarılamaz.

| Tür | Sonuçlanan | İsabet | ROI | CLV sayısı | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 4 | %25.0 | −%48.8 | 2 | −%24.59 |
| Düşük eşikli ayrı liste (EV ≥ -%8; değer değil, beklenen getiri eksi) | 16 | %31.2 | −%13.8 | 16 | −%16.65 |
| Maç başına en olası seçenek (bilgi, oynanmaz) | 231 | %34.6 | −%21.7 | 232 | −%19.43 |
| Motor değerli seçimi (kayıt anındaki eşik) | 4 | %25.0 | −%48.8 | 2 | −%24.59 |
| Anlık Nesine gecikme uyarısı (taze borsa fiyatına göre ≥ %4) | 1 | %0.0 | −%100.0 | 0 | - |

> Sonuçlanan seçim 200'den az olan türlerde ROI tamamen şansa açık; ± aralığı sıfırı içeriyorsa kâr da zarar da kanıt değildir.

## İlk 11 güncellemesi

Geç veya zamanı doğrulanamayan 25 maç ölçüm dışında. Maç öncesi ilk 11 kaydı olan maç: 705; eksik etkisi uygulanan (fiyat ilk 11'den önce alınmış ve düzenli oyuncu eksiği var): 12. Fark: güncel tahminin log-loss'u − ilk tahminin (negatif = güncelleme iyileştirdi). Üreten: `scripts/ilk11_guncelle.py`.

- 644: kadro öncesi olduğu doğrulanmayan fiyat.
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

445 maç önü eşleştirme; 412 doğrulanmış sonuç. Aynı erken fiyatla kadrolu/kadrosuz tahmin; en güncel tahminle kıyas değildir. Yalnız yeni zaman damgalı kayıtlar. Ana tahmin ve seçimler değiştirilmez.

| Pazar | Maç | Log-loss farkı |
| --- | ---: | ---: |
| MS (1X2) | 412 | +0.0026 ±0.0025 |
| 2.5 Alt/Üst | 411 | +0.0003 ±0.0025 |
| KG | 411 | -0.0010 ±0.0016 |
| 2.5 Üst + KG Var | 227 | -0.0003 ±0.0027 |
| İY (1X2) | 412 | +0.0005 ±0.0020 |

Birleşik pazar yalnız ilk 11 öncesi gol fiyatı ve iki kayıtlı ortak olasılık varsa ölçülür. Eski kayıtlar tekil olasılıkların çarpımıyla tamamlanmaz.

### Düzenli kalecisi eksik takımların maçları

Aynı maçta başka eksikler de olabilir. Fark tüm kadro güncellemesini ölçer. Küçük örneklemlerden kaleci etkisi çıkarılamaz.

| Kayıt | Pazar | Maç | Log-loss farkı |
|---|---|---:|---:|
| Erken fiyat | 2.5 Alt/Üst | 95 | -0.0023 |
| Erken fiyat | KG | 95 | -0.0043 |
| Erken fiyat | 2.5 Üst + KG Var | 50 | -0.0023 |
