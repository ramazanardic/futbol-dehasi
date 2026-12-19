# İleriye dönük kayıt: tüm dönem

Maçlar başlamadan önce kaydedilen tahminlerin gerçek sonuçlarla karşılaştırması. Kaynak: `data/ileri_kayit/`, üreten: `scripts/ileri_kayit.py` (`ileri-kayit` iş akışı). Haftalık dosyalar: `haftalik/`. Aynı anda kaydedilen oran kıyası: [PIYASA.md](PIYASA.md). Pazar pazar kör test: [KOR_PAZAR.md](KOR_PAZAR.md). Yarı pazarlarında Nesine oranının kapanışa göre değeri: [YARI_KAPANIS.md](YARI_KAPANIS.md).

**Maç önü veri kanıtı:** ESPN ilk 11 260 maç (mevki bilgisi kullanılabilir 202 maç); Premier League FPL durum bilgisi 10 maç. Ham gözlemler `mac_onu.jsonl` dosyalarında; tahmin başarısı sayımına dahil değil.

Pro Motoru maç öncesi 1X2 kaydı: 234. Aynı karar penceresinde sonuçlanan ortak maç: 72. Ortak maçlarda log-loss (Pro / Kapanış): 0.9013 / 0.9091. Eşli fark: örneklem küçük (en az 500 eşli maç gerekir): üstünlük iddiası yok.

**Pro ek lig deneyi:** 4 zaman damgalı kayıt (ARG: 1, USA: 3). Yalnız önceki skorlar; ana performansa ve seçimlere dahil değildir. Ham kayıt: `pro_golge.jsonl`.

[Günlük karneler](gunluk/) · [Haftalık karneler](haftalik/) · [Aylık karneler](aylik/) · [Motor ve oran paneli](PANEL.md)

Kayıtlı maç: 1185, sonucu doğrulanan: 845, sonuç bekleyen ya da doğrulanamayan: 340. Seçim: 1065.
LiveScore üzerinden doğrulanan sonuç: 398.
Nesine sonuç akışından (ev bilgisayarı, maç koduyla) doğrulanan sonuç: 37.
İki kaynak bağlantısıyla elle doğrulanan sonuç: 28.
İlk yarı skoru doğrulanan: 831/845 (İY, İY/MS ve yarı seçimleri yalnız bunlarda sonuçlanır).
Çalışma: 242; Nesine erişilemeyen: 0; ESPN günü okunamayan: 0.
Son sonuç turu (2026-12-19T13:24:35+00:00): 117 arandı, 3 eklendi; 114 bitmiş ESPN maçına eşleşmedi, 3 skor teyidi yok, 0 özet erişim hatası.
Son tur saatine göre açık kayıtlar: 182 başlamamış, 44 ilk 90 dakikada, 114 arama penceresinde ama doğrulanmamış, 0 arama penceresinden eski.

## Pazar bazında isabet ve kalibrasyon

İlk kayıtlar kullanılır. Yarı Motoru, Kapanış Motoru’nun skor dağılımını kullanır. Son iki sütun yalnızca her iki tarafta da fiyat veya tahmin bulunan aynı maçları karşılaştırır. Brier ve log-loss için düşük değer daha iyidir. Taban: hep en sık sonucu söyleyen tahminin isabeti; nadir pazarlarda (5.5/6.5 Üst gibi) isabet bu tabandan ibaret olabilir. Beceri: dönemin gerçek frekanslarını sabit tahmin etmeye göre Brier beceri skoru (0 = tabandan iyi değil, pozitif = daha iyi).

| Motor | Pazar | Maç | İsabet | Taban | Beceri | Brier | Log-loss | Ortak maç | Ortak log-loss (motor / piyasa) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Kapanış | MS (1X2) | 845 | %54.7 ±3.4 | %44.1 | +0.134 | 0.561 | 0.944 | 831 | 0.942 / 0.937 |
| Kapanış | 1.5 Alt/Üst | 666 | %76.7 ±3.2 | %76.7 | +0.023 | 0.349 | 0.532 | - | - |
| Kapanış | 2.5 Alt/Üst | 666 | %58.9 ±3.7 | %53.3 | +0.053 | 0.471 | 0.663 | 576 | 0.662 / 0.663 |
| Kapanış | 3.5 Alt/Üst | 666 | %68.2 ±3.5 | %66.7 | +0.052 | 0.421 | 0.611 | - | - |
| Kapanış | KG | 666 | %55.6 ±3.8 | %53.8 | +0.011 | 0.492 | 0.685 | - | - |
| Kapanış | Ev 1.5 Üst | 666 | %66.8 ±3.6 | %57.2 | +0.129 | 0.427 | 0.616 | - | - |
| Kapanış | Dep 1.5 Üst | 666 | %68.2 ±3.5 | %64.3 | +0.099 | 0.414 | 0.601 | - | - |
| Yarı | İY (1X2) | 831 | %46.7 ±3.4 | %37.1 | +0.068 | 0.616 | 1.019 | - | - |
| Yarı | 2Y (1X2) | 619 | %48.6 ±3.9 | %39.1 | +0.082 | 0.607 | 1.008 | - | - |
| Yarı | İY/MS | 831 | %35.1 ±3.2 | %27.3 | +0.062 | 0.782 | 1.823 | - | - |
| Yarı | İY 1.5 Üst | 654 | %65.3 ±3.6 | %65.1 | +0.021 | 0.445 | 0.636 | - | - |
| Yarı | 2Y 1.5 Üst | 654 | %55.8 ±3.8 | %54.0 | +0.011 | 0.491 | 0.684 | - | - |
| Yarı | İki Yarıda KG | 654 | %94.6 ±1.7 | %94.6 | +0.002 | 0.101 | 0.207 | - | - |
| Yarı | 5.5 Alt/Üst | 582 | %92.1 ±2.2 | %92.1 | +0.057 | 0.137 | 0.253 | - | - |
| Yarı | 6.5 Alt/Üst | 582 | %97.6 ±1.2 | %97.6 | +0.031 | 0.045 | 0.105 | - | - |
| Yarı | İY 0.5 Üst | 59 | %78.0 ±10.6 | %78.0 | -0.004 | 0.345 | 0.528 | - | - |
| Yarı | İY KG | 59 | %84.7 ±9.2 | %84.7 | -0.045 | 0.270 | 0.442 | - | - |
| Yarı | 2Y KG | 59 | %71.2 ±11.6 | %71.2 | -0.035 | 0.425 | 0.620 | - | - |
| Yarı | İki Yarıda 1.5 Üst | 59 | %84.7 ±9.2 | %84.7 | +0.013 | 0.255 | 0.425 | - | - |
| Yarı | Gol aralığı | 59 | %44.1 ±12.7 | %45.8 | -0.011 | 0.689 | 1.267 | - | - |
| Yarı | İY skoru | 570 | %28.6 ±3.7 | %26.8 | +0.020 | 0.815 | 1.965 | - | - |
| Yarı | 2Y skoru | 570 | %21.4 ±3.4 | %22.6 | +0.005 | 0.868 | 2.260 | - | - |

Kalibrasyon tablolarında gerçekleşenin yanındaki aralık 95% Wilson aralığıdır; tahmin bu aralığın dışındaysa bant "dışında" diye işaretlenir (ortalama sapma düşük olasılık bantlarındaki hatayı gizleyebilir).

### Kalibrasyon: MS (her seçim ayrı) (ortalama sapma %0.8)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 129 | %6.6 | %1.6 (%0.4-5.5) | dışında |
| %10-20 | 360 | %16.0 | %15.8 (%12.4-20.0) | aralıkta |
| %20-30 | 922 | %25.1 | %25.2 (%22.5-28.1) | aralıkta |
| %30-40 | 408 | %34.4 | %33.8 (%29.4-38.5) | aralıkta |
| %40-50 | 278 | %45.0 | %47.1 (%41.3-53.0) | aralıkta |
| %50-60 | 196 | %54.7 | %55.1 (%48.1-61.9) | aralıkta |
| %60-70 | 118 | %64.4 | %64.4 (%55.4-72.5) | aralıkta |
| %70-80 | 77 | %74.9 | %74.0 (%63.3-82.5) | aralıkta |
| %80-90 | 40 | %85.2 | %92.5 (%80.1-97.4) | aralıkta |
| %90-100 | 7 | %93.1 | %100.0 (%64.6-100.0) | aralıkta |

### Kalibrasyon: 2.5 Üst (ortalama sapma %2.6)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %20-30 | 5 | %29.1 | %0.0 (%0.0-43.4) | aralıkta |
| %30-40 | 38 | %36.2 | %36.8 (%23.4-52.7) | aralıkta |
| %40-50 | 146 | %46.2 | %42.5 (%34.7-50.6) | aralıkta |
| %50-60 | 271 | %54.7 | %51.7 (%45.7-57.5) | aralıkta |
| %60-70 | 142 | %64.3 | %64.1 (%55.9-71.5) | aralıkta |
| %70-80 | 55 | %73.9 | %72.7 (%59.8-82.7) | aralıkta |
| %80-90 | 9 | %82.5 | %88.9 (%56.5-98.0) | aralıkta |

### Kalibrasyon: KG Var (ortalama sapma %2.0)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %30-40 | 21 | %37.9 | %47.6 (%28.3-67.6) | aralıkta |
| %40-50 | 121 | %46.1 | %45.5 (%36.9-54.3) | aralıkta |
| %50-60 | 379 | %55.1 | %53.8 (%48.8-58.8) | aralıkta |
| %60-70 | 128 | %63.3 | %59.4 (%50.7-67.5) | aralıkta |
| %70-80 | 17 | %72.9 | %76.5 (%52.7-90.4) | aralıkta |

### Kalibrasyon: İY/MS (her seçim ayrı) (ortalama sapma %0.3)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 4264 | %4.4 | %4.3 (%3.7-5.0) | aralıkta |
| %10-20 | 2230 | %14.7 | %14.5 (%13.1-16.1) | aralıkta |
| %20-30 | 544 | %23.9 | %23.5 (%20.2-27.3) | aralıkta |
| %30-40 | 240 | %34.4 | %35.4 (%29.6-41.7) | aralıkta |
| %40-50 | 110 | %44.1 | %46.4 (%37.3-55.6) | aralıkta |
| %50-60 | 55 | %54.0 | %60.0 (%46.8-71.9) | aralıkta |
| %60-70 | 31 | %64.1 | %74.2 (%56.8-86.3) | aralıkta |
| %70-80 | 5 | %74.5 | %60.0 (%23.1-88.2) | aralıkta |

### Kalibrasyon: İki Yarıda KG Var (ortalama sapma %0.8)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 600 | %5.6 | %5.2 (%3.7-7.2) | aralıkta |
| %10-20 | 54 | %12.1 | %7.4 (%2.9-17.6) | aralıkta |

### Kalibrasyon: 5.5 Üst (ortalama sapma %1.5)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 443 | %5.8 | %4.7 (%3.1-7.1) | aralıkta |
| %10-20 | 117 | %13.5 | %16.2 (%10.6-24.0) | aralıkta |
| %20-30 | 20 | %23.0 | %25.0 (%11.2-46.9) | aralıkta |
| %30-40 | 2 | %32.5 | %50.0 (%9.5-90.5) | aralıkta |

## Seçimler: CLV ve sanal kâr/zarar (sabit 1 birim)

CLV: alınan oran × kapanış adil olasılığı − 1 (pozitif = kapanıştan iyi fiyat alındı). Uzun vadede kârı en iyi öngören ölçü budur; kâr/zarar çok daha gürültülüdür.

| Tür | Seçim | Sonuçlanan | Tutan | Ort. oran | Kâr (birim) | ROI | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 4 | 4 | 1 | 3.54 | -1.95 | −%48.8 ±100.4 | −%26.80 ±5.28 (n 2) |
| Düşük eşikli ayrı liste (EV ≥ -%8; değer değil, beklenen getiri eksi) | 11 | 1 | 0 | 6.61 | -1.00 | −%100.0 ±0.0 | −%23.46 ±10.08 (n 8) |
| Maç başına en olası seçenek (bilgi, oynanmaz) | 1044 | 802 | 397 | 1.72 | -184.03 | −%22.9 ±5.9 | −%17.97 ±0.37 (n 949) |
| Motor değerli seçimi (kayıt anındaki eşik) | 4 | 4 | 1 | 3.54 | -1.95 | −%48.8 ±100.4 | −%26.80 ±5.28 (n 2) |
| Anlık Nesine gecikme uyarısı (taze borsa fiyatına göre ≥ %4) | 1 | 1 | 0 | 2.55 | -1.00 | −%100.0 ±0.0 | - (n 0) |
| Yarı Motoru değerli seçimi (İY, İY/MS; kayıt anındaki eşik) | 1 | 1 | 0 | 6.55 | -1.00 | −%100.0 ±0.0 | −%21.20 (n 1) |

### 1,80 dahil, 5,00 hariç seçimler

Aynı seçim farklı türlerde yer alabilir. Satırlar toplanmaz. İsabet ve ROI yalnız sonuçlanan seçimleri, CLV ise sonraki fiyatı bulunan seçimleri kapsar. Az sayıda seçimden kalıcı avantaj çıkarılamaz.

| Tür | Sonuçlanan | İsabet | ROI | CLV sayısı | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 3 | %33.3 | −%31.7 | 1 | −%29.50 |
| Düşük eşikli ayrı liste (EV ≥ -%8; değer değil, beklenen getiri eksi) | 0 | - | - | 6 | −%20.72 |
| Maç başına en olası seçenek (bilgi, oynanmaz) | 124 | %27.4 | −%30.4 | 132 | −%20.37 |
| Motor değerli seçimi (kayıt anındaki eşik) | 3 | %33.3 | −%31.7 | 1 | −%29.50 |
| Anlık Nesine gecikme uyarısı (taze borsa fiyatına göre ≥ %4) | 1 | %0.0 | −%100.0 | 0 | - |

> Sonuçlanan seçim 200'den az olan türlerde ROI tamamen şansa açık; ± aralığı sıfırı içeriyorsa kâr da zarar da kanıt değildir.

## İlk 11 güncellemesi

Geç veya zamanı doğrulanamayan 20 maç ölçüm dışında. Maç öncesi ilk 11 kaydı olan maç: 280; eksik etkisi uygulanan (fiyat ilk 11'den önce alınmış ve düzenli oyuncu eksiği var): 6. Fark: güncel tahminin log-loss'u − ilk tahminin (negatif = güncelleme iyileştirdi). Üreten: `scripts/ilk11_guncelle.py`.

- 255: kadro öncesi olduğu doğrulanmayan fiyat.
- 19: takım geçmişi yetersiz (en az 5 önceki ilk 11 gerekli).

75 dakikalık muhafazakâr sınırı geçmek, fiyatın kadroyu kesin içerdiğini kanıtlamaz.

| Pazar | Maç | Log-loss farkı |
| --- | ---: | ---: |
| MS (1X2) | 6 | +0.0017 ±0.0198 |
| 2.5 Alt/Üst | 2 | +0.0012 ±0.0095 |
| KG | 2 | -0.0030 ±0.0001 |
| İY (1X2) | 6 | -0.0038 ±0.0115 |

### Erken fiyatla kadro deneyi

61 maç önü eşleştirme; 40 doğrulanmış sonuç. Aynı erken fiyatla kadrolu/kadrosuz tahmin; en güncel tahminle kıyas değildir. Yalnız yeni zaman damgalı kayıtlar. Ana tahmin ve seçimler değiştirilmez.

| Pazar | Maç | Log-loss farkı |
| --- | ---: | ---: |
| MS (1X2) | 40 | +0.0006 ±0.0083 |
| 2.5 Alt/Üst | 40 | -0.0006 ±0.0070 |
| KG | 40 | -0.0007 ±0.0052 |
| İY (1X2) | 40 | -0.0030 ±0.0068 |
