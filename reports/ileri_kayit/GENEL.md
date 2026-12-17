# İleriye dönük kayıt: tüm dönem

Maçlar başlamadan önce kaydedilen tahminlerin gerçek sonuçlarla karşılaştırması. Kaynak: `data/ileri_kayit/`, üreten: `scripts/ileri_kayit.py` (`ileri-kayit` iş akışı). Haftalık dosyalar: `haftalik/`. Aynı anda kaydedilen oran kıyası: [PIYASA.md](PIYASA.md). Pazar pazar kör test: [KOR_PAZAR.md](KOR_PAZAR.md). Yarı pazarlarında Nesine oranının kapanışa göre değeri: [YARI_KAPANIS.md](YARI_KAPANIS.md).

**Maç önü veri kanıtı:** ESPN ilk 11 191 maç (mevki bilgisi kullanılabilir 150 maç); Premier League FPL durum bilgisi 9 maç. Ham gözlemler `mac_onu.jsonl` dosyalarında; tahmin başarısı sayımına dahil değil.

Pro Motoru maç öncesi 1X2 kaydı: 170. Aynı karar penceresinde sonuçlanan ortak maç: 67. Ortak maçlarda log-loss (Pro / Kapanış): 0.9068 / 0.9157. Eşli fark: örneklem küçük (en az 500 eşli maç gerekir): üstünlük iddiası yok.

**Pro ek lig deneyi:** 3 zaman damgalı kayıt (ARG: 1, USA: 2). Yalnız önceki skorlar; ana performansa ve seçimlere dahil değildir. Ham kayıt: `pro_golge.jsonl`.

[Günlük karneler](gunluk/) · [Haftalık karneler](haftalik/) · [Aylık karneler](aylik/) · [Motor ve oran paneli](PANEL.md)

Kayıtlı maç: 820, sonucu doğrulanan: 746, sonuç bekleyen ya da doğrulanamayan: 74. Seçim: 750.
LiveScore üzerinden doğrulanan sonuç: 373.
Nesine sonuç akışından (ev bilgisayarı, maç koduyla) doğrulanan sonuç: 36.
İki kaynak bağlantısıyla elle doğrulanan sonuç: 28.
İlk yarı skoru doğrulanan: 732/746 (İY, İY/MS ve yarı seçimleri yalnız bunlarda sonuçlanır).
Çalışma: 185; Nesine erişilemeyen: 0; ESPN günü okunamayan: 0.
Son sonuç turu (2026-12-17T20:50:53+00:00): 49 arandı, 2 eklendi; 46 bitmiş ESPN maçına eşleşmedi, 1 skor teyidi yok, 0 özet erişim hatası.
Son tur saatine göre açık kayıtlar: 4 başlamamış, 23 ilk 90 dakikada, 47 arama penceresinde ama doğrulanmamış, 0 arama penceresinden eski.

## Pazar bazında isabet ve kalibrasyon

İlk kayıtlar kullanılır. Yarı Motoru, Kapanış Motoru’nun skor dağılımını kullanır. Son iki sütun yalnızca her iki tarafta da fiyat veya tahmin bulunan aynı maçları karşılaştırır. Brier ve log-loss için düşük değer daha iyidir. Taban: hep en sık sonucu söyleyen tahminin isabeti; nadir pazarlarda (5.5/6.5 Üst gibi) isabet bu tabandan ibaret olabilir. Beceri: dönemin gerçek frekanslarını sabit tahmin etmeye göre Brier beceri skoru (0 = tabandan iyi değil, pozitif = daha iyi).

| Motor | Pazar | Maç | İsabet | Taban | Beceri | Brier | Log-loss | Ortak maç | Ortak log-loss (motor / piyasa) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Kapanış | MS (1X2) | 746 | %53.8 ±3.6 | %43.4 | +0.129 | 0.567 | 0.952 | 732 | 0.951 / 0.947 |
| Kapanış | 1.5 Alt/Üst | 586 | %76.8 ±3.4 | %76.8 | +0.025 | 0.348 | 0.530 | - | - |
| Kapanış | 2.5 Alt/Üst | 586 | %59.6 ±4.0 | %53.4 | +0.057 | 0.469 | 0.661 | 496 | 0.660 / 0.661 |
| Kapanış | 3.5 Alt/Üst | 586 | %67.9 ±3.8 | %66.6 | +0.051 | 0.422 | 0.612 | - | - |
| Kapanış | KG | 586 | %56.0 ±4.0 | %54.1 | +0.014 | 0.490 | 0.683 | - | - |
| Kapanış | Ev 1.5 Üst | 586 | %66.7 ±3.8 | %57.3 | +0.127 | 0.427 | 0.617 | - | - |
| Kapanış | Dep 1.5 Üst | 586 | %67.7 ±3.8 | %63.5 | +0.103 | 0.416 | 0.604 | - | - |
| Yarı | İY (1X2) | 732 | %46.6 ±3.6 | %38.3 | +0.058 | 0.620 | 1.025 | - | - |
| Yarı | 2Y (1X2) | 520 | %49.0 ±4.3 | %38.3 | +0.086 | 0.605 | 1.007 | - | - |
| Yarı | İY/MS | 732 | %33.6 ±3.4 | %26.9 | +0.056 | 0.790 | 1.839 | - | - |
| Yarı | İY 1.5 Üst | 574 | %65.3 ±3.9 | %65.0 | +0.024 | 0.444 | 0.636 | - | - |
| Yarı | 2Y 1.5 Üst | 574 | %55.2 ±4.1 | %53.3 | +0.014 | 0.491 | 0.684 | - | - |
| Yarı | İki Yarıda KG | 574 | %94.1 ±1.9 | %94.1 | +0.005 | 0.111 | 0.222 | - | - |
| Yarı | 5.5 Alt/Üst | 502 | %92.8 ±2.3 | %92.8 | +0.055 | 0.126 | 0.236 | - | - |
| Yarı | 6.5 Alt/Üst | 502 | %98.0 ±1.2 | %98.0 | +0.040 | 0.037 | 0.090 | - | - |
| Yarı | İY skoru | 490 | %28.8 ±4.0 | %28.0 | +0.019 | 0.814 | 1.970 | - | - |
| Yarı | 2Y skoru | 490 | %21.8 ±3.7 | %22.4 | +0.008 | 0.868 | 2.256 | - | - |

Kalibrasyon tablolarında gerçekleşenin yanındaki aralık 95% Wilson aralığıdır; tahmin bu aralığın dışındaysa bant "dışında" diye işaretlenir (ortalama sapma düşük olasılık bantlarındaki hatayı gizleyebilir).

### Kalibrasyon: MS (her seçim ayrı) (ortalama sapma %0.8)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 101 | %6.7 | %1.0 (%0.2-5.4) | dışında |
| %10-20 | 321 | %16.0 | %16.5 (%12.8-21.0) | aralıkta |
| %20-30 | 817 | %25.1 | %25.0 (%22.1-28.0) | aralıkta |
| %30-40 | 372 | %34.4 | %34.4 (%29.8-39.4) | aralıkta |
| %40-50 | 243 | %45.1 | %45.7 (%39.5-52.0) | aralıkta |
| %50-60 | 175 | %54.7 | %55.4 (%48.0-62.6) | aralıkta |
| %60-70 | 106 | %64.3 | %66.0 (%56.6-74.4) | aralıkta |
| %70-80 | 66 | %74.7 | %72.7 (%61.0-82.0) | aralıkta |
| %80-90 | 33 | %85.1 | %90.9 (%76.4-96.9) | aralıkta |
| %90-100 | 4 | %92.1 | %100.0 (%51.0-100.0) | aralıkta |

### Kalibrasyon: 2.5 Üst (ortalama sapma %2.2)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %20-30 | 5 | %29.1 | %0.0 (%0.0-43.4) | aralıkta |
| %30-40 | 35 | %36.3 | %37.1 (%23.2-53.7) | aralıkta |
| %40-50 | 132 | %46.1 | %41.7 (%33.6-50.2) | aralıkta |
| %50-60 | 240 | %54.7 | %52.9 (%46.6-59.1) | aralıkta |
| %60-70 | 122 | %64.3 | %64.8 (%55.9-72.7) | aralıkta |
| %70-80 | 45 | %74.2 | %73.3 (%59.0-84.0) | aralıkta |
| %80-90 | 7 | %81.7 | %85.7 (%48.7-97.4) | aralıkta |

### Kalibrasyon: KG Var (ortalama sapma %1.2)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %30-40 | 18 | %37.8 | %44.4 (%24.6-66.3) | aralıkta |
| %40-50 | 105 | %46.2 | %45.7 (%36.5-55.2) | aralıkta |
| %50-60 | 340 | %55.1 | %53.8 (%48.5-59.1) | aralıkta |
| %60-70 | 109 | %63.3 | %62.4 (%53.0-70.9) | aralıkta |
| %70-80 | 14 | %73.4 | %71.4 (%45.4-88.3) | aralıkta |

### Kalibrasyon: İY/MS (her seçim ayrı) (ortalama sapma %0.2)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 3746 | %4.4 | %4.4 (%3.8-5.1) | aralıkta |
| %10-20 | 1975 | %14.7 | %14.8 (%13.3-16.4) | aralıkta |
| %20-30 | 482 | %23.9 | %22.8 (%19.3-26.8) | aralıkta |
| %30-40 | 216 | %34.5 | %34.7 (%28.7-41.3) | aralıkta |
| %40-50 | 96 | %44.2 | %45.8 (%36.2-55.8) | aralıkta |
| %50-60 | 46 | %54.3 | %60.9 (%46.5-73.6) | aralıkta |
| %60-70 | 25 | %64.1 | %72.0 (%52.4-85.7) | aralıkta |
| %70-80 | 2 | %71.3 | %0.0 (%0.0-65.8) | dışında |

### Kalibrasyon: İki Yarıda KG Var (ortalama sapma %0.3)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 529 | %5.6 | %5.7 (%4.0-8.0) | aralıkta |
| %10-20 | 45 | %12.2 | %8.9 (%3.5-20.7) | aralıkta |

### Kalibrasyon: 5.5 Üst (ortalama sapma %1.4)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 388 | %5.7 | %4.4 (%2.8-6.9) | aralıkta |
| %10-20 | 95 | %13.4 | %14.7 (%9.0-23.2) | aralıkta |
| %20-30 | 18 | %22.8 | %22.2 (%9.0-45.2) | aralıkta |
| %30-40 | 1 | %30.0 | %100.0 (%20.7-100.0) | aralıkta |

## Seçimler: CLV ve sanal kâr/zarar (sabit 1 birim)

CLV: alınan oran × kapanış adil olasılığı − 1 (pozitif = kapanıştan iyi fiyat alındı). Uzun vadede kârı en iyi öngören ölçü budur; kâr/zarar çok daha gürültülüdür.

| Tür | Seçim | Sonuçlanan | Tutan | Ort. oran | Kâr (birim) | ROI | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 4 | 3 | 1 | 2.34 | -0.95 | −%31.7 ±133.9 | −%26.80 ±5.28 (n 2) |
| Maç başına en olası seçenek (bilgi, oynanmaz) | 740 | 697 | 340 | 1.75 | -159.54 | −%22.9 ±6.4 | −%18.24 ±0.48 (n 652) |
| Motor değerli seçimi (kayıt anındaki eşik) | 4 | 3 | 1 | 2.34 | -0.95 | −%31.7 ±133.9 | −%26.80 ±5.28 (n 2) |
| Anlık Nesine gecikme uyarısı (taze borsa fiyatına göre ≥ %4) | 1 | 1 | 0 | 2.55 | -1.00 | −%100.0 ±0.0 | - (n 0) |
| Yarı Motoru değerli seçimi (İY, İY/MS; kayıt anındaki eşik) | 1 | 0 | 0 | - | +0.00 | - | −%21.20 (n 1) |

### 1,80 dahil, 5,00 hariç seçimler

Aynı seçim farklı türlerde yer alabilir. Satırlar toplanmaz. İsabet ve ROI yalnız sonuçlanan seçimleri, CLV ise sonraki fiyatı bulunan seçimleri kapsar. Az sayıda seçimden kalıcı avantaj çıkarılamaz.

| Tür | Sonuçlanan | İsabet | ROI | CLV sayısı | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 3 | %33.3 | −%31.7 | 1 | −%29.50 |
| Maç başına en olası seçenek (bilgi, oynanmaz) | 115 | %24.3 | −%35.9 | 111 | −%21.13 |
| Motor değerli seçimi (kayıt anındaki eşik) | 3 | %33.3 | −%31.7 | 1 | −%29.50 |
| Anlık Nesine gecikme uyarısı (taze borsa fiyatına göre ≥ %4) | 1 | %0.0 | −%100.0 | 0 | - |

> Sonuçlanan seçim 200'den az olan türlerde ROI tamamen şansa açık; ± aralığı sıfırı içeriyorsa kâr da zarar da kanıt değildir.

## İlk 11 güncellemesi

Geç veya zamanı doğrulanamayan 19 maç ölçüm dışında. Maç öncesi ilk 11 kaydı olan maç: 208; eksik etkisi uygulanan (fiyat ilk 11'den önce alınmış ve düzenli oyuncu eksiği var): 6. Fark: güncel tahminin log-loss'u − ilk tahminin (negatif = güncelleme iyileştirdi). Üreten: `scripts/ilk11_guncelle.py`.

- 196: kadro öncesi olduğu doğrulanmayan fiyat.
- 6: takım geçmişi yetersiz (en az 5 önceki ilk 11 gerekli).

75 dakikalık muhafazakâr sınırı geçmek, fiyatın kadroyu kesin içerdiğini kanıtlamaz.

| Pazar | Maç | Log-loss farkı |
| --- | ---: | ---: |
| MS (1X2) | 6 | +0.0017 ±0.0198 |
| 2.5 Alt/Üst | 2 | +0.0012 ±0.0095 |
| KG | 2 | -0.0030 ±0.0001 |
| İY (1X2) | 6 | -0.0038 ±0.0115 |

### Erken fiyatla kadro deneyi

2 maç önü eşleştirme; 2 doğrulanmış sonuç. Aynı erken fiyatla kadrolu/kadrosuz tahmin; en güncel tahminle kıyas değildir. Yalnız yeni zaman damgalı kayıtlar. Ana tahmin ve seçimler değiştirilmez.

| Pazar | Maç | Log-loss farkı |
| --- | ---: | ---: |
| MS (1X2) | 2 | -0.0160 ±0.0016 |
| 2.5 Alt/Üst | 2 | +0.0085 ±0.0042 |
| KG | 2 | -0.0043 ±0.0008 |
| İY (1X2) | 2 | -0.0245 ±0.0197 |
