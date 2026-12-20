# İleriye dönük kayıt: tüm dönem

Maçlar başlamadan önce kaydedilen tahminlerin gerçek sonuçlarla karşılaştırması. Kaynak: `data/ileri_kayit/`, üreten: `scripts/ileri_kayit.py` (`ileri-kayit` iş akışı). Haftalık dosyalar: `haftalik/`. Aynı anda kaydedilen oran kıyası: [PIYASA.md](PIYASA.md). [Günlük ilk 1, 3, 5 ve 10](GUNLUK_SIRALAMA.md). Pazar pazar kör test: [KOR_PAZAR.md](KOR_PAZAR.md). Yarı pazarlarında Nesine oranının kapanışa göre değeri: [YARI_KAPANIS.md](YARI_KAPANIS.md).

**Maç önü veri kanıtı:** ESPN ilk 11 422 maç (mevki bilgisi kullanılabilir 341 maç); Premier League FPL durum bilgisi 17 maç. Ham gözlemler `mac_onu.jsonl` dosyalarında; tahmin başarısı sayımına dahil değil.

Pro Motoru maç öncesi 1X2 kaydı: 267. Aynı karar penceresinde sonuçlanan ortak maç: 157. Ortak maçlarda log-loss (Pro / Kapanış): 0.9556 / 0.9470. Eşli fark: örneklem küçük (en az 500 eşli maç gerekir): üstünlük iddiası yok.

**Pro ek lig deneyi:** 4 zaman damgalı kayıt (ARG: 1, USA: 3). Yalnız önceki skorlar; ana performansa ve seçimlere dahil değildir. Ham kayıt: `pro_golge.jsonl`.

[Günlük karneler](gunluk/) · [Haftalık karneler](haftalik/) · [Aylık karneler](aylik/) · [Motor ve oran paneli](PANEL.md)

Kayıtlı maç: 1359, sonucu doğrulanan: 1104, sonuç bekleyen ya da doğrulanamayan: 255. Seçim: 1210.
LiveScore üzerinden doğrulanan sonuç: 476.
Nesine sonuç akışından (ev bilgisayarı, maç koduyla) doğrulanan sonuç: 37.
İki kaynak bağlantısıyla elle doğrulanan sonuç: 28.
İlk yarı skoru doğrulanan: 1090/1104 (İY, İY/MS ve yarı seçimleri yalnız bunlarda sonuçlanır).
Çalışma: 292; Nesine erişilemeyen: 1; ESPN günü okunamayan: 0.
Son sonuç turu (2026-12-20T20:24:41+00:00): 241 arandı, 3 eklendi; 233 bitmiş ESPN maçına eşleşmedi, 5 skor teyidi yok, 0 özet erişim hatası.
Son tur saatine göre açık kayıtlar: 3 başlamamış, 14 ilk 90 dakikada, 238 arama penceresinde ama doğrulanmamış, 0 arama penceresinden eski.

## Pazar bazında isabet ve kalibrasyon

İlk kayıtlar kullanılır. Yarı Motoru, Kapanış Motoru’nun skor dağılımını kullanır. Son iki sütun yalnızca her iki tarafta da fiyat veya tahmin bulunan aynı maçları karşılaştırır. Brier ve log-loss için düşük değer daha iyidir. Taban: hep en sık sonucu söyleyen tahminin isabeti; nadir pazarlarda (5.5/6.5 Üst gibi) isabet bu tabandan ibaret olabilir. Beceri: dönemin gerçek frekanslarını sabit tahmin etmeye göre Brier beceri skoru (0 = tabandan iyi değil, pozitif = daha iyi).

| Motor | Pazar | Maç | İsabet | Taban | Beceri | Brier | Log-loss | Ortak maç | Ortak log-loss (motor / piyasa) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Kapanış | MS (1X2) | 1104 | %54.7 ±2.9 | %43.6 | +0.134 | 0.562 | 0.946 | 1090 | 0.945 / 0.940 |
| Kapanış | 1.5 Alt/Üst | 869 | %77.9 ±2.8 | %77.9 | +0.025 | 0.336 | 0.517 | - | - |
| Kapanış | 2.5 Alt/Üst | 869 | %59.7 ±3.3 | %53.9 | +0.049 | 0.473 | 0.665 | 779 | 0.665 / 0.666 |
| Kapanış | 3.5 Alt/Üst | 869 | %66.4 ±3.1 | %65.2 | +0.044 | 0.434 | 0.624 | - | - |
| Kapanış | KG | 869 | %57.2 ±3.3 | %55.9 | +0.016 | 0.485 | 0.678 | - | - |
| Kapanış | Ev 1.5 Üst | 869 | %65.5 ±3.2 | %56.3 | +0.120 | 0.433 | 0.623 | - | - |
| Kapanış | Dep 1.5 Üst | 869 | %67.3 ±3.1 | %63.5 | +0.094 | 0.420 | 0.608 | - | - |
| Yarı | İY (1X2) | 1090 | %45.7 ±3.0 | %37.2 | +0.069 | 0.616 | 1.017 | - | - |
| Yarı | 2Y (1X2) | 878 | %48.4 ±3.3 | %38.8 | +0.079 | 0.610 | 1.014 | - | - |
| Yarı | İY/MS | 1090 | %34.8 ±2.8 | %26.3 | +0.061 | 0.787 | 1.840 | - | - |
| Yarı | İY 1.5 Üst | 857 | %64.1 ±3.2 | %64.2 | +0.014 | 0.453 | 0.645 | - | - |
| Yarı | 2Y 1.5 Üst | 857 | %56.5 ±3.3 | %53.1 | +0.018 | 0.489 | 0.682 | - | - |
| Yarı | İki Yarıda KG | 857 | %94.2 ±1.6 | %94.2 | +0.003 | 0.110 | 0.221 | - | - |
| Yarı | 5.5 Alt/Üst | 785 | %92.7 ±1.8 | %92.7 | +0.044 | 0.129 | 0.242 | - | - |
| Yarı | 6.5 Alt/Üst | 785 | %97.6 ±1.1 | %97.6 | +0.021 | 0.046 | 0.107 | - | - |
| Yarı | İY 0.5 Üst | 262 | %76.0 ±5.2 | %76.0 | +0.005 | 0.363 | 0.549 | - | - |
| Yarı | İY KG | 262 | %79.4 ±4.9 | %79.4 | -0.002 | 0.328 | 0.509 | - | - |
| Yarı | 2Y KG | 262 | %68.7 ±5.6 | %68.7 | +0.009 | 0.426 | 0.617 | - | - |
| Yarı | İki Yarıda 1.5 Üst | 262 | %79.4 ±4.9 | %79.4 | -0.001 | 0.328 | 0.508 | - | - |
| Yarı | Gol aralığı | 262 | %42.4 ±6.0 | %43.1 | +0.003 | 0.675 | 1.216 | - | - |
| Yarı | İY skoru | 773 | %28.3 ±3.2 | %26.3 | +0.020 | 0.819 | 1.985 | - | - |
| Yarı | 2Y skoru | 773 | %20.3 ±2.8 | %20.6 | +0.008 | 0.871 | 2.276 | - | - |

Kalibrasyon tablolarında gerçekleşenin yanındaki aralık 95% Wilson aralığıdır; tahmin bu aralığın dışındaysa bant "dışında" diye işaretlenir (ortalama sapma düşük olasılık bantlarındaki hatayı gizleyebilir).

### Kalibrasyon: MS (her seçim ayrı) (ortalama sapma %1.1)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 160 | %6.5 | %2.5 (%1.0-6.3) | dışında |
| %10-20 | 453 | %16.1 | %15.0 (%12.0-18.6) | aralıkta |
| %20-30 | 1222 | %25.2 | %25.4 (%23.0-27.9) | aralıkta |
| %30-40 | 545 | %34.4 | %33.0 (%29.2-37.1) | aralıkta |
| %40-50 | 365 | %44.9 | %46.0 (%41.0-51.2) | aralıkta |
| %50-60 | 265 | %54.7 | %56.6 (%50.6-62.4) | aralıkta |
| %60-70 | 152 | %64.4 | %67.1 (%59.3-74.1) | aralıkta |
| %70-80 | 91 | %74.8 | %75.8 (%66.1-83.5) | aralıkta |
| %80-90 | 46 | %85.0 | %89.1 (%77.0-95.3) | aralıkta |
| %90-100 | 13 | %92.9 | %92.3 (%66.7-98.6) | aralıkta |

### Kalibrasyon: 2.5 Üst (ortalama sapma %2.8)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %20-30 | 6 | %29.1 | %16.7 (%3.0-56.4) | aralıkta |
| %30-40 | 47 | %36.4 | %38.3 (%25.8-52.6) | aralıkta |
| %40-50 | 190 | %46.1 | %40.5 (%33.8-47.6) | aralıkta |
| %50-60 | 356 | %54.7 | %53.4 (%48.2-58.5) | aralıkta |
| %60-70 | 197 | %64.4 | %66.0 (%59.1-72.2) | aralıkta |
| %70-80 | 63 | %73.9 | %68.3 (%56.0-78.4) | aralıkta |
| %80-90 | 10 | %82.7 | %90.0 (%59.6-98.2) | aralıkta |

### Kalibrasyon: KG Var (ortalama sapma %0.7)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %20-30 | 1 | %28.1 | %0.0 (%0.0-79.3) | aralıkta |
| %30-40 | 23 | %37.6 | %43.5 (%25.6-63.2) | aralıkta |
| %40-50 | 147 | %46.3 | %47.6 (%39.7-55.7) | aralıkta |
| %50-60 | 498 | %55.2 | %55.4 (%51.0-59.7) | aralıkta |
| %60-70 | 181 | %63.4 | %64.1 (%56.9-70.7) | aralıkta |
| %70-80 | 19 | %72.7 | %73.7 (%51.2-88.2) | aralıkta |

### Kalibrasyon: İY/MS (her seçim ayrı) (ortalama sapma %0.3)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 5566 | %4.4 | %4.4 (%3.9-5.0) | aralıkta |
| %10-20 | 2955 | %14.7 | %14.3 (%13.1-15.7) | aralıkta |
| %20-30 | 717 | %23.9 | %24.1 (%21.1-27.4) | aralıkta |
| %30-40 | 319 | %34.3 | %35.1 (%30.1-40.5) | aralıkta |
| %40-50 | 142 | %44.0 | %45.8 (%37.8-54.0) | aralıkta |
| %50-60 | 66 | %54.0 | %59.1 (%47.0-70.1) | aralıkta |
| %60-70 | 35 | %64.2 | %74.3 (%57.9-85.8) | aralıkta |
| %70-80 | 9 | %74.0 | %55.6 (%26.7-81.1) | aralıkta |
| %80-90 | 1 | %82.2 | %100.0 (%20.7-100.0) | aralıkta |

### Kalibrasyon: İki Yarıda KG Var (ortalama sapma %0.7)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 784 | %5.7 | %5.9 (%4.4-7.7) | aralıkta |
| %10-20 | 73 | %12.0 | %5.5 (%2.2-13.3) | aralıkta |

### Kalibrasyon: 5.5 Üst (ortalama sapma %1.0)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 595 | %5.8 | %4.7 (%3.3-6.7) | aralıkta |
| %10-20 | 165 | %13.3 | %13.9 (%9.5-20.0) | aralıkta |
| %20-30 | 22 | %23.0 | %22.7 (%10.1-43.4) | aralıkta |
| %30-40 | 3 | %32.0 | %33.3 (%6.1-79.2) | aralıkta |

## Seçimler: CLV ve sanal kâr/zarar (sabit 1 birim)

CLV: alınan oran × kapanış adil olasılığı − 1 (pozitif = kapanıştan iyi fiyat alındı). Uzun vadede kârı en iyi öngören ölçü budur; kâr/zarar çok daha gürültülüdür.

| Tür | Seçim | Sonuçlanan | Tutan | Ort. oran | Kâr (birim) | ROI | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 4 | 4 | 1 | 3.54 | -1.95 | −%48.8 ±100.4 | −%26.80 ±5.28 (n 2) |
| Düşük eşikli ayrı liste (EV ≥ -%8; değer değil, beklenen getiri eksi) | 12 | 11 | 1 | 6.54 | -8.05 | −%73.2 ±52.6 | −%24.53 ±9.77 (n 8) |
| Maç başına en olası seçenek (bilgi, oynanmaz) | 1188 | 1065 | 567 | 1.65 | -203.03 | −%19.1 ±4.9 | −%17.85 ±0.34 (n 1085) |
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

Geç veya zamanı doğrulanamayan 24 maç ölçüm dışında. Maç öncesi ilk 11 kaydı olan maç: 445; eksik etkisi uygulanan (fiyat ilk 11'den önce alınmış ve düzenli oyuncu eksiği var): 7. Fark: güncel tahminin log-loss'u − ilk tahminin (negatif = güncelleme iyileştirdi). Üreten: `scripts/ilk11_guncelle.py`.

- 392: kadro öncesi olduğu doğrulanmayan fiyat.
- 46: takım geçmişi yetersiz (en az 5 önceki ilk 11 gerekli).

75 dakikalık muhafazakâr sınırı geçmek, fiyatın kadroyu kesin içerdiğini kanıtlamaz.

| Pazar | Maç | Log-loss farkı |
| --- | ---: | ---: |
| MS (1X2) | 7 | -0.0091 ±0.0271 |
| 2.5 Alt/Üst | 2 | +0.0012 ±0.0095 |
| KG | 2 | -0.0030 ±0.0001 |
| İY (1X2) | 7 | -0.0125 ±0.0196 |

### Erken fiyatla kadro deneyi

197 maç önü eşleştirme; 188 doğrulanmış sonuç. Aynı erken fiyatla kadrolu/kadrosuz tahmin; en güncel tahminle kıyas değildir. Yalnız yeni zaman damgalı kayıtlar. Ana tahmin ve seçimler değiştirilmez.

| Pazar | Maç | Log-loss farkı |
| --- | ---: | ---: |
| MS (1X2) | 188 | +0.0022 ±0.0037 |
| 2.5 Alt/Üst | 187 | +0.0011 ±0.0038 |
| KG | 187 | -0.0016 ±0.0023 |
| 2.5 Üst + KG Var | 3 | -0.0051 ±0.0351 |
| İY (1X2) | 188 | +0.0017 ±0.0030 |

Birleşik pazar yalnız ilk 11 öncesi gol fiyatı ve iki kayıtlı ortak olasılık varsa ölçülür. Eski kayıtlar tekil olasılıkların çarpımıyla tamamlanmaz.

### Düzenli kalecisi eksik takımların maçları

Aynı maçta başka eksikler de olabilir. Fark tüm kadro güncellemesini ölçer. Küçük örneklemlerden kaleci etkisi çıkarılamaz.

| Kayıt | Pazar | Maç | Log-loss farkı |
|---|---|---:|---:|
| Erken fiyat | 2.5 Alt/Üst | 46 | -0.0017 |
| Erken fiyat | KG | 46 | -0.0051 |
| Erken fiyat | 2.5 Üst + KG Var | 1 | +0.0281 |
