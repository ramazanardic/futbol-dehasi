# İleriye dönük kayıt: tüm dönem

Maçlar başlamadan önce kaydedilen tahminlerin gerçek sonuçlarla karşılaştırması. Kaynak: `data/ileri_kayit/`, üreten: `scripts/ileri_kayit.py` (`ileri-kayit` iş akışı). Haftalık dosyalar: `haftalik/`. Aynı anda kaydedilen oran kıyası: [PIYASA.md](PIYASA.md). [Günlük ilk 1, 3, 5 ve 10](GUNLUK_SIRALAMA.md). Pazar pazar kör test: [KOR_PAZAR.md](KOR_PAZAR.md). Yarı pazarlarında Nesine oranının kapanışa göre değeri: [YARI_KAPANIS.md](YARI_KAPANIS.md).

**Maç önü veri kanıtı:** ESPN ilk 11 428 maç (mevki bilgisi kullanılabilir 346 maç); Premier League FPL durum bilgisi 17 maç. Ham gözlemler `mac_onu.jsonl` dosyalarında; tahmin başarısı sayımına dahil değil.

Pro Motoru maç öncesi 1X2 kaydı: 273. Aynı karar penceresinde sonuçlanan ortak maç: 160. Ortak maçlarda log-loss (Pro / Kapanış): 0.9569 / 0.9478. Eşli fark: örneklem küçük (en az 500 eşli maç gerekir): üstünlük iddiası yok.

**Pro ek lig deneyi:** 4 zaman damgalı kayıt (ARG: 1, USA: 3). Yalnız önceki skorlar; ana performansa ve seçimlere dahil değildir. Ham kayıt: `pro_golge.jsonl`.

[Günlük karneler](gunluk/) · [Haftalık karneler](haftalik/) · [Aylık karneler](aylik/) · [Motor ve oran paneli](PANEL.md)

Kayıtlı maç: 1408, sonucu doğrulanan: 1120, sonuç bekleyen ya da doğrulanamayan: 288. Seçim: 1257.
LiveScore üzerinden doğrulanan sonuç: 481.
Nesine sonuç akışından (ev bilgisayarı, maç koduyla) doğrulanan sonuç: 37.
İki kaynak bağlantısıyla elle doğrulanan sonuç: 28.
İlk yarı skoru doğrulanan: 1106/1120 (İY, İY/MS ve yarı seçimleri yalnız bunlarda sonuçlanır).
Çalışma: 318; Nesine erişilemeyen: 1; ESPN günü okunamayan: 0.
Son sonuç turu (2026-12-21T16:26:55+00:00): 260 arandı, 1 eklendi; 253 bitmiş ESPN maçına eşleşmedi, 6 skor teyidi yok, 0 özet erişim hatası.
Son tur saatine göre açık kayıtlar: 25 başlamamış, 4 ilk 90 dakikada, 259 arama penceresinde ama doğrulanmamış, 0 arama penceresinden eski.

## Pazar bazında isabet ve kalibrasyon

İlk kayıtlar kullanılır. Yarı Motoru, Kapanış Motoru’nun skor dağılımını kullanır. Son iki sütun yalnızca her iki tarafta da fiyat veya tahmin bulunan aynı maçları karşılaştırır. Brier ve log-loss için düşük değer daha iyidir. Taban: hep en sık sonucu söyleyen tahminin isabeti; nadir pazarlarda (5.5/6.5 Üst gibi) isabet bu tabandan ibaret olabilir. Beceri: dönemin gerçek frekanslarını sabit tahmin etmeye göre Brier beceri skoru (0 = tabandan iyi değil, pozitif = daha iyi).

| Motor | Pazar | Maç | İsabet | Taban | Beceri | Brier | Log-loss | Ortak maç | Ortak log-loss (motor / piyasa) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Kapanış | MS (1X2) | 1120 | %54.5 ±2.9 | %43.5 | +0.135 | 0.562 | 0.946 | 1106 | 0.945 / 0.939 |
| Kapanış | 1.5 Alt/Üst | 879 | %77.8 ±2.7 | %77.8 | +0.022 | 0.338 | 0.519 | - | - |
| Kapanış | 2.5 Alt/Üst | 879 | %59.8 ±3.2 | %53.7 | +0.049 | 0.473 | 0.665 | 789 | 0.665 / 0.666 |
| Kapanış | 3.5 Alt/Üst | 879 | %66.2 ±3.1 | %65.3 | +0.043 | 0.434 | 0.624 | - | - |
| Kapanış | KG | 879 | %57.3 ±3.3 | %55.9 | +0.017 | 0.485 | 0.678 | - | - |
| Kapanış | Ev 1.5 Üst | 879 | %65.2 ±3.1 | %56.3 | +0.114 | 0.436 | 0.626 | - | - |
| Kapanış | Dep 1.5 Üst | 879 | %67.5 ±3.1 | %63.5 | +0.097 | 0.418 | 0.606 | - | - |
| Yarı | İY (1X2) | 1106 | %45.9 ±2.9 | %37.3 | +0.071 | 0.615 | 1.015 | - | - |
| Yarı | 2Y (1X2) | 894 | %48.4 ±3.3 | %38.8 | +0.077 | 0.611 | 1.016 | - | - |
| Yarı | İY/MS | 1106 | %34.5 ±2.8 | %26.1 | +0.062 | 0.787 | 1.843 | - | - |
| Yarı | İY 1.5 Üst | 867 | %64.1 ±3.2 | %64.4 | +0.013 | 0.453 | 0.644 | - | - |
| Yarı | 2Y 1.5 Üst | 867 | %56.4 ±3.3 | %53.1 | +0.016 | 0.490 | 0.683 | - | - |
| Yarı | İki Yarıda KG | 867 | %94.2 ±1.6 | %94.2 | +0.003 | 0.108 | 0.219 | - | - |
| Yarı | 5.5 Alt/Üst | 795 | %92.8 ±1.8 | %92.8 | +0.042 | 0.128 | 0.240 | - | - |
| Yarı | 6.5 Alt/Üst | 795 | %97.6 ±1.1 | %97.6 | +0.019 | 0.046 | 0.106 | - | - |
| Yarı | İY 0.5 Üst | 272 | %75.4 ±5.1 | %75.4 | +0.006 | 0.369 | 0.556 | - | - |
| Yarı | İY KG | 272 | %79.4 ±4.8 | %79.4 | +0.002 | 0.326 | 0.506 | - | - |
| Yarı | 2Y KG | 272 | %69.1 ±5.5 | %69.1 | +0.010 | 0.423 | 0.614 | - | - |
| Yarı | İki Yarıda 1.5 Üst | 272 | %79.8 ±4.8 | %79.8 | -0.003 | 0.324 | 0.503 | - | - |
| Yarı | Gol aralığı | 272 | %42.3 ±5.9 | %43.0 | +0.002 | 0.676 | 1.218 | - | - |
| Yarı | İY skoru | 783 | %28.5 ±3.2 | %26.4 | +0.020 | 0.818 | 1.981 | - | - |
| Yarı | 2Y skoru | 783 | %20.3 ±2.8 | %20.4 | +0.007 | 0.871 | 2.275 | - | - |

Kalibrasyon tablolarında gerçekleşenin yanındaki aralık 95% Wilson aralığıdır; tahmin bu aralığın dışındaysa bant "dışında" diye işaretlenir (ortalama sapma düşük olasılık bantlarındaki hatayı gizleyebilir).

### Kalibrasyon: MS (her seçim ayrı) (ortalama sapma %1.2)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 166 | %6.4 | %2.4 (%0.9-6.0) | dışında |
| %10-20 | 462 | %16.0 | %14.9 (%12.0-18.5) | aralıkta |
| %20-30 | 1232 | %25.2 | %25.6 (%23.3-28.2) | aralıkta |
| %30-40 | 557 | %34.4 | %32.9 (%29.1-36.9) | aralıkta |
| %40-50 | 366 | %44.9 | %45.9 (%40.9-51.0) | aralıkta |
| %50-60 | 268 | %54.7 | %56.0 (%50.0-61.8) | aralıkta |
| %60-70 | 155 | %64.5 | %67.1 (%59.4-74.0) | aralıkta |
| %70-80 | 92 | %74.8 | %76.1 (%66.4-83.6) | aralıkta |
| %80-90 | 48 | %85.0 | %89.6 (%77.8-95.5) | aralıkta |
| %90-100 | 14 | %93.1 | %92.9 (%68.5-98.7) | aralıkta |

### Kalibrasyon: 2.5 Üst (ortalama sapma %2.9)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %20-30 | 6 | %29.1 | %16.7 (%3.0-56.4) | aralıkta |
| %30-40 | 47 | %36.4 | %38.3 (%25.8-52.6) | aralıkta |
| %40-50 | 193 | %46.1 | %39.9 (%33.2-46.9) | aralıkta |
| %50-60 | 360 | %54.7 | %53.3 (%48.2-58.4) | aralıkta |
| %60-70 | 198 | %64.4 | %66.2 (%59.3-72.4) | aralıkta |
| %70-80 | 64 | %73.8 | %68.8 (%56.6-78.8) | aralıkta |
| %80-90 | 11 | %82.6 | %81.8 (%52.3-94.9) | aralıkta |

### Kalibrasyon: KG Var (ortalama sapma %0.7)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %20-30 | 1 | %28.1 | %0.0 (%0.0-79.3) | aralıkta |
| %30-40 | 23 | %37.6 | %43.5 (%25.6-63.2) | aralıkta |
| %40-50 | 151 | %46.3 | %47.0 (%39.2-55.0) | aralıkta |
| %50-60 | 503 | %55.2 | %55.5 (%51.1-59.8) | aralıkta |
| %60-70 | 182 | %63.4 | %64.3 (%57.1-70.9) | aralıkta |
| %70-80 | 19 | %72.7 | %73.7 (%51.2-88.2) | aralıkta |

### Kalibrasyon: İY/MS (her seçim ayrı) (ortalama sapma %0.2)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 5652 | %4.4 | %4.4 (%3.9-5.0) | aralıkta |
| %10-20 | 2992 | %14.7 | %14.4 (%13.2-15.7) | aralıkta |
| %20-30 | 728 | %23.8 | %24.0 (%21.1-27.3) | aralıkta |
| %30-40 | 322 | %34.3 | %34.8 (%29.8-40.1) | aralıkta |
| %40-50 | 146 | %44.1 | %45.2 (%37.4-53.3) | aralıkta |
| %50-60 | 67 | %54.1 | %59.7 (%47.7-70.6) | aralıkta |
| %60-70 | 36 | %64.2 | %72.2 (%56.0-84.2) | aralıkta |
| %70-80 | 10 | %74.6 | %60.0 (%31.3-83.2) | aralıkta |
| %80-90 | 1 | %82.2 | %100.0 (%20.7-100.0) | aralıkta |

### Kalibrasyon: İki Yarıda KG Var (ortalama sapma %0.6)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 793 | %5.7 | %5.8 (%4.4-7.7) | aralıkta |
| %10-20 | 74 | %12.0 | %5.4 (%2.1-13.1) | aralıkta |

### Kalibrasyon: 5.5 Üst (ortalama sapma %1.0)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 602 | %5.8 | %4.7 (%3.2-6.6) | aralıkta |
| %10-20 | 167 | %13.3 | %13.8 (%9.4-19.8) | aralıkta |
| %20-30 | 23 | %23.2 | %21.7 (%9.7-41.9) | aralıkta |
| %30-40 | 3 | %32.0 | %33.3 (%6.1-79.2) | aralıkta |

## Seçimler: CLV ve sanal kâr/zarar (sabit 1 birim)

CLV: alınan oran × kapanış adil olasılığı − 1 (pozitif = kapanıştan iyi fiyat alındı). Uzun vadede kârı en iyi öngören ölçü budur; kâr/zarar çok daha gürültülüdür.

| Tür | Seçim | Sonuçlanan | Tutan | Ort. oran | Kâr (birim) | ROI | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 5 | 5 | 2 | 3.60 | +0.89 | +%17.8 ±151.9 | −%23.40 ±7.33 (n 3) |
| Düşük eşikli ayrı liste (EV ≥ -%8; değer değil, beklenen getiri eksi) | 15 | 11 | 1 | 6.54 | -8.05 | −%73.2 ±52.6 | −%20.59 ±8.30 (n 11) |
| Maç başına en olası seçenek (bilgi, oynanmaz) | 1231 | 1081 | 576 | 1.65 | -206.94 | −%19.1 ±4.9 | −%17.78 ±0.34 (n 1125) |
| Motor değerli seçimi (kayıt anındaki eşik) | 4 | 4 | 1 | 3.54 | -1.95 | −%48.8 ±100.4 | −%26.80 ±5.28 (n 2) |
| Anlık Nesine gecikme uyarısı (taze borsa fiyatına göre ≥ %4) | 1 | 1 | 0 | 2.55 | -1.00 | −%100.0 ±0.0 | - (n 0) |
| Yarı Motoru değerli seçimi (İY, İY/MS; kayıt anındaki eşik) | 1 | 1 | 0 | 6.55 | -1.00 | −%100.0 ±0.0 | −%21.20 (n 1) |

### 1,80 dahil, 5,00 hariç seçimler

Aynı seçim farklı türlerde yer alabilir. Satırlar toplanmaz. İsabet ve ROI yalnız sonuçlanan seçimleri, CLV ise sonraki fiyatı bulunan seçimleri kapsar. Az sayıda seçimden kalıcı avantaj çıkarılamaz.

| Tür | Sonuçlanan | İsabet | ROI | CLV sayısı | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 4 | %50.0 | +%47.2 | 2 | −%23.05 |
| Düşük eşikli ayrı liste (EV ≥ -%8; değer değil, beklenen getiri eksi) | 6 | %16.7 | −%50.8 | 7 | −%19.58 |
| Maç başına en olası seçenek (bilgi, oynanmaz) | 139 | %30.2 | −%26.0 | 142 | −%19.99 |
| Motor değerli seçimi (kayıt anındaki eşik) | 3 | %33.3 | −%31.7 | 1 | −%29.50 |
| Anlık Nesine gecikme uyarısı (taze borsa fiyatına göre ≥ %4) | 1 | %0.0 | −%100.0 | 0 | - |

> Sonuçlanan seçim 200'den az olan türlerde ROI tamamen şansa açık; ± aralığı sıfırı içeriyorsa kâr da zarar da kanıt değildir.

## İlk 11 güncellemesi

Geç veya zamanı doğrulanamayan 24 maç ölçüm dışında. Maç öncesi ilk 11 kaydı olan maç: 452; eksik etkisi uygulanan (fiyat ilk 11'den önce alınmış ve düzenli oyuncu eksiği var): 7. Fark: güncel tahminin log-loss'u − ilk tahminin (negatif = güncelleme iyileştirdi). Üreten: `scripts/ilk11_guncelle.py`.

- 398: kadro öncesi olduğu doğrulanmayan fiyat.
- 47: takım geçmişi yetersiz (en az 5 önceki ilk 11 gerekli).

75 dakikalık muhafazakâr sınırı geçmek, fiyatın kadroyu kesin içerdiğini kanıtlamaz.

| Pazar | Maç | Log-loss farkı |
| --- | ---: | ---: |
| MS (1X2) | 7 | -0.0091 ±0.0271 |
| 2.5 Alt/Üst | 2 | +0.0012 ±0.0095 |
| KG | 2 | -0.0030 ±0.0001 |
| İY (1X2) | 7 | -0.0125 ±0.0196 |

### Erken fiyatla kadro deneyi

202 maç önü eşleştirme; 194 doğrulanmış sonuç. Aynı erken fiyatla kadrolu/kadrosuz tahmin; en güncel tahminle kıyas değildir. Yalnız yeni zaman damgalı kayıtlar. Ana tahmin ve seçimler değiştirilmez.

| Pazar | Maç | Log-loss farkı |
| --- | ---: | ---: |
| MS (1X2) | 194 | +0.0023 ±0.0036 |
| 2.5 Alt/Üst | 193 | +0.0006 ±0.0037 |
| KG | 193 | -0.0017 ±0.0023 |
| 2.5 Üst + KG Var | 9 | -0.0026 ±0.0125 |
| İY (1X2) | 194 | +0.0016 ±0.0029 |

Birleşik pazar yalnız ilk 11 öncesi gol fiyatı ve iki kayıtlı ortak olasılık varsa ölçülür. Eski kayıtlar tekil olasılıkların çarpımıyla tamamlanmaz.

### Düzenli kalecisi eksik takımların maçları

Aynı maçta başka eksikler de olabilir. Fark tüm kadro güncellemesini ölçer. Küçük örneklemlerden kaleci etkisi çıkarılamaz.

| Kayıt | Pazar | Maç | Log-loss farkı |
|---|---|---:|---:|
| Erken fiyat | 2.5 Alt/Üst | 46 | -0.0017 |
| Erken fiyat | KG | 46 | -0.0051 |
| Erken fiyat | 2.5 Üst + KG Var | 1 | +0.0281 |
