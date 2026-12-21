# İleriye dönük kayıt: tüm dönem

Maçlar başlamadan önce kaydedilen tahminlerin gerçek sonuçlarla karşılaştırması. Kaynak: `data/ileri_kayit/`, üreten: `scripts/ileri_kayit.py` (`ileri-kayit` iş akışı). Haftalık dosyalar: `haftalik/`. Aynı anda kaydedilen oran kıyası: [PIYASA.md](PIYASA.md). [Günlük ilk 1, 3, 5 ve 10](GUNLUK_SIRALAMA.md). Pazar pazar kör test: [KOR_PAZAR.md](KOR_PAZAR.md). Yarı pazarlarında Nesine oranının kapanışa göre değeri: [YARI_KAPANIS.md](YARI_KAPANIS.md).

**Maç önü veri kanıtı:** ESPN ilk 11 432 maç (mevki bilgisi kullanılabilir 349 maç); Premier League FPL durum bilgisi 18 maç. Ham gözlemler `mac_onu.jsonl` dosyalarında; tahmin başarısı sayımına dahil değil.

Pro Motoru maç öncesi 1X2 kaydı: 273. Aynı karar penceresinde sonuçlanan ortak maç: 161. Ortak maçlarda log-loss (Pro / Kapanış): 0.9598 / 0.9541. Eşli fark: örneklem küçük (en az 500 eşli maç gerekir): üstünlük iddiası yok.

**Pro ek lig deneyi:** 4 zaman damgalı kayıt (ARG: 1, USA: 3). Yalnız önceki skorlar; ana performansa ve seçimlere dahil değildir. Ham kayıt: `pro_golge.jsonl`.

[Günlük karneler](gunluk/) · [Haftalık karneler](haftalik/) · [Aylık karneler](aylik/) · [Motor ve oran paneli](PANEL.md)

Kayıtlı maç: 1411, sonucu doğrulanan: 1127, sonuç bekleyen ya da doğrulanamayan: 284. Seçim: 1262.
LiveScore üzerinden doğrulanan sonuç: 484.
Nesine sonuç akışından (ev bilgisayarı, maç koduyla) doğrulanan sonuç: 37.
İki kaynak bağlantısıyla elle doğrulanan sonuç: 28.
İlk yarı skoru doğrulanan: 1113/1127 (İY, İY/MS ve yarı seçimleri yalnız bunlarda sonuçlanır).
Çalışma: 323; Nesine erişilemeyen: 1; ESPN günü okunamayan: 0.
Son sonuç turu (2026-12-21T19:32:44+00:00): 267 arandı, 0 eklendi; 260 bitmiş ESPN maçına eşleşmedi, 7 skor teyidi yok, 0 özet erişim hatası.
Son tur saatine göre açık kayıtlar: 5 başlamamış, 12 ilk 90 dakikada, 267 arama penceresinde ama doğrulanmamış, 0 arama penceresinden eski.

## Pazar bazında isabet ve kalibrasyon

İlk kayıtlar kullanılır. Yarı Motoru, Kapanış Motoru’nun skor dağılımını kullanır. Son iki sütun yalnızca her iki tarafta da fiyat veya tahmin bulunan aynı maçları karşılaştırır. Brier ve log-loss için düşük değer daha iyidir. Taban: hep en sık sonucu söyleyen tahminin isabeti; nadir pazarlarda (5.5/6.5 Üst gibi) isabet bu tabandan ibaret olabilir. Beceri: dönemin gerçek frekanslarını sabit tahmin etmeye göre Brier beceri skoru (0 = tabandan iyi değil, pozitif = daha iyi).

| Motor | Pazar | Maç | İsabet | Taban | Beceri | Brier | Log-loss | Ortak maç | Ortak log-loss (motor / piyasa) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Kapanış | MS (1X2) | 1127 | %54.4 ±2.9 | %43.3 | +0.135 | 0.563 | 0.946 | 1113 | 0.945 / 0.939 |
| Kapanış | 1.5 Alt/Üst | 884 | %77.7 ±2.7 | %77.7 | +0.022 | 0.339 | 0.521 | - | - |
| Kapanış | 2.5 Alt/Üst | 884 | %59.7 ±3.2 | %53.6 | +0.048 | 0.473 | 0.666 | 794 | 0.665 / 0.666 |
| Kapanış | 3.5 Alt/Üst | 884 | %66.2 ±3.1 | %65.3 | +0.044 | 0.433 | 0.624 | - | - |
| Kapanış | KG | 884 | %57.4 ±3.3 | %55.8 | +0.018 | 0.485 | 0.678 | - | - |
| Kapanış | Ev 1.5 Üst | 884 | %65.2 ±3.1 | %56.4 | +0.114 | 0.436 | 0.626 | - | - |
| Kapanış | Dep 1.5 Üst | 884 | %67.4 ±3.1 | %63.5 | +0.099 | 0.418 | 0.605 | - | - |
| Yarı | İY (1X2) | 1113 | %45.9 ±2.9 | %37.2 | +0.072 | 0.614 | 1.014 | - | - |
| Yarı | 2Y (1X2) | 901 | %48.3 ±3.3 | %38.7 | +0.076 | 0.612 | 1.017 | - | - |
| Yarı | İY/MS | 1113 | %34.6 ±2.8 | %26.1 | +0.062 | 0.787 | 1.842 | - | - |
| Yarı | İY 1.5 Üst | 872 | %64.0 ±3.2 | %64.2 | +0.014 | 0.453 | 0.645 | - | - |
| Yarı | 2Y 1.5 Üst | 872 | %56.4 ±3.3 | %53.2 | +0.015 | 0.491 | 0.684 | - | - |
| Yarı | İki Yarıda KG | 872 | %94.2 ±1.6 | %94.2 | +0.004 | 0.110 | 0.220 | - | - |
| Yarı | 5.5 Alt/Üst | 800 | %92.8 ±1.8 | %92.8 | +0.042 | 0.129 | 0.242 | - | - |
| Yarı | 6.5 Alt/Üst | 800 | %97.5 ±1.1 | %97.5 | +0.019 | 0.048 | 0.110 | - | - |
| Yarı | İY 0.5 Üst | 277 | %75.5 ±5.1 | %75.5 | +0.007 | 0.368 | 0.554 | - | - |
| Yarı | İY KG | 277 | %79.1 ±4.8 | %79.1 | +0.003 | 0.330 | 0.511 | - | - |
| Yarı | 2Y KG | 277 | %69.3 ±5.4 | %69.3 | +0.012 | 0.420 | 0.611 | - | - |
| Yarı | İki Yarıda 1.5 Üst | 277 | %79.8 ±4.7 | %79.8 | -0.004 | 0.324 | 0.503 | - | - |
| Yarı | Gol aralığı | 277 | %41.9 ±5.8 | %42.6 | +0.002 | 0.679 | 1.224 | - | - |
| Yarı | İY skoru | 788 | %28.6 ±3.2 | %26.4 | +0.020 | 0.818 | 1.986 | - | - |
| Yarı | 2Y skoru | 788 | %20.3 ±2.8 | %20.6 | +0.007 | 0.871 | 2.273 | - | - |

Kalibrasyon tablolarında gerçekleşenin yanındaki aralık 95% Wilson aralığıdır; tahmin bu aralığın dışındaysa bant "dışında" diye işaretlenir (ortalama sapma düşük olasılık bantlarındaki hatayı gizleyebilir).

### Kalibrasyon: MS (her seçim ayrı) (ortalama sapma %1.2)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 169 | %6.4 | %2.4 (%0.9-5.9) | dışında |
| %10-20 | 466 | %16.0 | %15.0 (%12.1-18.6) | aralıkta |
| %20-30 | 1239 | %25.2 | %25.7 (%23.4-28.3) | aralıkta |
| %30-40 | 557 | %34.4 | %32.9 (%29.1-36.9) | aralıkta |
| %40-50 | 368 | %44.9 | %45.7 (%40.6-50.8) | aralıkta |
| %50-60 | 269 | %54.7 | %55.8 (%49.8-61.6) | aralıkta |
| %60-70 | 157 | %64.5 | %66.9 (%59.2-73.8) | aralıkta |
| %70-80 | 93 | %74.8 | %76.3 (%66.8-83.8) | aralıkta |
| %80-90 | 48 | %85.0 | %89.6 (%77.8-95.5) | aralıkta |
| %90-100 | 15 | %92.9 | %93.3 (%70.2-98.8) | aralıkta |

### Kalibrasyon: 2.5 Üst (ortalama sapma %2.9)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %20-30 | 6 | %29.1 | %16.7 (%3.0-56.4) | aralıkta |
| %30-40 | 47 | %36.4 | %38.3 (%25.8-52.6) | aralıkta |
| %40-50 | 193 | %46.1 | %39.9 (%33.2-46.9) | aralıkta |
| %50-60 | 362 | %54.7 | %53.0 (%47.9-58.1) | aralıkta |
| %60-70 | 200 | %64.4 | %66.0 (%59.2-72.2) | aralıkta |
| %70-80 | 65 | %73.8 | %69.2 (%57.2-79.1) | aralıkta |
| %80-90 | 11 | %82.6 | %81.8 (%52.3-94.9) | aralıkta |

### Kalibrasyon: KG Var (ortalama sapma %0.6)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %20-30 | 1 | %28.1 | %0.0 (%0.0-79.3) | aralıkta |
| %30-40 | 24 | %37.7 | %41.7 (%24.5-61.2) | aralıkta |
| %40-50 | 151 | %46.3 | %47.0 (%39.2-55.0) | aralıkta |
| %50-60 | 505 | %55.2 | %55.4 (%51.1-59.7) | aralıkta |
| %60-70 | 184 | %63.4 | %64.1 (%57.0-70.7) | aralıkta |
| %70-80 | 19 | %72.7 | %73.7 (%51.2-88.2) | aralıkta |

### Kalibrasyon: İY/MS (her seçim ayrı) (ortalama sapma %0.3)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 5691 | %4.4 | %4.4 (%3.9-5.0) | aralıkta |
| %10-20 | 3007 | %14.7 | %14.3 (%13.1-15.6) | aralıkta |
| %20-30 | 732 | %23.8 | %23.9 (%21.0-27.1) | aralıkta |
| %30-40 | 324 | %34.3 | %34.9 (%29.9-40.2) | aralıkta |
| %40-50 | 147 | %44.1 | %44.9 (%37.1-53.0) | aralıkta |
| %50-60 | 68 | %54.0 | %60.3 (%48.4-71.1) | aralıkta |
| %60-70 | 37 | %64.3 | %73.0 (%57.0-84.6) | aralıkta |
| %70-80 | 10 | %74.6 | %60.0 (%31.3-83.2) | aralıkta |
| %80-90 | 1 | %82.2 | %100.0 (%20.7-100.0) | aralıkta |

### Kalibrasyon: İki Yarıda KG Var (ortalama sapma %0.7)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 798 | %5.7 | %5.9 (%4.5-7.7) | aralıkta |
| %10-20 | 74 | %12.0 | %5.4 (%2.1-13.1) | aralıkta |

### Kalibrasyon: 5.5 Üst (ortalama sapma %1.1)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 604 | %5.8 | %4.6 (%3.2-6.6) | aralıkta |
| %10-20 | 170 | %13.3 | %14.1 (%9.7-20.1) | aralıkta |
| %20-30 | 23 | %23.2 | %21.7 (%9.7-41.9) | aralıkta |
| %30-40 | 3 | %32.0 | %33.3 (%6.1-79.2) | aralıkta |

## Seçimler: CLV ve sanal kâr/zarar (sabit 1 birim)

CLV: alınan oran × kapanış adil olasılığı − 1 (pozitif = kapanıştan iyi fiyat alındı). Uzun vadede kârı en iyi öngören ölçü budur; kâr/zarar çok daha gürültülüdür.

| Tür | Seçim | Sonuçlanan | Tutan | Ort. oran | Kâr (birim) | ROI | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 5 | 5 | 2 | 3.60 | +0.89 | +%17.8 ±151.9 | −%23.40 ±7.33 (n 3) |
| Düşük eşikli ayrı liste (EV ≥ -%8; değer değil, beklenen getiri eksi) | 16 | 11 | 1 | 6.54 | -8.05 | −%73.2 ±52.6 | −%19.89 ±7.66 (n 12) |
| Maç başına en olası seçenek (bilgi, oynanmaz) | 1235 | 1085 | 578 | 1.65 | -208.49 | −%19.2 ±4.8 | −%17.78 ±0.34 (n 1129) |
| Motor değerli seçimi (kayıt anındaki eşik) | 4 | 4 | 1 | 3.54 | -1.95 | −%48.8 ±100.4 | −%26.80 ±5.28 (n 2) |
| Anlık Nesine gecikme uyarısı (taze borsa fiyatına göre ≥ %4) | 1 | 1 | 0 | 2.55 | -1.00 | −%100.0 ±0.0 | - (n 0) |
| Yarı Motoru değerli seçimi (İY, İY/MS; kayıt anındaki eşik) | 1 | 1 | 0 | 6.55 | -1.00 | −%100.0 ±0.0 | −%21.20 (n 1) |

### 1,80 dahil, 5,00 hariç seçimler

Aynı seçim farklı türlerde yer alabilir. Satırlar toplanmaz. İsabet ve ROI yalnız sonuçlanan seçimleri, CLV ise sonraki fiyatı bulunan seçimleri kapsar. Az sayıda seçimden kalıcı avantaj çıkarılamaz.

| Tür | Sonuçlanan | İsabet | ROI | CLV sayısı | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 4 | %50.0 | +%47.2 | 2 | −%23.05 |
| Düşük eşikli ayrı liste (EV ≥ -%8; değer değil, beklenen getiri eksi) | 6 | %16.7 | −%50.8 | 8 | −%19.13 |
| Maç başına en olası seçenek (bilgi, oynanmaz) | 139 | %30.2 | −%26.0 | 143 | −%19.98 |
| Motor değerli seçimi (kayıt anındaki eşik) | 3 | %33.3 | −%31.7 | 1 | −%29.50 |
| Anlık Nesine gecikme uyarısı (taze borsa fiyatına göre ≥ %4) | 1 | %0.0 | −%100.0 | 0 | - |

> Sonuçlanan seçim 200'den az olan türlerde ROI tamamen şansa açık; ± aralığı sıfırı içeriyorsa kâr da zarar da kanıt değildir.

## İlk 11 güncellemesi

Geç veya zamanı doğrulanamayan 24 maç ölçüm dışında. Maç öncesi ilk 11 kaydı olan maç: 457; eksik etkisi uygulanan (fiyat ilk 11'den önce alınmış ve düzenli oyuncu eksiği var): 7. Fark: güncel tahminin log-loss'u − ilk tahminin (negatif = güncelleme iyileştirdi). Üreten: `scripts/ilk11_guncelle.py`.

- 403: kadro öncesi olduğu doğrulanmayan fiyat.
- 47: takım geçmişi yetersiz (en az 5 önceki ilk 11 gerekli).

75 dakikalık muhafazakâr sınırı geçmek, fiyatın kadroyu kesin içerdiğini kanıtlamaz.

| Pazar | Maç | Log-loss farkı |
| --- | ---: | ---: |
| MS (1X2) | 7 | -0.0091 ±0.0271 |
| 2.5 Alt/Üst | 2 | +0.0012 ±0.0095 |
| KG | 2 | -0.0030 ±0.0001 |
| İY (1X2) | 7 | -0.0125 ±0.0196 |

### Erken fiyatla kadro deneyi

207 maç önü eşleştirme; 197 doğrulanmış sonuç. Aynı erken fiyatla kadrolu/kadrosuz tahmin; en güncel tahminle kıyas değildir. Yalnız yeni zaman damgalı kayıtlar. Ana tahmin ve seçimler değiştirilmez.

| Pazar | Maç | Log-loss farkı |
| --- | ---: | ---: |
| MS (1X2) | 197 | +0.0023 ±0.0035 |
| 2.5 Alt/Üst | 196 | +0.0005 ±0.0037 |
| KG | 196 | -0.0017 ±0.0022 |
| 2.5 Üst + KG Var | 12 | -0.0014 ±0.0098 |
| İY (1X2) | 197 | +0.0014 ±0.0029 |

Birleşik pazar yalnız ilk 11 öncesi gol fiyatı ve iki kayıtlı ortak olasılık varsa ölçülür. Eski kayıtlar tekil olasılıkların çarpımıyla tamamlanmaz.

### Düzenli kalecisi eksik takımların maçları

Aynı maçta başka eksikler de olabilir. Fark tüm kadro güncellemesini ölçer. Küçük örneklemlerden kaleci etkisi çıkarılamaz.

| Kayıt | Pazar | Maç | Log-loss farkı |
|---|---|---:|---:|
| Erken fiyat | 2.5 Alt/Üst | 46 | -0.0017 |
| Erken fiyat | KG | 46 | -0.0051 |
| Erken fiyat | 2.5 Üst + KG Var | 1 | +0.0281 |
