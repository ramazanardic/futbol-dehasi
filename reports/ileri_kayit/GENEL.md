# İleriye dönük kayıt: tüm dönem

Maçlar başlamadan önce kaydedilen tahminlerin gerçek sonuçlarla karşılaştırması. Kaynak: `data/ileri_kayit/`, üreten: `scripts/ileri_kayit.py` (`ileri-kayit` iş akışı). Haftalık dosyalar: `haftalik/`. Aynı anda kaydedilen oran kıyası: [PIYASA.md](PIYASA.md). [Günlük ilk 1, 3, 5 ve 10](GUNLUK_SIRALAMA.md). Pazar pazar kör test: [KOR_PAZAR.md](KOR_PAZAR.md). Yarı pazarlarında Nesine oranının kapanışa göre değeri: [YARI_KAPANIS.md](YARI_KAPANIS.md).

**Maç önü veri kanıtı:** ESPN ilk 11 352 maç (mevki bilgisi kullanılabilir 281 maç); Premier League FPL durum bilgisi 14 maç. Ham gözlemler `mac_onu.jsonl` dosyalarında; tahmin başarısı sayımına dahil değil.

Pro Motoru maç öncesi 1X2 kaydı: 234. Aynı karar penceresinde sonuçlanan ortak maç: 121. Ortak maçlarda log-loss (Pro / Kapanış): 0.9399 / 0.9446. Eşli fark: örneklem küçük (en az 500 eşli maç gerekir): üstünlük iddiası yok.

**Pro ek lig deneyi:** 4 zaman damgalı kayıt (ARG: 1, USA: 3). Yalnız önceki skorlar; ana performansa ve seçimlere dahil değildir. Ham kayıt: `pro_golge.jsonl`.

[Günlük karneler](gunluk/) · [Haftalık karneler](haftalik/) · [Aylık karneler](aylik/) · [Motor ve oran paneli](PANEL.md)

Kayıtlı maç: 1192, sonucu doğrulanan: 991, sonuç bekleyen ya da doğrulanamayan: 201. Seçim: 1081.
LiveScore üzerinden doğrulanan sonuç: 446.
Nesine sonuç akışından (ev bilgisayarı, maç koduyla) doğrulanan sonuç: 37.
İki kaynak bağlantısıyla elle doğrulanan sonuç: 28.
İlk yarı skoru doğrulanan: 977/991 (İY, İY/MS ve yarı seçimleri yalnız bunlarda sonuçlanır).
Çalışma: 256; Nesine erişilemeyen: 0; ESPN günü okunamayan: 0.
Son sonuç turu (2026-12-19T20:23:10+00:00): 190 arandı, 12 eklendi; 176 bitmiş ESPN maçına eşleşmedi, 4 skor teyidi yok, 0 özet erişim hatası.
Son tur saatine göre açık kayıtlar: 5 başlamamış, 18 ilk 90 dakikada, 178 arama penceresinde ama doğrulanmamış, 0 arama penceresinden eski.

## Pazar bazında isabet ve kalibrasyon

İlk kayıtlar kullanılır. Yarı Motoru, Kapanış Motoru’nun skor dağılımını kullanır. Son iki sütun yalnızca her iki tarafta da fiyat veya tahmin bulunan aynı maçları karşılaştırır. Brier ve log-loss için düşük değer daha iyidir. Taban: hep en sık sonucu söyleyen tahminin isabeti; nadir pazarlarda (5.5/6.5 Üst gibi) isabet bu tabandan ibaret olabilir. Beceri: dönemin gerçek frekanslarını sabit tahmin etmeye göre Brier beceri skoru (0 = tabandan iyi değil, pozitif = daha iyi).

| Motor | Pazar | Maç | İsabet | Taban | Beceri | Brier | Log-loss | Ortak maç | Ortak log-loss (motor / piyasa) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Kapanış | MS (1X2) | 991 | %53.9 ±3.1 | %43.4 | +0.124 | 0.570 | 0.957 | 977 | 0.956 / 0.950 |
| Kapanış | 1.5 Alt/Üst | 777 | %77.5 ±2.9 | %77.5 | +0.020 | 0.342 | 0.524 | - | - |
| Kapanış | 2.5 Alt/Üst | 777 | %58.6 ±3.5 | %53.2 | +0.044 | 0.476 | 0.668 | 687 | 0.668 / 0.669 |
| Kapanış | 3.5 Alt/Üst | 777 | %67.2 ±3.3 | %65.8 | +0.047 | 0.429 | 0.620 | - | - |
| Kapanış | KG | 777 | %56.4 ±3.5 | %55.5 | +0.012 | 0.488 | 0.681 | - | - |
| Kapanış | Ev 1.5 Üst | 777 | %65.3 ±3.3 | %56.9 | +0.113 | 0.435 | 0.625 | - | - |
| Kapanış | Dep 1.5 Üst | 777 | %68.0 ±3.3 | %64.4 | +0.093 | 0.416 | 0.604 | - | - |
| Yarı | İY (1X2) | 977 | %45.6 ±3.1 | %37.6 | +0.062 | 0.620 | 1.023 | - | - |
| Yarı | 2Y (1X2) | 765 | %47.2 ±3.5 | %38.7 | +0.069 | 0.616 | 1.023 | - | - |
| Yarı | İY/MS | 977 | %34.0 ±3.0 | %26.2 | +0.055 | 0.793 | 1.855 | - | - |
| Yarı | İY 1.5 Üst | 765 | %64.1 ±3.4 | %64.3 | +0.013 | 0.453 | 0.645 | - | - |
| Yarı | 2Y 1.5 Üst | 765 | %55.9 ±3.5 | %53.9 | +0.016 | 0.489 | 0.682 | - | - |
| Yarı | İki Yarıda KG | 765 | %94.6 ±1.6 | %94.6 | +0.003 | 0.101 | 0.207 | - | - |
| Yarı | 5.5 Alt/Üst | 693 | %92.5 ±2.0 | %92.5 | +0.047 | 0.132 | 0.247 | - | - |
| Yarı | 6.5 Alt/Üst | 693 | %97.5 ±1.2 | %97.5 | +0.025 | 0.047 | 0.108 | - | - |
| Yarı | İY 0.5 Üst | 170 | %76.5 ±6.4 | %76.5 | -0.002 | 0.361 | 0.545 | - | - |
| Yarı | İY KG | 170 | %77.6 ±6.3 | %77.6 | -0.005 | 0.349 | 0.533 | - | - |
| Yarı | 2Y KG | 170 | %71.8 ±6.8 | %71.8 | +0.008 | 0.402 | 0.592 | - | - |
| Yarı | İki Yarıda 1.5 Üst | 170 | %79.4 ±6.1 | %79.4 | +0.007 | 0.325 | 0.503 | - | - |
| Yarı | Gol aralığı | 170 | %42.9 ±7.4 | %43.5 | +0.000 | 0.680 | 1.231 | - | - |
| Yarı | İY skoru | 681 | %28.2 ±3.4 | %26.4 | +0.019 | 0.819 | 1.988 | - | - |
| Yarı | 2Y skoru | 681 | %20.9 ±3.1 | %21.6 | +0.005 | 0.870 | 2.272 | - | - |

Kalibrasyon tablolarında gerçekleşenin yanındaki aralık 95% Wilson aralığıdır; tahmin bu aralığın dışındaysa bant "dışında" diye işaretlenir (ortalama sapma düşük olasılık bantlarındaki hatayı gizleyebilir).

### Kalibrasyon: MS (her seçim ayrı) (ortalama sapma %0.8)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 138 | %6.6 | %2.2 (%0.7-6.2) | dışında |
| %10-20 | 410 | %16.1 | %16.1 (%12.9-20.0) | aralıkta |
| %20-30 | 1101 | %25.1 | %25.5 (%23.0-28.2) | aralıkta |
| %30-40 | 488 | %34.4 | %33.6 (%29.6-37.9) | aralıkta |
| %40-50 | 323 | %45.0 | %45.8 (%40.5-51.3) | aralıkta |
| %50-60 | 242 | %54.7 | %55.0 (%48.7-61.1) | aralıkta |
| %60-70 | 140 | %64.4 | %65.0 (%56.8-72.4) | aralıkta |
| %70-80 | 80 | %74.9 | %73.8 (%63.2-82.1) | aralıkta |
| %80-90 | 42 | %85.1 | %90.5 (%77.9-96.2) | aralıkta |
| %90-100 | 9 | %92.8 | %88.9 (%56.5-98.0) | aralıkta |

### Kalibrasyon: 2.5 Üst (ortalama sapma %3.0)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %20-30 | 5 | %29.1 | %0.0 (%0.0-43.4) | aralıkta |
| %30-40 | 42 | %36.4 | %40.5 (%27.0-55.5) | aralıkta |
| %40-50 | 167 | %46.2 | %41.3 (%34.1-48.9) | aralıkta |
| %50-60 | 324 | %54.7 | %52.2 (%46.7-57.5) | aralıkta |
| %60-70 | 171 | %64.2 | %62.6 (%55.1-69.5) | aralıkta |
| %70-80 | 59 | %74.0 | %72.9 (%60.4-82.6) | aralıkta |
| %80-90 | 9 | %82.5 | %88.9 (%56.5-98.0) | aralıkta |

### Kalibrasyon: KG Var (ortalama sapma %0.8)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %30-40 | 21 | %37.9 | %47.6 (%28.3-67.6) | aralıkta |
| %40-50 | 130 | %46.2 | %47.7 (%39.3-56.2) | aralıkta |
| %50-60 | 452 | %55.1 | %54.6 (%50.0-59.2) | aralıkta |
| %60-70 | 156 | %63.4 | %63.5 (%55.7-70.6) | aralıkta |
| %70-80 | 18 | %72.9 | %72.2 (%49.1-87.5) | aralıkta |

### Kalibrasyon: İY/MS (her seçim ayrı) (ortalama sapma %0.2)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 4985 | %4.4 | %4.5 (%4.0-5.1) | aralıkta |
| %10-20 | 2651 | %14.7 | %14.5 (%13.2-15.9) | aralıkta |
| %20-30 | 640 | %23.8 | %23.6 (%20.5-27.0) | aralıkta |
| %30-40 | 291 | %34.3 | %34.4 (%29.1-40.0) | aralıkta |
| %40-50 | 129 | %43.9 | %44.2 (%35.9-52.8) | aralıkta |
| %50-60 | 59 | %54.1 | %57.6 (%44.9-69.4) | aralıkta |
| %60-70 | 31 | %64.1 | %74.2 (%56.8-86.3) | aralıkta |
| %70-80 | 7 | %74.1 | %42.9 (%15.8-75.0) | aralıkta |

### Kalibrasyon: İki Yarıda KG Var (ortalama sapma %0.9)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 703 | %5.7 | %5.3 (%3.8-7.2) | aralıkta |
| %10-20 | 62 | %12.1 | %6.5 (%2.5-15.4) | aralıkta |

### Kalibrasyon: 5.5 Üst (ortalama sapma %1.0)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 531 | %5.8 | %4.9 (%3.4-7.1) | aralıkta |
| %10-20 | 138 | %13.3 | %14.5 (%9.6-21.3) | aralıkta |
| %20-30 | 22 | %23.0 | %22.7 (%10.1-43.4) | aralıkta |
| %30-40 | 2 | %32.5 | %50.0 (%9.5-90.5) | aralıkta |

## Seçimler: CLV ve sanal kâr/zarar (sabit 1 birim)

CLV: alınan oran × kapanış adil olasılığı − 1 (pozitif = kapanıştan iyi fiyat alındı). Uzun vadede kârı en iyi öngören ölçü budur; kâr/zarar çok daha gürültülüdür.

| Tür | Seçim | Sonuçlanan | Tutan | Ort. oran | Kâr (birim) | ROI | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 4 | 4 | 1 | 3.54 | -1.95 | −%48.8 ±100.4 | −%26.80 ±5.28 (n 2) |
| Düşük eşikli ayrı liste (EV ≥ -%8; değer değil, beklenen getiri eksi) | 12 | 9 | 1 | 6.63 | -6.05 | −%67.2 ±64.2 | −%24.53 ±9.77 (n 8) |
| Maç başına en olası seçenek (bilgi, oynanmaz) | 1059 | 960 | 492 | 1.67 | -203.60 | −%21.2 ±5.2 | −%18.00 ±0.37 (n 961) |
| Motor değerli seçimi (kayıt anındaki eşik) | 4 | 4 | 1 | 3.54 | -1.95 | −%48.8 ±100.4 | −%26.80 ±5.28 (n 2) |
| Anlık Nesine gecikme uyarısı (taze borsa fiyatına göre ≥ %4) | 1 | 1 | 0 | 2.55 | -1.00 | −%100.0 ±0.0 | - (n 0) |
| Yarı Motoru değerli seçimi (İY, İY/MS; kayıt anındaki eşik) | 1 | 1 | 0 | 6.55 | -1.00 | −%100.0 ±0.0 | −%21.20 (n 1) |

### 1,80 dahil, 5,00 hariç seçimler

Aynı seçim farklı türlerde yer alabilir. Satırlar toplanmaz. İsabet ve ROI yalnız sonuçlanan seçimleri, CLV ise sonraki fiyatı bulunan seçimleri kapsar. Az sayıda seçimden kalıcı avantaj çıkarılamaz.

| Tür | Sonuçlanan | İsabet | ROI | CLV sayısı | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 3 | %33.3 | −%31.7 | 1 | −%29.50 |
| Düşük eşikli ayrı liste (EV ≥ -%8; değer değil, beklenen getiri eksi) | 5 | %20.0 | −%41.0 | 6 | −%22.37 |
| Maç başına en olası seçenek (bilgi, oynanmaz) | 134 | %29.9 | −%26.5 | 132 | −%20.49 |
| Motor değerli seçimi (kayıt anındaki eşik) | 3 | %33.3 | −%31.7 | 1 | −%29.50 |
| Anlık Nesine gecikme uyarısı (taze borsa fiyatına göre ≥ %4) | 1 | %0.0 | −%100.0 | 0 | - |

> Sonuçlanan seçim 200'den az olan türlerde ROI tamamen şansa açık; ± aralığı sıfırı içeriyorsa kâr da zarar da kanıt değildir.

## İlk 11 güncellemesi

Geç veya zamanı doğrulanamayan 21 maç ölçüm dışında. Maç öncesi ilk 11 kaydı olan maç: 372; eksik etkisi uygulanan (fiyat ilk 11'den önce alınmış ve düzenli oyuncu eksiği var): 6. Fark: güncel tahminin log-loss'u − ilk tahminin (negatif = güncelleme iyileştirdi). Üreten: `scripts/ilk11_guncelle.py`.

- 334: kadro öncesi olduğu doğrulanmayan fiyat.
- 32: takım geçmişi yetersiz (en az 5 önceki ilk 11 gerekli).

75 dakikalık muhafazakâr sınırı geçmek, fiyatın kadroyu kesin içerdiğini kanıtlamaz.

| Pazar | Maç | Log-loss farkı |
| --- | ---: | ---: |
| MS (1X2) | 6 | +0.0017 ±0.0198 |
| 2.5 Alt/Üst | 2 | +0.0012 ±0.0095 |
| KG | 2 | -0.0030 ±0.0001 |
| İY (1X2) | 6 | -0.0038 ±0.0115 |

### Erken fiyatla kadro deneyi

140 maç önü eşleştirme; 126 doğrulanmış sonuç. Aynı erken fiyatla kadrolu/kadrosuz tahmin; en güncel tahminle kıyas değildir. Yalnız yeni zaman damgalı kayıtlar. Ana tahmin ve seçimler değiştirilmez.

| Pazar | Maç | Log-loss farkı |
| --- | ---: | ---: |
| MS (1X2) | 126 | +0.0021 ±0.0045 |
| 2.5 Alt/Üst | 126 | +0.0014 ±0.0046 |
| KG | 126 | -0.0011 ±0.0029 |
| İY (1X2) | 126 | -0.0002 ±0.0035 |
