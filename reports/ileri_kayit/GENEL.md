# İleriye dönük kayıt: tüm dönem

Maçlar başlamadan önce kaydedilen tahminlerin gerçek sonuçlarla karşılaştırması. Kaynak: `data/ileri_kayit/`, üreten: `scripts/ileri_kayit.py` (`ileri-kayit` iş akışı). Haftalık dosyalar: `haftalik/`. Aynı anda kaydedilen oran kıyası: [PIYASA.md](PIYASA.md). [Günlük ilk 1, 3, 5 ve 10](GUNLUK_SIRALAMA.md). Pazar pazar kör test: [KOR_PAZAR.md](KOR_PAZAR.md). Yarı pazarlarında Nesine oranının kapanışa göre değeri: [YARI_KAPANIS.md](YARI_KAPANIS.md).

**Maç önü veri kanıtı:** ESPN ilk 11 511 maç (mevki bilgisi kullanılabilir 416 maç); Premier League FPL durum bilgisi 24 maç. Ham gözlemler `mac_onu.jsonl` dosyalarında; tahmin başarısı sayımına dahil değil.

Pro Motoru maç öncesi 1X2 kaydı: 331. Aynı karar penceresinde sonuçlanan ortak maç: 182. Ortak maçlarda log-loss (Pro / Kapanış): 0.9781 / 0.9731. Eşli fark: örneklem küçük (en az 500 eşli maç gerekir): üstünlük iddiası yok.

**Pro ek lig deneyi:** 4 zaman damgalı kayıt (ARG: 1, USA: 3). Yalnız önceki skorlar; ana performansa ve seçimlere dahil değildir. Ham kayıt: `pro_golge.jsonl`.

[Günlük karneler](gunluk/) · [Haftalık karneler](haftalik/) · [Aylık karneler](aylik/) · [Motor ve oran paneli](PANEL.md)

Kayıtlı maç: 1691, sonucu doğrulanan: 1482, sonuç bekleyen ya da doğrulanamayan: 209. Seçim: 1590.
LiveScore üzerinden doğrulanan sonuç: 699.
Nesine sonuç akışından (maç koduyla) doğrulanan sonuç: 147.
Depodaki football-data lig dosyalarından doğrulanan sonuç: 2.
İki kaynak bağlantısıyla elle doğrulanan sonuç: 28.
İlk yarı skoru doğrulanan: 1463/1482 (İY, İY/MS ve yarı seçimleri yalnız bunlarda sonuçlanır).
Çalışma: 476; Nesine erişilemeyen: 1; ESPN günü okunamayan: 0.
Son sonuç turu (2026-12-26T16:42:32+00:00): 178 arandı, 3 eklendi; 177 bitmiş ESPN maçına eşleşmedi, 1 skor teyidi yok, 0 özet erişim hatası.
Son tur saatine göre açık kayıtlar: 12 başlamamış, 4 ilk 90 dakikada, 175 arama penceresinde ama doğrulanmamış, 18 arama penceresinden eski.

## Pazar bazında isabet ve kalibrasyon

İlk kayıtlar kullanılır. Yarı Motoru, Kapanış Motoru’nun skor dağılımını kullanır. Son iki sütun yalnızca her iki tarafta da fiyat veya tahmin bulunan aynı maçları karşılaştırır. Brier ve log-loss için düşük değer daha iyidir. Taban: hep en sık sonucu söyleyen tahminin isabeti; nadir pazarlarda (5.5/6.5 Üst gibi) isabet bu tabandan ibaret olabilir. Beceri: dönemin gerçek frekanslarını sabit tahmin etmeye göre Brier beceri skoru (0 = tabandan iyi değil, pozitif = daha iyi).

| Motor | Pazar | Maç | İsabet | Taban | Beceri | Brier | Log-loss | Ortak maç | Ortak log-loss (motor / piyasa) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Kapanış | MS (1X2) | 1482 | %54.0 ±2.5 | %43.3 | +0.128 | 0.566 | 0.953 | 1469 | 0.952 / 0.946 |
| Kapanış | 1.5 Alt/Üst | 1099 | %77.4 ±2.5 | %77.4 | +0.025 | 0.341 | 0.522 | - | - |
| Kapanış | 2.5 Alt/Üst | 1099 | %59.9 ±2.9 | %53.5 | +0.049 | 0.473 | 0.666 | 1010 | 0.665 / 0.665 |
| Kapanış | 3.5 Alt/Üst | 1099 | %67.0 ±2.8 | %65.8 | +0.053 | 0.426 | 0.616 | - | - |
| Kapanış | KG | 1099 | %56.8 ±2.9 | %55.1 | +0.017 | 0.486 | 0.679 | - | - |
| Kapanış | Ev 1.5 Üst | 1099 | %64.2 ±2.8 | %56.1 | +0.101 | 0.443 | 0.634 | - | - |
| Kapanış | Dep 1.5 Üst | 1099 | %68.1 ±2.8 | %63.1 | +0.102 | 0.418 | 0.606 | - | - |
| Yarı | İY (1X2) | 1463 | %47.5 ±2.6 | %38.4 | +0.075 | 0.611 | 1.011 | - | - |
| Yarı | 2Y (1X2) | 1251 | %46.9 ±2.8 | %38.3 | +0.069 | 0.617 | 1.025 | - | - |
| Yarı | İY/MS | 1463 | %34.4 ±2.4 | %26.0 | +0.063 | 0.786 | 1.836 | - | - |
| Yarı | İY 1.5 Üst | 1082 | %64.6 ±2.8 | %64.3 | +0.020 | 0.450 | 0.641 | - | - |
| Yarı | 2Y 1.5 Üst | 1082 | %56.8 ±3.0 | %53.2 | +0.018 | 0.489 | 0.682 | - | - |
| Yarı | İki Yarıda KG | 1082 | %94.2 ±1.4 | %94.2 | +0.005 | 0.109 | 0.219 | - | - |
| Yarı | 5.5 Alt/Üst | 1015 | %92.5 ±1.6 | %92.5 | +0.047 | 0.132 | 0.246 | - | - |
| Yarı | 6.5 Alt/Üst | 1015 | %97.3 ±1.0 | %97.3 | +0.027 | 0.050 | 0.114 | - | - |
| Yarı | İY 0.5 Üst | 477 | %71.7 ±4.0 | %71.7 | +0.020 | 0.398 | 0.586 | - | - |
| Yarı | İY KG | 477 | %78.8 ±3.7 | %78.8 | +0.010 | 0.331 | 0.511 | - | - |
| Yarı | 2Y KG | 477 | %72.3 ±4.0 | %72.3 | +0.009 | 0.397 | 0.585 | - | - |
| Yarı | İki Yarıda 1.5 Üst | 477 | %81.6 ±3.5 | %81.6 | +0.025 | 0.293 | 0.465 | - | - |
| Yarı | Gol aralığı | 482 | %43.2 ±4.4 | %43.8 | +0.016 | 0.672 | 1.213 | - | - |
| Yarı | İY skoru | 998 | %29.5 ±2.8 | %27.6 | +0.021 | 0.817 | 1.989 | - | - |
| Yarı | 2Y skoru | 998 | %20.4 ±2.5 | %20.6 | +0.008 | 0.870 | 2.268 | - | - |

Kalibrasyon tablolarında gerçekleşenin yanındaki aralık 95% Wilson aralığıdır; tahmin bu aralığın dışındaysa bant "dışında" diye işaretlenir (ortalama sapma düşük olasılık bantlarındaki hatayı gizleyebilir).

### Kalibrasyon: MS (her seçim ayrı) (ortalama sapma %0.9)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 228 | %6.5 | %3.9 (%2.1-7.3) | aralıkta |
| %10-20 | 614 | %16.1 | %15.1 (%12.5-18.2) | aralıkta |
| %20-30 | 1619 | %25.2 | %25.6 (%23.6-27.8) | aralıkta |
| %30-40 | 728 | %34.3 | %33.8 (%30.4-37.3) | aralıkta |
| %40-50 | 479 | %44.7 | %44.1 (%39.7-48.5) | aralıkta |
| %50-60 | 368 | %54.6 | %56.5 (%51.4-61.5) | aralıkta |
| %60-70 | 203 | %64.5 | %64.0 (%57.2-70.3) | aralıkta |
| %70-80 | 124 | %75.1 | %76.6 (%68.4-83.2) | aralıkta |
| %80-90 | 64 | %84.9 | %90.6 (%81.0-95.6) | aralıkta |
| %90-100 | 19 | %92.7 | %89.5 (%68.6-97.1) | aralıkta |

### Kalibrasyon: 2.5 Üst (ortalama sapma %2.2)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %20-30 | 8 | %29.1 | %12.5 (%2.2-47.1) | aralıkta |
| %30-40 | 59 | %36.2 | %37.3 (%26.1-50.0) | aralıkta |
| %40-50 | 233 | %46.0 | %39.5 (%33.4-45.9) | dışında |
| %50-60 | 463 | %54.8 | %54.0 (%49.4-58.5) | aralıkta |
| %60-70 | 248 | %64.3 | %64.5 (%58.4-70.2) | aralıkta |
| %70-80 | 76 | %73.9 | %69.7 (%58.7-78.9) | aralıkta |
| %80-90 | 12 | %82.6 | %83.3 (%55.2-95.3) | aralıkta |

### Kalibrasyon: KG Var (ortalama sapma %0.5)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %20-30 | 1 | %28.1 | %0.0 (%0.0-79.3) | aralıkta |
| %30-40 | 29 | %37.8 | %41.4 (%25.5-59.3) | aralıkta |
| %40-50 | 194 | %46.3 | %46.9 (%40.0-53.9) | aralıkta |
| %50-60 | 632 | %55.2 | %54.9 (%51.0-58.7) | aralıkta |
| %60-70 | 223 | %63.4 | %63.2 (%56.7-69.3) | aralıkta |
| %70-80 | 20 | %72.6 | %75.0 (%53.1-88.8) | aralıkta |

### Kalibrasyon: İY/MS (her seçim ayrı) (ortalama sapma %0.2)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 7483 | %4.4 | %4.3 (%3.9-4.8) | aralıkta |
| %10-20 | 3939 | %14.7 | %14.6 (%13.5-15.7) | aralıkta |
| %20-30 | 968 | %23.8 | %23.6 (%21.0-26.3) | aralıkta |
| %30-40 | 434 | %34.2 | %34.3 (%30.0-38.9) | aralıkta |
| %40-50 | 187 | %44.1 | %45.5 (%38.5-52.6) | aralıkta |
| %50-60 | 93 | %54.0 | %61.3 (%51.1-70.6) | aralıkta |
| %60-70 | 48 | %64.3 | %72.9 (%59.0-83.4) | aralıkta |
| %70-80 | 14 | %74.4 | %64.3 (%38.8-83.7) | aralıkta |
| %80-90 | 1 | %82.2 | %100.0 (%20.7-100.0) | aralıkta |

### Kalibrasyon: İki Yarıda KG Var (ortalama sapma %0.5)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 1000 | %5.7 | %5.8 (%4.5-7.4) | aralıkta |
| %10-20 | 82 | %11.9 | %6.1 (%2.6-13.5) | aralıkta |

### Kalibrasyon: 5.5 Üst (ortalama sapma %0.9)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 777 | %5.8 | %5.0 (%3.7-6.8) | aralıkta |
| %10-20 | 209 | %13.2 | %13.9 (%9.8-19.2) | aralıkta |
| %20-30 | 26 | %23.4 | %26.9 (%13.7-46.1) | aralıkta |
| %30-40 | 3 | %32.0 | %33.3 (%6.1-79.2) | aralıkta |

## Seçimler: CLV ve sanal kâr/zarar (sabit 1 birim)

CLV: alınan oran × kapanış adil olasılığı − 1 (pozitif = kapanıştan iyi fiyat alındı). Uzun vadede kârı en iyi öngören ölçü budur; kâr/zarar çok daha gürültülüdür.

| Tür | Seçim | Sonuçlanan | Tutan | Ort. oran | Kâr (birim) | ROI | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 4 | 4 | 1 | 3.54 | -1.95 | −%48.8 ±100.4 | −%26.80 ±5.28 (n 2) |
| Düşük eşikli ayrı liste (EV ≥ -%8; değer değil, beklenen getiri eksi) | 21 | 20 | 5 | 5.27 | -7.83 | −%39.1 ±52.0 | −%20.18 ±5.47 (n 17) |
| Maç başına en olası seçenek (bilgi, oynanmaz) | 1559 | 1425 | 769 | 1.61 | -271.50 | −%19.1 ±4.1 | −%17.68 ±0.29 (n 1434) |
| Motor değerli seçimi (kayıt anındaki eşik) | 4 | 4 | 1 | 3.54 | -1.95 | −%48.8 ±100.4 | −%26.80 ±5.28 (n 2) |
| Anlık Nesine gecikme uyarısı (taze borsa fiyatına göre ≥ %4) | 1 | 1 | 0 | 2.55 | -1.00 | −%100.0 ±0.0 | - (n 0) |
| Yarı Motoru değerli seçimi (İY, İY/MS; kayıt anındaki eşik) | 1 | 1 | 0 | 6.55 | -1.00 | −%100.0 ±0.0 | −%21.20 (n 1) |

### 1,80 dahil, 5,00 hariç seçimler

Aynı seçim farklı türlerde yer alabilir. Satırlar toplanmaz. İsabet ve ROI yalnız sonuçlanan seçimleri, CLV ise sonraki fiyatı bulunan seçimleri kapsar. Az sayıda seçimden kalıcı avantaj çıkarılamaz.

| Tür | Sonuçlanan | İsabet | ROI | CLV sayısı | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 3 | %33.3 | −%31.7 | 1 | −%29.50 |
| Düşük eşikli ayrı liste (EV ≥ -%8; değer değil, beklenen getiri eksi) | 11 | %27.3 | −%19.4 | 12 | −%19.20 |
| Maç başına en olası seçenek (bilgi, oynanmaz) | 183 | %32.2 | −%25.0 | 176 | −%19.57 |
| Motor değerli seçimi (kayıt anındaki eşik) | 3 | %33.3 | −%31.7 | 1 | −%29.50 |
| Anlık Nesine gecikme uyarısı (taze borsa fiyatına göre ≥ %4) | 1 | %0.0 | −%100.0 | 0 | - |

> Sonuçlanan seçim 200'den az olan türlerde ROI tamamen şansa açık; ± aralığı sıfırı içeriyorsa kâr da zarar da kanıt değildir.

## İlk 11 güncellemesi

Geç veya zamanı doğrulanamayan 24 maç ölçüm dışında. Maç öncesi ilk 11 kaydı olan maç: 529; eksik etkisi uygulanan (fiyat ilk 11'den önce alınmış ve düzenli oyuncu eksiği var): 7. Fark: güncel tahminin log-loss'u − ilk tahminin (negatif = güncelleme iyileştirdi). Üreten: `scripts/ilk11_guncelle.py`.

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

275 maç önü eşleştirme; 215 doğrulanmış sonuç. Aynı erken fiyatla kadrolu/kadrosuz tahmin; en güncel tahminle kıyas değildir. Yalnız yeni zaman damgalı kayıtlar. Ana tahmin ve seçimler değiştirilmez.

| Pazar | Maç | Log-loss farkı |
| --- | ---: | ---: |
| MS (1X2) | 215 | +0.0026 ±0.0034 |
| 2.5 Alt/Üst | 214 | +0.0001 ±0.0035 |
| KG | 214 | -0.0019 ±0.0021 |
| 2.5 Üst + KG Var | 30 | -0.0049 ±0.0074 |
| İY (1X2) | 215 | +0.0014 ±0.0027 |

Birleşik pazar yalnız ilk 11 öncesi gol fiyatı ve iki kayıtlı ortak olasılık varsa ölçülür. Eski kayıtlar tekil olasılıkların çarpımıyla tamamlanmaz.

### Düzenli kalecisi eksik takımların maçları

Aynı maçta başka eksikler de olabilir. Fark tüm kadro güncellemesini ölçer. Küçük örneklemlerden kaleci etkisi çıkarılamaz.

| Kayıt | Pazar | Maç | Log-loss farkı |
|---|---|---:|---:|
| Erken fiyat | 2.5 Alt/Üst | 50 | -0.0028 |
| Erken fiyat | KG | 50 | -0.0058 |
| Erken fiyat | 2.5 Üst + KG Var | 5 | -0.0144 |
