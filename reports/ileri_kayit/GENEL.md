# İleriye dönük kayıt: tüm dönem

Maçlar başlamadan önce kaydedilen tahminlerin gerçek sonuçlarla karşılaştırması. Kaynak: `data/ileri_kayit/`, üreten: `scripts/ileri_kayit.py` (`ileri-kayit` iş akışı). Haftalık dosyalar: `haftalik/`. Aynı anda kaydedilen oran kıyası: [PIYASA.md](PIYASA.md). [Günlük ilk 1, 3, 5 ve 10](GUNLUK_SIRALAMA.md). Pazar pazar kör test: [KOR_PAZAR.md](KOR_PAZAR.md). Yarı pazarlarında Nesine oranının kapanışa göre değeri: [YARI_KAPANIS.md](YARI_KAPANIS.md).

**Maç önü veri kanıtı:** ESPN ilk 11 398 maç (mevki bilgisi kullanılabilir 319 maç); Premier League FPL durum bilgisi 17 maç. Ham gözlemler `mac_onu.jsonl` dosyalarında; tahmin başarısı sayımına dahil değil.

Pro Motoru maç öncesi 1X2 kaydı: 267. Aynı karar penceresinde sonuçlanan ortak maç: 134. Ortak maçlarda log-loss (Pro / Kapanış): 0.9540 / 0.9576. Eşli fark: örneklem küçük (en az 500 eşli maç gerekir): üstünlük iddiası yok.

**Pro ek lig deneyi:** 4 zaman damgalı kayıt (ARG: 1, USA: 3). Yalnız önceki skorlar; ana performansa ve seçimlere dahil değildir. Ham kayıt: `pro_golge.jsonl`.

[Günlük karneler](gunluk/) · [Haftalık karneler](haftalik/) · [Aylık karneler](aylik/) · [Motor ve oran paneli](PANEL.md)

Kayıtlı maç: 1358, sonucu doğrulanan: 1049, sonuç bekleyen ya da doğrulanamayan: 309. Seçim: 1203.
LiveScore üzerinden doğrulanan sonuç: 463.
Nesine sonuç akışından (ev bilgisayarı, maç koduyla) doğrulanan sonuç: 37.
İki kaynak bağlantısıyla elle doğrulanan sonuç: 28.
İlk yarı skoru doğrulanan: 1035/1049 (İY, İY/MS ve yarı seçimleri yalnız bunlarda sonuçlanır).
Çalışma: 284; Nesine erişilemeyen: 1; ESPN günü okunamayan: 0.
Son sonuç turu (2026-12-20T15:40:38+00:00): 237 arandı, 14 eklendi; 222 bitmiş ESPN maçına eşleşmedi, 5 skor teyidi yok, 0 özet erişim hatası.
Son tur saatine göre açık kayıtlar: 66 başlamamış, 20 ilk 90 dakikada, 223 arama penceresinde ama doğrulanmamış, 0 arama penceresinden eski.

## Pazar bazında isabet ve kalibrasyon

İlk kayıtlar kullanılır. Yarı Motoru, Kapanış Motoru’nun skor dağılımını kullanır. Son iki sütun yalnızca her iki tarafta da fiyat veya tahmin bulunan aynı maçları karşılaştırır. Brier ve log-loss için düşük değer daha iyidir. Taban: hep en sık sonucu söyleyen tahminin isabeti; nadir pazarlarda (5.5/6.5 Üst gibi) isabet bu tabandan ibaret olabilir. Beceri: dönemin gerçek frekanslarını sabit tahmin etmeye göre Brier beceri skoru (0 = tabandan iyi değil, pozitif = daha iyi).

| Motor | Pazar | Maç | İsabet | Taban | Beceri | Brier | Log-loss | Ortak maç | Ortak log-loss (motor / piyasa) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Kapanış | MS (1X2) | 1049 | %54.3 ±3.0 | %43.4 | +0.131 | 0.565 | 0.949 | 1035 | 0.948 / 0.943 |
| Kapanış | 1.5 Alt/Üst | 820 | %78.0 ±2.8 | %78.0 | +0.021 | 0.335 | 0.516 | - | - |
| Kapanış | 2.5 Alt/Üst | 820 | %58.7 ±3.4 | %53.5 | +0.041 | 0.477 | 0.669 | 730 | 0.669 / 0.670 |
| Kapanış | 3.5 Alt/Üst | 820 | %66.8 ±3.2 | %65.6 | +0.039 | 0.434 | 0.625 | - | - |
| Kapanış | KG | 820 | %56.5 ±3.4 | %55.9 | +0.012 | 0.487 | 0.680 | - | - |
| Kapanış | Ev 1.5 Üst | 820 | %64.6 ±3.3 | %56.7 | +0.110 | 0.437 | 0.627 | - | - |
| Kapanış | Dep 1.5 Üst | 820 | %67.7 ±3.2 | %63.7 | +0.097 | 0.418 | 0.605 | - | - |
| Yarı | İY (1X2) | 1035 | %45.6 ±3.0 | %37.4 | +0.067 | 0.617 | 1.018 | - | - |
| Yarı | 2Y (1X2) | 823 | %48.0 ±3.4 | %38.4 | +0.078 | 0.611 | 1.016 | - | - |
| Yarı | İY/MS | 1035 | %34.6 ±2.9 | %26.3 | +0.060 | 0.788 | 1.842 | - | - |
| Yarı | İY 1.5 Üst | 808 | %63.9 ±3.3 | %64.0 | +0.011 | 0.456 | 0.648 | - | - |
| Yarı | 2Y 1.5 Üst | 808 | %55.9 ±3.4 | %53.7 | +0.013 | 0.491 | 0.684 | - | - |
| Yarı | İki Yarıda KG | 808 | %94.1 ±1.6 | %94.1 | +0.001 | 0.112 | 0.224 | - | - |
| Yarı | 5.5 Alt/Üst | 736 | %92.7 ±1.9 | %92.7 | +0.040 | 0.130 | 0.245 | - | - |
| Yarı | 6.5 Alt/Üst | 736 | %97.6 ±1.1 | %97.6 | +0.019 | 0.047 | 0.109 | - | - |
| Yarı | İY 0.5 Üst | 213 | %77.5 ±5.6 | %77.5 | -0.016 | 0.355 | 0.540 | - | - |
| Yarı | İY KG | 213 | %77.0 ±5.7 | %77.0 | -0.013 | 0.359 | 0.546 | - | - |
| Yarı | 2Y KG | 213 | %70.0 ±6.2 | %70.0 | +0.002 | 0.419 | 0.611 | - | - |
| Yarı | İki Yarıda 1.5 Üst | 213 | %80.3 ±5.3 | %80.3 | -0.013 | 0.321 | 0.502 | - | - |
| Yarı | Gol aralığı | 213 | %44.1 ±6.7 | %45.1 | -0.007 | 0.675 | 1.222 | - | - |
| Yarı | İY skoru | 724 | %27.9 ±3.3 | %26.0 | +0.018 | 0.820 | 1.990 | - | - |
| Yarı | 2Y skoru | 724 | %20.9 ±3.0 | %21.3 | +0.006 | 0.870 | 2.277 | - | - |

Kalibrasyon tablolarında gerçekleşenin yanındaki aralık 95% Wilson aralığıdır; tahmin bu aralığın dışındaysa bant "dışında" diye işaretlenir (ortalama sapma düşük olasılık bantlarındaki hatayı gizleyebilir).

### Kalibrasyon: MS (her seçim ayrı) (ortalama sapma %0.9)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 151 | %6.5 | %2.0 (%0.7-5.7) | dışında |
| %10-20 | 431 | %16.1 | %15.5 (%12.4-19.3) | aralıkta |
| %20-30 | 1164 | %25.1 | %25.5 (%23.1-28.1) | aralıkta |
| %30-40 | 515 | %34.4 | %33.4 (%29.5-37.6) | aralıkta |
| %40-50 | 344 | %44.9 | %45.1 (%39.9-50.3) | aralıkta |
| %50-60 | 255 | %54.7 | %56.1 (%49.9-62.0) | aralıkta |
| %60-70 | 147 | %64.4 | %66.7 (%58.7-73.8) | aralıkta |
| %70-80 | 85 | %75.0 | %75.3 (%65.2-83.2) | aralıkta |
| %80-90 | 44 | %85.1 | %90.9 (%78.8-96.4) | aralıkta |
| %90-100 | 11 | %93.0 | %90.9 (%62.3-98.4) | aralıkta |

### Kalibrasyon: 2.5 Üst (ortalama sapma %2.8)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %20-30 | 6 | %29.1 | %16.7 (%3.0-56.4) | aralıkta |
| %30-40 | 44 | %36.4 | %40.9 (%27.7-55.6) | aralıkta |
| %40-50 | 174 | %46.2 | %41.4 (%34.3-48.8) | aralıkta |
| %50-60 | 343 | %54.8 | %52.8 (%47.5-58.0) | aralıkta |
| %60-70 | 182 | %64.3 | %63.2 (%56.0-69.9) | aralıkta |
| %70-80 | 61 | %73.9 | %70.5 (%58.1-80.4) | aralıkta |
| %80-90 | 10 | %82.7 | %90.0 (%59.6-98.2) | aralıkta |

### Kalibrasyon: KG Var (ortalama sapma %0.9)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %30-40 | 23 | %37.6 | %43.5 (%25.6-63.2) | aralıkta |
| %40-50 | 134 | %46.2 | %49.3 (%40.9-57.6) | aralıkta |
| %50-60 | 473 | %55.2 | %55.0 (%50.5-59.4) | aralıkta |
| %60-70 | 171 | %63.4 | %63.2 (%55.7-70.0) | aralıkta |
| %70-80 | 19 | %72.7 | %73.7 (%51.2-88.2) | aralıkta |

### Kalibrasyon: İY/MS (her seçim ayrı) (ortalama sapma %0.2)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 5285 | %4.4 | %4.4 (%3.9-5.0) | aralıkta |
| %10-20 | 2806 | %14.7 | %14.5 (%13.2-15.8) | aralıkta |
| %20-30 | 677 | %23.9 | %23.6 (%20.6-27.0) | aralıkta |
| %30-40 | 307 | %34.3 | %35.2 (%30.1-40.7) | aralıkta |
| %40-50 | 136 | %43.9 | %44.9 (%36.7-53.2) | aralıkta |
| %50-60 | 62 | %54.1 | %59.7 (%47.3-71.0) | aralıkta |
| %60-70 | 33 | %64.1 | %75.8 (%59.0-87.2) | aralıkta |
| %70-80 | 8 | %73.9 | %50.0 (%21.5-78.5) | aralıkta |
| %80-90 | 1 | %82.2 | %100.0 (%20.7-100.0) | aralıkta |

### Kalibrasyon: İki Yarıda KG Var (ortalama sapma %0.7)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 739 | %5.7 | %6.0 (%4.5-7.9) | aralıkta |
| %10-20 | 69 | %12.0 | %5.8 (%2.3-14.0) | aralıkta |

### Kalibrasyon: 5.5 Üst (ortalama sapma %0.7)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 561 | %5.8 | %5.0 (%3.5-7.1) | aralıkta |
| %10-20 | 150 | %13.3 | %13.3 (%8.8-19.7) | aralıkta |
| %20-30 | 22 | %23.0 | %22.7 (%10.1-43.4) | aralıkta |
| %30-40 | 3 | %32.0 | %33.3 (%6.1-79.2) | aralıkta |

## Seçimler: CLV ve sanal kâr/zarar (sabit 1 birim)

CLV: alınan oran × kapanış adil olasılığı − 1 (pozitif = kapanıştan iyi fiyat alındı). Uzun vadede kârı en iyi öngören ölçü budur; kâr/zarar çok daha gürültülüdür.

| Tür | Seçim | Sonuçlanan | Tutan | Ort. oran | Kâr (birim) | ROI | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 4 | 4 | 1 | 3.54 | -1.95 | −%48.8 ±100.4 | −%26.80 ±5.28 (n 2) |
| Düşük eşikli ayrı liste (EV ≥ -%8; değer değil, beklenen getiri eksi) | 12 | 11 | 1 | 6.54 | -8.05 | −%73.2 ±52.6 | −%24.53 ±9.77 (n 8) |
| Maç başına en olası seçenek (bilgi, oynanmaz) | 1181 | 1015 | 532 | 1.66 | -202.19 | −%19.9 ±5.1 | −%17.86 ±0.34 (n 1080) |
| Motor değerli seçimi (kayıt anındaki eşik) | 4 | 4 | 1 | 3.54 | -1.95 | −%48.8 ±100.4 | −%26.80 ±5.28 (n 2) |
| Anlık Nesine gecikme uyarısı (taze borsa fiyatına göre ≥ %4) | 1 | 1 | 0 | 2.55 | -1.00 | −%100.0 ±0.0 | - (n 0) |
| Yarı Motoru değerli seçimi (İY, İY/MS; kayıt anındaki eşik) | 1 | 1 | 0 | 6.55 | -1.00 | −%100.0 ±0.0 | −%21.20 (n 1) |

### 1,80 dahil, 5,00 hariç seçimler

Aynı seçim farklı türlerde yer alabilir. Satırlar toplanmaz. İsabet ve ROI yalnız sonuçlanan seçimleri, CLV ise sonraki fiyatı bulunan seçimleri kapsar. Az sayıda seçimden kalıcı avantaj çıkarılamaz.

| Tür | Sonuçlanan | İsabet | ROI | CLV sayısı | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 3 | %33.3 | −%31.7 | 1 | −%29.50 |
| Düşük eşikli ayrı liste (EV ≥ -%8; değer değil, beklenen getiri eksi) | 6 | %16.7 | −%50.8 | 6 | −%22.37 |
| Maç başına en olası seçenek (bilgi, oynanmaz) | 135 | %30.4 | −%25.4 | 137 | −%20.31 |
| Motor değerli seçimi (kayıt anındaki eşik) | 3 | %33.3 | −%31.7 | 1 | −%29.50 |
| Anlık Nesine gecikme uyarısı (taze borsa fiyatına göre ≥ %4) | 1 | %0.0 | −%100.0 | 0 | - |

> Sonuçlanan seçim 200'den az olan türlerde ROI tamamen şansa açık; ± aralığı sıfırı içeriyorsa kâr da zarar da kanıt değildir.

## İlk 11 güncellemesi

Geç veya zamanı doğrulanamayan 21 maç ölçüm dışında. Maç öncesi ilk 11 kaydı olan maç: 420; eksik etkisi uygulanan (fiyat ilk 11'den önce alınmış ve düzenli oyuncu eksiği var): 7. Fark: güncel tahminin log-loss'u − ilk tahminin (negatif = güncelleme iyileştirdi). Üreten: `scripts/ilk11_guncelle.py`.

- 374: kadro öncesi olduğu doğrulanmayan fiyat.
- 39: takım geçmişi yetersiz (en az 5 önceki ilk 11 gerekli).

75 dakikalık muhafazakâr sınırı geçmek, fiyatın kadroyu kesin içerdiğini kanıtlamaz.

| Pazar | Maç | Log-loss farkı |
| --- | ---: | ---: |
| MS (1X2) | 7 | -0.0091 ±0.0271 |
| 2.5 Alt/Üst | 2 | +0.0012 ±0.0095 |
| KG | 2 | -0.0030 ±0.0001 |
| İY (1X2) | 7 | -0.0125 ±0.0196 |

### Erken fiyatla kadro deneyi

179 maç önü eşleştirme; 155 doğrulanmış sonuç. Aynı erken fiyatla kadrolu/kadrosuz tahmin; en güncel tahminle kıyas değildir. Yalnız yeni zaman damgalı kayıtlar. Ana tahmin ve seçimler değiştirilmez.

| Pazar | Maç | Log-loss farkı |
| --- | ---: | ---: |
| MS (1X2) | 155 | +0.0023 ±0.0042 |
| 2.5 Alt/Üst | 154 | +0.0013 ±0.0041 |
| KG | 154 | -0.0020 ±0.0025 |
| İY (1X2) | 155 | +0.0008 ±0.0031 |
