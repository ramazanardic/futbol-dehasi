# İleriye dönük kayıt: tüm dönem

Maçlar başlamadan önce kaydedilen tahminlerin gerçek sonuçlarla karşılaştırması. Kaynak: `data/ileri_kayit/`, üreten: `scripts/ileri_kayit.py` (`ileri-kayit` iş akışı). Haftalık dosyalar: `haftalik/`. Aynı anda kaydedilen oran kıyası: [PIYASA.md](PIYASA.md). Pazar pazar kör test: [KOR_PAZAR.md](KOR_PAZAR.md). Yarı pazarlarında Nesine oranının kapanışa göre değeri: [YARI_KAPANIS.md](YARI_KAPANIS.md).

**Maç önü veri kanıtı:** ESPN ilk 11 321 maç (mevki bilgisi kullanılabilir 256 maç); Premier League FPL durum bilgisi 14 maç. Ham gözlemler `mac_onu.jsonl` dosyalarında; tahmin başarısı sayımına dahil değil.

Pro Motoru maç öncesi 1X2 kaydı: 234. Aynı karar penceresinde sonuçlanan ortak maç: 87. Ortak maçlarda log-loss (Pro / Kapanış): 0.9185 / 0.9269. Eşli fark: örneklem küçük (en az 500 eşli maç gerekir): üstünlük iddiası yok.

**Pro ek lig deneyi:** 4 zaman damgalı kayıt (ARG: 1, USA: 3). Yalnız önceki skorlar; ana performansa ve seçimlere dahil değildir. Ham kayıt: `pro_golge.jsonl`.

[Günlük karneler](gunluk/) · [Haftalık karneler](haftalik/) · [Aylık karneler](aylik/) · [Motor ve oran paneli](PANEL.md)

Kayıtlı maç: 1188, sonucu doğrulanan: 893, sonuç bekleyen ya da doğrulanamayan: 295. Seçim: 1077.
LiveScore üzerinden doğrulanan sonuç: 411.
Nesine sonuç akışından (ev bilgisayarı, maç koduyla) doğrulanan sonuç: 37.
İki kaynak bağlantısıyla elle doğrulanan sonuç: 28.
İlk yarı skoru doğrulanan: 879/893 (İY, İY/MS ve yarı seçimleri yalnız bunlarda sonuçlanır).
Çalışma: 249; Nesine erişilemeyen: 0; ESPN günü okunamayan: 0.
Son sonuç turu (2026-12-19T16:37:30+00:00): 234 arandı, 13 eklendi; 218 bitmiş ESPN maçına eşleşmedi, 4 skor teyidi yok, 0 özet erişim hatası.
Son tur saatine göre açık kayıtlar: 50 başlamamış, 24 ilk 90 dakikada, 221 arama penceresinde ama doğrulanmamış, 0 arama penceresinden eski.

## Pazar bazında isabet ve kalibrasyon

İlk kayıtlar kullanılır. Yarı Motoru, Kapanış Motoru’nun skor dağılımını kullanır. Son iki sütun yalnızca her iki tarafta da fiyat veya tahmin bulunan aynı maçları karşılaştırır. Brier ve log-loss için düşük değer daha iyidir. Taban: hep en sık sonucu söyleyen tahminin isabeti; nadir pazarlarda (5.5/6.5 Üst gibi) isabet bu tabandan ibaret olabilir. Beceri: dönemin gerçek frekanslarını sabit tahmin etmeye göre Brier beceri skoru (0 = tabandan iyi değil, pozitif = daha iyi).

| Motor | Pazar | Maç | İsabet | Taban | Beceri | Brier | Log-loss | Ortak maç | Ortak log-loss (motor / piyasa) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Kapanış | MS (1X2) | 893 | %54.2 ±3.3 | %43.7 | +0.127 | 0.567 | 0.952 | 879 | 0.951 / 0.945 |
| Kapanış | 1.5 Alt/Üst | 703 | %77.7 ±3.1 | %77.7 | +0.024 | 0.338 | 0.520 | - | - |
| Kapanış | 2.5 Alt/Üst | 703 | %58.9 ±3.6 | %53.8 | +0.051 | 0.472 | 0.664 | 613 | 0.663 / 0.663 |
| Kapanış | 3.5 Alt/Üst | 703 | %67.3 ±3.5 | %65.7 | +0.053 | 0.427 | 0.617 | - | - |
| Kapanış | KG | 703 | %56.6 ±3.7 | %55.0 | +0.014 | 0.488 | 0.681 | - | - |
| Kapanış | Ev 1.5 Üst | 703 | %66.1 ±3.5 | %57.0 | +0.122 | 0.431 | 0.620 | - | - |
| Kapanış | Dep 1.5 Üst | 703 | %67.9 ±3.5 | %63.9 | +0.102 | 0.414 | 0.602 | - | - |
| Yarı | İY (1X2) | 879 | %46.2 ±3.3 | %37.2 | +0.065 | 0.618 | 1.021 | - | - |
| Yarı | 2Y (1X2) | 667 | %47.7 ±3.8 | %38.5 | +0.076 | 0.611 | 1.015 | - | - |
| Yarı | İY/MS | 879 | %34.8 ±3.1 | %27.1 | +0.059 | 0.786 | 1.835 | - | - |
| Yarı | İY 1.5 Üst | 691 | %63.7 ±3.6 | %63.7 | +0.019 | 0.454 | 0.646 | - | - |
| Yarı | 2Y 1.5 Üst | 691 | %56.6 ±3.7 | %53.7 | +0.017 | 0.489 | 0.682 | - | - |
| Yarı | İki Yarıda KG | 691 | %94.4 ±1.7 | %94.4 | +0.005 | 0.106 | 0.214 | - | - |
| Yarı | 5.5 Alt/Üst | 619 | %91.9 ±2.1 | %91.9 | +0.053 | 0.141 | 0.258 | - | - |
| Yarı | 6.5 Alt/Üst | 619 | %97.3 ±1.3 | %97.3 | +0.028 | 0.052 | 0.117 | - | - |
| Yarı | İY 0.5 Üst | 96 | %81.2 ±7.8 | %81.2 | -0.036 | 0.316 | 0.496 | - | - |
| Yarı | İY KG | 96 | %72.9 ±8.9 | %72.9 | -0.022 | 0.404 | 0.595 | - | - |
| Yarı | 2Y KG | 96 | %70.8 ±9.1 | %70.8 | +0.009 | 0.410 | 0.601 | - | - |
| Yarı | İki Yarıda 1.5 Üst | 96 | %78.1 ±8.3 | %78.1 | +0.024 | 0.334 | 0.513 | - | - |
| Yarı | Gol aralığı | 96 | %44.8 ±9.9 | %44.8 | +0.004 | 0.681 | 1.248 | - | - |
| Yarı | İY skoru | 607 | %27.7 ±3.6 | %26.0 | +0.020 | 0.821 | 1.994 | - | - |
| Yarı | 2Y skoru | 607 | %20.9 ±3.2 | %22.4 | +0.005 | 0.870 | 2.269 | - | - |

Kalibrasyon tablolarında gerçekleşenin yanındaki aralık 95% Wilson aralığıdır; tahmin bu aralığın dışındaysa bant "dışında" diye işaretlenir (ortalama sapma düşük olasılık bantlarındaki hatayı gizleyebilir).

### Kalibrasyon: MS (her seçim ayrı) (ortalama sapma %0.9)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 131 | %6.6 | %2.3 (%0.8-6.5) | dışında |
| %10-20 | 376 | %16.1 | %16.0 (%12.6-20.0) | aralıkta |
| %20-30 | 981 | %25.1 | %25.5 (%22.9-28.3) | aralıkta |
| %30-40 | 434 | %34.4 | %33.6 (%29.4-38.2) | aralıkta |
| %40-50 | 295 | %45.0 | %46.8 (%41.2-52.5) | aralıkta |
| %50-60 | 211 | %54.7 | %54.5 (%47.8-61.1) | aralıkta |
| %60-70 | 126 | %64.4 | %63.5 (%54.8-71.4) | aralıkta |
| %70-80 | 77 | %74.9 | %74.0 (%63.3-82.5) | aralıkta |
| %80-90 | 40 | %85.2 | %92.5 (%80.1-97.4) | aralıkta |
| %90-100 | 8 | %92.7 | %87.5 (%52.9-97.8) | aralıkta |

### Kalibrasyon: 2.5 Üst (ortalama sapma %2.6)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %20-30 | 5 | %29.1 | %0.0 (%0.0-43.4) | aralıkta |
| %30-40 | 40 | %36.3 | %40.0 (%26.3-55.4) | aralıkta |
| %40-50 | 151 | %46.2 | %42.4 (%34.8-50.4) | aralıkta |
| %50-60 | 291 | %54.7 | %51.9 (%46.2-57.6) | aralıkta |
| %60-70 | 150 | %64.2 | %64.7 (%56.7-71.9) | aralıkta |
| %70-80 | 57 | %74.0 | %73.7 (%61.0-83.4) | aralıkta |
| %80-90 | 9 | %82.5 | %88.9 (%56.5-98.0) | aralıkta |

### Kalibrasyon: KG Var (ortalama sapma %0.8)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %30-40 | 21 | %37.9 | %47.6 (%28.3-67.6) | aralıkta |
| %40-50 | 124 | %46.1 | %46.0 (%37.4-54.7) | aralıkta |
| %50-60 | 400 | %55.1 | %54.8 (%49.9-59.6) | aralıkta |
| %60-70 | 141 | %63.3 | %62.4 (%54.2-70.0) | aralıkta |
| %70-80 | 17 | %72.9 | %76.5 (%52.7-90.4) | aralıkta |

### Kalibrasyon: İY/MS (her seçim ayrı) (ortalama sapma %0.2)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 4503 | %4.4 | %4.4 (%3.8-5.0) | aralıkta |
| %10-20 | 2364 | %14.7 | %14.5 (%13.1-16.0) | aralıkta |
| %20-30 | 579 | %23.9 | %23.8 (%20.5-27.5) | aralıkta |
| %30-40 | 256 | %34.3 | %34.0 (%28.5-40.0) | aralıkta |
| %40-50 | 117 | %44.0 | %46.2 (%37.4-55.2) | aralıkta |
| %50-60 | 55 | %54.0 | %60.0 (%46.8-71.9) | aralıkta |
| %60-70 | 31 | %64.1 | %74.2 (%56.8-86.3) | aralıkta |
| %70-80 | 6 | %73.9 | %50.0 (%18.8-81.2) | aralıkta |

### Kalibrasyon: İki Yarıda KG Var (ortalama sapma %0.6)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 634 | %5.7 | %5.5 (%4.0-7.6) | aralıkta |
| %10-20 | 57 | %12.1 | %7.0 (%2.8-16.7) | aralıkta |

### Kalibrasyon: 5.5 Üst (ortalama sapma %1.2)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 473 | %5.8 | %5.1 (%3.4-7.4) | aralıkta |
| %10-20 | 123 | %13.4 | %16.3 (%10.8-23.8) | aralıkta |
| %20-30 | 21 | %23.1 | %23.8 (%10.6-45.1) | aralıkta |
| %30-40 | 2 | %32.5 | %50.0 (%9.5-90.5) | aralıkta |

## Seçimler: CLV ve sanal kâr/zarar (sabit 1 birim)

CLV: alınan oran × kapanış adil olasılığı − 1 (pozitif = kapanıştan iyi fiyat alındı). Uzun vadede kârı en iyi öngören ölçü budur; kâr/zarar çok daha gürültülüdür.

| Tür | Seçim | Sonuçlanan | Tutan | Ort. oran | Kâr (birim) | ROI | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 4 | 4 | 1 | 3.54 | -1.95 | −%48.8 ±100.4 | −%26.80 ±5.28 (n 2) |
| Düşük eşikli ayrı liste (EV ≥ -%8; değer değil, beklenen getiri eksi) | 12 | 6 | 1 | 7.05 | -3.05 | −%50.8 ±96.4 | −%23.60 ±9.33 (n 8) |
| Maç başına en olası seçenek (bilgi, oynanmaz) | 1055 | 855 | 431 | 1.70 | -187.24 | −%21.9 ±5.6 | −%17.98 ±0.37 (n 957) |
| Motor değerli seçimi (kayıt anındaki eşik) | 4 | 4 | 1 | 3.54 | -1.95 | −%48.8 ±100.4 | −%26.80 ±5.28 (n 2) |
| Anlık Nesine gecikme uyarısı (taze borsa fiyatına göre ≥ %4) | 1 | 1 | 0 | 2.55 | -1.00 | −%100.0 ±0.0 | - (n 0) |
| Yarı Motoru değerli seçimi (İY, İY/MS; kayıt anındaki eşik) | 1 | 1 | 0 | 6.55 | -1.00 | −%100.0 ±0.0 | −%21.20 (n 1) |

### 1,80 dahil, 5,00 hariç seçimler

Aynı seçim farklı türlerde yer alabilir. Satırlar toplanmaz. İsabet ve ROI yalnız sonuçlanan seçimleri, CLV ise sonraki fiyatı bulunan seçimleri kapsar. Az sayıda seçimden kalıcı avantaj çıkarılamaz.

| Tür | Sonuçlanan | İsabet | ROI | CLV sayısı | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 3 | %33.3 | −%31.7 | 1 | −%29.50 |
| Düşük eşikli ayrı liste (EV ≥ -%8; değer değil, beklenen getiri eksi) | 3 | %33.3 | −%1.7 | 6 | −%21.72 |
| Maç başına en olası seçenek (bilgi, oynanmaz) | 126 | %27.8 | −%30.0 | 132 | −%20.49 |
| Motor değerli seçimi (kayıt anındaki eşik) | 3 | %33.3 | −%31.7 | 1 | −%29.50 |
| Anlık Nesine gecikme uyarısı (taze borsa fiyatına göre ≥ %4) | 1 | %0.0 | −%100.0 | 0 | - |

> Sonuçlanan seçim 200'den az olan türlerde ROI tamamen şansa açık; ± aralığı sıfırı içeriyorsa kâr da zarar da kanıt değildir.

## İlk 11 güncellemesi

Geç veya zamanı doğrulanamayan 21 maç ölçüm dışında. Maç öncesi ilk 11 kaydı olan maç: 341; eksik etkisi uygulanan (fiyat ilk 11'den önce alınmış ve düzenli oyuncu eksiği var): 6. Fark: güncel tahminin log-loss'u − ilk tahminin (negatif = güncelleme iyileştirdi). Üreten: `scripts/ilk11_guncelle.py`.

- 310: kadro öncesi olduğu doğrulanmayan fiyat.
- 25: takım geçmişi yetersiz (en az 5 önceki ilk 11 gerekli).

75 dakikalık muhafazakâr sınırı geçmek, fiyatın kadroyu kesin içerdiğini kanıtlamaz.

| Pazar | Maç | Log-loss farkı |
| --- | ---: | ---: |
| MS (1X2) | 6 | +0.0017 ±0.0198 |
| 2.5 Alt/Üst | 2 | +0.0012 ±0.0095 |
| KG | 2 | -0.0030 ±0.0001 |
| İY (1X2) | 6 | -0.0038 ±0.0115 |

### Erken fiyatla kadro deneyi

116 maç önü eşleştirme; 69 doğrulanmış sonuç. Aynı erken fiyatla kadrolu/kadrosuz tahmin; en güncel tahminle kıyas değildir. Yalnız yeni zaman damgalı kayıtlar. Ana tahmin ve seçimler değiştirilmez.

| Pazar | Maç | Log-loss farkı |
| --- | ---: | ---: |
| MS (1X2) | 69 | -0.0005 ±0.0061 |
| 2.5 Alt/Üst | 69 | -0.0006 ±0.0060 |
| KG | 69 | -0.0027 ±0.0038 |
| İY (1X2) | 69 | -0.0019 ±0.0051 |
