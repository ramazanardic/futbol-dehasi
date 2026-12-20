# İleriye dönük kayıt: tüm dönem

Maçlar başlamadan önce kaydedilen tahminlerin gerçek sonuçlarla karşılaştırması. Kaynak: `data/ileri_kayit/`, üreten: `scripts/ileri_kayit.py` (`ileri-kayit` iş akışı). Haftalık dosyalar: `haftalik/`. Aynı anda kaydedilen oran kıyası: [PIYASA.md](PIYASA.md). [Günlük ilk 1, 3, 5 ve 10](GUNLUK_SIRALAMA.md). Pazar pazar kör test: [KOR_PAZAR.md](KOR_PAZAR.md). Yarı pazarlarında Nesine oranının kapanışa göre değeri: [YARI_KAPANIS.md](YARI_KAPANIS.md).

**Maç önü veri kanıtı:** ESPN ilk 11 412 maç (mevki bilgisi kullanılabilir 331 maç); Premier League FPL durum bilgisi 17 maç. Ham gözlemler `mac_onu.jsonl` dosyalarında; tahmin başarısı sayımına dahil değil.

Pro Motoru maç öncesi 1X2 kaydı: 267. Aynı karar penceresinde sonuçlanan ortak maç: 141. Ortak maçlarda log-loss (Pro / Kapanış): 0.9554 / 0.9559. Eşli fark: örneklem küçük (en az 500 eşli maç gerekir): üstünlük iddiası yok.

**Pro ek lig deneyi:** 4 zaman damgalı kayıt (ARG: 1, USA: 3). Yalnız önceki skorlar; ana performansa ve seçimlere dahil değildir. Ham kayıt: `pro_golge.jsonl`.

[Günlük karneler](gunluk/) · [Haftalık karneler](haftalik/) · [Aylık karneler](aylik/) · [Motor ve oran paneli](PANEL.md)

Kayıtlı maç: 1358, sonucu doğrulanan: 1073, sonuç bekleyen ya da doğrulanamayan: 285. Seçim: 1208.
LiveScore üzerinden doğrulanan sonuç: 471.
Nesine sonuç akışından (ev bilgisayarı, maç koduyla) doğrulanan sonuç: 37.
İki kaynak bağlantısıyla elle doğrulanan sonuç: 28.
İlk yarı skoru doğrulanan: 1059/1073 (İY, İY/MS ve yarı seçimleri yalnız bunlarda sonuçlanır).
Çalışma: 287; Nesine erişilemeyen: 1; ESPN günü okunamayan: 0.
Son sonuç turu (2026-12-20T17:25:07+00:00): 230 arandı, 10 eklendi; 220 bitmiş ESPN maçına eşleşmedi, 5 skor teyidi yok, 0 özet erişim hatası.
Son tur saatine göre açık kayıtlar: 35 başlamamış, 30 ilk 90 dakikada, 220 arama penceresinde ama doğrulanmamış, 0 arama penceresinden eski.

## Pazar bazında isabet ve kalibrasyon

İlk kayıtlar kullanılır. Yarı Motoru, Kapanış Motoru’nun skor dağılımını kullanır. Son iki sütun yalnızca her iki tarafta da fiyat veya tahmin bulunan aynı maçları karşılaştırır. Brier ve log-loss için düşük değer daha iyidir. Taban: hep en sık sonucu söyleyen tahminin isabeti; nadir pazarlarda (5.5/6.5 Üst gibi) isabet bu tabandan ibaret olabilir. Beceri: dönemin gerçek frekanslarını sabit tahmin etmeye göre Brier beceri skoru (0 = tabandan iyi değil, pozitif = daha iyi).

| Motor | Pazar | Maç | İsabet | Taban | Beceri | Brier | Log-loss | Ortak maç | Ortak log-loss (motor / piyasa) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Kapanış | MS (1X2) | 1073 | %54.3 ±3.0 | %43.3 | +0.131 | 0.565 | 0.950 | 1059 | 0.949 / 0.943 |
| Kapanış | 1.5 Alt/Üst | 843 | %78.1 ±2.8 | %78.1 | +0.022 | 0.335 | 0.516 | - | - |
| Kapanış | 2.5 Alt/Üst | 843 | %59.2 ±3.3 | %53.9 | +0.043 | 0.475 | 0.668 | 753 | 0.667 / 0.669 |
| Kapanış | 3.5 Alt/Üst | 843 | %66.3 ±3.2 | %65.1 | +0.040 | 0.436 | 0.627 | - | - |
| Kapanış | KG | 843 | %56.7 ±3.3 | %56.1 | +0.012 | 0.487 | 0.679 | - | - |
| Kapanış | Ev 1.5 Üst | 843 | %65.0 ±3.2 | %56.3 | +0.115 | 0.435 | 0.625 | - | - |
| Kapanış | Dep 1.5 Üst | 843 | %67.4 ±3.2 | %63.6 | +0.093 | 0.420 | 0.607 | - | - |
| Yarı | İY (1X2) | 1059 | %45.6 ±3.0 | %37.1 | +0.068 | 0.617 | 1.018 | - | - |
| Yarı | 2Y (1X2) | 847 | %48.1 ±3.4 | %38.6 | +0.078 | 0.611 | 1.016 | - | - |
| Yarı | İY/MS | 1059 | %34.7 ±2.9 | %26.4 | +0.060 | 0.788 | 1.845 | - | - |
| Yarı | İY 1.5 Üst | 831 | %63.9 ±3.3 | %64.0 | +0.011 | 0.456 | 0.648 | - | - |
| Yarı | 2Y 1.5 Üst | 831 | %56.3 ±3.4 | %53.4 | +0.015 | 0.490 | 0.683 | - | - |
| Yarı | İki Yarıda KG | 831 | %94.2 ±1.6 | %94.2 | +0.001 | 0.109 | 0.220 | - | - |
| Yarı | 5.5 Alt/Üst | 759 | %92.8 ±1.8 | %92.8 | +0.041 | 0.129 | 0.243 | - | - |
| Yarı | 6.5 Alt/Üst | 759 | %97.6 ±1.1 | %97.6 | +0.018 | 0.045 | 0.106 | - | - |
| Yarı | İY 0.5 Üst | 236 | %77.5 ±5.3 | %77.5 | -0.018 | 0.355 | 0.540 | - | - |
| Yarı | İY KG | 236 | %78.4 ±5.3 | %78.4 | -0.010 | 0.342 | 0.526 | - | - |
| Yarı | 2Y KG | 236 | %69.1 ±5.9 | %69.1 | +0.000 | 0.427 | 0.619 | - | - |
| Yarı | İki Yarıda 1.5 Üst | 236 | %79.7 ±5.1 | %79.7 | -0.016 | 0.329 | 0.513 | - | - |
| Yarı | Gol aralığı | 236 | %42.4 ±6.3 | %43.2 | -0.006 | 0.679 | 1.225 | - | - |
| Yarı | İY skoru | 747 | %28.0 ±3.2 | %25.8 | +0.018 | 0.820 | 1.988 | - | - |
| Yarı | 2Y skoru | 747 | %20.7 ±2.9 | %21.0 | +0.007 | 0.871 | 2.281 | - | - |

Kalibrasyon tablolarında gerçekleşenin yanındaki aralık 95% Wilson aralığıdır; tahmin bu aralığın dışındaysa bant "dışında" diye işaretlenir (ortalama sapma düşük olasılık bantlarındaki hatayı gizleyebilir).

### Kalibrasyon: MS (her seçim ayrı) (ortalama sapma %1.0)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 156 | %6.5 | %2.6 (%1.0-6.4) | dışında |
| %10-20 | 440 | %16.0 | %15.5 (%12.4-19.1) | aralıkta |
| %20-30 | 1190 | %25.2 | %25.5 (%23.1-28.1) | aralıkta |
| %30-40 | 528 | %34.4 | %33.1 (%29.3-37.3) | aralıkta |
| %40-50 | 354 | %44.9 | %45.8 (%40.6-51.0) | aralıkta |
| %50-60 | 257 | %54.7 | %55.6 (%49.5-61.6) | aralıkta |
| %60-70 | 149 | %64.4 | %67.1 (%59.2-74.1) | aralıkta |
| %70-80 | 87 | %74.9 | %74.7 (%64.7-82.7) | aralıkta |
| %80-90 | 46 | %85.0 | %89.1 (%77.0-95.3) | aralıkta |
| %90-100 | 12 | %92.9 | %91.7 (%64.6-98.5) | aralıkta |

### Kalibrasyon: 2.5 Üst (ortalama sapma %2.5)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %20-30 | 6 | %29.1 | %16.7 (%3.0-56.4) | aralıkta |
| %30-40 | 44 | %36.4 | %40.9 (%27.7-55.6) | aralıkta |
| %40-50 | 181 | %46.1 | %40.9 (%34.0-48.2) | aralıkta |
| %50-60 | 351 | %54.7 | %53.3 (%48.0-58.4) | aralıkta |
| %60-70 | 189 | %64.3 | %64.6 (%57.5-71.0) | aralıkta |
| %70-80 | 62 | %73.9 | %69.4 (%57.0-79.4) | aralıkta |
| %80-90 | 10 | %82.7 | %90.0 (%59.6-98.2) | aralıkta |

### Kalibrasyon: KG Var (ortalama sapma %1.0)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %20-30 | 1 | %28.1 | %0.0 (%0.0-79.3) | aralıkta |
| %30-40 | 23 | %37.6 | %43.5 (%25.6-63.2) | aralıkta |
| %40-50 | 139 | %46.2 | %49.6 (%41.5-57.8) | aralıkta |
| %50-60 | 487 | %55.2 | %55.4 (%51.0-59.8) | aralıkta |
| %60-70 | 174 | %63.4 | %63.2 (%55.8-70.0) | aralıkta |
| %70-80 | 19 | %72.7 | %73.7 (%51.2-88.2) | aralıkta |

### Kalibrasyon: İY/MS (her seçim ayrı) (ortalama sapma %0.3)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 5408 | %4.4 | %4.4 (%3.9-5.0) | aralıkta |
| %10-20 | 2870 | %14.7 | %14.3 (%13.1-15.6) | aralıkta |
| %20-30 | 697 | %23.9 | %24.1 (%21.1-27.4) | aralıkta |
| %30-40 | 310 | %34.3 | %35.2 (%30.1-40.6) | aralıkta |
| %40-50 | 138 | %44.0 | %44.9 (%36.9-53.3) | aralıkta |
| %50-60 | 64 | %54.1 | %59.4 (%47.1-70.5) | aralıkta |
| %60-70 | 35 | %64.2 | %74.3 (%57.9-85.8) | aralıkta |
| %70-80 | 8 | %73.9 | %50.0 (%21.5-78.5) | aralıkta |
| %80-90 | 1 | %82.2 | %100.0 (%20.7-100.0) | aralıkta |

### Kalibrasyon: İki Yarıda KG Var (ortalama sapma %0.6)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 761 | %5.7 | %5.8 (%4.3-7.7) | aralıkta |
| %10-20 | 70 | %12.1 | %5.7 (%2.2-13.8) | aralıkta |

### Kalibrasyon: 5.5 Üst (ortalama sapma %0.8)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 577 | %5.8 | %4.9 (%3.4-6.9) | aralıkta |
| %10-20 | 157 | %13.3 | %13.4 (%8.9-19.6) | aralıkta |
| %20-30 | 22 | %23.0 | %22.7 (%10.1-43.4) | aralıkta |
| %30-40 | 3 | %32.0 | %33.3 (%6.1-79.2) | aralıkta |

## Seçimler: CLV ve sanal kâr/zarar (sabit 1 birim)

CLV: alınan oran × kapanış adil olasılığı − 1 (pozitif = kapanıştan iyi fiyat alındı). Uzun vadede kârı en iyi öngören ölçü budur; kâr/zarar çok daha gürültülüdür.

| Tür | Seçim | Sonuçlanan | Tutan | Ort. oran | Kâr (birim) | ROI | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 4 | 4 | 1 | 3.54 | -1.95 | −%48.8 ±100.4 | −%26.80 ±5.28 (n 2) |
| Düşük eşikli ayrı liste (EV ≥ -%8; değer değil, beklenen getiri eksi) | 12 | 11 | 1 | 6.54 | -8.05 | −%73.2 ±52.6 | −%24.53 ±9.77 (n 8) |
| Maç başına en olası seçenek (bilgi, oynanmaz) | 1186 | 1036 | 544 | 1.66 | -206.73 | −%20.0 ±5.0 | −%17.85 ±0.34 (n 1084) |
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

Geç veya zamanı doğrulanamayan 24 maç ölçüm dışında. Maç öncesi ilk 11 kaydı olan maç: 434; eksik etkisi uygulanan (fiyat ilk 11'den önce alınmış ve düzenli oyuncu eksiği var): 7. Fark: güncel tahminin log-loss'u − ilk tahminin (negatif = güncelleme iyileştirdi). Üreten: `scripts/ilk11_guncelle.py`.

- 384: kadro öncesi olduğu doğrulanmayan fiyat.
- 43: takım geçmişi yetersiz (en az 5 önceki ilk 11 gerekli).

75 dakikalık muhafazakâr sınırı geçmek, fiyatın kadroyu kesin içerdiğini kanıtlamaz.

| Pazar | Maç | Log-loss farkı |
| --- | ---: | ---: |
| MS (1X2) | 7 | -0.0091 ±0.0271 |
| 2.5 Alt/Üst | 2 | +0.0012 ±0.0095 |
| KG | 2 | -0.0030 ±0.0001 |
| İY (1X2) | 7 | -0.0125 ±0.0196 |

### Erken fiyatla kadro deneyi

189 maç önü eşleştirme; 170 doğrulanmış sonuç. Aynı erken fiyatla kadrolu/kadrosuz tahmin; en güncel tahminle kıyas değildir. Yalnız yeni zaman damgalı kayıtlar. Ana tahmin ve seçimler değiştirilmez.

| Pazar | Maç | Log-loss farkı |
| --- | ---: | ---: |
| MS (1X2) | 170 | +0.0027 ±0.0040 |
| 2.5 Alt/Üst | 169 | +0.0015 ±0.0040 |
| KG | 169 | -0.0019 ±0.0024 |
| İY (1X2) | 170 | +0.0018 ±0.0032 |

Birleşik pazar yalnız ilk 11 öncesi gol fiyatı ve iki kayıtlı ortak olasılık varsa ölçülür. Eski kayıtlar tekil olasılıkların çarpımıyla tamamlanmaz.

### Düzenli kalecisi eksik takımların maçları

Aynı maçta başka eksikler de olabilir. Fark tüm kadro güncellemesini ölçer. Küçük örneklemlerden kaleci etkisi çıkarılamaz.

| Kayıt | Pazar | Maç | Log-loss farkı |
|---|---|---:|---:|
| Erken fiyat | 2.5 Alt/Üst | 40 | -0.0023 |
| Erken fiyat | KG | 40 | -0.0079 |
