# İleriye dönük kayıt: tüm dönem

Maçlar başlamadan önce kaydedilen tahminlerin gerçek sonuçlarla karşılaştırması. Kaynak: `data/ileri_kayit/`, üreten: `scripts/ileri_kayit.py` (`ileri-kayit` iş akışı). Haftalık dosyalar: `haftalik/`. Aynı anda kaydedilen oran kıyası: [PIYASA.md](PIYASA.md). Pazar pazar kör test: [KOR_PAZAR.md](KOR_PAZAR.md). Yarı pazarlarında Nesine oranının kapanışa göre değeri: [YARI_KAPANIS.md](YARI_KAPANIS.md).

**Maç önü veri kanıtı:** ESPN ilk 11 237 maç (mevki bilgisi kullanılabilir 184 maç); Premier League FPL durum bilgisi 9 maç. Ham gözlemler `mac_onu.jsonl` dosyalarında; tahmin başarısı sayımına dahil değil.

Pro Motoru maç öncesi 1X2 kaydı: 192. Aynı karar penceresinde sonuçlanan ortak maç: 71. Ortak maçlarda log-loss (Pro / Kapanış): 0.9077 / 0.9182. Eşli fark: örneklem küçük (en az 500 eşli maç gerekir): üstünlük iddiası yok.

**Pro ek lig deneyi:** 4 zaman damgalı kayıt (ARG: 1, USA: 3). Yalnız önceki skorlar; ana performansa ve seçimlere dahil değildir. Ham kayıt: `pro_golge.jsonl`.

[Günlük karneler](gunluk/) · [Haftalık karneler](haftalik/) · [Aylık karneler](aylik/) · [Motor ve oran paneli](PANEL.md)

Kayıtlı maç: 1025, sonucu doğrulanan: 831, sonuç bekleyen ya da doğrulanamayan: 194. Seçim: 907.
LiveScore üzerinden doğrulanan sonuç: 395.
Nesine sonuç akışından (ev bilgisayarı, maç koduyla) doğrulanan sonuç: 37.
İki kaynak bağlantısıyla elle doğrulanan sonuç: 28.
İlk yarı skoru doğrulanan: 817/831 (İY, İY/MS ve yarı seçimleri yalnız bunlarda sonuçlanır).
Çalışma: 232; Nesine erişilemeyen: 0; ESPN günü okunamayan: 0.
Son sonuç turu (2026-12-19T06:22:12+00:00): 109 arandı, 3 eklendi; 103 bitmiş ESPN maçına eşleşmedi, 3 skor teyidi yok, 0 özet erişim hatası.
Son tur saatine göre açık kayıtlar: 80 başlamamış, 8 ilk 90 dakikada, 106 arama penceresinde ama doğrulanmamış, 0 arama penceresinden eski.

## Pazar bazında isabet ve kalibrasyon

İlk kayıtlar kullanılır. Yarı Motoru, Kapanış Motoru’nun skor dağılımını kullanır. Son iki sütun yalnızca her iki tarafta da fiyat veya tahmin bulunan aynı maçları karşılaştırır. Brier ve log-loss için düşük değer daha iyidir. Taban: hep en sık sonucu söyleyen tahminin isabeti; nadir pazarlarda (5.5/6.5 Üst gibi) isabet bu tabandan ibaret olabilir. Beceri: dönemin gerçek frekanslarını sabit tahmin etmeye göre Brier beceri skoru (0 = tabandan iyi değil, pozitif = daha iyi).

| Motor | Pazar | Maç | İsabet | Taban | Beceri | Brier | Log-loss | Ortak maç | Ortak log-loss (motor / piyasa) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Kapanış | MS (1X2) | 831 | %54.9 ±3.4 | %44.0 | +0.138 | 0.559 | 0.940 | 817 | 0.939 / 0.934 |
| Kapanış | 1.5 Alt/Üst | 652 | %77.0 ±3.2 | %77.0 | +0.024 | 0.346 | 0.528 | - | - |
| Kapanış | 2.5 Alt/Üst | 652 | %58.7 ±3.8 | %53.4 | +0.052 | 0.472 | 0.663 | 562 | 0.663 / 0.663 |
| Kapanış | 3.5 Alt/Üst | 652 | %67.9 ±3.6 | %66.4 | +0.051 | 0.423 | 0.614 | - | - |
| Kapanış | KG | 652 | %55.7 ±3.8 | %54.0 | +0.011 | 0.491 | 0.684 | - | - |
| Kapanış | Ev 1.5 Üst | 652 | %67.0 ±3.6 | %57.1 | +0.132 | 0.425 | 0.614 | - | - |
| Kapanış | Dep 1.5 Üst | 652 | %68.3 ±3.6 | %64.0 | +0.102 | 0.414 | 0.602 | - | - |
| Yarı | İY (1X2) | 817 | %46.5 ±3.4 | %36.5 | +0.067 | 0.618 | 1.021 | - | - |
| Yarı | 2Y (1X2) | 605 | %48.9 ±4.0 | %39.0 | +0.088 | 0.603 | 1.002 | - | - |
| Yarı | İY/MS | 817 | %35.3 ±3.3 | %27.5 | +0.063 | 0.781 | 1.820 | - | - |
| Yarı | İY 1.5 Üst | 640 | %65.3 ±3.7 | %65.2 | +0.021 | 0.445 | 0.636 | - | - |
| Yarı | 2Y 1.5 Üst | 640 | %55.6 ±3.8 | %53.6 | +0.012 | 0.491 | 0.684 | - | - |
| Yarı | İki Yarıda KG | 640 | %94.7 ±1.7 | %94.7 | +0.001 | 0.100 | 0.207 | - | - |
| Yarı | 5.5 Alt/Üst | 568 | %91.9 ±2.2 | %91.9 | +0.057 | 0.140 | 0.257 | - | - |
| Yarı | 6.5 Alt/Üst | 568 | %97.5 ±1.3 | %97.5 | +0.031 | 0.047 | 0.107 | - | - |
| Yarı | İY 0.5 Üst | 45 | %86.7 ±9.9 | %86.7 | -0.168 | 0.270 | 0.445 | - | - |
| Yarı | İY KG | 45 | %86.7 ±9.9 | %86.7 | -0.101 | 0.255 | 0.427 | - | - |
| Yarı | 2Y KG | 45 | %66.7 ±13.8 | %66.7 | -0.047 | 0.465 | 0.664 | - | - |
| Yarı | İki Yarıda 1.5 Üst | 45 | %82.2 ±11.2 | %82.2 | +0.023 | 0.286 | 0.463 | - | - |
| Yarı | Gol aralığı | 45 | %44.4 ±14.5 | %46.7 | -0.021 | 0.698 | 1.303 | - | - |
| Yarı | İY skoru | 556 | %28.1 ±3.7 | %26.3 | +0.019 | 0.816 | 1.969 | - | - |
| Yarı | 2Y skoru | 556 | %21.8 ±3.4 | %22.5 | +0.007 | 0.868 | 2.260 | - | - |

Kalibrasyon tablolarında gerçekleşenin yanındaki aralık 95% Wilson aralığıdır; tahmin bu aralığın dışındaysa bant "dışında" diye işaretlenir (ortalama sapma düşük olasılık bantlarındaki hatayı gizleyebilir).

### Kalibrasyon: MS (her seçim ayrı) (ortalama sapma %0.8)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 127 | %6.6 | %0.8 (%0.1-4.3) | dışında |
| %10-20 | 356 | %16.0 | %16.0 (%12.6-20.2) | aralıkta |
| %20-30 | 904 | %25.1 | %25.0 (%22.3-27.9) | aralıkta |
| %30-40 | 402 | %34.4 | %34.1 (%29.6-38.8) | aralıkta |
| %40-50 | 272 | %45.0 | %46.7 (%40.8-52.6) | aralıkta |
| %50-60 | 193 | %54.8 | %55.4 (%48.4-62.3) | aralıkta |
| %60-70 | 117 | %64.3 | %65.0 (%56.0-73.0) | aralıkta |
| %70-80 | 75 | %74.8 | %74.7 (%63.8-83.1) | aralıkta |
| %80-90 | 40 | %85.2 | %92.5 (%80.1-97.4) | aralıkta |
| %90-100 | 7 | %93.1 | %100.0 (%64.6-100.0) | aralıkta |

### Kalibrasyon: 2.5 Üst (ortalama sapma %2.6)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %20-30 | 5 | %29.1 | %0.0 (%0.0-43.4) | aralıkta |
| %30-40 | 37 | %36.1 | %37.8 (%24.1-53.9) | aralıkta |
| %40-50 | 143 | %46.2 | %42.7 (%34.8-50.9) | aralıkta |
| %50-60 | 265 | %54.7 | %51.7 (%45.7-57.6) | aralıkta |
| %60-70 | 138 | %64.3 | %63.8 (%55.5-71.3) | aralıkta |
| %70-80 | 55 | %73.9 | %72.7 (%59.8-82.7) | aralıkta |
| %80-90 | 9 | %82.5 | %88.9 (%56.5-98.0) | aralıkta |

### Kalibrasyon: KG Var (ortalama sapma %1.8)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %30-40 | 21 | %37.9 | %47.6 (%28.3-67.6) | aralıkta |
| %40-50 | 118 | %46.1 | %45.8 (%37.0-54.7) | aralıkta |
| %50-60 | 371 | %55.1 | %53.6 (%48.6-58.7) | aralıkta |
| %60-70 | 125 | %63.3 | %60.8 (%52.0-68.9) | aralıkta |
| %70-80 | 17 | %72.9 | %76.5 (%52.7-90.4) | aralıkta |

### Kalibrasyon: İY/MS (her seçim ayrı) (ortalama sapma %0.3)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 4195 | %4.4 | %4.3 (%3.7-5.0) | aralıkta |
| %10-20 | 2188 | %14.7 | %14.4 (%13.0-16.0) | aralıkta |
| %20-30 | 535 | %23.9 | %23.7 (%20.3-27.5) | aralıkta |
| %30-40 | 237 | %34.4 | %35.4 (%29.6-41.7) | aralıkta |
| %40-50 | 109 | %44.1 | %46.8 (%37.7-56.1) | aralıkta |
| %50-60 | 53 | %54.0 | %60.4 (%46.9-72.4) | aralıkta |
| %60-70 | 31 | %64.1 | %74.2 (%56.8-86.3) | aralıkta |
| %70-80 | 5 | %74.5 | %60.0 (%23.1-88.2) | aralıkta |

### Kalibrasyon: İki Yarıda KG Var (ortalama sapma %0.9)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 586 | %5.6 | %5.1 (%3.6-7.2) | aralıkta |
| %10-20 | 54 | %12.1 | %7.4 (%2.9-17.6) | aralıkta |

### Kalibrasyon: 5.5 Üst (ortalama sapma %1.4)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 430 | %5.7 | %4.9 (%3.2-7.4) | aralıkta |
| %10-20 | 116 | %13.5 | %16.4 (%10.7-24.2) | aralıkta |
| %20-30 | 20 | %23.0 | %25.0 (%11.2-46.9) | aralıkta |
| %30-40 | 2 | %32.5 | %50.0 (%9.5-90.5) | aralıkta |

## Seçimler: CLV ve sanal kâr/zarar (sabit 1 birim)

CLV: alınan oran × kapanış adil olasılığı − 1 (pozitif = kapanıştan iyi fiyat alındı). Uzun vadede kârı en iyi öngören ölçü budur; kâr/zarar çok daha gürültülüdür.

| Tür | Seçim | Sonuçlanan | Tutan | Ort. oran | Kâr (birim) | ROI | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 4 | 4 | 1 | 3.54 | -1.95 | −%48.8 ±100.4 | −%26.80 ±5.28 (n 2) |
| Düşük eşikli ayrı liste (EV ≥ -%8; değer değil, beklenen getiri eksi) | 6 | 0 | 0 | - | +0.00 | - | −%7.67 ±2.09 (n 4) |
| Maç başına en olası seçenek (bilgi, oynanmaz) | 891 | 790 | 390 | 1.72 | -181.81 | −%23.0 ±5.9 | −%18.04 ±0.42 (n 792) |
| Motor değerli seçimi (kayıt anındaki eşik) | 4 | 4 | 1 | 3.54 | -1.95 | −%48.8 ±100.4 | −%26.80 ±5.28 (n 2) |
| Anlık Nesine gecikme uyarısı (taze borsa fiyatına göre ≥ %4) | 1 | 1 | 0 | 2.55 | -1.00 | −%100.0 ±0.0 | - (n 0) |
| Yarı Motoru değerli seçimi (İY, İY/MS; kayıt anındaki eşik) | 1 | 1 | 0 | 6.55 | -1.00 | −%100.0 ±0.0 | −%21.20 (n 1) |

### 1,80 dahil, 5,00 hariç seçimler

Aynı seçim farklı türlerde yer alabilir. Satırlar toplanmaz. İsabet ve ROI yalnız sonuçlanan seçimleri, CLV ise sonraki fiyatı bulunan seçimleri kapsar. Az sayıda seçimden kalıcı avantaj çıkarılamaz.

| Tür | Sonuçlanan | İsabet | ROI | CLV sayısı | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 3 | %33.3 | −%31.7 | 1 | −%29.50 |
| Düşük eşikli ayrı liste (EV ≥ -%8; değer değil, beklenen getiri eksi) | 0 | - | - | 3 | −%6.79 |
| Maç başına en olası seçenek (bilgi, oynanmaz) | 124 | %27.4 | −%30.4 | 121 | −%20.69 |
| Motor değerli seçimi (kayıt anındaki eşik) | 3 | %33.3 | −%31.7 | 1 | −%29.50 |
| Anlık Nesine gecikme uyarısı (taze borsa fiyatına göre ≥ %4) | 1 | %0.0 | −%100.0 | 0 | - |

> Sonuçlanan seçim 200'den az olan türlerde ROI tamamen şansa açık; ± aralığı sıfırı içeriyorsa kâr da zarar da kanıt değildir.

## İlk 11 güncellemesi

Geç veya zamanı doğrulanamayan 20 maç ölçüm dışında. Maç öncesi ilk 11 kaydı olan maç: 256; eksik etkisi uygulanan (fiyat ilk 11'den önce alınmış ve düzenli oyuncu eksiği var): 6. Fark: güncel tahminin log-loss'u − ilk tahminin (negatif = güncelleme iyileştirdi). Üreten: `scripts/ilk11_guncelle.py`.

- 233: kadro öncesi olduğu doğrulanmayan fiyat.
- 17: takım geçmişi yetersiz (en az 5 önceki ilk 11 gerekli).

75 dakikalık muhafazakâr sınırı geçmek, fiyatın kadroyu kesin içerdiğini kanıtlamaz.

| Pazar | Maç | Log-loss farkı |
| --- | ---: | ---: |
| MS (1X2) | 6 | +0.0017 ±0.0198 |
| 2.5 Alt/Üst | 2 | +0.0012 ±0.0095 |
| KG | 2 | -0.0030 ±0.0001 |
| İY (1X2) | 6 | -0.0038 ±0.0115 |

### Erken fiyatla kadro deneyi

39 maç önü eşleştirme; 29 doğrulanmış sonuç. Aynı erken fiyatla kadrolu/kadrosuz tahmin; en güncel tahminle kıyas değildir. Yalnız yeni zaman damgalı kayıtlar. Ana tahmin ve seçimler değiştirilmez.

| Pazar | Maç | Log-loss farkı |
| --- | ---: | ---: |
| MS (1X2) | 29 | -0.0034 ±0.0089 |
| 2.5 Alt/Üst | 29 | +0.0023 ±0.0078 |
| KG | 29 | -0.0028 ±0.0043 |
| İY (1X2) | 29 | -0.0050 ±0.0084 |
