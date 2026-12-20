# İleriye dönük kayıt: tüm dönem

Maçlar başlamadan önce kaydedilen tahminlerin gerçek sonuçlarla karşılaştırması. Kaynak: `data/ileri_kayit/`, üreten: `scripts/ileri_kayit.py` (`ileri-kayit` iş akışı). Haftalık dosyalar: `haftalik/`. Aynı anda kaydedilen oran kıyası: [PIYASA.md](PIYASA.md). [Günlük ilk 1, 3, 5 ve 10](GUNLUK_SIRALAMA.md). Pazar pazar kör test: [KOR_PAZAR.md](KOR_PAZAR.md). Yarı pazarlarında Nesine oranının kapanışa göre değeri: [YARI_KAPANIS.md](YARI_KAPANIS.md).

**Maç önü veri kanıtı:** ESPN ilk 11 354 maç (mevki bilgisi kullanılabilir 282 maç); Premier League FPL durum bilgisi 14 maç. Ham gözlemler `mac_onu.jsonl` dosyalarında; tahmin başarısı sayımına dahil değil.

Pro Motoru maç öncesi 1X2 kaydı: 266. Aynı karar penceresinde sonuçlanan ortak maç: 127. Ortak maçlarda log-loss (Pro / Kapanış): 0.9615 / 0.9626. Eşli fark: örneklem küçük (en az 500 eşli maç gerekir): üstünlük iddiası yok.

**Pro ek lig deneyi:** 4 zaman damgalı kayıt (ARG: 1, USA: 3). Yalnız önceki skorlar; ana performansa ve seçimlere dahil değildir. Ham kayıt: `pro_golge.jsonl`.

[Günlük karneler](gunluk/) · [Haftalık karneler](haftalik/) · [Aylık karneler](aylik/) · [Motor ve oran paneli](PANEL.md)

Kayıtlı maç: 1341, sonucu doğrulanan: 1013, sonuç bekleyen ya da doğrulanamayan: 328. Seçim: 1189.
LiveScore üzerinden doğrulanan sonuç: 449.
Nesine sonuç akışından (ev bilgisayarı, maç koduyla) doğrulanan sonuç: 37.
İki kaynak bağlantısıyla elle doğrulanan sonuç: 28.
İlk yarı skoru doğrulanan: 999/1013 (İY, İY/MS ve yarı seçimleri yalnız bunlarda sonuçlanır).
Çalışma: 273; Nesine erişilemeyen: 0; ESPN günü okunamayan: 0.
Son sonuç turu (2026-12-20T08:24:58+00:00): 182 arandı, 0 eklendi; 178 bitmiş ESPN maçına eşleşmedi, 4 skor teyidi yok, 0 özet erişim hatası.
Son tur saatine göre açık kayıtlar: 144 başlamamış, 2 ilk 90 dakikada, 182 arama penceresinde ama doğrulanmamış, 0 arama penceresinden eski.

## Pazar bazında isabet ve kalibrasyon

İlk kayıtlar kullanılır. Yarı Motoru, Kapanış Motoru’nun skor dağılımını kullanır. Son iki sütun yalnızca her iki tarafta da fiyat veya tahmin bulunan aynı maçları karşılaştırır. Brier ve log-loss için düşük değer daha iyidir. Taban: hep en sık sonucu söyleyen tahminin isabeti; nadir pazarlarda (5.5/6.5 Üst gibi) isabet bu tabandan ibaret olabilir. Beceri: dönemin gerçek frekanslarını sabit tahmin etmeye göre Brier beceri skoru (0 = tabandan iyi değil, pozitif = daha iyi).

| Motor | Pazar | Maç | İsabet | Taban | Beceri | Brier | Log-loss | Ortak maç | Ortak log-loss (motor / piyasa) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Kapanış | MS (1X2) | 1013 | %53.8 ±3.1 | %43.3 | +0.126 | 0.569 | 0.955 | 999 | 0.954 / 0.948 |
| Kapanış | 1.5 Alt/Üst | 791 | %77.5 ±2.9 | %77.5 | +0.019 | 0.342 | 0.524 | - | - |
| Kapanış | 2.5 Alt/Üst | 791 | %58.5 ±3.4 | %53.2 | +0.042 | 0.477 | 0.669 | 701 | 0.669 / 0.670 |
| Kapanış | 3.5 Alt/Üst | 791 | %66.9 ±3.3 | %65.6 | +0.041 | 0.433 | 0.624 | - | - |
| Kapanış | KG | 791 | %56.4 ±3.5 | %55.4 | +0.012 | 0.488 | 0.681 | - | - |
| Kapanış | Ev 1.5 Üst | 791 | %65.0 ±3.3 | %56.9 | +0.111 | 0.436 | 0.626 | - | - |
| Kapanış | Dep 1.5 Üst | 791 | %67.6 ±3.3 | %64.1 | +0.092 | 0.418 | 0.605 | - | - |
| Yarı | İY (1X2) | 999 | %45.8 ±3.1 | %37.8 | +0.064 | 0.618 | 1.020 | - | - |
| Yarı | 2Y (1X2) | 787 | %47.3 ±3.5 | %38.5 | +0.071 | 0.615 | 1.022 | - | - |
| Yarı | İY/MS | 999 | %34.1 ±2.9 | %26.2 | +0.057 | 0.791 | 1.847 | - | - |
| Yarı | İY 1.5 Üst | 779 | %63.7 ±3.4 | %63.8 | +0.012 | 0.456 | 0.648 | - | - |
| Yarı | 2Y 1.5 Üst | 779 | %55.7 ±3.5 | %54.0 | +0.012 | 0.491 | 0.684 | - | - |
| Yarı | İki Yarıda KG | 779 | %94.4 ±1.6 | %94.4 | +0.002 | 0.106 | 0.216 | - | - |
| Yarı | 5.5 Alt/Üst | 707 | %92.5 ±1.9 | %92.5 | +0.044 | 0.133 | 0.248 | - | - |
| Yarı | 6.5 Alt/Üst | 707 | %97.6 ±1.1 | %97.6 | +0.022 | 0.046 | 0.106 | - | - |
| Yarı | İY 0.5 Üst | 184 | %76.1 ±6.2 | %76.1 | -0.006 | 0.366 | 0.552 | - | - |
| Yarı | İY KG | 184 | %76.6 ±6.1 | %76.6 | -0.012 | 0.362 | 0.550 | - | - |
| Yarı | 2Y KG | 184 | %71.7 ±6.5 | %71.7 | +0.004 | 0.404 | 0.594 | - | - |
| Yarı | İki Yarıda 1.5 Üst | 184 | %79.3 ±5.8 | %79.3 | -0.008 | 0.330 | 0.513 | - | - |
| Yarı | Gol aralığı | 184 | %41.8 ±7.1 | %42.9 | -0.007 | 0.687 | 1.246 | - | - |
| Yarı | İY skoru | 695 | %28.1 ±3.3 | %26.5 | +0.019 | 0.820 | 1.993 | - | - |
| Yarı | 2Y skoru | 695 | %21.0 ±3.0 | %21.7 | +0.005 | 0.870 | 2.275 | - | - |

Kalibrasyon tablolarında gerçekleşenin yanındaki aralık 95% Wilson aralığıdır; tahmin bu aralığın dışındaysa bant "dışında" diye işaretlenir (ortalama sapma düşük olasılık bantlarındaki hatayı gizleyebilir).

### Kalibrasyon: MS (her seçim ayrı) (ortalama sapma %0.8)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 144 | %6.5 | %2.1 (%0.7-5.9) | dışında |
| %10-20 | 418 | %16.1 | %16.0 (%12.8-19.9) | aralıkta |
| %20-30 | 1123 | %25.1 | %25.6 (%23.2-28.3) | aralıkta |
| %30-40 | 498 | %34.4 | %33.5 (%29.5-37.8) | aralıkta |
| %40-50 | 331 | %44.9 | %45.0 (%39.7-50.4) | aralıkta |
| %50-60 | 248 | %54.7 | %55.2 (%49.0-61.3) | aralıkta |
| %60-70 | 142 | %64.4 | %65.5 (%57.4-72.8) | aralıkta |
| %70-80 | 82 | %74.9 | %74.4 (%64.0-82.6) | aralıkta |
| %80-90 | 43 | %85.1 | %90.7 (%78.4-96.3) | aralıkta |
| %90-100 | 10 | %93.2 | %90.0 (%59.6-98.2) | aralıkta |

### Kalibrasyon: 2.5 Üst (ortalama sapma %2.9)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %20-30 | 6 | %29.1 | %16.7 (%3.0-56.4) | aralıkta |
| %30-40 | 43 | %36.4 | %39.5 (%26.4-54.4) | aralıkta |
| %40-50 | 169 | %46.2 | %41.4 (%34.3-49.0) | aralıkta |
| %50-60 | 331 | %54.8 | %52.6 (%47.2-57.9) | aralıkta |
| %60-70 | 173 | %64.2 | %61.8 (%54.4-68.8) | aralıkta |
| %70-80 | 59 | %74.0 | %72.9 (%60.4-82.6) | aralıkta |
| %80-90 | 10 | %82.7 | %90.0 (%59.6-98.2) | aralıkta |

### Kalibrasyon: KG Var (ortalama sapma %0.8)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %30-40 | 23 | %37.6 | %43.5 (%25.6-63.2) | aralıkta |
| %40-50 | 131 | %46.1 | %48.1 (%39.7-56.6) | aralıkta |
| %50-60 | 456 | %55.2 | %54.8 (%50.2-59.3) | aralıkta |
| %60-70 | 163 | %63.3 | %62.6 (%54.9-69.6) | aralıkta |
| %70-80 | 18 | %72.9 | %72.2 (%49.1-87.5) | aralıkta |

### Kalibrasyon: İY/MS (her seçim ayrı) (ortalama sapma %0.2)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 5099 | %4.4 | %4.4 (%3.9-5.0) | aralıkta |
| %10-20 | 2709 | %14.7 | %14.5 (%13.3-15.9) | aralıkta |
| %20-30 | 654 | %23.9 | %23.5 (%20.5-26.9) | aralıkta |
| %30-40 | 299 | %34.3 | %35.1 (%29.9-40.7) | aralıkta |
| %40-50 | 130 | %44.0 | %43.8 (%35.6-52.4) | aralıkta |
| %50-60 | 60 | %54.1 | %58.3 (%45.7-69.9) | aralıkta |
| %60-70 | 32 | %64.0 | %75.0 (%57.9-86.7) | aralıkta |
| %70-80 | 7 | %74.1 | %42.9 (%15.8-75.0) | aralıkta |
| %80-90 | 1 | %82.2 | %100.0 (%20.7-100.0) | aralıkta |

### Kalibrasyon: İki Yarıda KG Var (ortalama sapma %0.6)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 715 | %5.7 | %5.6 (%4.1-7.5) | aralıkta |
| %10-20 | 64 | %12.0 | %6.2 (%2.5-15.0) | aralıkta |

### Kalibrasyon: 5.5 Üst (ortalama sapma %0.9)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 542 | %5.8 | %5.0 (%3.4-7.2) | aralıkta |
| %10-20 | 140 | %13.3 | %14.3 (%9.4-21.0) | aralıkta |
| %20-30 | 22 | %23.0 | %22.7 (%10.1-43.4) | aralıkta |
| %30-40 | 3 | %32.0 | %33.3 (%6.1-79.2) | aralıkta |

## Seçimler: CLV ve sanal kâr/zarar (sabit 1 birim)

CLV: alınan oran × kapanış adil olasılığı − 1 (pozitif = kapanıştan iyi fiyat alındı). Uzun vadede kârı en iyi öngören ölçü budur; kâr/zarar çok daha gürültülüdür.

| Tür | Seçim | Sonuçlanan | Tutan | Ort. oran | Kâr (birim) | ROI | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 4 | 4 | 1 | 3.54 | -1.95 | −%48.8 ±100.4 | −%26.80 ±5.28 (n 2) |
| Düşük eşikli ayrı liste (EV ≥ -%8; değer değil, beklenen getiri eksi) | 12 | 11 | 1 | 6.54 | -8.05 | −%73.2 ±52.6 | −%24.53 ±9.77 (n 8) |
| Maç başına en olası seçenek (bilgi, oynanmaz) | 1167 | 981 | 508 | 1.67 | -201.52 | −%20.5 ±5.2 | −%17.93 ±0.33 (n 1061) |
| Motor değerli seçimi (kayıt anındaki eşik) | 4 | 4 | 1 | 3.54 | -1.95 | −%48.8 ±100.4 | −%26.80 ±5.28 (n 2) |
| Anlık Nesine gecikme uyarısı (taze borsa fiyatına göre ≥ %4) | 1 | 1 | 0 | 2.55 | -1.00 | −%100.0 ±0.0 | - (n 0) |
| Yarı Motoru değerli seçimi (İY, İY/MS; kayıt anındaki eşik) | 1 | 1 | 0 | 6.55 | -1.00 | −%100.0 ±0.0 | −%21.20 (n 1) |

### 1,80 dahil, 5,00 hariç seçimler

Aynı seçim farklı türlerde yer alabilir. Satırlar toplanmaz. İsabet ve ROI yalnız sonuçlanan seçimleri, CLV ise sonraki fiyatı bulunan seçimleri kapsar. Az sayıda seçimden kalıcı avantaj çıkarılamaz.

| Tür | Sonuçlanan | İsabet | ROI | CLV sayısı | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 3 | %33.3 | −%31.7 | 1 | −%29.50 |
| Düşük eşikli ayrı liste (EV ≥ -%8; değer değil, beklenen getiri eksi) | 6 | %16.7 | −%50.8 | 6 | −%22.37 |
| Maç başına en olası seçenek (bilgi, oynanmaz) | 134 | %29.9 | −%26.5 | 135 | −%20.45 |
| Motor değerli seçimi (kayıt anındaki eşik) | 3 | %33.3 | −%31.7 | 1 | −%29.50 |
| Anlık Nesine gecikme uyarısı (taze borsa fiyatına göre ≥ %4) | 1 | %0.0 | −%100.0 | 0 | - |

> Sonuçlanan seçim 200'den az olan türlerde ROI tamamen şansa açık; ± aralığı sıfırı içeriyorsa kâr da zarar da kanıt değildir.

## İlk 11 güncellemesi

Geç veya zamanı doğrulanamayan 21 maç ölçüm dışında. Maç öncesi ilk 11 kaydı olan maç: 375; eksik etkisi uygulanan (fiyat ilk 11'den önce alınmış ve düzenli oyuncu eksiği var): 7. Fark: güncel tahminin log-loss'u − ilk tahminin (negatif = güncelleme iyileştirdi). Üreten: `scripts/ilk11_guncelle.py`.

- 336: kadro öncesi olduğu doğrulanmayan fiyat.
- 32: takım geçmişi yetersiz (en az 5 önceki ilk 11 gerekli).

75 dakikalık muhafazakâr sınırı geçmek, fiyatın kadroyu kesin içerdiğini kanıtlamaz.

| Pazar | Maç | Log-loss farkı |
| --- | ---: | ---: |
| MS (1X2) | 6 | +0.0017 ±0.0198 |
| 2.5 Alt/Üst | 2 | +0.0012 ±0.0095 |
| KG | 2 | -0.0030 ±0.0001 |
| İY (1X2) | 6 | -0.0038 ±0.0115 |

### Erken fiyatla kadro deneyi

141 maç önü eşleştirme; 137 doğrulanmış sonuç. Aynı erken fiyatla kadrolu/kadrosuz tahmin; en güncel tahminle kıyas değildir. Yalnız yeni zaman damgalı kayıtlar. Ana tahmin ve seçimler değiştirilmez.

| Pazar | Maç | Log-loss farkı |
| --- | ---: | ---: |
| MS (1X2) | 137 | +0.0019 ±0.0043 |
| 2.5 Alt/Üst | 137 | +0.0018 ±0.0044 |
| KG | 137 | -0.0014 ±0.0027 |
| İY (1X2) | 137 | -0.0001 ±0.0033 |
