# İleriye dönük kayıt: tüm dönem

Maçlar başlamadan önce kaydedilen tahminlerin gerçek sonuçlarla karşılaştırması. Kaynak: `data/ileri_kayit/`, üreten: `scripts/ileri_kayit.py` (`ileri-kayit` iş akışı). Haftalık dosyalar: `haftalik/`. Aynı anda kaydedilen oran kıyası: [PIYASA.md](PIYASA.md). [Günlük ilk 1, 3, 5 ve 10](GUNLUK_SIRALAMA.md). Pazar pazar kör test: [KOR_PAZAR.md](KOR_PAZAR.md). Yarı pazarlarında Nesine oranının kapanışa göre değeri: [YARI_KAPANIS.md](YARI_KAPANIS.md).

**Maç önü veri kanıtı:** ESPN ilk 11 443 maç (mevki bilgisi kullanılabilir 357 maç); Premier League FPL durum bilgisi 18 maç. Ham gözlemler `mac_onu.jsonl` dosyalarında; tahmin başarısı sayımına dahil değil.

Pro Motoru maç öncesi 1X2 kaydı: 281. Aynı karar penceresinde sonuçlanan ortak maç: 170. Ortak maçlarda log-loss (Pro / Kapanış): 0.9541 / 0.9455. Eşli fark: örneklem küçük (en az 500 eşli maç gerekir): üstünlük iddiası yok.

**Pro ek lig deneyi:** 4 zaman damgalı kayıt (ARG: 1, USA: 3). Yalnız önceki skorlar; ana performansa ve seçimlere dahil değildir. Ham kayıt: `pro_golge.jsonl`.

[Günlük karneler](gunluk/) · [Haftalık karneler](haftalik/) · [Aylık karneler](aylik/) · [Motor ve oran paneli](PANEL.md)

Kayıtlı maç: 1484, sonucu doğrulanan: 1316, sonuç bekleyen ya da doğrulanamayan: 168. Seçim: 1362.
LiveScore üzerinden doğrulanan sonuç: 659.
Nesine sonuç akışından (ev bilgisayarı, maç koduyla) doğrulanan sonuç: 37.
İki kaynak bağlantısıyla elle doğrulanan sonuç: 28.
İlk yarı skoru doğrulanan: 1301/1316 (İY, İY/MS ve yarı seçimleri yalnız bunlarda sonuçlanır).
Çalışma: 383; Nesine erişilemeyen: 1; ESPN günü okunamayan: 0.
Son sonuç turu (2026-12-23T17:17:14+00:00): 139 arandı, 2 eklendi; 137 bitmiş ESPN maçına eşleşmedi, 2 skor teyidi yok, 0 özet erişim hatası.
Son tur saatine göre açık kayıtlar: 21 başlamamış, 7 ilk 90 dakikada, 137 arama penceresinde ama doğrulanmamış, 3 arama penceresinden eski.

## Pazar bazında isabet ve kalibrasyon

İlk kayıtlar kullanılır. Yarı Motoru, Kapanış Motoru’nun skor dağılımını kullanır. Son iki sütun yalnızca her iki tarafta da fiyat veya tahmin bulunan aynı maçları karşılaştırır. Brier ve log-loss için düşük değer daha iyidir. Taban: hep en sık sonucu söyleyen tahminin isabeti; nadir pazarlarda (5.5/6.5 Üst gibi) isabet bu tabandan ibaret olabilir. Beceri: dönemin gerçek frekanslarını sabit tahmin etmeye göre Brier beceri skoru (0 = tabandan iyi değil, pozitif = daha iyi).

| Motor | Pazar | Maç | İsabet | Taban | Beceri | Brier | Log-loss | Ortak maç | Ortak log-loss (motor / piyasa) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Kapanış | MS (1X2) | 1316 | %54.1 ±2.7 | %43.6 | +0.131 | 0.564 | 0.949 | 1303 | 0.948 / 0.941 |
| Kapanış | 1.5 Alt/Üst | 1017 | %77.8 ±2.6 | %77.8 | +0.022 | 0.338 | 0.520 | - | - |
| Kapanış | 2.5 Alt/Üst | 1017 | %59.1 ±3.0 | %53.3 | +0.044 | 0.476 | 0.668 | 928 | 0.668 / 0.669 |
| Kapanış | 3.5 Alt/Üst | 1017 | %66.8 ±2.9 | %65.7 | +0.049 | 0.429 | 0.619 | - | - |
| Kapanış | KG | 1017 | %56.8 ±3.0 | %55.7 | +0.014 | 0.487 | 0.680 | - | - |
| Kapanış | Ev 1.5 Üst | 1017 | %64.0 ±2.9 | %56.3 | +0.102 | 0.442 | 0.632 | - | - |
| Kapanış | Dep 1.5 Üst | 1017 | %67.8 ±2.9 | %63.2 | +0.100 | 0.418 | 0.606 | - | - |
| Yarı | İY (1X2) | 1301 | %46.5 ±2.7 | %37.7 | +0.071 | 0.615 | 1.016 | - | - |
| Yarı | 2Y (1X2) | 1089 | %47.6 ±3.0 | %38.5 | +0.071 | 0.616 | 1.022 | - | - |
| Yarı | İY/MS | 1301 | %34.3 ±2.6 | %26.1 | +0.062 | 0.786 | 1.838 | - | - |
| Yarı | İY 1.5 Üst | 1004 | %64.9 ±3.0 | %64.8 | +0.018 | 0.448 | 0.640 | - | - |
| Yarı | 2Y 1.5 Üst | 1004 | %56.3 ±3.1 | %52.5 | +0.015 | 0.491 | 0.684 | - | - |
| Yarı | İki Yarıda KG | 1004 | %94.1 ±1.5 | %94.1 | +0.002 | 0.110 | 0.223 | - | - |
| Yarı | 5.5 Alt/Üst | 933 | %92.3 ±1.7 | %92.3 | +0.042 | 0.136 | 0.253 | - | - |
| Yarı | 6.5 Alt/Üst | 933 | %97.1 ±1.1 | %97.1 | +0.019 | 0.055 | 0.124 | - | - |
| Yarı | İY 0.5 Üst | 398 | %71.6 ±4.4 | %71.6 | +0.016 | 0.400 | 0.589 | - | - |
| Yarı | İY KG | 398 | %80.2 ±3.9 | %80.2 | +0.007 | 0.316 | 0.494 | - | - |
| Yarı | 2Y KG | 398 | %69.8 ±4.5 | %69.8 | +0.001 | 0.421 | 0.612 | - | - |
| Yarı | İki Yarıda 1.5 Üst | 398 | %81.4 ±3.8 | %81.4 | +0.015 | 0.298 | 0.472 | - | - |
| Yarı | Gol aralığı | 399 | %43.9 ±4.9 | %44.6 | +0.011 | 0.672 | 1.219 | - | - |
| Yarı | İY skoru | 920 | %29.3 ±2.9 | %27.5 | +0.020 | 0.815 | 1.978 | - | - |
| Yarı | 2Y skoru | 920 | %19.8 ±2.6 | %20.1 | +0.008 | 0.873 | 2.286 | - | - |

Kalibrasyon tablolarında gerçekleşenin yanındaki aralık 95% Wilson aralığıdır; tahmin bu aralığın dışındaysa bant "dışında" diye işaretlenir (ortalama sapma düşük olasılık bantlarındaki hatayı gizleyebilir).

### Kalibrasyon: MS (her seçim ayrı) (ortalama sapma %1.0)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 204 | %6.5 | %3.4 (%1.7-6.9) | aralıkta |
| %10-20 | 545 | %16.1 | %14.7 (%12.0-17.9) | aralıkta |
| %20-30 | 1439 | %25.2 | %25.9 (%23.7-28.2) | aralıkta |
| %30-40 | 650 | %34.4 | %33.5 (%30.0-37.3) | aralıkta |
| %40-50 | 429 | %44.8 | %44.8 (%40.1-49.5) | aralıkta |
| %50-60 | 319 | %54.6 | %54.9 (%49.4-60.2) | aralıkta |
| %60-70 | 174 | %64.6 | %67.2 (%60.0-73.8) | aralıkta |
| %70-80 | 115 | %75.1 | %76.5 (%68.0-83.3) | aralıkta |
| %80-90 | 56 | %85.0 | %91.1 (%80.7-96.1) | aralıkta |
| %90-100 | 17 | %92.7 | %88.2 (%65.7-96.7) | aralıkta |

### Kalibrasyon: 2.5 Üst (ortalama sapma %2.5)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %20-30 | 7 | %29.1 | %14.3 (%2.6-51.3) | aralıkta |
| %30-40 | 52 | %36.2 | %38.5 (%26.5-52.0) | aralıkta |
| %40-50 | 218 | %46.1 | %40.4 (%34.1-47.0) | aralıkta |
| %50-60 | 427 | %54.7 | %52.9 (%48.2-57.6) | aralıkta |
| %60-70 | 230 | %64.3 | %64.3 (%58.0-70.3) | aralıkta |
| %70-80 | 72 | %73.9 | %69.4 (%58.0-78.9) | aralıkta |
| %80-90 | 11 | %82.6 | %81.8 (%52.3-94.9) | aralıkta |

### Kalibrasyon: KG Var (ortalama sapma %0.8)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %20-30 | 1 | %28.1 | %0.0 (%0.0-79.3) | aralıkta |
| %30-40 | 26 | %37.6 | %42.3 (%25.5-61.1) | aralıkta |
| %40-50 | 177 | %46.3 | %48.0 (%40.8-55.3) | aralıkta |
| %50-60 | 586 | %55.2 | %55.5 (%51.4-59.4) | aralıkta |
| %60-70 | 207 | %63.4 | %62.8 (%56.0-69.1) | aralıkta |
| %70-80 | 20 | %72.6 | %75.0 (%53.1-88.8) | aralıkta |

### Kalibrasyon: İY/MS (her seçim ayrı) (ortalama sapma %0.2)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 6649 | %4.4 | %4.3 (%3.9-4.8) | aralıkta |
| %10-20 | 3517 | %14.7 | %14.7 (%13.5-15.9) | aralıkta |
| %20-30 | 859 | %23.8 | %23.5 (%20.8-26.5) | aralıkta |
| %30-40 | 374 | %34.2 | %34.0 (%29.3-38.9) | aralıkta |
| %40-50 | 169 | %44.1 | %45.0 (%37.7-52.5) | aralıkta |
| %50-60 | 85 | %53.9 | %62.4 (%51.7-71.9) | aralıkta |
| %60-70 | 43 | %64.1 | %72.1 (%57.3-83.3) | aralıkta |
| %70-80 | 12 | %74.1 | %58.3 (%32.0-80.7) | aralıkta |
| %80-90 | 1 | %82.2 | %100.0 (%20.7-100.0) | aralıkta |

### Kalibrasyon: İki Yarıda KG Var (ortalama sapma %0.7)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 925 | %5.7 | %5.9 (%4.6-7.7) | aralıkta |
| %10-20 | 79 | %12.0 | %5.1 (%2.0-12.3) | aralıkta |

### Kalibrasyon: 5.5 Üst (ortalama sapma %0.8)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 713 | %5.9 | %5.2 (%3.8-7.1) | aralıkta |
| %10-20 | 192 | %13.2 | %14.6 (%10.3-20.3) | aralıkta |
| %20-30 | 25 | %23.2 | %24.0 (%11.5-43.4) | aralıkta |
| %30-40 | 3 | %32.0 | %33.3 (%6.1-79.2) | aralıkta |

## Seçimler: CLV ve sanal kâr/zarar (sabit 1 birim)

CLV: alınan oran × kapanış adil olasılığı − 1 (pozitif = kapanıştan iyi fiyat alındı). Uzun vadede kârı en iyi öngören ölçü budur; kâr/zarar çok daha gürültülüdür.

| Tür | Seçim | Sonuçlanan | Tutan | Ort. oran | Kâr (birim) | ROI | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 5 | 5 | 2 | 3.60 | +0.89 | +%17.8 ±151.9 | −%23.40 ±7.33 (n 3) |
| Düşük eşikli ayrı liste (EV ≥ -%8; değer değil, beklenen getiri eksi) | 19 | 17 | 3 | 5.80 | -8.41 | −%49.5 ±57.5 | −%20.05 ±6.22 (n 15) |
| Maç başına en olası seçenek (bilgi, oynanmaz) | 1332 | 1239 | 662 | 1.62 | -244.23 | −%19.7 ±4.5 | −%17.75 ±0.33 (n 1220) |
| Motor değerli seçimi (kayıt anındaki eşik) | 4 | 4 | 1 | 3.54 | -1.95 | −%48.8 ±100.4 | −%26.80 ±5.28 (n 2) |
| Anlık Nesine gecikme uyarısı (taze borsa fiyatına göre ≥ %4) | 1 | 1 | 0 | 2.55 | -1.00 | −%100.0 ±0.0 | - (n 0) |
| Yarı Motoru değerli seçimi (İY, İY/MS; kayıt anındaki eşik) | 1 | 1 | 0 | 6.55 | -1.00 | −%100.0 ±0.0 | −%21.20 (n 1) |

### 1,80 dahil, 5,00 hariç seçimler

Aynı seçim farklı türlerde yer alabilir. Satırlar toplanmaz. İsabet ve ROI yalnız sonuçlanan seçimleri, CLV ise sonraki fiyatı bulunan seçimleri kapsar. Az sayıda seçimden kalıcı avantaj çıkarılamaz.

| Tür | Sonuçlanan | İsabet | ROI | CLV sayısı | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 4 | %50.0 | +%47.2 | 2 | −%23.05 |
| Düşük eşikli ayrı liste (EV ≥ -%8; değer değil, beklenen getiri eksi) | 9 | %22.2 | −%21.9 | 10 | −%18.82 |
| Maç başına en olası seçenek (bilgi, oynanmaz) | 149 | %30.9 | −%25.6 | 151 | −%19.74 |
| Motor değerli seçimi (kayıt anındaki eşik) | 3 | %33.3 | −%31.7 | 1 | −%29.50 |
| Anlık Nesine gecikme uyarısı (taze borsa fiyatına göre ≥ %4) | 1 | %0.0 | −%100.0 | 0 | - |

> Sonuçlanan seçim 200'den az olan türlerde ROI tamamen şansa açık; ± aralığı sıfırı içeriyorsa kâr da zarar da kanıt değildir.

## İlk 11 güncellemesi

Geç veya zamanı doğrulanamayan 24 maç ölçüm dışında. Maç öncesi ilk 11 kaydı olan maç: 463; eksik etkisi uygulanan (fiyat ilk 11'den önce alınmış ve düzenli oyuncu eksiği var): 7. Fark: güncel tahminin log-loss'u − ilk tahminin (negatif = güncelleme iyileştirdi). Üreten: `scripts/ilk11_guncelle.py`.

- 407: kadro öncesi olduğu doğrulanmayan fiyat.
- 49: takım geçmişi yetersiz (en az 5 önceki ilk 11 gerekli).

75 dakikalık muhafazakâr sınırı geçmek, fiyatın kadroyu kesin içerdiğini kanıtlamaz.

| Pazar | Maç | Log-loss farkı |
| --- | ---: | ---: |
| MS (1X2) | 7 | -0.0091 ±0.0271 |
| 2.5 Alt/Üst | 2 | +0.0012 ±0.0095 |
| KG | 2 | -0.0030 ±0.0001 |
| İY (1X2) | 7 | -0.0125 ±0.0196 |

### Erken fiyatla kadro deneyi

209 maç önü eşleştirme; 205 doğrulanmış sonuç. Aynı erken fiyatla kadrolu/kadrosuz tahmin; en güncel tahminle kıyas değildir. Yalnız yeni zaman damgalı kayıtlar. Ana tahmin ve seçimler değiştirilmez.

| Pazar | Maç | Log-loss farkı |
| --- | ---: | ---: |
| MS (1X2) | 205 | +0.0023 ±0.0034 |
| 2.5 Alt/Üst | 204 | +0.0004 ±0.0036 |
| KG | 204 | -0.0018 ±0.0022 |
| 2.5 Üst + KG Var | 20 | -0.0021 ±0.0068 |
| İY (1X2) | 205 | +0.0012 ±0.0028 |

Birleşik pazar yalnız ilk 11 öncesi gol fiyatı ve iki kayıtlı ortak olasılık varsa ölçülür. Eski kayıtlar tekil olasılıkların çarpımıyla tamamlanmaz.

### Düzenli kalecisi eksik takımların maçları

Aynı maçta başka eksikler de olabilir. Fark tüm kadro güncellemesini ölçer. Küçük örneklemlerden kaleci etkisi çıkarılamaz.

| Kayıt | Pazar | Maç | Log-loss farkı |
|---|---|---:|---:|
| Erken fiyat | 2.5 Alt/Üst | 47 | -0.0018 |
| Erken fiyat | KG | 47 | -0.0052 |
| Erken fiyat | 2.5 Üst + KG Var | 2 | +0.0070 |
