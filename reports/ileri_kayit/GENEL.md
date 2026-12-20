# İleriye dönük kayıt: tüm dönem

Maçlar başlamadan önce kaydedilen tahminlerin gerçek sonuçlarla karşılaştırması. Kaynak: `data/ileri_kayit/`, üreten: `scripts/ileri_kayit.py` (`ileri-kayit` iş akışı). Haftalık dosyalar: `haftalik/`. Aynı anda kaydedilen oran kıyası: [PIYASA.md](PIYASA.md). [Günlük ilk 1, 3, 5 ve 10](GUNLUK_SIRALAMA.md). Pazar pazar kör test: [KOR_PAZAR.md](KOR_PAZAR.md). Yarı pazarlarında Nesine oranının kapanışa göre değeri: [YARI_KAPANIS.md](YARI_KAPANIS.md).

**Maç önü veri kanıtı:** ESPN ilk 11 417 maç (mevki bilgisi kullanılabilir 336 maç); Premier League FPL durum bilgisi 17 maç. Ham gözlemler `mac_onu.jsonl` dosyalarında; tahmin başarısı sayımına dahil değil.

Pro Motoru maç öncesi 1X2 kaydı: 267. Aynı karar penceresinde sonuçlanan ortak maç: 149. Ortak maçlarda log-loss (Pro / Kapanış): 0.9505 / 0.9475. Eşli fark: örneklem küçük (en az 500 eşli maç gerekir): üstünlük iddiası yok.

**Pro ek lig deneyi:** 4 zaman damgalı kayıt (ARG: 1, USA: 3). Yalnız önceki skorlar; ana performansa ve seçimlere dahil değildir. Ham kayıt: `pro_golge.jsonl`.

[Günlük karneler](gunluk/) · [Haftalık karneler](haftalik/) · [Aylık karneler](aylik/) · [Motor ve oran paneli](PANEL.md)

Kayıtlı maç: 1359, sonucu doğrulanan: 1094, sonuç bekleyen ya da doğrulanamayan: 265. Seçim: 1209.
LiveScore üzerinden doğrulanan sonuç: 475.
Nesine sonuç akışından (ev bilgisayarı, maç koduyla) doğrulanan sonuç: 37.
İki kaynak bağlantısıyla elle doğrulanan sonuç: 28.
İlk yarı skoru doğrulanan: 1080/1094 (İY, İY/MS ve yarı seçimleri yalnız bunlarda sonuçlanır).
Çalışma: 290; Nesine erişilemeyen: 1; ESPN günü okunamayan: 0.
Son sonuç turu (2026-12-20T18:57:08+00:00): 229 arandı, 0 eklendi; 224 bitmiş ESPN maçına eşleşmedi, 5 skor teyidi yok, 0 özet erişim hatası.
Son tur saatine göre açık kayıtlar: 17 başlamamış, 19 ilk 90 dakikada, 229 arama penceresinde ama doğrulanmamış, 0 arama penceresinden eski.

## Pazar bazında isabet ve kalibrasyon

İlk kayıtlar kullanılır. Yarı Motoru, Kapanış Motoru’nun skor dağılımını kullanır. Son iki sütun yalnızca her iki tarafta da fiyat veya tahmin bulunan aynı maçları karşılaştırır. Brier ve log-loss için düşük değer daha iyidir. Taban: hep en sık sonucu söyleyen tahminin isabeti; nadir pazarlarda (5.5/6.5 Üst gibi) isabet bu tabandan ibaret olabilir. Beceri: dönemin gerçek frekanslarını sabit tahmin etmeye göre Brier beceri skoru (0 = tabandan iyi değil, pozitif = daha iyi).

| Motor | Pazar | Maç | İsabet | Taban | Beceri | Brier | Log-loss | Ortak maç | Ortak log-loss (motor / piyasa) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Kapanış | MS (1X2) | 1094 | %54.8 ±2.9 | %43.3 | +0.135 | 0.562 | 0.946 | 1080 | 0.945 / 0.939 |
| Kapanış | 1.5 Alt/Üst | 859 | %78.0 ±2.8 | %78.0 | +0.024 | 0.335 | 0.516 | - | - |
| Kapanış | 2.5 Alt/Üst | 859 | %59.6 ±3.3 | %54.0 | +0.047 | 0.473 | 0.665 | 769 | 0.665 / 0.666 |
| Kapanış | 3.5 Alt/Üst | 859 | %66.2 ±3.2 | %65.1 | +0.042 | 0.435 | 0.626 | - | - |
| Kapanış | KG | 859 | %57.2 ±3.3 | %56.1 | +0.014 | 0.486 | 0.679 | - | - |
| Kapanış | Ev 1.5 Üst | 859 | %65.5 ±3.2 | %56.5 | +0.121 | 0.432 | 0.622 | - | - |
| Kapanış | Dep 1.5 Üst | 859 | %67.2 ±3.1 | %63.3 | +0.093 | 0.421 | 0.609 | - | - |
| Yarı | İY (1X2) | 1080 | %45.7 ±3.0 | %37.0 | +0.070 | 0.616 | 1.017 | - | - |
| Yarı | 2Y (1X2) | 868 | %48.4 ±3.3 | %38.6 | +0.080 | 0.610 | 1.014 | - | - |
| Yarı | İY/MS | 1080 | %34.9 ±2.8 | %26.3 | +0.062 | 0.786 | 1.839 | - | - |
| Yarı | İY 1.5 Üst | 847 | %64.0 ±3.2 | %64.1 | +0.013 | 0.454 | 0.646 | - | - |
| Yarı | 2Y 1.5 Üst | 847 | %56.4 ±3.3 | %53.0 | +0.018 | 0.489 | 0.682 | - | - |
| Yarı | İki Yarıda KG | 847 | %94.1 ±1.6 | %94.1 | +0.003 | 0.111 | 0.222 | - | - |
| Yarı | 5.5 Alt/Üst | 775 | %92.6 ±1.8 | %92.6 | +0.044 | 0.130 | 0.244 | - | - |
| Yarı | 6.5 Alt/Üst | 775 | %97.5 ±1.1 | %97.5 | +0.021 | 0.047 | 0.108 | - | - |
| Yarı | İY 0.5 Üst | 252 | %77.0 ±5.2 | %77.0 | -0.004 | 0.356 | 0.541 | - | - |
| Yarı | İY KG | 252 | %79.0 ±5.0 | %79.0 | -0.006 | 0.334 | 0.516 | - | - |
| Yarı | 2Y KG | 252 | %68.3 ±5.7 | %68.3 | +0.005 | 0.431 | 0.623 | - | - |
| Yarı | İki Yarıda 1.5 Üst | 252 | %79.0 ±5.0 | %79.0 | -0.004 | 0.333 | 0.516 | - | - |
| Yarı | Gol aralığı | 252 | %42.1 ±6.1 | %42.9 | -0.000 | 0.678 | 1.223 | - | - |
| Yarı | İY skoru | 763 | %28.0 ±3.2 | %26.0 | +0.020 | 0.819 | 1.987 | - | - |
| Yarı | 2Y skoru | 763 | %20.3 ±2.9 | %20.7 | +0.007 | 0.871 | 2.280 | - | - |

Kalibrasyon tablolarında gerçekleşenin yanındaki aralık 95% Wilson aralığıdır; tahmin bu aralığın dışındaysa bant "dışında" diye işaretlenir (ortalama sapma düşük olasılık bantlarındaki hatayı gizleyebilir).

### Kalibrasyon: MS (her seçim ayrı) (ortalama sapma %1.1)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 160 | %6.5 | %2.5 (%1.0-6.3) | dışında |
| %10-20 | 452 | %16.0 | %15.0 (%12.0-18.6) | aralıkta |
| %20-30 | 1209 | %25.2 | %25.4 (%23.0-27.9) | aralıkta |
| %30-40 | 537 | %34.4 | %33.0 (%29.1-37.0) | aralıkta |
| %40-50 | 360 | %44.9 | %46.1 (%41.0-51.3) | aralıkta |
| %50-60 | 262 | %54.7 | %56.5 (%50.4-62.4) | aralıkta |
| %60-70 | 152 | %64.4 | %67.1 (%59.3-74.1) | aralıkta |
| %70-80 | 91 | %74.8 | %75.8 (%66.1-83.5) | aralıkta |
| %80-90 | 46 | %85.0 | %89.1 (%77.0-95.3) | aralıkta |
| %90-100 | 13 | %92.9 | %92.3 (%66.7-98.6) | aralıkta |

### Kalibrasyon: 2.5 Üst (ortalama sapma %2.5)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %20-30 | 6 | %29.1 | %16.7 (%3.0-56.4) | aralıkta |
| %30-40 | 47 | %36.4 | %38.3 (%25.8-52.6) | aralıkta |
| %40-50 | 185 | %46.1 | %41.1 (%34.2-48.3) | aralıkta |
| %50-60 | 353 | %54.7 | %53.5 (%48.3-58.7) | aralıkta |
| %60-70 | 195 | %64.4 | %65.6 (%58.7-71.9) | aralıkta |
| %70-80 | 63 | %73.9 | %68.3 (%56.0-78.4) | aralıkta |
| %80-90 | 10 | %82.7 | %90.0 (%59.6-98.2) | aralıkta |

### Kalibrasyon: KG Var (ortalama sapma %0.9)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %20-30 | 1 | %28.1 | %0.0 (%0.0-79.3) | aralıkta |
| %30-40 | 23 | %37.6 | %43.5 (%25.6-63.2) | aralıkta |
| %40-50 | 145 | %46.2 | %48.3 (%40.3-56.3) | aralıkta |
| %50-60 | 493 | %55.2 | %55.8 (%51.4-60.1) | aralıkta |
| %60-70 | 178 | %63.4 | %63.5 (%56.2-70.2) | aralıkta |
| %70-80 | 19 | %72.7 | %73.7 (%51.2-88.2) | aralıkta |

### Kalibrasyon: İY/MS (her seçim ayrı) (ortalama sapma %0.3)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 5521 | %4.4 | %4.4 (%3.9-5.0) | aralıkta |
| %10-20 | 2920 | %14.7 | %14.3 (%13.1-15.6) | aralıkta |
| %20-30 | 710 | %23.9 | %24.1 (%21.1-27.4) | aralıkta |
| %30-40 | 316 | %34.3 | %35.4 (%30.4-40.9) | aralıkta |
| %40-50 | 142 | %44.0 | %45.8 (%37.8-54.0) | aralıkta |
| %50-60 | 66 | %54.0 | %59.1 (%47.0-70.1) | aralıkta |
| %60-70 | 35 | %64.2 | %74.3 (%57.9-85.8) | aralıkta |
| %70-80 | 9 | %74.0 | %55.6 (%26.7-81.1) | aralıkta |
| %80-90 | 1 | %82.2 | %100.0 (%20.7-100.0) | aralıkta |

### Kalibrasyon: İki Yarıda KG Var (ortalama sapma %0.7)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 775 | %5.7 | %5.9 (%4.5-7.8) | aralıkta |
| %10-20 | 72 | %12.0 | %5.6 (%2.2-13.4) | aralıkta |

### Kalibrasyon: 5.5 Üst (ortalama sapma %0.9)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 586 | %5.8 | %4.8 (%3.3-6.8) | aralıkta |
| %10-20 | 164 | %13.3 | %14.0 (%9.5-20.2) | aralıkta |
| %20-30 | 22 | %23.0 | %22.7 (%10.1-43.4) | aralıkta |
| %30-40 | 3 | %32.0 | %33.3 (%6.1-79.2) | aralıkta |

## Seçimler: CLV ve sanal kâr/zarar (sabit 1 birim)

CLV: alınan oran × kapanış adil olasılığı − 1 (pozitif = kapanıştan iyi fiyat alındı). Uzun vadede kârı en iyi öngören ölçü budur; kâr/zarar çok daha gürültülüdür.

| Tür | Seçim | Sonuçlanan | Tutan | Ort. oran | Kâr (birim) | ROI | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 4 | 4 | 1 | 3.54 | -1.95 | −%48.8 ±100.4 | −%26.80 ±5.28 (n 2) |
| Düşük eşikli ayrı liste (EV ≥ -%8; değer değil, beklenen getiri eksi) | 12 | 11 | 1 | 6.54 | -8.05 | −%73.2 ±52.6 | −%24.53 ±9.77 (n 8) |
| Maç başına en olası seçenek (bilgi, oynanmaz) | 1187 | 1055 | 559 | 1.65 | -204.93 | −%19.4 ±4.9 | −%17.85 ±0.34 (n 1085) |
| Motor değerli seçimi (kayıt anındaki eşik) | 4 | 4 | 1 | 3.54 | -1.95 | −%48.8 ±100.4 | −%26.80 ±5.28 (n 2) |
| Anlık Nesine gecikme uyarısı (taze borsa fiyatına göre ≥ %4) | 1 | 1 | 0 | 2.55 | -1.00 | −%100.0 ±0.0 | - (n 0) |
| Yarı Motoru değerli seçimi (İY, İY/MS; kayıt anındaki eşik) | 1 | 1 | 0 | 6.55 | -1.00 | −%100.0 ±0.0 | −%21.20 (n 1) |

### 1,80 dahil, 5,00 hariç seçimler

Aynı seçim farklı türlerde yer alabilir. Satırlar toplanmaz. İsabet ve ROI yalnız sonuçlanan seçimleri, CLV ise sonraki fiyatı bulunan seçimleri kapsar. Az sayıda seçimden kalıcı avantaj çıkarılamaz.

| Tür | Sonuçlanan | İsabet | ROI | CLV sayısı | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 3 | %33.3 | −%31.7 | 1 | −%29.50 |
| Düşük eşikli ayrı liste (EV ≥ -%8; değer değil, beklenen getiri eksi) | 6 | %16.7 | −%50.8 | 6 | −%22.37 |
| Maç başına en olası seçenek (bilgi, oynanmaz) | 137 | %30.7 | −%25.0 | 137 | −%20.31 |
| Motor değerli seçimi (kayıt anındaki eşik) | 3 | %33.3 | −%31.7 | 1 | −%29.50 |
| Anlık Nesine gecikme uyarısı (taze borsa fiyatına göre ≥ %4) | 1 | %0.0 | −%100.0 | 0 | - |

> Sonuçlanan seçim 200'den az olan türlerde ROI tamamen şansa açık; ± aralığı sıfırı içeriyorsa kâr da zarar da kanıt değildir.

## İlk 11 güncellemesi

Geç veya zamanı doğrulanamayan 24 maç ölçüm dışında. Maç öncesi ilk 11 kaydı olan maç: 439; eksik etkisi uygulanan (fiyat ilk 11'den önce alınmış ve düzenli oyuncu eksiği var): 7. Fark: güncel tahminin log-loss'u − ilk tahminin (negatif = güncelleme iyileştirdi). Üreten: `scripts/ilk11_guncelle.py`.

- 388: kadro öncesi olduğu doğrulanmayan fiyat.
- 44: takım geçmişi yetersiz (en az 5 önceki ilk 11 gerekli).

75 dakikalık muhafazakâr sınırı geçmek, fiyatın kadroyu kesin içerdiğini kanıtlamaz.

| Pazar | Maç | Log-loss farkı |
| --- | ---: | ---: |
| MS (1X2) | 7 | -0.0091 ±0.0271 |
| 2.5 Alt/Üst | 2 | +0.0012 ±0.0095 |
| KG | 2 | -0.0030 ±0.0001 |
| İY (1X2) | 7 | -0.0125 ±0.0196 |

### Erken fiyatla kadro deneyi

193 maç önü eşleştirme; 179 doğrulanmış sonuç. Aynı erken fiyatla kadrolu/kadrosuz tahmin; en güncel tahminle kıyas değildir. Yalnız yeni zaman damgalı kayıtlar. Ana tahmin ve seçimler değiştirilmez.

| Pazar | Maç | Log-loss farkı |
| --- | ---: | ---: |
| MS (1X2) | 179 | +0.0020 ±0.0038 |
| 2.5 Alt/Üst | 178 | +0.0009 ±0.0039 |
| KG | 178 | -0.0014 ±0.0024 |
| İY (1X2) | 179 | +0.0013 ±0.0031 |

Birleşik pazar yalnız ilk 11 öncesi gol fiyatı ve iki kayıtlı ortak olasılık varsa ölçülür. Eski kayıtlar tekil olasılıkların çarpımıyla tamamlanmaz.

### Düzenli kalecisi eksik takımların maçları

Aynı maçta başka eksikler de olabilir. Fark tüm kadro güncellemesini ölçer. Küçük örneklemlerden kaleci etkisi çıkarılamaz.

| Kayıt | Pazar | Maç | Log-loss farkı |
|---|---|---:|---:|
| Erken fiyat | 2.5 Alt/Üst | 44 | -0.0037 |
| Erken fiyat | KG | 44 | -0.0056 |
