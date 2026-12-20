# İleriye dönük kayıt: tüm dönem

Maçlar başlamadan önce kaydedilen tahminlerin gerçek sonuçlarla karşılaştırması. Kaynak: `data/ileri_kayit/`, üreten: `scripts/ileri_kayit.py` (`ileri-kayit` iş akışı). Haftalık dosyalar: `haftalik/`. Aynı anda kaydedilen oran kıyası: [PIYASA.md](PIYASA.md). [Günlük ilk 1, 3, 5 ve 10](GUNLUK_SIRALAMA.md). Pazar pazar kör test: [KOR_PAZAR.md](KOR_PAZAR.md). Yarı pazarlarında Nesine oranının kapanışa göre değeri: [YARI_KAPANIS.md](YARI_KAPANIS.md).

**Maç önü veri kanıtı:** ESPN ilk 11 406 maç (mevki bilgisi kullanılabilir 325 maç); Premier League FPL durum bilgisi 17 maç. Ham gözlemler `mac_onu.jsonl` dosyalarında; tahmin başarısı sayımına dahil değil.

Pro Motoru maç öncesi 1X2 kaydı: 267. Aynı karar penceresinde sonuçlanan ortak maç: 139. Ortak maçlarda log-loss (Pro / Kapanış): 0.9574 / 0.9587. Eşli fark: örneklem küçük (en az 500 eşli maç gerekir): üstünlük iddiası yok.

**Pro ek lig deneyi:** 4 zaman damgalı kayıt (ARG: 1, USA: 3). Yalnız önceki skorlar; ana performansa ve seçimlere dahil değildir. Ham kayıt: `pro_golge.jsonl`.

[Günlük karneler](gunluk/) · [Haftalık karneler](haftalik/) · [Aylık karneler](aylik/) · [Motor ve oran paneli](PANEL.md)

Kayıtlı maç: 1358, sonucu doğrulanan: 1063, sonuç bekleyen ya da doğrulanamayan: 295. Seçim: 1208.
LiveScore üzerinden doğrulanan sonuç: 466.
Nesine sonuç akışından (ev bilgisayarı, maç koduyla) doğrulanan sonuç: 37.
İki kaynak bağlantısıyla elle doğrulanan sonuç: 28.
İlk yarı skoru doğrulanan: 1049/1063 (İY, İY/MS ve yarı seçimleri yalnız bunlarda sonuçlanır).
Çalışma: 286; Nesine erişilemeyen: 1; ESPN günü okunamayan: 0.
Son sonuç turu (2026-12-20T16:25:10+00:00): 214 arandı, 2 eklendi; 208 bitmiş ESPN maçına eşleşmedi, 5 skor teyidi yok, 0 özet erişim hatası.
Son tur saatine göre açık kayıtlar: 53 başlamamış, 30 ilk 90 dakikada, 212 arama penceresinde ama doğrulanmamış, 0 arama penceresinden eski.

## Pazar bazında isabet ve kalibrasyon

İlk kayıtlar kullanılır. Yarı Motoru, Kapanış Motoru’nun skor dağılımını kullanır. Son iki sütun yalnızca her iki tarafta da fiyat veya tahmin bulunan aynı maçları karşılaştırır. Brier ve log-loss için düşük değer daha iyidir. Taban: hep en sık sonucu söyleyen tahminin isabeti; nadir pazarlarda (5.5/6.5 Üst gibi) isabet bu tabandan ibaret olabilir. Beceri: dönemin gerçek frekanslarını sabit tahmin etmeye göre Brier beceri skoru (0 = tabandan iyi değil, pozitif = daha iyi).

| Motor | Pazar | Maç | İsabet | Taban | Beceri | Brier | Log-loss | Ortak maç | Ortak log-loss (motor / piyasa) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Kapanış | MS (1X2) | 1063 | %54.2 ±3.0 | %43.4 | +0.129 | 0.566 | 0.952 | 1049 | 0.951 / 0.945 |
| Kapanış | 1.5 Alt/Üst | 834 | %78.1 ±2.8 | %78.1 | +0.022 | 0.335 | 0.515 | - | - |
| Kapanış | 2.5 Alt/Üst | 834 | %58.9 ±3.3 | %53.7 | +0.043 | 0.476 | 0.668 | 744 | 0.668 / 0.670 |
| Kapanış | 3.5 Alt/Üst | 834 | %66.7 ±3.2 | %65.5 | +0.040 | 0.434 | 0.625 | - | - |
| Kapanış | KG | 834 | %56.5 ±3.4 | %56.1 | +0.012 | 0.487 | 0.680 | - | - |
| Kapanış | Ev 1.5 Üst | 834 | %64.9 ±3.2 | %56.5 | +0.112 | 0.436 | 0.626 | - | - |
| Kapanış | Dep 1.5 Üst | 834 | %67.6 ±3.2 | %63.7 | +0.094 | 0.419 | 0.607 | - | - |
| Yarı | İY (1X2) | 1049 | %45.8 ±3.0 | %37.2 | +0.068 | 0.617 | 1.018 | - | - |
| Yarı | 2Y (1X2) | 837 | %47.8 ±3.4 | %38.5 | +0.076 | 0.612 | 1.018 | - | - |
| Yarı | İY/MS | 1049 | %34.6 ±2.9 | %26.4 | +0.059 | 0.789 | 1.848 | - | - |
| Yarı | İY 1.5 Üst | 822 | %64.0 ±3.3 | %64.1 | +0.011 | 0.455 | 0.647 | - | - |
| Yarı | 2Y 1.5 Üst | 822 | %56.3 ±3.4 | %53.6 | +0.014 | 0.490 | 0.683 | - | - |
| Yarı | İki Yarıda KG | 822 | %94.2 ±1.6 | %94.2 | +0.001 | 0.110 | 0.221 | - | - |
| Yarı | 5.5 Alt/Üst | 750 | %92.8 ±1.8 | %92.8 | +0.040 | 0.128 | 0.242 | - | - |
| Yarı | 6.5 Alt/Üst | 750 | %97.6 ±1.1 | %97.6 | +0.019 | 0.046 | 0.107 | - | - |
| Yarı | İY 0.5 Üst | 227 | %78.0 ±5.4 | %78.0 | -0.018 | 0.350 | 0.534 | - | - |
| Yarı | İY KG | 227 | %77.5 ±5.4 | %77.5 | -0.012 | 0.352 | 0.538 | - | - |
| Yarı | 2Y KG | 227 | %69.6 ±6.0 | %69.6 | +0.003 | 0.422 | 0.614 | - | - |
| Yarı | İki Yarıda 1.5 Üst | 227 | %80.6 ±5.1 | %80.6 | -0.012 | 0.316 | 0.497 | - | - |
| Yarı | Gol aralığı | 227 | %43.6 ±6.5 | %44.5 | -0.005 | 0.674 | 1.217 | - | - |
| Yarı | İY skoru | 738 | %27.9 ±3.2 | %25.7 | +0.018 | 0.820 | 1.987 | - | - |
| Yarı | 2Y skoru | 738 | %20.7 ±2.9 | %21.1 | +0.006 | 0.871 | 2.279 | - | - |

Kalibrasyon tablolarında gerçekleşenin yanındaki aralık 95% Wilson aralığıdır; tahmin bu aralığın dışındaysa bant "dışında" diye işaretlenir (ortalama sapma düşük olasılık bantlarındaki hatayı gizleyebilir).

### Kalibrasyon: MS (her seçim ayrı) (ortalama sapma %1.0)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 153 | %6.5 | %2.6 (%1.0-6.5) | aralıkta |
| %10-20 | 437 | %16.1 | %15.6 (%12.5-19.3) | aralıkta |
| %20-30 | 1180 | %25.2 | %25.6 (%23.2-28.2) | aralıkta |
| %30-40 | 522 | %34.4 | %33.1 (%29.2-37.3) | aralıkta |
| %40-50 | 350 | %44.9 | %45.4 (%40.3-50.7) | aralıkta |
| %50-60 | 256 | %54.7 | %55.9 (%49.7-61.8) | aralıkta |
| %60-70 | 148 | %64.4 | %66.9 (%59.0-74.0) | aralıkta |
| %70-80 | 87 | %74.9 | %74.7 (%64.7-82.7) | aralıkta |
| %80-90 | 45 | %85.0 | %88.9 (%76.5-95.2) | aralıkta |
| %90-100 | 11 | %93.0 | %90.9 (%62.3-98.4) | aralıkta |

### Kalibrasyon: 2.5 Üst (ortalama sapma %2.6)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %20-30 | 6 | %29.1 | %16.7 (%3.0-56.4) | aralıkta |
| %30-40 | 44 | %36.4 | %40.9 (%27.7-55.6) | aralıkta |
| %40-50 | 179 | %46.2 | %41.3 (%34.4-48.7) | aralıkta |
| %50-60 | 348 | %54.8 | %52.9 (%47.6-58.1) | aralıkta |
| %60-70 | 186 | %64.3 | %64.0 (%56.9-70.5) | aralıkta |
| %70-80 | 61 | %73.9 | %70.5 (%58.1-80.4) | aralıkta |
| %80-90 | 10 | %82.7 | %90.0 (%59.6-98.2) | aralıkta |

### Kalibrasyon: KG Var (ortalama sapma %0.9)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %30-40 | 23 | %37.6 | %43.5 (%25.6-63.2) | aralıkta |
| %40-50 | 136 | %46.2 | %50.0 (%41.7-58.3) | aralıkta |
| %50-60 | 483 | %55.2 | %55.1 (%50.6-59.5) | aralıkta |
| %60-70 | 173 | %63.4 | %63.6 (%56.2-70.4) | aralıkta |
| %70-80 | 19 | %72.7 | %73.7 (%51.2-88.2) | aralıkta |

### Kalibrasyon: İY/MS (her seçim ayrı) (ortalama sapma %0.3)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 5355 | %4.4 | %4.5 (%3.9-5.0) | aralıkta |
| %10-20 | 2847 | %14.7 | %14.4 (%13.1-15.7) | aralıkta |
| %20-30 | 687 | %23.9 | %23.7 (%20.7-27.0) | aralıkta |
| %30-40 | 309 | %34.3 | %35.3 (%30.2-40.8) | aralıkta |
| %40-50 | 137 | %44.0 | %44.5 (%36.5-52.9) | aralıkta |
| %50-60 | 64 | %54.1 | %59.4 (%47.1-70.5) | aralıkta |
| %60-70 | 33 | %64.1 | %75.8 (%59.0-87.2) | aralıkta |
| %70-80 | 8 | %73.9 | %50.0 (%21.5-78.5) | aralıkta |
| %80-90 | 1 | %82.2 | %100.0 (%20.7-100.0) | aralıkta |

### Kalibrasyon: İki Yarıda KG Var (ortalama sapma %0.6)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 753 | %5.7 | %5.8 (%4.4-7.8) | aralıkta |
| %10-20 | 69 | %12.0 | %5.8 (%2.3-14.0) | aralıkta |

### Kalibrasyon: 5.5 Üst (ortalama sapma %0.8)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 572 | %5.8 | %4.9 (%3.4-7.0) | aralıkta |
| %10-20 | 153 | %13.3 | %13.1 (%8.6-19.3) | aralıkta |
| %20-30 | 22 | %23.0 | %22.7 (%10.1-43.4) | aralıkta |
| %30-40 | 3 | %32.0 | %33.3 (%6.1-79.2) | aralıkta |

## Seçimler: CLV ve sanal kâr/zarar (sabit 1 birim)

CLV: alınan oran × kapanış adil olasılığı − 1 (pozitif = kapanıştan iyi fiyat alındı). Uzun vadede kârı en iyi öngören ölçü budur; kâr/zarar çok daha gürültülüdür.

| Tür | Seçim | Sonuçlanan | Tutan | Ort. oran | Kâr (birim) | ROI | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 4 | 4 | 1 | 3.54 | -1.95 | −%48.8 ±100.4 | −%26.80 ±5.28 (n 2) |
| Düşük eşikli ayrı liste (EV ≥ -%8; değer değil, beklenen getiri eksi) | 12 | 11 | 1 | 6.54 | -8.05 | −%73.2 ±52.6 | −%24.53 ±9.77 (n 8) |
| Maç başına en olası seçenek (bilgi, oynanmaz) | 1186 | 1029 | 540 | 1.66 | -205.07 | −%19.9 ±5.0 | −%17.84 ±0.34 (n 1084) |
| Motor değerli seçimi (kayıt anındaki eşik) | 4 | 4 | 1 | 3.54 | -1.95 | −%48.8 ±100.4 | −%26.80 ±5.28 (n 2) |
| Anlık Nesine gecikme uyarısı (taze borsa fiyatına göre ≥ %4) | 1 | 1 | 0 | 2.55 | -1.00 | −%100.0 ±0.0 | - (n 0) |
| Yarı Motoru değerli seçimi (İY, İY/MS; kayıt anındaki eşik) | 1 | 1 | 0 | 6.55 | -1.00 | −%100.0 ±0.0 | −%21.20 (n 1) |

### 1,80 dahil, 5,00 hariç seçimler

Aynı seçim farklı türlerde yer alabilir. Satırlar toplanmaz. İsabet ve ROI yalnız sonuçlanan seçimleri, CLV ise sonraki fiyatı bulunan seçimleri kapsar. Az sayıda seçimden kalıcı avantaj çıkarılamaz.

| Tür | Sonuçlanan | İsabet | ROI | CLV sayısı | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 3 | %33.3 | −%31.7 | 1 | −%29.50 |
| Düşük eşikli ayrı liste (EV ≥ -%8; değer değil, beklenen getiri eksi) | 6 | %16.7 | −%50.8 | 6 | −%22.37 |
| Maç başına en olası seçenek (bilgi, oynanmaz) | 135 | %30.4 | −%25.4 | 137 | −%20.31 |
| Motor değerli seçimi (kayıt anındaki eşik) | 3 | %33.3 | −%31.7 | 1 | −%29.50 |
| Anlık Nesine gecikme uyarısı (taze borsa fiyatına göre ≥ %4) | 1 | %0.0 | −%100.0 | 0 | - |

> Sonuçlanan seçim 200'den az olan türlerde ROI tamamen şansa açık; ± aralığı sıfırı içeriyorsa kâr da zarar da kanıt değildir.

## İlk 11 güncellemesi

Geç veya zamanı doğrulanamayan 21 maç ölçüm dışında. Maç öncesi ilk 11 kaydı olan maç: 428; eksik etkisi uygulanan (fiyat ilk 11'den önce alınmış ve düzenli oyuncu eksiği var): 7. Fark: güncel tahminin log-loss'u − ilk tahminin (negatif = güncelleme iyileştirdi). Üreten: `scripts/ilk11_guncelle.py`.

- 378: kadro öncesi olduğu doğrulanmayan fiyat.
- 43: takım geçmişi yetersiz (en az 5 önceki ilk 11 gerekli).

75 dakikalık muhafazakâr sınırı geçmek, fiyatın kadroyu kesin içerdiğini kanıtlamaz.

| Pazar | Maç | Log-loss farkı |
| --- | ---: | ---: |
| MS (1X2) | 7 | -0.0091 ±0.0271 |
| 2.5 Alt/Üst | 2 | +0.0012 ±0.0095 |
| KG | 2 | -0.0030 ±0.0001 |
| İY (1X2) | 7 | -0.0125 ±0.0196 |

### Erken fiyatla kadro deneyi

183 maç önü eşleştirme; 165 doğrulanmış sonuç. Aynı erken fiyatla kadrolu/kadrosuz tahmin; en güncel tahminle kıyas değildir. Yalnız yeni zaman damgalı kayıtlar. Ana tahmin ve seçimler değiştirilmez.

| Pazar | Maç | Log-loss farkı |
| --- | ---: | ---: |
| MS (1X2) | 165 | +0.0032 ±0.0040 |
| 2.5 Alt/Üst | 164 | +0.0021 ±0.0040 |
| KG | 164 | -0.0019 ±0.0024 |
| İY (1X2) | 165 | +0.0019 ±0.0031 |
