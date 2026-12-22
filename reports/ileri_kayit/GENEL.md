# İleriye dönük kayıt: tüm dönem

Maçlar başlamadan önce kaydedilen tahminlerin gerçek sonuçlarla karşılaştırması. Kaynak: `data/ileri_kayit/`, üreten: `scripts/ileri_kayit.py` (`ileri-kayit` iş akışı). Haftalık dosyalar: `haftalik/`. Aynı anda kaydedilen oran kıyası: [PIYASA.md](PIYASA.md). [Günlük ilk 1, 3, 5 ve 10](GUNLUK_SIRALAMA.md). Pazar pazar kör test: [KOR_PAZAR.md](KOR_PAZAR.md). Yarı pazarlarında Nesine oranının kapanışa göre değeri: [YARI_KAPANIS.md](YARI_KAPANIS.md).

**Maç önü veri kanıtı:** ESPN ilk 11 443 maç (mevki bilgisi kullanılabilir 357 maç); Premier League FPL durum bilgisi 18 maç. Ham gözlemler `mac_onu.jsonl` dosyalarında; tahmin başarısı sayımına dahil değil.

Pro Motoru maç öncesi 1X2 kaydı: 275. Aynı karar penceresinde sonuçlanan ortak maç: 168. Ortak maçlarda log-loss (Pro / Kapanış): 0.9532 / 0.9452. Eşli fark: örneklem küçük (en az 500 eşli maç gerekir): üstünlük iddiası yok.

**Pro ek lig deneyi:** 4 zaman damgalı kayıt (ARG: 1, USA: 3). Yalnız önceki skorlar; ana performansa ve seçimlere dahil değildir. Ham kayıt: `pro_golge.jsonl`.

[Günlük karneler](gunluk/) · [Haftalık karneler](haftalik/) · [Aylık karneler](aylik/) · [Motor ve oran paneli](PANEL.md)

Kayıtlı maç: 1466, sonucu doğrulanan: 1163, sonuç bekleyen ya da doğrulanamayan: 303. Seçim: 1312.
LiveScore üzerinden doğrulanan sonuç: 506.
Nesine sonuç akışından (ev bilgisayarı, maç koduyla) doğrulanan sonuç: 37.
İki kaynak bağlantısıyla elle doğrulanan sonuç: 28.
İlk yarı skoru doğrulanan: 1148/1163 (İY, İY/MS ve yarı seçimleri yalnız bunlarda sonuçlanır).
Çalışma: 358; Nesine erişilemeyen: 1; ESPN günü okunamayan: 0.
Son sonuç turu (2026-12-22T22:30:22+00:00): 296 arandı, 0 eklendi; 288 bitmiş ESPN maçına eşleşmedi, 8 skor teyidi yok, 0 özet erişim hatası.
Son tur saatine göre açık kayıtlar: 3 başlamamış, 0 ilk 90 dakikada, 296 arama penceresinde ama doğrulanmamış, 4 arama penceresinden eski.

## Pazar bazında isabet ve kalibrasyon

İlk kayıtlar kullanılır. Yarı Motoru, Kapanış Motoru’nun skor dağılımını kullanır. Son iki sütun yalnızca her iki tarafta da fiyat veya tahmin bulunan aynı maçları karşılaştırır. Brier ve log-loss için düşük değer daha iyidir. Taban: hep en sık sonucu söyleyen tahminin isabeti; nadir pazarlarda (5.5/6.5 Üst gibi) isabet bu tabandan ibaret olabilir. Beceri: dönemin gerçek frekanslarını sabit tahmin etmeye göre Brier beceri skoru (0 = tabandan iyi değil, pozitif = daha iyi).

| Motor | Pazar | Maç | İsabet | Taban | Beceri | Brier | Log-loss | Ortak maç | Ortak log-loss (motor / piyasa) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Kapanış | MS (1X2) | 1163 | %54.5 ±2.9 | %43.3 | +0.138 | 0.561 | 0.943 | 1149 | 0.942 / 0.936 |
| Kapanış | 1.5 Alt/Üst | 911 | %77.9 ±2.7 | %77.9 | +0.021 | 0.337 | 0.518 | - | - |
| Kapanış | 2.5 Alt/Üst | 911 | %59.9 ±3.2 | %53.9 | +0.048 | 0.473 | 0.665 | 821 | 0.665 / 0.665 |
| Kapanış | 3.5 Alt/Üst | 911 | %66.2 ±3.1 | %65.1 | +0.045 | 0.434 | 0.625 | - | - |
| Kapanış | KG | 911 | %57.3 ±3.2 | %56.1 | +0.016 | 0.485 | 0.678 | - | - |
| Kapanış | Ev 1.5 Üst | 911 | %64.9 ±3.1 | %56.3 | +0.111 | 0.437 | 0.627 | - | - |
| Kapanış | Dep 1.5 Üst | 911 | %67.4 ±3.0 | %63.1 | +0.100 | 0.419 | 0.606 | - | - |
| Yarı | İY (1X2) | 1148 | %46.3 ±2.9 | %37.0 | +0.075 | 0.613 | 1.012 | - | - |
| Yarı | 2Y (1X2) | 936 | %48.1 ±3.2 | %38.6 | +0.076 | 0.612 | 1.018 | - | - |
| Yarı | İY/MS | 1148 | %34.8 ±2.8 | %26.1 | +0.065 | 0.784 | 1.836 | - | - |
| Yarı | İY 1.5 Üst | 898 | %64.1 ±3.1 | %64.1 | +0.016 | 0.453 | 0.645 | - | - |
| Yarı | 2Y 1.5 Üst | 898 | %56.6 ±3.2 | %52.9 | +0.016 | 0.490 | 0.683 | - | - |
| Yarı | İki Yarıda KG | 898 | %94.1 ±1.5 | %94.1 | +0.002 | 0.111 | 0.223 | - | - |
| Yarı | 5.5 Alt/Üst | 827 | %92.3 ±1.8 | %92.3 | +0.047 | 0.136 | 0.252 | - | - |
| Yarı | 6.5 Alt/Üst | 827 | %97.2 ±1.1 | %97.2 | +0.024 | 0.053 | 0.118 | - | - |
| Yarı | İY 0.5 Üst | 303 | %75.6 ±4.8 | %75.6 | +0.014 | 0.364 | 0.550 | - | - |
| Yarı | İY KG | 303 | %79.2 ±4.6 | %79.2 | -0.001 | 0.330 | 0.511 | - | - |
| Yarı | 2Y KG | 303 | %68.0 ±5.3 | %68.0 | +0.004 | 0.434 | 0.626 | - | - |
| Yarı | İki Yarıda 1.5 Üst | 303 | %79.9 ±4.5 | %79.9 | +0.009 | 0.319 | 0.497 | - | - |
| Yarı | Gol aralığı | 304 | %42.1 ±5.6 | %42.8 | +0.006 | 0.681 | 1.233 | - | - |
| Yarı | İY skoru | 814 | %28.7 ±3.1 | %26.3 | +0.021 | 0.818 | 1.988 | - | - |
| Yarı | 2Y skoru | 814 | %20.0 ±2.7 | %20.3 | +0.007 | 0.872 | 2.281 | - | - |

Kalibrasyon tablolarında gerçekleşenin yanındaki aralık 95% Wilson aralığıdır; tahmin bu aralığın dışındaysa bant "dışında" diye işaretlenir (ortalama sapma düşük olasılık bantlarındaki hatayı gizleyebilir).

### Kalibrasyon: MS (her seçim ayrı) (ortalama sapma %1.2)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 176 | %6.5 | %2.3 (%0.9-5.7) | dışında |
| %10-20 | 483 | %16.1 | %14.7 (%11.8-18.1) | aralıkta |
| %20-30 | 1279 | %25.1 | %25.7 (%23.4-28.2) | aralıkta |
| %30-40 | 568 | %34.4 | %33.1 (%29.4-37.1) | aralıkta |
| %40-50 | 377 | %44.9 | %45.4 (%40.4-50.4) | aralıkta |
| %50-60 | 283 | %54.7 | %55.8 (%50.0-61.5) | aralıkta |
| %60-70 | 161 | %64.5 | %67.1 (%59.5-73.9) | aralıkta |
| %70-80 | 96 | %74.8 | %77.1 (%67.7-84.4) | aralıkta |
| %80-90 | 51 | %84.9 | %90.2 (%79.0-95.7) | aralıkta |
| %90-100 | 15 | %92.9 | %93.3 (%70.2-98.8) | aralıkta |

### Kalibrasyon: 2.5 Üst (ortalama sapma %2.7)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %20-30 | 6 | %29.1 | %16.7 (%3.0-56.4) | aralıkta |
| %30-40 | 48 | %36.4 | %39.6 (%27.0-53.7) | aralıkta |
| %40-50 | 195 | %46.1 | %39.5 (%32.9-46.5) | aralıkta |
| %50-60 | 377 | %54.7 | %53.6 (%48.5-58.6) | aralıkta |
| %60-70 | 207 | %64.4 | %65.7 (%59.0-71.8) | aralıkta |
| %70-80 | 67 | %73.9 | %70.1 (%58.3-79.8) | aralıkta |
| %80-90 | 11 | %82.6 | %81.8 (%52.3-94.9) | aralıkta |

### Kalibrasyon: KG Var (ortalama sapma %0.9)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %20-30 | 1 | %28.1 | %0.0 (%0.0-79.3) | aralıkta |
| %30-40 | 24 | %37.7 | %41.7 (%24.5-61.2) | aralıkta |
| %40-50 | 156 | %46.3 | %48.1 (%40.4-55.9) | aralıkta |
| %50-60 | 520 | %55.2 | %55.6 (%51.3-59.8) | aralıkta |
| %60-70 | 191 | %63.4 | %64.4 (%57.4-70.8) | aralıkta |
| %70-80 | 19 | %72.7 | %73.7 (%51.2-88.2) | aralıkta |

### Kalibrasyon: İY/MS (her seçim ayrı) (ortalama sapma %0.3)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 5877 | %4.4 | %4.4 (%3.9-5.0) | aralıkta |
| %10-20 | 3095 | %14.7 | %14.4 (%13.2-15.7) | aralıkta |
| %20-30 | 748 | %23.8 | %23.7 (%20.8-26.8) | aralıkta |
| %30-40 | 339 | %34.2 | %34.8 (%29.9-40.0) | aralıkta |
| %40-50 | 152 | %44.1 | %45.4 (%37.7-53.3) | aralıkta |
| %50-60 | 71 | %54.0 | %62.0 (%50.3-72.4) | aralıkta |
| %60-70 | 39 | %64.2 | %74.4 (%58.9-85.4) | aralıkta |
| %70-80 | 10 | %74.6 | %60.0 (%31.3-83.2) | aralıkta |
| %80-90 | 1 | %82.2 | %100.0 (%20.7-100.0) | aralıkta |

### Kalibrasyon: İki Yarıda KG Var (ortalama sapma %0.8)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 823 | %5.7 | %6.0 (%4.5-7.8) | aralıkta |
| %10-20 | 75 | %12.0 | %5.3 (%2.1-12.9) | aralıkta |

### Kalibrasyon: 5.5 Üst (ortalama sapma %1.0)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 623 | %5.8 | %5.0 (%3.5-7.0) | aralıkta |
| %10-20 | 177 | %13.3 | %14.7 (%10.2-20.7) | aralıkta |
| %20-30 | 24 | %23.2 | %25.0 (%12.0-44.9) | aralıkta |
| %30-40 | 3 | %32.0 | %33.3 (%6.1-79.2) | aralıkta |

## Seçimler: CLV ve sanal kâr/zarar (sabit 1 birim)

CLV: alınan oran × kapanış adil olasılığı − 1 (pozitif = kapanıştan iyi fiyat alındı). Uzun vadede kârı en iyi öngören ölçü budur; kâr/zarar çok daha gürültülüdür.

| Tür | Seçim | Sonuçlanan | Tutan | Ort. oran | Kâr (birim) | ROI | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 5 | 5 | 2 | 3.60 | +0.89 | +%17.8 ±151.9 | −%23.40 ±7.33 (n 3) |
| Düşük eşikli ayrı liste (EV ≥ -%8; değer değil, beklenen getiri eksi) | 18 | 14 | 2 | 6.21 | -6.97 | −%49.8 ±67.9 | −%19.99 ±6.70 (n 14) |
| Maç başına en olası seçenek (bilgi, oynanmaz) | 1283 | 1128 | 605 | 1.64 | -215.20 | −%19.1 ±4.7 | −%17.76 ±0.33 (n 1173) |
| Motor değerli seçimi (kayıt anındaki eşik) | 4 | 4 | 1 | 3.54 | -1.95 | −%48.8 ±100.4 | −%26.80 ±5.28 (n 2) |
| Anlık Nesine gecikme uyarısı (taze borsa fiyatına göre ≥ %4) | 1 | 1 | 0 | 2.55 | -1.00 | −%100.0 ±0.0 | - (n 0) |
| Yarı Motoru değerli seçimi (İY, İY/MS; kayıt anındaki eşik) | 1 | 1 | 0 | 6.55 | -1.00 | −%100.0 ±0.0 | −%21.20 (n 1) |

### 1,80 dahil, 5,00 hariç seçimler

Aynı seçim farklı türlerde yer alabilir. Satırlar toplanmaz. İsabet ve ROI yalnız sonuçlanan seçimleri, CLV ise sonraki fiyatı bulunan seçimleri kapsar. Az sayıda seçimden kalıcı avantaj çıkarılamaz.

| Tür | Sonuçlanan | İsabet | ROI | CLV sayısı | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 4 | %50.0 | +%47.2 | 2 | −%23.05 |
| Düşük eşikli ayrı liste (EV ≥ -%8; değer değil, beklenen getiri eksi) | 8 | %25.0 | −%12.1 | 9 | −%18.58 |
| Maç başına en olası seçenek (bilgi, oynanmaz) | 140 | %30.0 | −%26.6 | 147 | −%19.85 |
| Motor değerli seçimi (kayıt anındaki eşik) | 3 | %33.3 | −%31.7 | 1 | −%29.50 |
| Anlık Nesine gecikme uyarısı (taze borsa fiyatına göre ≥ %4) | 1 | %0.0 | −%100.0 | 0 | - |

> Sonuçlanan seçim 200'den az olan türlerde ROI tamamen şansa açık; ± aralığı sıfırı içeriyorsa kâr da zarar da kanıt değildir.

## İlk 11 güncellemesi

Geç veya zamanı doğrulanamayan 24 maç ölçüm dışında. Maç öncesi ilk 11 kaydı olan maç: 469; eksik etkisi uygulanan (fiyat ilk 11'den önce alınmış ve düzenli oyuncu eksiği var): 7. Fark: güncel tahminin log-loss'u − ilk tahminin (negatif = güncelleme iyileştirdi). Üreten: `scripts/ilk11_guncelle.py`.

- 410: kadro öncesi olduğu doğrulanmayan fiyat.
- 52: takım geçmişi yetersiz (en az 5 önceki ilk 11 gerekli).

75 dakikalık muhafazakâr sınırı geçmek, fiyatın kadroyu kesin içerdiğini kanıtlamaz.

| Pazar | Maç | Log-loss farkı |
| --- | ---: | ---: |
| MS (1X2) | 7 | -0.0091 ±0.0271 |
| 2.5 Alt/Üst | 2 | +0.0012 ±0.0095 |
| KG | 2 | -0.0030 ±0.0001 |
| İY (1X2) | 7 | -0.0125 ±0.0196 |

### Erken fiyatla kadro deneyi

212 maç önü eşleştirme; 204 doğrulanmış sonuç. Aynı erken fiyatla kadrolu/kadrosuz tahmin; en güncel tahminle kıyas değildir. Yalnız yeni zaman damgalı kayıtlar. Ana tahmin ve seçimler değiştirilmez.

| Pazar | Maç | Log-loss farkı |
| --- | ---: | ---: |
| MS (1X2) | 204 | +0.0023 ±0.0034 |
| 2.5 Alt/Üst | 203 | +0.0004 ±0.0036 |
| KG | 203 | -0.0017 ±0.0022 |
| 2.5 Üst + KG Var | 19 | -0.0019 ±0.0072 |
| İY (1X2) | 204 | +0.0013 ±0.0028 |

Birleşik pazar yalnız ilk 11 öncesi gol fiyatı ve iki kayıtlı ortak olasılık varsa ölçülür. Eski kayıtlar tekil olasılıkların çarpımıyla tamamlanmaz.

### Düzenli kalecisi eksik takımların maçları

Aynı maçta başka eksikler de olabilir. Fark tüm kadro güncellemesini ölçer. Küçük örneklemlerden kaleci etkisi çıkarılamaz.

| Kayıt | Pazar | Maç | Log-loss farkı |
|---|---|---:|---:|
| Erken fiyat | 2.5 Alt/Üst | 47 | -0.0018 |
| Erken fiyat | KG | 47 | -0.0052 |
| Erken fiyat | 2.5 Üst + KG Var | 2 | +0.0070 |
