# İleriye dönük kayıt: tüm dönem

Maçlar başlamadan önce kaydedilen tahminlerin gerçek sonuçlarla karşılaştırması. Kaynak: `data/ileri_kayit/`, üreten: `scripts/ileri_kayit.py` (`ileri-kayit` iş akışı). Haftalık dosyalar: `haftalik/`. Aynı anda kaydedilen oran kıyası: [PIYASA.md](PIYASA.md). [Günlük ilk 1, 3, 5 ve 10](GUNLUK_SIRALAMA.md). Pazar pazar kör test: [KOR_PAZAR.md](KOR_PAZAR.md). Yarı pazarlarında Nesine oranının kapanışa göre değeri: [YARI_KAPANIS.md](YARI_KAPANIS.md).

**Maç önü veri kanıtı:** ESPN ilk 11 453 maç (mevki bilgisi kullanılabilir 366 maç); Premier League FPL durum bilgisi 19 maç. Ham gözlemler `mac_onu.jsonl` dosyalarında; tahmin başarısı sayımına dahil değil.

Pro Motoru maç öncesi 1X2 kaydı: 331. Aynı karar penceresinde sonuçlanan ortak maç: 177. Ortak maçlarda log-loss (Pro / Kapanış): 0.9753 / 0.9674. Eşli fark: örneklem küçük (en az 500 eşli maç gerekir): üstünlük iddiası yok.

**Pro ek lig deneyi:** 4 zaman damgalı kayıt (ARG: 1, USA: 3). Yalnız önceki skorlar; ana performansa ve seçimlere dahil değildir. Ham kayıt: `pro_golge.jsonl`.

[Günlük karneler](gunluk/) · [Haftalık karneler](haftalik/) · [Aylık karneler](aylik/) · [Motor ve oran paneli](PANEL.md)

Kayıtlı maç: 1689, sonucu doğrulanan: 1450, sonuç bekleyen ya da doğrulanamayan: 239. Seçim: 1579.
LiveScore üzerinden doğrulanan sonuç: 695.
Nesine sonuç akışından (maç koduyla) doğrulanan sonuç: 125.
Depodaki football-data lig dosyalarından doğrulanan sonuç: 2.
İki kaynak bağlantısıyla elle doğrulanan sonuç: 28.
İlk yarı skoru doğrulanan: 1431/1450 (İY, İY/MS ve yarı seçimleri yalnız bunlarda sonuçlanır).
Çalışma: 471; Nesine erişilemeyen: 1; ESPN günü okunamayan: 0.
Son sonuç turu (2026-12-26T13:14:37+00:00): 87 arandı, 1 eklendi; 86 bitmiş ESPN maçına eşleşmedi, 1 skor teyidi yok, 0 özet erişim hatası.
Son tur saatine göre açık kayıtlar: 108 başlamamış, 28 ilk 90 dakikada, 86 arama penceresinde ama doğrulanmamış, 17 arama penceresinden eski.

## Pazar bazında isabet ve kalibrasyon

İlk kayıtlar kullanılır. Yarı Motoru, Kapanış Motoru’nun skor dağılımını kullanır. Son iki sütun yalnızca her iki tarafta da fiyat veya tahmin bulunan aynı maçları karşılaştırır. Brier ve log-loss için düşük değer daha iyidir. Taban: hep en sık sonucu söyleyen tahminin isabeti; nadir pazarlarda (5.5/6.5 Üst gibi) isabet bu tabandan ibaret olabilir. Beceri: dönemin gerçek frekanslarını sabit tahmin etmeye göre Brier beceri skoru (0 = tabandan iyi değil, pozitif = daha iyi).

| Motor | Pazar | Maç | İsabet | Taban | Beceri | Brier | Log-loss | Ortak maç | Ortak log-loss (motor / piyasa) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Kapanış | MS (1X2) | 1450 | %53.9 ±2.6 | %43.7 | +0.129 | 0.565 | 0.951 | 1437 | 0.950 / 0.944 |
| Kapanış | 1.5 Alt/Üst | 1079 | %77.5 ±2.5 | %77.5 | +0.026 | 0.340 | 0.521 | - | - |
| Kapanış | 2.5 Alt/Üst | 1079 | %59.9 ±2.9 | %53.4 | +0.049 | 0.473 | 0.665 | 990 | 0.665 / 0.665 |
| Kapanış | 3.5 Alt/Üst | 1079 | %66.7 ±2.8 | %65.5 | +0.053 | 0.428 | 0.618 | - | - |
| Kapanış | KG | 1079 | %56.6 ±3.0 | %55.1 | +0.018 | 0.486 | 0.679 | - | - |
| Kapanış | Ev 1.5 Üst | 1079 | %64.2 ±2.9 | %56.1 | +0.102 | 0.442 | 0.633 | - | - |
| Kapanış | Dep 1.5 Üst | 1079 | %67.9 ±2.8 | %63.2 | +0.101 | 0.418 | 0.606 | - | - |
| Yarı | İY (1X2) | 1431 | %47.2 ±2.6 | %38.1 | +0.075 | 0.611 | 1.010 | - | - |
| Yarı | 2Y (1X2) | 1219 | %46.7 ±2.8 | %38.6 | +0.070 | 0.616 | 1.023 | - | - |
| Yarı | İY/MS | 1431 | %34.7 ±2.5 | %26.3 | +0.063 | 0.784 | 1.832 | - | - |
| Yarı | İY 1.5 Üst | 1062 | %64.8 ±2.9 | %64.5 | +0.021 | 0.448 | 0.640 | - | - |
| Yarı | 2Y 1.5 Üst | 1062 | %56.7 ±3.0 | %52.9 | +0.019 | 0.489 | 0.682 | - | - |
| Yarı | İki Yarıda KG | 1062 | %94.1 ±1.4 | %94.1 | +0.006 | 0.111 | 0.222 | - | - |
| Yarı | 5.5 Alt/Üst | 995 | %92.5 ±1.6 | %92.5 | +0.048 | 0.133 | 0.246 | - | - |
| Yarı | 6.5 Alt/Üst | 995 | %97.3 ±1.0 | %97.3 | +0.028 | 0.051 | 0.116 | - | - |
| Yarı | İY 0.5 Üst | 457 | %71.6 ±4.1 | %71.6 | +0.022 | 0.398 | 0.587 | - | - |
| Yarı | İY KG | 457 | %79.4 ±3.7 | %79.4 | +0.010 | 0.324 | 0.503 | - | - |
| Yarı | 2Y KG | 457 | %71.8 ±4.1 | %71.8 | +0.010 | 0.401 | 0.590 | - | - |
| Yarı | İki Yarıda 1.5 Üst | 457 | %81.0 ±3.6 | %81.0 | +0.027 | 0.300 | 0.473 | - | - |
| Yarı | Gol aralığı | 462 | %42.6 ±4.5 | %43.3 | +0.016 | 0.674 | 1.216 | - | - |
| Yarı | İY skoru | 978 | %29.4 ±2.9 | %27.6 | +0.021 | 0.816 | 1.987 | - | - |
| Yarı | 2Y skoru | 978 | %19.9 ±2.5 | %20.8 | +0.008 | 0.871 | 2.270 | - | - |

Kalibrasyon tablolarında gerçekleşenin yanındaki aralık 95% Wilson aralığıdır; tahmin bu aralığın dışındaysa bant "dışında" diye işaretlenir (ortalama sapma düşük olasılık bantlarındaki hatayı gizleyebilir).

### Kalibrasyon: MS (her seçim ayrı) (ortalama sapma %1.1)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 228 | %6.5 | %3.9 (%2.1-7.3) | aralıkta |
| %10-20 | 600 | %16.1 | %14.8 (%12.2-17.9) | aralıkta |
| %20-30 | 1578 | %25.2 | %25.9 (%23.8-28.1) | aralıkta |
| %30-40 | 717 | %34.3 | %33.8 (%30.4-37.3) | aralıkta |
| %40-50 | 467 | %44.7 | %43.7 (%39.3-48.2) | aralıkta |
| %50-60 | 355 | %54.6 | %55.8 (%50.6-60.9) | aralıkta |
| %60-70 | 199 | %64.5 | %64.8 (%58.0-71.1) | aralıkta |
| %70-80 | 123 | %75.1 | %77.2 (%69.1-83.8) | aralıkta |
| %80-90 | 64 | %84.9 | %90.6 (%81.0-95.6) | aralıkta |
| %90-100 | 19 | %92.7 | %89.5 (%68.6-97.1) | aralıkta |

### Kalibrasyon: 2.5 Üst (ortalama sapma %2.4)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %20-30 | 8 | %29.1 | %12.5 (%2.2-47.1) | aralıkta |
| %30-40 | 59 | %36.2 | %37.3 (%26.1-50.0) | aralıkta |
| %40-50 | 233 | %46.0 | %39.5 (%33.4-45.9) | dışında |
| %50-60 | 450 | %54.8 | %53.8 (%49.2-58.3) | aralıkta |
| %60-70 | 241 | %64.3 | %64.7 (%58.5-70.5) | aralıkta |
| %70-80 | 76 | %73.9 | %69.7 (%58.7-78.9) | aralıkta |
| %80-90 | 12 | %82.6 | %83.3 (%55.2-95.3) | aralıkta |

### Kalibrasyon: KG Var (ortalama sapma %0.7)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %20-30 | 1 | %28.1 | %0.0 (%0.0-79.3) | aralıkta |
| %30-40 | 29 | %37.8 | %41.4 (%25.5-59.3) | aralıkta |
| %40-50 | 193 | %46.3 | %47.2 (%40.2-54.2) | aralıkta |
| %50-60 | 617 | %55.2 | %54.6 (%50.7-58.5) | aralıkta |
| %60-70 | 219 | %63.4 | %63.5 (%56.9-69.6) | aralıkta |
| %70-80 | 20 | %72.6 | %75.0 (%53.1-88.8) | aralıkta |

### Kalibrasyon: İY/MS (her seçim ayrı) (ortalama sapma %0.3)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 7324 | %4.4 | %4.3 (%3.9-4.8) | aralıkta |
| %10-20 | 3851 | %14.7 | %14.6 (%13.5-15.7) | aralıkta |
| %20-30 | 945 | %23.8 | %23.5 (%20.9-26.3) | aralıkta |
| %30-40 | 420 | %34.2 | %34.5 (%30.1-39.2) | aralıkta |
| %40-50 | 184 | %44.1 | %46.2 (%39.1-53.4) | aralıkta |
| %50-60 | 92 | %54.0 | %62.0 (%51.7-71.2) | aralıkta |
| %60-70 | 48 | %64.3 | %72.9 (%59.0-83.4) | aralıkta |
| %70-80 | 14 | %74.4 | %64.3 (%38.8-83.7) | aralıkta |
| %80-90 | 1 | %82.2 | %100.0 (%20.7-100.0) | aralıkta |

### Kalibrasyon: İki Yarıda KG Var (ortalama sapma %0.6)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 980 | %5.7 | %5.9 (%4.6-7.6) | aralıkta |
| %10-20 | 82 | %11.9 | %6.1 (%2.6-13.5) | aralıkta |

### Kalibrasyon: 5.5 Üst (ortalama sapma %0.9)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 762 | %5.8 | %5.0 (%3.7-6.8) | aralıkta |
| %10-20 | 204 | %13.3 | %14.2 (%10.1-19.7) | aralıkta |
| %20-30 | 26 | %23.4 | %26.9 (%13.7-46.1) | aralıkta |
| %30-40 | 3 | %32.0 | %33.3 (%6.1-79.2) | aralıkta |

## Seçimler: CLV ve sanal kâr/zarar (sabit 1 birim)

CLV: alınan oran × kapanış adil olasılığı − 1 (pozitif = kapanıştan iyi fiyat alındı). Uzun vadede kârı en iyi öngören ölçü budur; kâr/zarar çok daha gürültülüdür.

| Tür | Seçim | Sonuçlanan | Tutan | Ort. oran | Kâr (birim) | ROI | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 4 | 4 | 1 | 3.54 | -1.95 | −%48.8 ±100.4 | −%26.80 ±5.28 (n 2) |
| Düşük eşikli ayrı liste (EV ≥ -%8; değer değil, beklenen getiri eksi) | 21 | 19 | 4 | 5.45 | -8.67 | −%45.6 ±53.2 | −%20.10 ±5.47 (n 17) |
| Maç başına en olası seçenek (bilgi, oynanmaz) | 1548 | 1383 | 743 | 1.61 | -268.33 | −%19.4 ±4.2 | −%17.66 ±0.29 (n 1424) |
| Motor değerli seçimi (kayıt anındaki eşik) | 4 | 4 | 1 | 3.54 | -1.95 | −%48.8 ±100.4 | −%26.80 ±5.28 (n 2) |
| Anlık Nesine gecikme uyarısı (taze borsa fiyatına göre ≥ %4) | 1 | 1 | 0 | 2.55 | -1.00 | −%100.0 ±0.0 | - (n 0) |
| Yarı Motoru değerli seçimi (İY, İY/MS; kayıt anındaki eşik) | 1 | 1 | 0 | 6.55 | -1.00 | −%100.0 ±0.0 | −%21.20 (n 1) |

### 1,80 dahil, 5,00 hariç seçimler

Aynı seçim farklı türlerde yer alabilir. Satırlar toplanmaz. İsabet ve ROI yalnız sonuçlanan seçimleri, CLV ise sonraki fiyatı bulunan seçimleri kapsar. Az sayıda seçimden kalıcı avantaj çıkarılamaz.

| Tür | Sonuçlanan | İsabet | ROI | CLV sayısı | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 3 | %33.3 | −%31.7 | 1 | −%29.50 |
| Düşük eşikli ayrı liste (EV ≥ -%8; değer değil, beklenen getiri eksi) | 10 | %20.0 | −%29.7 | 12 | −%19.09 |
| Maç başına en olası seçenek (bilgi, oynanmaz) | 177 | %31.6 | −%25.6 | 176 | −%19.56 |
| Motor değerli seçimi (kayıt anındaki eşik) | 3 | %33.3 | −%31.7 | 1 | −%29.50 |
| Anlık Nesine gecikme uyarısı (taze borsa fiyatına göre ≥ %4) | 1 | %0.0 | −%100.0 | 0 | - |

> Sonuçlanan seçim 200'den az olan türlerde ROI tamamen şansa açık; ± aralığı sıfırı içeriyorsa kâr da zarar da kanıt değildir.

## İlk 11 güncellemesi

Geç veya zamanı doğrulanamayan 24 maç ölçüm dışında. Maç öncesi ilk 11 kaydı olan maç: 471; eksik etkisi uygulanan (fiyat ilk 11'den önce alınmış ve düzenli oyuncu eksiği var): 7. Fark: güncel tahminin log-loss'u − ilk tahminin (negatif = güncelleme iyileştirdi). Üreten: `scripts/ilk11_guncelle.py`.

- 415: kadro öncesi olduğu doğrulanmayan fiyat.
- 49: takım geçmişi yetersiz (en az 5 önceki ilk 11 gerekli).

75 dakikalık muhafazakâr sınırı geçmek, fiyatın kadroyu kesin içerdiğini kanıtlamaz.

| Pazar | Maç | Log-loss farkı |
| --- | ---: | ---: |
| MS (1X2) | 7 | -0.0091 ±0.0271 |
| 2.5 Alt/Üst | 2 | +0.0012 ±0.0095 |
| KG | 2 | -0.0030 ±0.0001 |
| İY (1X2) | 7 | -0.0125 ±0.0196 |

### Erken fiyatla kadro deneyi

217 maç önü eşleştirme; 209 doğrulanmış sonuç. Aynı erken fiyatla kadrolu/kadrosuz tahmin; en güncel tahminle kıyas değildir. Yalnız yeni zaman damgalı kayıtlar. Ana tahmin ve seçimler değiştirilmez.

| Pazar | Maç | Log-loss farkı |
| --- | ---: | ---: |
| MS (1X2) | 209 | +0.0020 ±0.0034 |
| 2.5 Alt/Üst | 208 | +0.0001 ±0.0036 |
| KG | 208 | -0.0019 ±0.0022 |
| 2.5 Üst + KG Var | 24 | -0.0047 ±0.0079 |
| İY (1X2) | 209 | +0.0011 ±0.0028 |

Birleşik pazar yalnız ilk 11 öncesi gol fiyatı ve iki kayıtlı ortak olasılık varsa ölçülür. Eski kayıtlar tekil olasılıkların çarpımıyla tamamlanmaz.

### Düzenli kalecisi eksik takımların maçları

Aynı maçta başka eksikler de olabilir. Fark tüm kadro güncellemesini ölçer. Küçük örneklemlerden kaleci etkisi çıkarılamaz.

| Kayıt | Pazar | Maç | Log-loss farkı |
|---|---|---:|---:|
| Erken fiyat | 2.5 Alt/Üst | 48 | -0.0030 |
| Erken fiyat | KG | 48 | -0.0060 |
| Erken fiyat | 2.5 Üst + KG Var | 3 | -0.0181 |
