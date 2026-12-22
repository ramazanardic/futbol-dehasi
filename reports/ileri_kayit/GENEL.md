# İleriye dönük kayıt: tüm dönem

Maçlar başlamadan önce kaydedilen tahminlerin gerçek sonuçlarla karşılaştırması. Kaynak: `data/ileri_kayit/`, üreten: `scripts/ileri_kayit.py` (`ileri-kayit` iş akışı). Haftalık dosyalar: `haftalik/`. Aynı anda kaydedilen oran kıyası: [PIYASA.md](PIYASA.md). [Günlük ilk 1, 3, 5 ve 10](GUNLUK_SIRALAMA.md). Pazar pazar kör test: [KOR_PAZAR.md](KOR_PAZAR.md). Yarı pazarlarında Nesine oranının kapanışa göre değeri: [YARI_KAPANIS.md](YARI_KAPANIS.md).

**Maç önü veri kanıtı:** ESPN ilk 11 433 maç (mevki bilgisi kullanılabilir 350 maç); Premier League FPL durum bilgisi 18 maç. Ham gözlemler `mac_onu.jsonl` dosyalarında; tahmin başarısı sayımına dahil değil.

Pro Motoru maç öncesi 1X2 kaydı: 273. Aynı karar penceresinde sonuçlanan ortak maç: 166. Ortak maçlarda log-loss (Pro / Kapanış): 0.9528 / 0.9462. Eşli fark: örneklem küçük (en az 500 eşli maç gerekir): üstünlük iddiası yok.

**Pro ek lig deneyi:** 4 zaman damgalı kayıt (ARG: 1, USA: 3). Yalnız önceki skorlar; ana performansa ve seçimlere dahil değildir. Ham kayıt: `pro_golge.jsonl`.

[Günlük karneler](gunluk/) · [Haftalık karneler](haftalik/) · [Aylık karneler](aylik/) · [Motor ve oran paneli](PANEL.md)

Kayıtlı maç: 1425, sonucu doğrulanan: 1140, sonuç bekleyen ya da doğrulanamayan: 285. Seçim: 1273.
LiveScore üzerinden doğrulanan sonuç: 492.
Nesine sonuç akışından (ev bilgisayarı, maç koduyla) doğrulanan sonuç: 37.
İki kaynak bağlantısıyla elle doğrulanan sonuç: 28.
İlk yarı skoru doğrulanan: 1125/1140 (İY, İY/MS ve yarı seçimleri yalnız bunlarda sonuçlanır).
Çalışma: 334; Nesine erişilemeyen: 1; ESPN günü okunamayan: 0.
Son sonuç turu (2026-12-22T04:58:13+00:00): 272 arandı, 0 eklendi; 264 bitmiş ESPN maçına eşleşmedi, 8 skor teyidi yok, 0 özet erişim hatası.
Son tur saatine göre açık kayıtlar: 13 başlamamış, 0 ilk 90 dakikada, 272 arama penceresinde ama doğrulanmamış, 0 arama penceresinden eski.

## Pazar bazında isabet ve kalibrasyon

İlk kayıtlar kullanılır. Yarı Motoru, Kapanış Motoru’nun skor dağılımını kullanır. Son iki sütun yalnızca her iki tarafta da fiyat veya tahmin bulunan aynı maçları karşılaştırır. Brier ve log-loss için düşük değer daha iyidir. Taban: hep en sık sonucu söyleyen tahminin isabeti; nadir pazarlarda (5.5/6.5 Üst gibi) isabet bu tabandan ibaret olabilir. Beceri: dönemin gerçek frekanslarını sabit tahmin etmeye göre Brier beceri skoru (0 = tabandan iyi değil, pozitif = daha iyi).

| Motor | Pazar | Maç | İsabet | Taban | Beceri | Brier | Log-loss | Ortak maç | Ortak log-loss (motor / piyasa) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Kapanış | MS (1X2) | 1140 | %54.5 ±2.9 | %43.2 | +0.137 | 0.561 | 0.944 | 1126 | 0.943 / 0.937 |
| Kapanış | 1.5 Alt/Üst | 892 | %77.7 ±2.7 | %77.7 | +0.021 | 0.339 | 0.522 | - | - |
| Kapanış | 2.5 Alt/Üst | 892 | %59.8 ±3.2 | %53.7 | +0.047 | 0.474 | 0.666 | 802 | 0.666 / 0.666 |
| Kapanış | 3.5 Alt/Üst | 892 | %66.1 ±3.1 | %65.1 | +0.043 | 0.435 | 0.626 | - | - |
| Kapanış | KG | 892 | %57.2 ±3.2 | %55.7 | +0.016 | 0.485 | 0.678 | - | - |
| Kapanış | Ev 1.5 Üst | 892 | %65.1 ±3.1 | %56.4 | +0.110 | 0.438 | 0.628 | - | - |
| Kapanış | Dep 1.5 Üst | 892 | %67.4 ±3.1 | %63.3 | +0.101 | 0.418 | 0.605 | - | - |
| Yarı | İY (1X2) | 1125 | %46.0 ±2.9 | %36.9 | +0.073 | 0.614 | 1.014 | - | - |
| Yarı | 2Y (1X2) | 913 | %48.1 ±3.2 | %38.7 | +0.076 | 0.612 | 1.018 | - | - |
| Yarı | İY/MS | 1125 | %34.8 ±2.8 | %26.0 | +0.064 | 0.786 | 1.840 | - | - |
| Yarı | İY 1.5 Üst | 879 | %63.9 ±3.2 | %64.1 | +0.014 | 0.454 | 0.646 | - | - |
| Yarı | 2Y 1.5 Üst | 879 | %56.3 ±3.3 | %53.1 | +0.015 | 0.491 | 0.684 | - | - |
| Yarı | İki Yarıda KG | 879 | %94.0 ±1.6 | %94.0 | +0.002 | 0.113 | 0.226 | - | - |
| Yarı | 5.5 Alt/Üst | 808 | %92.5 ±1.8 | %92.5 | +0.043 | 0.134 | 0.249 | - | - |
| Yarı | 6.5 Alt/Üst | 808 | %97.3 ±1.1 | %97.3 | +0.024 | 0.052 | 0.117 | - | - |
| Yarı | İY 0.5 Üst | 284 | %76.1 ±5.0 | %76.1 | +0.007 | 0.362 | 0.547 | - | - |
| Yarı | İY KG | 284 | %78.5 ±4.8 | %78.5 | -0.000 | 0.337 | 0.519 | - | - |
| Yarı | 2Y KG | 284 | %69.4 ±5.4 | %69.4 | +0.008 | 0.422 | 0.612 | - | - |
| Yarı | İki Yarıda 1.5 Üst | 284 | %79.6 ±4.7 | %79.6 | -0.001 | 0.325 | 0.505 | - | - |
| Yarı | Gol aralığı | 285 | %41.4 ±5.7 | %42.1 | +0.002 | 0.684 | 1.238 | - | - |
| Yarı | İY skoru | 795 | %28.4 ±3.1 | %26.2 | +0.021 | 0.819 | 1.992 | - | - |
| Yarı | 2Y skoru | 795 | %20.1 ±2.8 | %20.6 | +0.007 | 0.871 | 2.277 | - | - |

Kalibrasyon tablolarında gerçekleşenin yanındaki aralık 95% Wilson aralığıdır; tahmin bu aralığın dışındaysa bant "dışında" diye işaretlenir (ortalama sapma düşük olasılık bantlarındaki hatayı gizleyebilir).

### Kalibrasyon: MS (her seçim ayrı) (ortalama sapma %1.2)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 173 | %6.4 | %2.3 (%0.9-5.8) | dışında |
| %10-20 | 470 | %16.1 | %14.9 (%12.0-18.4) | aralıkta |
| %20-30 | 1256 | %25.2 | %25.7 (%23.4-28.2) | aralıkta |
| %30-40 | 559 | %34.4 | %32.9 (%29.1-36.9) | aralıkta |
| %40-50 | 371 | %44.9 | %45.6 (%40.6-50.6) | aralıkta |
| %50-60 | 275 | %54.7 | %56.0 (%50.1-61.7) | aralıkta |
| %60-70 | 157 | %64.5 | %66.9 (%59.2-73.8) | aralıkta |
| %70-80 | 95 | %74.8 | %76.8 (%67.4-84.2) | aralıkta |
| %80-90 | 49 | %85.1 | %89.8 (%78.2-95.6) | aralıkta |
| %90-100 | 15 | %92.9 | %93.3 (%70.2-98.8) | aralıkta |

### Kalibrasyon: 2.5 Üst (ortalama sapma %2.6)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %20-30 | 6 | %29.1 | %16.7 (%3.0-56.4) | aralıkta |
| %30-40 | 47 | %36.4 | %38.3 (%25.8-52.6) | aralıkta |
| %40-50 | 193 | %46.1 | %39.9 (%33.2-46.9) | aralıkta |
| %50-60 | 367 | %54.7 | %53.4 (%48.3-58.4) | aralıkta |
| %60-70 | 202 | %64.4 | %65.3 (%58.6-71.6) | aralıkta |
| %70-80 | 66 | %73.8 | %69.7 (%57.8-79.4) | aralıkta |
| %80-90 | 11 | %82.6 | %81.8 (%52.3-94.9) | aralıkta |

### Kalibrasyon: KG Var (ortalama sapma %0.5)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %20-30 | 1 | %28.1 | %0.0 (%0.0-79.3) | aralıkta |
| %30-40 | 24 | %37.7 | %41.7 (%24.5-61.2) | aralıkta |
| %40-50 | 154 | %46.3 | %47.4 (%39.7-55.3) | aralıkta |
| %50-60 | 507 | %55.2 | %55.4 (%51.1-59.7) | aralıkta |
| %60-70 | 187 | %63.4 | %63.6 (%56.5-70.2) | aralıkta |
| %70-80 | 19 | %72.7 | %73.7 (%51.2-88.2) | aralıkta |

### Kalibrasyon: İY/MS (her seçim ayrı) (ortalama sapma %0.3)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 5754 | %4.4 | %4.4 (%3.9-5.0) | aralıkta |
| %10-20 | 3038 | %14.7 | %14.3 (%13.1-15.6) | aralıkta |
| %20-30 | 736 | %23.8 | %23.8 (%20.8-27.0) | aralıkta |
| %30-40 | 331 | %34.2 | %35.0 (%30.1-40.3) | aralıkta |
| %40-50 | 148 | %44.1 | %45.3 (%37.5-53.3) | aralıkta |
| %50-60 | 69 | %54.0 | %60.9 (%49.1-71.5) | aralıkta |
| %60-70 | 38 | %64.3 | %73.7 (%58.0-85.0) | aralıkta |
| %70-80 | 10 | %74.6 | %60.0 (%31.3-83.2) | aralıkta |
| %80-90 | 1 | %82.2 | %100.0 (%20.7-100.0) | aralıkta |

### Kalibrasyon: İki Yarıda KG Var (ortalama sapma %0.9)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 804 | %5.7 | %6.1 (%4.6-8.0) | aralıkta |
| %10-20 | 75 | %12.0 | %5.3 (%2.1-12.9) | aralıkta |

### Kalibrasyon: 5.5 Üst (ortalama sapma %1.0)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 609 | %5.8 | %4.9 (%3.5-6.9) | aralıkta |
| %10-20 | 173 | %13.3 | %14.5 (%10.0-20.5) | aralıkta |
| %20-30 | 23 | %23.2 | %21.7 (%9.7-41.9) | aralıkta |
| %30-40 | 3 | %32.0 | %33.3 (%6.1-79.2) | aralıkta |

## Seçimler: CLV ve sanal kâr/zarar (sabit 1 birim)

CLV: alınan oran × kapanış adil olasılığı − 1 (pozitif = kapanıştan iyi fiyat alındı). Uzun vadede kârı en iyi öngören ölçü budur; kâr/zarar çok daha gürültülüdür.

| Tür | Seçim | Sonuçlanan | Tutan | Ort. oran | Kâr (birim) | ROI | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 5 | 5 | 2 | 3.60 | +0.89 | +%17.8 ±151.9 | −%23.40 ±7.33 (n 3) |
| Düşük eşikli ayrı liste (EV ≥ -%8; değer değil, beklenen getiri eksi) | 16 | 13 | 1 | 6.37 | -10.05 | −%77.3 ±44.5 | −%20.15 ±7.64 (n 12) |
| Maç başına en olası seçenek (bilgi, oynanmaz) | 1246 | 1099 | 587 | 1.64 | -210.18 | −%19.1 ±4.8 | −%17.78 ±0.34 (n 1135) |
| Motor değerli seçimi (kayıt anındaki eşik) | 4 | 4 | 1 | 3.54 | -1.95 | −%48.8 ±100.4 | −%26.80 ±5.28 (n 2) |
| Anlık Nesine gecikme uyarısı (taze borsa fiyatına göre ≥ %4) | 1 | 1 | 0 | 2.55 | -1.00 | −%100.0 ±0.0 | - (n 0) |
| Yarı Motoru değerli seçimi (İY, İY/MS; kayıt anındaki eşik) | 1 | 1 | 0 | 6.55 | -1.00 | −%100.0 ±0.0 | −%21.20 (n 1) |

### 1,80 dahil, 5,00 hariç seçimler

Aynı seçim farklı türlerde yer alabilir. Satırlar toplanmaz. İsabet ve ROI yalnız sonuçlanan seçimleri, CLV ise sonraki fiyatı bulunan seçimleri kapsar. Az sayıda seçimden kalıcı avantaj çıkarılamaz.

| Tür | Sonuçlanan | İsabet | ROI | CLV sayısı | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 4 | %50.0 | +%47.2 | 2 | −%23.05 |
| Düşük eşikli ayrı liste (EV ≥ -%8; değer değil, beklenen getiri eksi) | 7 | %14.3 | −%57.9 | 8 | −%19.51 |
| Maç başına en olası seçenek (bilgi, oynanmaz) | 139 | %30.2 | −%26.0 | 144 | −%19.95 |
| Motor değerli seçimi (kayıt anındaki eşik) | 3 | %33.3 | −%31.7 | 1 | −%29.50 |
| Anlık Nesine gecikme uyarısı (taze borsa fiyatına göre ≥ %4) | 1 | %0.0 | −%100.0 | 0 | - |

> Sonuçlanan seçim 200'den az olan türlerde ROI tamamen şansa açık; ± aralığı sıfırı içeriyorsa kâr da zarar da kanıt değildir.

## İlk 11 güncellemesi

Geç veya zamanı doğrulanamayan 24 maç ölçüm dışında. Maç öncesi ilk 11 kaydı olan maç: 458; eksik etkisi uygulanan (fiyat ilk 11'den önce alınmış ve düzenli oyuncu eksiği var): 7. Fark: güncel tahminin log-loss'u − ilk tahminin (negatif = güncelleme iyileştirdi). Üreten: `scripts/ilk11_guncelle.py`.

- 404: kadro öncesi olduğu doğrulanmayan fiyat.
- 47: takım geçmişi yetersiz (en az 5 önceki ilk 11 gerekli).

75 dakikalık muhafazakâr sınırı geçmek, fiyatın kadroyu kesin içerdiğini kanıtlamaz.

| Pazar | Maç | Log-loss farkı |
| --- | ---: | ---: |
| MS (1X2) | 7 | -0.0091 ±0.0271 |
| 2.5 Alt/Üst | 2 | +0.0012 ±0.0095 |
| KG | 2 | -0.0030 ±0.0001 |
| İY (1X2) | 7 | -0.0125 ±0.0196 |

### Erken fiyatla kadro deneyi

208 maç önü eşleştirme; 202 doğrulanmış sonuç. Aynı erken fiyatla kadrolu/kadrosuz tahmin; en güncel tahminle kıyas değildir. Yalnız yeni zaman damgalı kayıtlar. Ana tahmin ve seçimler değiştirilmez.

| Pazar | Maç | Log-loss farkı |
| --- | ---: | ---: |
| MS (1X2) | 202 | +0.0023 ±0.0035 |
| 2.5 Alt/Üst | 201 | +0.0005 ±0.0036 |
| KG | 201 | -0.0016 ±0.0022 |
| 2.5 Üst + KG Var | 17 | -0.0009 ±0.0073 |
| İY (1X2) | 202 | +0.0014 ±0.0028 |

Birleşik pazar yalnız ilk 11 öncesi gol fiyatı ve iki kayıtlı ortak olasılık varsa ölçülür. Eski kayıtlar tekil olasılıkların çarpımıyla tamamlanmaz.

### Düzenli kalecisi eksik takımların maçları

Aynı maçta başka eksikler de olabilir. Fark tüm kadro güncellemesini ölçer. Küçük örneklemlerden kaleci etkisi çıkarılamaz.

| Kayıt | Pazar | Maç | Log-loss farkı |
|---|---|---:|---:|
| Erken fiyat | 2.5 Alt/Üst | 47 | -0.0018 |
| Erken fiyat | KG | 47 | -0.0052 |
| Erken fiyat | 2.5 Üst + KG Var | 2 | +0.0070 |
