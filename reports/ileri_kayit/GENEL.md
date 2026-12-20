# İleriye dönük kayıt: tüm dönem

Maçlar başlamadan önce kaydedilen tahminlerin gerçek sonuçlarla karşılaştırması. Kaynak: `data/ileri_kayit/`, üreten: `scripts/ileri_kayit.py` (`ileri-kayit` iş akışı). Haftalık dosyalar: `haftalik/`. Aynı anda kaydedilen oran kıyası: [PIYASA.md](PIYASA.md). [Günlük ilk 1, 3, 5 ve 10](GUNLUK_SIRALAMA.md). Pazar pazar kör test: [KOR_PAZAR.md](KOR_PAZAR.md). Yarı pazarlarında Nesine oranının kapanışa göre değeri: [YARI_KAPANIS.md](YARI_KAPANIS.md).

**Maç önü veri kanıtı:** ESPN ilk 11 359 maç (mevki bilgisi kullanılabilir 286 maç); Premier League FPL durum bilgisi 14 maç. Ham gözlemler `mac_onu.jsonl` dosyalarında; tahmin başarısı sayımına dahil değil.

Pro Motoru maç öncesi 1X2 kaydı: 267. Aynı karar penceresinde sonuçlanan ortak maç: 127. Ortak maçlarda log-loss (Pro / Kapanış): 0.9615 / 0.9626. Eşli fark: örneklem küçük (en az 500 eşli maç gerekir): üstünlük iddiası yok.

**Pro ek lig deneyi:** 4 zaman damgalı kayıt (ARG: 1, USA: 3). Yalnız önceki skorlar; ana performansa ve seçimlere dahil değildir. Ham kayıt: `pro_golge.jsonl`.

[Günlük karneler](gunluk/) · [Haftalık karneler](haftalik/) · [Aylık karneler](aylik/) · [Motor ve oran paneli](PANEL.md)

Kayıtlı maç: 1349, sonucu doğrulanan: 1017, sonuç bekleyen ya da doğrulanamayan: 332. Seçim: 1200.
LiveScore üzerinden doğrulanan sonuç: 451.
Nesine sonuç akışından (ev bilgisayarı, maç koduyla) doğrulanan sonuç: 37.
İki kaynak bağlantısıyla elle doğrulanan sonuç: 28.
İlk yarı skoru doğrulanan: 1003/1017 (İY, İY/MS ve yarı seçimleri yalnız bunlarda sonuçlanır).
Çalışma: 277; Nesine erişilemeyen: 0; ESPN günü okunamayan: 0.
Son sonuç turu (2026-12-20T11:11:44+00:00): 187 arandı, 1 eklendi; 182 bitmiş ESPN maçına eşleşmedi, 4 skor teyidi yok, 0 özet erişim hatası.
Son tur saatine göre açık kayıtlar: 136 başlamamış, 10 ilk 90 dakikada, 186 arama penceresinde ama doğrulanmamış, 0 arama penceresinden eski.

## Pazar bazında isabet ve kalibrasyon

İlk kayıtlar kullanılır. Yarı Motoru, Kapanış Motoru’nun skor dağılımını kullanır. Son iki sütun yalnızca her iki tarafta da fiyat veya tahmin bulunan aynı maçları karşılaştırır. Brier ve log-loss için düşük değer daha iyidir. Taban: hep en sık sonucu söyleyen tahminin isabeti; nadir pazarlarda (5.5/6.5 Üst gibi) isabet bu tabandan ibaret olabilir. Beceri: dönemin gerçek frekanslarını sabit tahmin etmeye göre Brier beceri skoru (0 = tabandan iyi değil, pozitif = daha iyi).

| Motor | Pazar | Maç | İsabet | Taban | Beceri | Brier | Log-loss | Ortak maç | Ortak log-loss (motor / piyasa) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Kapanış | MS (1X2) | 1017 | %53.9 ±3.1 | %43.3 | +0.127 | 0.568 | 0.954 | 1003 | 0.953 / 0.947 |
| Kapanış | 1.5 Alt/Üst | 793 | %77.6 ±2.9 | %77.6 | +0.019 | 0.341 | 0.523 | - | - |
| Kapanış | 2.5 Alt/Üst | 793 | %58.5 ±3.4 | %53.2 | +0.041 | 0.478 | 0.670 | 703 | 0.670 / 0.671 |
| Kapanış | 3.5 Alt/Üst | 793 | %66.8 ±3.3 | %65.6 | +0.040 | 0.433 | 0.625 | - | - |
| Kapanış | KG | 793 | %56.5 ±3.5 | %55.5 | +0.013 | 0.488 | 0.681 | - | - |
| Kapanış | Ev 1.5 Üst | 793 | %64.8 ±3.3 | %56.9 | +0.109 | 0.437 | 0.627 | - | - |
| Kapanış | Dep 1.5 Üst | 793 | %67.6 ±3.3 | %64.1 | +0.092 | 0.418 | 0.605 | - | - |
| Yarı | İY (1X2) | 1003 | %45.9 ±3.1 | %37.9 | +0.065 | 0.618 | 1.020 | - | - |
| Yarı | 2Y (1X2) | 791 | %47.3 ±3.5 | %38.3 | +0.073 | 0.614 | 1.021 | - | - |
| Yarı | İY/MS | 1003 | %34.2 ±2.9 | %26.2 | +0.058 | 0.790 | 1.846 | - | - |
| Yarı | İY 1.5 Üst | 781 | %63.6 ±3.4 | %63.8 | +0.012 | 0.457 | 0.649 | - | - |
| Yarı | 2Y 1.5 Üst | 781 | %55.7 ±3.5 | %53.9 | +0.013 | 0.491 | 0.684 | - | - |
| Yarı | İki Yarıda KG | 781 | %94.2 ±1.6 | %94.2 | +0.002 | 0.108 | 0.219 | - | - |
| Yarı | 5.5 Alt/Üst | 709 | %92.4 ±2.0 | %92.4 | +0.042 | 0.135 | 0.251 | - | - |
| Yarı | 6.5 Alt/Üst | 709 | %97.5 ±1.2 | %97.5 | +0.021 | 0.048 | 0.111 | - | - |
| Yarı | İY 0.5 Üst | 186 | %75.8 ±6.2 | %75.8 | -0.009 | 0.370 | 0.557 | - | - |
| Yarı | İY KG | 186 | %76.3 ±6.1 | %76.3 | -0.014 | 0.366 | 0.554 | - | - |
| Yarı | 2Y KG | 186 | %71.0 ±6.5 | %71.0 | +0.007 | 0.409 | 0.599 | - | - |
| Yarı | İki Yarıda 1.5 Üst | 186 | %79.0 ±5.9 | %79.0 | -0.012 | 0.335 | 0.519 | - | - |
| Yarı | Gol aralığı | 186 | %41.9 ±7.1 | %43.0 | -0.008 | 0.689 | 1.252 | - | - |
| Yarı | İY skoru | 697 | %28.1 ±3.3 | %26.5 | +0.019 | 0.820 | 1.996 | - | - |
| Yarı | 2Y skoru | 697 | %20.9 ±3.0 | %21.7 | +0.005 | 0.870 | 2.278 | - | - |

Kalibrasyon tablolarında gerçekleşenin yanındaki aralık 95% Wilson aralığıdır; tahmin bu aralığın dışındaysa bant "dışında" diye işaretlenir (ortalama sapma düşük olasılık bantlarındaki hatayı gizleyebilir).

### Kalibrasyon: MS (her seçim ayrı) (ortalama sapma %0.8)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 145 | %6.5 | %2.1 (%0.7-5.9) | dışında |
| %10-20 | 420 | %16.1 | %16.0 (%12.8-19.8) | aralıkta |
| %20-30 | 1127 | %25.1 | %25.6 (%23.2-28.3) | aralıkta |
| %30-40 | 499 | %34.4 | %33.5 (%29.5-37.7) | aralıkta |
| %40-50 | 332 | %44.9 | %44.9 (%39.6-50.3) | aralıkta |
| %50-60 | 250 | %54.7 | %55.6 (%49.4-61.6) | aralıkta |
| %60-70 | 142 | %64.4 | %65.5 (%57.4-72.8) | aralıkta |
| %70-80 | 83 | %75.0 | %74.7 (%64.4-82.8) | aralıkta |
| %80-90 | 43 | %85.1 | %90.7 (%78.4-96.3) | aralıkta |
| %90-100 | 10 | %93.2 | %90.0 (%59.6-98.2) | aralıkta |

### Kalibrasyon: 2.5 Üst (ortalama sapma %2.9)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %20-30 | 6 | %29.1 | %16.7 (%3.0-56.4) | aralıkta |
| %30-40 | 43 | %36.4 | %39.5 (%26.4-54.4) | aralıkta |
| %40-50 | 169 | %46.2 | %41.4 (%34.3-49.0) | aralıkta |
| %50-60 | 332 | %54.8 | %52.7 (%47.3-58.0) | aralıkta |
| %60-70 | 173 | %64.2 | %61.8 (%54.4-68.8) | aralıkta |
| %70-80 | 60 | %74.0 | %71.7 (%59.2-81.5) | aralıkta |
| %80-90 | 10 | %82.7 | %90.0 (%59.6-98.2) | aralıkta |

### Kalibrasyon: KG Var (ortalama sapma %0.8)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %30-40 | 23 | %37.6 | %43.5 (%25.6-63.2) | aralıkta |
| %40-50 | 131 | %46.1 | %48.1 (%39.7-56.6) | aralıkta |
| %50-60 | 457 | %55.2 | %54.9 (%50.3-59.4) | aralıkta |
| %60-70 | 163 | %63.3 | %62.6 (%54.9-69.6) | aralıkta |
| %70-80 | 19 | %72.7 | %73.7 (%51.2-88.2) | aralıkta |

### Kalibrasyon: İY/MS (her seçim ayrı) (ortalama sapma %0.2)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 5120 | %4.4 | %4.4 (%3.9-5.0) | aralıkta |
| %10-20 | 2719 | %14.7 | %14.6 (%13.3-15.9) | aralıkta |
| %20-30 | 656 | %23.9 | %23.5 (%20.4-26.9) | aralıkta |
| %30-40 | 301 | %34.3 | %35.2 (%30.0-40.8) | aralıkta |
| %40-50 | 130 | %44.0 | %43.8 (%35.6-52.4) | aralıkta |
| %50-60 | 61 | %54.1 | %59.0 (%46.5-70.5) | aralıkta |
| %60-70 | 32 | %64.0 | %75.0 (%57.9-86.7) | aralıkta |
| %70-80 | 7 | %74.1 | %42.9 (%15.8-75.0) | aralıkta |
| %80-90 | 1 | %82.2 | %100.0 (%20.7-100.0) | aralıkta |

### Kalibrasyon: İki Yarıda KG Var (ortalama sapma %0.5)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 716 | %5.7 | %5.7 (%4.2-7.7) | aralıkta |
| %10-20 | 65 | %12.1 | %6.2 (%2.4-14.8) | aralıkta |

### Kalibrasyon: 5.5 Üst (ortalama sapma %0.7)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 543 | %5.8 | %5.2 (%3.6-7.4) | aralıkta |
| %10-20 | 141 | %13.3 | %14.2 (%9.4-20.9) | aralıkta |
| %20-30 | 22 | %23.0 | %22.7 (%10.1-43.4) | aralıkta |
| %30-40 | 3 | %32.0 | %33.3 (%6.1-79.2) | aralıkta |

## Seçimler: CLV ve sanal kâr/zarar (sabit 1 birim)

CLV: alınan oran × kapanış adil olasılığı − 1 (pozitif = kapanıştan iyi fiyat alındı). Uzun vadede kârı en iyi öngören ölçü budur; kâr/zarar çok daha gürültülüdür.

| Tür | Seçim | Sonuçlanan | Tutan | Ort. oran | Kâr (birim) | ROI | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 4 | 4 | 1 | 3.54 | -1.95 | −%48.8 ±100.4 | −%26.80 ±5.28 (n 2) |
| Düşük eşikli ayrı liste (EV ≥ -%8; değer değil, beklenen getiri eksi) | 12 | 11 | 1 | 6.54 | -8.05 | −%73.2 ±52.6 | −%24.53 ±9.77 (n 8) |
| Maç başına en olası seçenek (bilgi, oynanmaz) | 1178 | 984 | 510 | 1.67 | -201.61 | −%20.5 ±5.2 | −%17.87 ±0.33 (n 1077) |
| Motor değerli seçimi (kayıt anındaki eşik) | 4 | 4 | 1 | 3.54 | -1.95 | −%48.8 ±100.4 | −%26.80 ±5.28 (n 2) |
| Anlık Nesine gecikme uyarısı (taze borsa fiyatına göre ≥ %4) | 1 | 1 | 0 | 2.55 | -1.00 | −%100.0 ±0.0 | - (n 0) |
| Yarı Motoru değerli seçimi (İY, İY/MS; kayıt anındaki eşik) | 1 | 1 | 0 | 6.55 | -1.00 | −%100.0 ±0.0 | −%21.20 (n 1) |

### 1,80 dahil, 5,00 hariç seçimler

Aynı seçim farklı türlerde yer alabilir. Satırlar toplanmaz. İsabet ve ROI yalnız sonuçlanan seçimleri, CLV ise sonraki fiyatı bulunan seçimleri kapsar. Az sayıda seçimden kalıcı avantaj çıkarılamaz.

| Tür | Sonuçlanan | İsabet | ROI | CLV sayısı | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 3 | %33.3 | −%31.7 | 1 | −%29.50 |
| Düşük eşikli ayrı liste (EV ≥ -%8; değer değil, beklenen getiri eksi) | 6 | %16.7 | −%50.8 | 6 | −%22.37 |
| Maç başına en olası seçenek (bilgi, oynanmaz) | 134 | %29.9 | −%26.5 | 137 | −%20.30 |
| Motor değerli seçimi (kayıt anındaki eşik) | 3 | %33.3 | −%31.7 | 1 | −%29.50 |
| Anlık Nesine gecikme uyarısı (taze borsa fiyatına göre ≥ %4) | 1 | %0.0 | −%100.0 | 0 | - |

> Sonuçlanan seçim 200'den az olan türlerde ROI tamamen şansa açık; ± aralığı sıfırı içeriyorsa kâr da zarar da kanıt değildir.

## İlk 11 güncellemesi

Geç veya zamanı doğrulanamayan 21 maç ölçüm dışında. Maç öncesi ilk 11 kaydı olan maç: 380; eksik etkisi uygulanan (fiyat ilk 11'den önce alınmış ve düzenli oyuncu eksiği var): 7. Fark: güncel tahminin log-loss'u − ilk tahminin (negatif = güncelleme iyileştirdi). Üreten: `scripts/ilk11_guncelle.py`.

- 341: kadro öncesi olduğu doğrulanmayan fiyat.
- 32: takım geçmişi yetersiz (en az 5 önceki ilk 11 gerekli).

75 dakikalık muhafazakâr sınırı geçmek, fiyatın kadroyu kesin içerdiğini kanıtlamaz.

| Pazar | Maç | Log-loss farkı |
| --- | ---: | ---: |
| MS (1X2) | 7 | -0.0091 ±0.0271 |
| 2.5 Alt/Üst | 2 | +0.0012 ±0.0095 |
| KG | 2 | -0.0030 ±0.0001 |
| İY (1X2) | 7 | -0.0125 ±0.0196 |

### Erken fiyatla kadro deneyi

146 maç önü eşleştirme; 138 doğrulanmış sonuç. Aynı erken fiyatla kadrolu/kadrosuz tahmin; en güncel tahminle kıyas değildir. Yalnız yeni zaman damgalı kayıtlar. Ana tahmin ve seçimler değiştirilmez.

| Pazar | Maç | Log-loss farkı |
| --- | ---: | ---: |
| MS (1X2) | 138 | +0.0019 ±0.0043 |
| 2.5 Alt/Üst | 138 | +0.0017 ±0.0044 |
| KG | 138 | -0.0014 ±0.0027 |
| İY (1X2) | 138 | -0.0001 ±0.0033 |
