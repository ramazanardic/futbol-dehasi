# İleriye dönük kayıt: tüm dönem

Maçlar başlamadan önce kaydedilen tahminlerin gerçek sonuçlarla karşılaştırması. Kaynak: `data/ileri_kayit/`, üreten: `scripts/ileri_kayit.py` (`ileri-kayit` iş akışı). Haftalık dosyalar: `haftalik/`. Aynı anda kaydedilen oran kıyası: [PIYASA.md](PIYASA.md). [Günlük ilk 1, 3, 5 ve 10](GUNLUK_SIRALAMA.md). Pazar pazar kör test: [KOR_PAZAR.md](KOR_PAZAR.md). Yarı pazarlarında Nesine oranının kapanışa göre değeri: [YARI_KAPANIS.md](YARI_KAPANIS.md).

**Maç önü veri kanıtı:** ESPN ilk 11 433 maç (mevki bilgisi kullanılabilir 350 maç); Premier League FPL durum bilgisi 18 maç. Ham gözlemler `mac_onu.jsonl` dosyalarında; tahmin başarısı sayımına dahil değil.

Pro Motoru maç öncesi 1X2 kaydı: 273. Aynı karar penceresinde sonuçlanan ortak maç: 162. Ortak maçlarda log-loss (Pro / Kapanış): 0.9553 / 0.9490. Eşli fark: örneklem küçük (en az 500 eşli maç gerekir): üstünlük iddiası yok.

**Pro ek lig deneyi:** 4 zaman damgalı kayıt (ARG: 1, USA: 3). Yalnız önceki skorlar; ana performansa ve seçimlere dahil değildir. Ham kayıt: `pro_golge.jsonl`.

[Günlük karneler](gunluk/) · [Haftalık karneler](haftalik/) · [Aylık karneler](aylik/) · [Motor ve oran paneli](PANEL.md)

Kayıtlı maç: 1414, sonucu doğrulanan: 1135, sonuç bekleyen ya da doğrulanamayan: 279. Seçim: 1264.
LiveScore üzerinden doğrulanan sonuç: 491.
Nesine sonuç akışından (ev bilgisayarı, maç koduyla) doğrulanan sonuç: 37.
İki kaynak bağlantısıyla elle doğrulanan sonuç: 28.
İlk yarı skoru doğrulanan: 1121/1135 (İY, İY/MS ve yarı seçimleri yalnız bunlarda sonuçlanır).
Çalışma: 325; Nesine erişilemeyen: 1; ESPN günü okunamayan: 0.
Son sonuç turu (2026-12-21T21:12:09+00:00): 278 arandı, 7 eklendi; 270 bitmiş ESPN maçına eşleşmedi, 7 skor teyidi yok, 0 özet erişim hatası.
Son tur saatine göre açık kayıtlar: 5 başlamamış, 3 ilk 90 dakikada, 271 arama penceresinde ama doğrulanmamış, 0 arama penceresinden eski.

## Pazar bazında isabet ve kalibrasyon

İlk kayıtlar kullanılır. Yarı Motoru, Kapanış Motoru’nun skor dağılımını kullanır. Son iki sütun yalnızca her iki tarafta da fiyat veya tahmin bulunan aynı maçları karşılaştırır. Brier ve log-loss için düşük değer daha iyidir. Taban: hep en sık sonucu söyleyen tahminin isabeti; nadir pazarlarda (5.5/6.5 Üst gibi) isabet bu tabandan ibaret olabilir. Beceri: dönemin gerçek frekanslarını sabit tahmin etmeye göre Brier beceri skoru (0 = tabandan iyi değil, pozitif = daha iyi).

| Motor | Pazar | Maç | İsabet | Taban | Beceri | Brier | Log-loss | Ortak maç | Ortak log-loss (motor / piyasa) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Kapanış | MS (1X2) | 1135 | %54.5 ±2.9 | %43.3 | +0.137 | 0.561 | 0.944 | 1121 | 0.943 / 0.937 |
| Kapanış | 1.5 Alt/Üst | 887 | %77.7 ±2.7 | %77.7 | +0.021 | 0.340 | 0.522 | - | - |
| Kapanış | 2.5 Alt/Üst | 887 | %59.8 ±3.2 | %53.7 | +0.048 | 0.473 | 0.666 | 797 | 0.665 / 0.666 |
| Kapanış | 3.5 Alt/Üst | 887 | %66.2 ±3.1 | %65.2 | +0.044 | 0.434 | 0.625 | - | - |
| Kapanış | KG | 887 | %57.3 ±3.3 | %55.7 | +0.017 | 0.485 | 0.678 | - | - |
| Kapanış | Ev 1.5 Üst | 887 | %65.2 ±3.1 | %56.4 | +0.112 | 0.437 | 0.627 | - | - |
| Kapanış | Dep 1.5 Üst | 887 | %67.4 ±3.1 | %63.5 | +0.100 | 0.418 | 0.605 | - | - |
| Yarı | İY (1X2) | 1121 | %46.0 ±2.9 | %37.0 | +0.073 | 0.614 | 1.013 | - | - |
| Yarı | 2Y (1X2) | 909 | %48.2 ±3.2 | %38.6 | +0.077 | 0.612 | 1.017 | - | - |
| Yarı | İY/MS | 1121 | %34.8 ±2.8 | %26.1 | +0.064 | 0.786 | 1.840 | - | - |
| Yarı | İY 1.5 Üst | 875 | %64.1 ±3.2 | %64.2 | +0.014 | 0.453 | 0.645 | - | - |
| Yarı | 2Y 1.5 Üst | 875 | %56.3 ±3.3 | %53.1 | +0.015 | 0.491 | 0.684 | - | - |
| Yarı | İki Yarıda KG | 875 | %94.1 ±1.6 | %94.1 | +0.003 | 0.111 | 0.223 | - | - |
| Yarı | 5.5 Alt/Üst | 803 | %92.5 ±1.8 | %92.5 | +0.044 | 0.132 | 0.247 | - | - |
| Yarı | 6.5 Alt/Üst | 803 | %97.4 ±1.1 | %97.4 | +0.025 | 0.050 | 0.112 | - | - |
| Yarı | İY 0.5 Üst | 280 | %75.7 ±5.0 | %75.7 | +0.008 | 0.365 | 0.551 | - | - |
| Yarı | İY KG | 280 | %78.9 ±4.8 | %78.9 | +0.003 | 0.332 | 0.513 | - | - |
| Yarı | 2Y KG | 280 | %69.3 ±5.4 | %69.3 | +0.011 | 0.421 | 0.612 | - | - |
| Yarı | İki Yarıda 1.5 Üst | 280 | %79.6 ±4.7 | %79.6 | +0.000 | 0.324 | 0.504 | - | - |
| Yarı | Gol aralığı | 280 | %41.4 ±5.8 | %42.1 | +0.003 | 0.683 | 1.233 | - | - |
| Yarı | İY skoru | 791 | %28.6 ±3.1 | %26.3 | +0.021 | 0.818 | 1.985 | - | - |
| Yarı | 2Y skoru | 791 | %20.2 ±2.8 | %20.6 | +0.007 | 0.871 | 2.276 | - | - |

Kalibrasyon tablolarında gerçekleşenin yanındaki aralık 95% Wilson aralığıdır; tahmin bu aralığın dışındaysa bant "dışında" diye işaretlenir (ortalama sapma düşük olasılık bantlarındaki hatayı gizleyebilir).

### Kalibrasyon: MS (her seçim ayrı) (ortalama sapma %1.2)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 172 | %6.4 | %2.3 (%0.9-5.8) | dışında |
| %10-20 | 469 | %16.1 | %14.9 (%12.0-18.4) | aralıkta |
| %20-30 | 1249 | %25.2 | %25.7 (%23.4-28.2) | aralıkta |
| %30-40 | 557 | %34.4 | %32.9 (%29.1-36.9) | aralıkta |
| %40-50 | 369 | %44.9 | %45.8 (%40.8-50.9) | aralıkta |
| %50-60 | 274 | %54.7 | %55.8 (%49.9-61.6) | aralıkta |
| %60-70 | 157 | %64.5 | %66.9 (%59.2-73.8) | aralıkta |
| %70-80 | 94 | %74.9 | %76.6 (%67.1-84.0) | aralıkta |
| %80-90 | 49 | %85.1 | %89.8 (%78.2-95.6) | aralıkta |
| %90-100 | 15 | %92.9 | %93.3 (%70.2-98.8) | aralıkta |

### Kalibrasyon: 2.5 Üst (ortalama sapma %2.8)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %20-30 | 6 | %29.1 | %16.7 (%3.0-56.4) | aralıkta |
| %30-40 | 47 | %36.4 | %38.3 (%25.8-52.6) | aralıkta |
| %40-50 | 193 | %46.1 | %39.9 (%33.2-46.9) | aralıkta |
| %50-60 | 363 | %54.7 | %53.2 (%48.0-58.2) | aralıkta |
| %60-70 | 201 | %64.4 | %65.7 (%58.9-71.9) | aralıkta |
| %70-80 | 66 | %73.8 | %69.7 (%57.8-79.4) | aralıkta |
| %80-90 | 11 | %82.6 | %81.8 (%52.3-94.9) | aralıkta |

### Kalibrasyon: KG Var (ortalama sapma %0.5)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %20-30 | 1 | %28.1 | %0.0 (%0.0-79.3) | aralıkta |
| %30-40 | 24 | %37.7 | %41.7 (%24.5-61.2) | aralıkta |
| %40-50 | 153 | %46.3 | %47.1 (%39.3-54.9) | aralıkta |
| %50-60 | 505 | %55.2 | %55.4 (%51.1-59.7) | aralıkta |
| %60-70 | 185 | %63.5 | %63.8 (%56.6-70.4) | aralıkta |
| %70-80 | 19 | %72.7 | %73.7 (%51.2-88.2) | aralıkta |

### Kalibrasyon: İY/MS (her seçim ayrı) (ortalama sapma %0.3)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 5734 | %4.4 | %4.4 (%3.9-5.0) | aralıkta |
| %10-20 | 3027 | %14.7 | %14.3 (%13.1-15.6) | aralıkta |
| %20-30 | 733 | %23.8 | %23.9 (%20.9-27.1) | aralıkta |
| %30-40 | 330 | %34.3 | %35.2 (%30.2-40.4) | aralıkta |
| %40-50 | 147 | %44.1 | %44.9 (%37.1-53.0) | aralıkta |
| %50-60 | 69 | %54.0 | %60.9 (%49.1-71.5) | aralıkta |
| %60-70 | 38 | %64.3 | %73.7 (%58.0-85.0) | aralıkta |
| %70-80 | 10 | %74.6 | %60.0 (%31.3-83.2) | aralıkta |
| %80-90 | 1 | %82.2 | %100.0 (%20.7-100.0) | aralıkta |

### Kalibrasyon: İki Yarıda KG Var (ortalama sapma %0.8)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 800 | %5.7 | %6.0 (%4.6-7.9) | aralıkta |
| %10-20 | 75 | %12.0 | %5.3 (%2.1-12.9) | aralıkta |

### Kalibrasyon: 5.5 Üst (ortalama sapma %1.1)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 605 | %5.8 | %4.8 (%3.4-6.8) | aralıkta |
| %10-20 | 172 | %13.3 | %14.5 (%10.0-20.6) | aralıkta |
| %20-30 | 23 | %23.2 | %21.7 (%9.7-41.9) | aralıkta |
| %30-40 | 3 | %32.0 | %33.3 (%6.1-79.2) | aralıkta |

## Seçimler: CLV ve sanal kâr/zarar (sabit 1 birim)

CLV: alınan oran × kapanış adil olasılığı − 1 (pozitif = kapanıştan iyi fiyat alındı). Uzun vadede kârı en iyi öngören ölçü budur; kâr/zarar çok daha gürültülüdür.

| Tür | Seçim | Sonuçlanan | Tutan | Ort. oran | Kâr (birim) | ROI | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 5 | 5 | 2 | 3.60 | +0.89 | +%17.8 ±151.9 | −%23.40 ±7.33 (n 3) |
| Düşük eşikli ayrı liste (EV ≥ -%8; değer değil, beklenen getiri eksi) | 16 | 11 | 1 | 6.54 | -8.05 | −%73.2 ±52.6 | −%18.89 ±8.09 (n 12) |
| Maç başına en olası seçenek (bilgi, oynanmaz) | 1237 | 1093 | 584 | 1.64 | -208.42 | −%19.1 ±4.8 | −%17.79 ±0.34 (n 1129) |
| Motor değerli seçimi (kayıt anındaki eşik) | 4 | 4 | 1 | 3.54 | -1.95 | −%48.8 ±100.4 | −%26.80 ±5.28 (n 2) |
| Anlık Nesine gecikme uyarısı (taze borsa fiyatına göre ≥ %4) | 1 | 1 | 0 | 2.55 | -1.00 | −%100.0 ±0.0 | - (n 0) |
| Yarı Motoru değerli seçimi (İY, İY/MS; kayıt anındaki eşik) | 1 | 1 | 0 | 6.55 | -1.00 | −%100.0 ±0.0 | −%21.20 (n 1) |

### 1,80 dahil, 5,00 hariç seçimler

Aynı seçim farklı türlerde yer alabilir. Satırlar toplanmaz. İsabet ve ROI yalnız sonuçlanan seçimleri, CLV ise sonraki fiyatı bulunan seçimleri kapsar. Az sayıda seçimden kalıcı avantaj çıkarılamaz.

| Tür | Sonuçlanan | İsabet | ROI | CLV sayısı | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 4 | %50.0 | +%47.2 | 2 | −%23.05 |
| Düşük eşikli ayrı liste (EV ≥ -%8; değer değil, beklenen getiri eksi) | 6 | %16.7 | −%50.8 | 8 | −%17.62 |
| Maç başına en olası seçenek (bilgi, oynanmaz) | 139 | %30.2 | −%26.0 | 143 | −%19.98 |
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

208 maç önü eşleştirme; 198 doğrulanmış sonuç. Aynı erken fiyatla kadrolu/kadrosuz tahmin; en güncel tahminle kıyas değildir. Yalnız yeni zaman damgalı kayıtlar. Ana tahmin ve seçimler değiştirilmez.

| Pazar | Maç | Log-loss farkı |
| --- | ---: | ---: |
| MS (1X2) | 198 | +0.0023 ±0.0035 |
| 2.5 Alt/Üst | 197 | +0.0004 ±0.0037 |
| KG | 197 | -0.0017 ±0.0022 |
| 2.5 Üst + KG Var | 13 | -0.0024 ±0.0092 |
| İY (1X2) | 198 | +0.0014 ±0.0029 |

Birleşik pazar yalnız ilk 11 öncesi gol fiyatı ve iki kayıtlı ortak olasılık varsa ölçülür. Eski kayıtlar tekil olasılıkların çarpımıyla tamamlanmaz.

### Düzenli kalecisi eksik takımların maçları

Aynı maçta başka eksikler de olabilir. Fark tüm kadro güncellemesini ölçer. Küçük örneklemlerden kaleci etkisi çıkarılamaz.

| Kayıt | Pazar | Maç | Log-loss farkı |
|---|---|---:|---:|
| Erken fiyat | 2.5 Alt/Üst | 47 | -0.0018 |
| Erken fiyat | KG | 47 | -0.0052 |
| Erken fiyat | 2.5 Üst + KG Var | 2 | +0.0070 |
