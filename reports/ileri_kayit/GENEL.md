# İleriye dönük kayıt: tüm dönem

Maçlar başlamadan önce kaydedilen tahminlerin gerçek sonuçlarla karşılaştırması. Kaynak: `data/ileri_kayit/`, üreten: `scripts/ileri_kayit.py` (`ileri-kayit` iş akışı). Haftalık dosyalar: `haftalik/`. Aynı anda kaydedilen oran kıyası: [PIYASA.md](PIYASA.md). Pazar pazar kör test: [KOR_PAZAR.md](KOR_PAZAR.md). Yarı pazarlarında Nesine oranının kapanışa göre değeri: [YARI_KAPANIS.md](YARI_KAPANIS.md).

**Maç önü veri kanıtı:** ESPN ilk 11 239 maç (mevki bilgisi kullanılabilir 185 maç); Premier League FPL durum bilgisi 10 maç. Ham gözlemler `mac_onu.jsonl` dosyalarında; tahmin başarısı sayımına dahil değil.

Pro Motoru maç öncesi 1X2 kaydı: 234. Aynı karar penceresinde sonuçlanan ortak maç: 71. Ortak maçlarda log-loss (Pro / Kapanış): 0.9077 / 0.9182. Eşli fark: örneklem küçük (en az 500 eşli maç gerekir): üstünlük iddiası yok.

**Pro ek lig deneyi:** 4 zaman damgalı kayıt (ARG: 1, USA: 3). Yalnız önceki skorlar; ana performansa ve seçimlere dahil değildir. Ham kayıt: `pro_golge.jsonl`.

[Günlük karneler](gunluk/) · [Haftalık karneler](haftalik/) · [Aylık karneler](aylik/) · [Motor ve oran paneli](PANEL.md)

Kayıtlı maç: 1181, sonucu doğrulanan: 841, sonuç bekleyen ya da doğrulanamayan: 340. Seçim: 1059.
LiveScore üzerinden doğrulanan sonuç: 395.
Nesine sonuç akışından (ev bilgisayarı, maç koduyla) doğrulanan sonuç: 37.
İki kaynak bağlantısıyla elle doğrulanan sonuç: 28.
İlk yarı skoru doğrulanan: 827/841 (İY, İY/MS ve yarı seçimleri yalnız bunlarda sonuçlanır).
Çalışma: 239; Nesine erişilemeyen: 0; ESPN günü okunamayan: 0.
Son sonuç turu (2026-12-19T11:24:42+00:00): 109 arandı, 0 eklendi; 106 bitmiş ESPN maçına eşleşmedi, 3 skor teyidi yok, 0 özet erişim hatası.
Son tur saatine göre açık kayıtlar: 225 başlamamış, 6 ilk 90 dakikada, 109 arama penceresinde ama doğrulanmamış, 0 arama penceresinden eski.

## Pazar bazında isabet ve kalibrasyon

İlk kayıtlar kullanılır. Yarı Motoru, Kapanış Motoru’nun skor dağılımını kullanır. Son iki sütun yalnızca her iki tarafta da fiyat veya tahmin bulunan aynı maçları karşılaştırır. Brier ve log-loss için düşük değer daha iyidir. Taban: hep en sık sonucu söyleyen tahminin isabeti; nadir pazarlarda (5.5/6.5 Üst gibi) isabet bu tabandan ibaret olabilir. Beceri: dönemin gerçek frekanslarını sabit tahmin etmeye göre Brier beceri skoru (0 = tabandan iyi değil, pozitif = daha iyi).

| Motor | Pazar | Maç | İsabet | Taban | Beceri | Brier | Log-loss | Ortak maç | Ortak log-loss (motor / piyasa) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Kapanış | MS (1X2) | 841 | %54.7 ±3.4 | %44.0 | +0.136 | 0.560 | 0.942 | 827 | 0.941 / 0.935 |
| Kapanış | 1.5 Alt/Üst | 662 | %76.9 ±3.2 | %76.9 | +0.025 | 0.347 | 0.529 | - | - |
| Kapanış | 2.5 Alt/Üst | 662 | %58.9 ±3.7 | %53.3 | +0.054 | 0.471 | 0.663 | 572 | 0.662 / 0.662 |
| Kapanış | 3.5 Alt/Üst | 662 | %68.1 ±3.5 | %66.6 | +0.053 | 0.421 | 0.611 | - | - |
| Kapanış | KG | 662 | %55.4 ±3.8 | %53.8 | +0.009 | 0.492 | 0.686 | - | - |
| Kapanış | Ev 1.5 Üst | 662 | %67.2 ±3.6 | %57.3 | +0.134 | 0.424 | 0.613 | - | - |
| Kapanış | Dep 1.5 Üst | 662 | %68.3 ±3.5 | %64.2 | +0.100 | 0.414 | 0.601 | - | - |
| Yarı | İY (1X2) | 827 | %46.7 ±3.4 | %36.9 | +0.068 | 0.617 | 1.019 | - | - |
| Yarı | 2Y (1X2) | 615 | %48.8 ±4.0 | %39.0 | +0.085 | 0.605 | 1.005 | - | - |
| Yarı | İY/MS | 827 | %35.2 ±3.3 | %27.3 | +0.063 | 0.782 | 1.821 | - | - |
| Yarı | İY 1.5 Üst | 650 | %65.4 ±3.7 | %65.2 | +0.021 | 0.444 | 0.636 | - | - |
| Yarı | 2Y 1.5 Üst | 650 | %56.0 ±3.8 | %53.8 | +0.012 | 0.491 | 0.684 | - | - |
| Yarı | İki Yarıda KG | 650 | %94.8 ±1.7 | %94.8 | +0.001 | 0.099 | 0.204 | - | - |
| Yarı | 5.5 Alt/Üst | 578 | %92.0 ±2.2 | %92.0 | +0.057 | 0.138 | 0.254 | - | - |
| Yarı | 6.5 Alt/Üst | 578 | %97.6 ±1.3 | %97.6 | +0.031 | 0.046 | 0.105 | - | - |
| Yarı | İY 0.5 Üst | 55 | %78.2 ±10.9 | %78.2 | +0.006 | 0.339 | 0.520 | - | - |
| Yarı | İY KG | 55 | %87.3 ±8.8 | %87.3 | -0.097 | 0.244 | 0.413 | - | - |
| Yarı | 2Y KG | 55 | %70.9 ±12.0 | %70.9 | -0.044 | 0.431 | 0.627 | - | - |
| Yarı | İki Yarıda 1.5 Üst | 55 | %85.5 ±9.3 | %85.5 | +0.017 | 0.244 | 0.412 | - | - |
| Yarı | Gol aralığı | 55 | %45.5 ±13.2 | %47.3 | -0.009 | 0.682 | 1.257 | - | - |
| Yarı | İY skoru | 566 | %28.6 ±3.7 | %26.9 | +0.020 | 0.815 | 1.966 | - | - |
| Yarı | 2Y skoru | 566 | %21.6 ±3.4 | %22.6 | +0.006 | 0.868 | 2.259 | - | - |

Kalibrasyon tablolarında gerçekleşenin yanındaki aralık 95% Wilson aralığıdır; tahmin bu aralığın dışındaysa bant "dışında" diye işaretlenir (ortalama sapma düşük olasılık bantlarındaki hatayı gizleyebilir).

### Kalibrasyon: MS (her seçim ayrı) (ortalama sapma %0.8)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 127 | %6.6 | %0.8 (%0.1-4.3) | dışında |
| %10-20 | 358 | %16.0 | %15.9 (%12.5-20.1) | aralıkta |
| %20-30 | 918 | %25.1 | %25.2 (%22.5-28.1) | aralıkta |
| %30-40 | 408 | %34.4 | %33.8 (%29.4-38.5) | aralıkta |
| %40-50 | 277 | %45.0 | %46.9 (%41.1-52.8) | aralıkta |
| %50-60 | 195 | %54.7 | %55.4 (%48.4-62.2) | aralıkta |
| %60-70 | 118 | %64.4 | %64.4 (%55.4-72.5) | aralıkta |
| %70-80 | 75 | %74.8 | %74.7 (%63.8-83.1) | aralıkta |
| %80-90 | 40 | %85.2 | %92.5 (%80.1-97.4) | aralıkta |
| %90-100 | 7 | %93.1 | %100.0 (%64.6-100.0) | aralıkta |

### Kalibrasyon: 2.5 Üst (ortalama sapma %2.6)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %20-30 | 5 | %29.1 | %0.0 (%0.0-43.4) | aralıkta |
| %30-40 | 38 | %36.2 | %36.8 (%23.4-52.7) | aralıkta |
| %40-50 | 146 | %46.2 | %42.5 (%34.7-50.6) | aralıkta |
| %50-60 | 268 | %54.7 | %51.5 (%45.5-57.4) | aralıkta |
| %60-70 | 141 | %64.2 | %64.5 (%56.4-72.0) | aralıkta |
| %70-80 | 55 | %73.9 | %72.7 (%59.8-82.7) | aralıkta |
| %80-90 | 9 | %82.5 | %88.9 (%56.5-98.0) | aralıkta |

### Kalibrasyon: KG Var (ortalama sapma %2.0)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %30-40 | 21 | %37.9 | %47.6 (%28.3-67.6) | aralıkta |
| %40-50 | 120 | %46.1 | %45.8 (%37.2-54.7) | aralıkta |
| %50-60 | 376 | %55.1 | %53.7 (%48.7-58.7) | aralıkta |
| %60-70 | 128 | %63.3 | %59.4 (%50.7-67.5) | aralıkta |
| %70-80 | 17 | %72.9 | %76.5 (%52.7-90.4) | aralıkta |

### Kalibrasyon: İY/MS (her seçim ayrı) (ortalama sapma %0.3)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 4241 | %4.4 | %4.3 (%3.7-4.9) | aralıkta |
| %10-20 | 2222 | %14.7 | %14.5 (%13.1-16.1) | aralıkta |
| %20-30 | 542 | %23.9 | %23.6 (%20.2-27.4) | aralıkta |
| %30-40 | 239 | %34.4 | %35.6 (%29.8-41.8) | aralıkta |
| %40-50 | 110 | %44.1 | %46.4 (%37.3-55.6) | aralıkta |
| %50-60 | 53 | %54.0 | %60.4 (%46.9-72.4) | aralıkta |
| %60-70 | 31 | %64.1 | %74.2 (%56.8-86.3) | aralıkta |
| %70-80 | 5 | %74.5 | %60.0 (%23.1-88.2) | aralıkta |

### Kalibrasyon: İki Yarıda KG Var (ortalama sapma %0.9)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 596 | %5.6 | %5.0 (%3.5-7.1) | aralıkta |
| %10-20 | 54 | %12.1 | %7.4 (%2.9-17.6) | aralıkta |

### Kalibrasyon: 5.5 Üst (ortalama sapma %1.5)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 440 | %5.8 | %4.8 (%3.1-7.2) | aralıkta |
| %10-20 | 116 | %13.5 | %16.4 (%10.7-24.2) | aralıkta |
| %20-30 | 20 | %23.0 | %25.0 (%11.2-46.9) | aralıkta |
| %30-40 | 2 | %32.5 | %50.0 (%9.5-90.5) | aralıkta |

## Seçimler: CLV ve sanal kâr/zarar (sabit 1 birim)

CLV: alınan oran × kapanış adil olasılığı − 1 (pozitif = kapanıştan iyi fiyat alındı). Uzun vadede kârı en iyi öngören ölçü budur; kâr/zarar çok daha gürültülüdür.

| Tür | Seçim | Sonuçlanan | Tutan | Ort. oran | Kâr (birim) | ROI | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 4 | 4 | 1 | 3.54 | -1.95 | −%48.8 ±100.4 | −%26.80 ±5.28 (n 2) |
| Düşük eşikli ayrı liste (EV ≥ -%8; değer değil, beklenen getiri eksi) | 11 | 1 | 0 | 6.61 | -1.00 | −%100.0 ±0.0 | −%16.77 ±3.71 (n 6) |
| Maç başına en olası seçenek (bilgi, oynanmaz) | 1038 | 797 | 394 | 1.72 | -183.00 | −%23.0 ±5.9 | −%17.97 ±0.37 (n 938) |
| Motor değerli seçimi (kayıt anındaki eşik) | 4 | 4 | 1 | 3.54 | -1.95 | −%48.8 ±100.4 | −%26.80 ±5.28 (n 2) |
| Anlık Nesine gecikme uyarısı (taze borsa fiyatına göre ≥ %4) | 1 | 1 | 0 | 2.55 | -1.00 | −%100.0 ±0.0 | - (n 0) |
| Yarı Motoru değerli seçimi (İY, İY/MS; kayıt anındaki eşik) | 1 | 1 | 0 | 6.55 | -1.00 | −%100.0 ±0.0 | −%21.20 (n 1) |

### 1,80 dahil, 5,00 hariç seçimler

Aynı seçim farklı türlerde yer alabilir. Satırlar toplanmaz. İsabet ve ROI yalnız sonuçlanan seçimleri, CLV ise sonraki fiyatı bulunan seçimleri kapsar. Az sayıda seçimden kalıcı avantaj çıkarılamaz.

| Tür | Sonuçlanan | İsabet | ROI | CLV sayısı | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 3 | %33.3 | −%31.7 | 1 | −%29.50 |
| Düşük eşikli ayrı liste (EV ≥ -%8; değer değil, beklenen getiri eksi) | 0 | - | - | 5 | −%18.06 |
| Maç başına en olası seçenek (bilgi, oynanmaz) | 124 | %27.4 | −%30.4 | 131 | −%20.48 |
| Motor değerli seçimi (kayıt anındaki eşik) | 3 | %33.3 | −%31.7 | 1 | −%29.50 |
| Anlık Nesine gecikme uyarısı (taze borsa fiyatına göre ≥ %4) | 1 | %0.0 | −%100.0 | 0 | - |

> Sonuçlanan seçim 200'den az olan türlerde ROI tamamen şansa açık; ± aralığı sıfırı içeriyorsa kâr da zarar da kanıt değildir.

## İlk 11 güncellemesi

Geç veya zamanı doğrulanamayan 20 maç ölçüm dışında. Maç öncesi ilk 11 kaydı olan maç: 258; eksik etkisi uygulanan (fiyat ilk 11'den önce alınmış ve düzenli oyuncu eksiği var): 6. Fark: güncel tahminin log-loss'u − ilk tahminin (negatif = güncelleme iyileştirdi). Üreten: `scripts/ilk11_guncelle.py`.

- 235: kadro öncesi olduğu doğrulanmayan fiyat.
- 17: takım geçmişi yetersiz (en az 5 önceki ilk 11 gerekli).

75 dakikalık muhafazakâr sınırı geçmek, fiyatın kadroyu kesin içerdiğini kanıtlamaz.

| Pazar | Maç | Log-loss farkı |
| --- | ---: | ---: |
| MS (1X2) | 6 | +0.0017 ±0.0198 |
| 2.5 Alt/Üst | 2 | +0.0012 ±0.0095 |
| KG | 2 | -0.0030 ±0.0001 |
| İY (1X2) | 6 | -0.0038 ±0.0115 |

### Erken fiyatla kadro deneyi

41 maç önü eşleştirme; 39 doğrulanmış sonuç. Aynı erken fiyatla kadrolu/kadrosuz tahmin; en güncel tahminle kıyas değildir. Yalnız yeni zaman damgalı kayıtlar. Ana tahmin ve seçimler değiştirilmez.

| Pazar | Maç | Log-loss farkı |
| --- | ---: | ---: |
| MS (1X2) | 39 | +0.0005 ±0.0085 |
| 2.5 Alt/Üst | 39 | -0.0000 ±0.0070 |
| KG | 39 | -0.0005 ±0.0053 |
| İY (1X2) | 39 | -0.0034 ±0.0070 |
