# İleriye dönük kayıt: tüm dönem

Maçlar başlamadan önce kaydedilen tahminlerin gerçek sonuçlarla karşılaştırması. Kaynak: `data/ileri_kayit/`, üreten: `scripts/ileri_kayit.py` (`ileri-kayit` iş akışı). Haftalık dosyalar: `haftalik/`. Aynı anda kaydedilen oran kıyası: [PIYASA.md](PIYASA.md). [Günlük ilk 1, 3, 5 ve 10](GUNLUK_SIRALAMA.md). Pazar pazar kör test: [KOR_PAZAR.md](KOR_PAZAR.md). Yarı pazarlarında Nesine oranının kapanışa göre değeri: [YARI_KAPANIS.md](YARI_KAPANIS.md).

**Maç önü veri kanıtı:** ESPN ilk 11 387 maç (mevki bilgisi kullanılabilir 310 maç); Premier League FPL durum bilgisi 16 maç. Ham gözlemler `mac_onu.jsonl` dosyalarında; tahmin başarısı sayımına dahil değil.

Pro Motoru maç öncesi 1X2 kaydı: 267. Aynı karar penceresinde sonuçlanan ortak maç: 131. Ortak maçlarda log-loss (Pro / Kapanış): 0.9519 / 0.9539. Eşli fark: örneklem küçük (en az 500 eşli maç gerekir): üstünlük iddiası yok.

**Pro ek lig deneyi:** 4 zaman damgalı kayıt (ARG: 1, USA: 3). Yalnız önceki skorlar; ana performansa ve seçimlere dahil değildir. Ham kayıt: `pro_golge.jsonl`.

[Günlük karneler](gunluk/) · [Haftalık karneler](haftalik/) · [Aylık karneler](aylik/) · [Motor ve oran paneli](PANEL.md)

Kayıtlı maç: 1354, sonucu doğrulanan: 1030, sonuç bekleyen ya da doğrulanamayan: 324. Seçim: 1202.
LiveScore üzerinden doğrulanan sonuç: 458.
Nesine sonuç akışından (ev bilgisayarı, maç koduyla) doğrulanan sonuç: 37.
İki kaynak bağlantısıyla elle doğrulanan sonuç: 28.
İlk yarı skoru doğrulanan: 1016/1030 (İY, İY/MS ve yarı seçimleri yalnız bunlarda sonuçlanır).
Çalışma: 282; Nesine erişilemeyen: 0; ESPN günü okunamayan: 0.
Son sonuç turu (2026-12-20T14:10:32+00:00): 207 arandı, 4 eklendi; 201 bitmiş ESPN maçına eşleşmedi, 4 skor teyidi yok, 0 özet erişim hatası.
Son tur saatine göre açık kayıtlar: 82 başlamamış, 39 ilk 90 dakikada, 203 arama penceresinde ama doğrulanmamış, 0 arama penceresinden eski.

## Pazar bazında isabet ve kalibrasyon

İlk kayıtlar kullanılır. Yarı Motoru, Kapanış Motoru’nun skor dağılımını kullanır. Son iki sütun yalnızca her iki tarafta da fiyat veya tahmin bulunan aynı maçları karşılaştırır. Brier ve log-loss için düşük değer daha iyidir. Taban: hep en sık sonucu söyleyen tahminin isabeti; nadir pazarlarda (5.5/6.5 Üst gibi) isabet bu tabandan ibaret olabilir. Beceri: dönemin gerçek frekanslarını sabit tahmin etmeye göre Brier beceri skoru (0 = tabandan iyi değil, pozitif = daha iyi).

| Motor | Pazar | Maç | İsabet | Taban | Beceri | Brier | Log-loss | Ortak maç | Ortak log-loss (motor / piyasa) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Kapanış | MS (1X2) | 1030 | %54.0 ±3.0 | %43.4 | +0.128 | 0.567 | 0.953 | 1016 | 0.952 / 0.946 |
| Kapanış | 1.5 Alt/Üst | 805 | %77.8 ±2.9 | %77.8 | +0.020 | 0.339 | 0.520 | - | - |
| Kapanış | 2.5 Alt/Üst | 805 | %58.5 ±3.4 | %53.5 | +0.039 | 0.478 | 0.670 | 715 | 0.670 / 0.672 |
| Kapanış | 3.5 Alt/Üst | 805 | %67.0 ±3.2 | %65.7 | +0.037 | 0.434 | 0.625 | - | - |
| Kapanış | KG | 805 | %56.5 ±3.4 | %55.7 | +0.012 | 0.488 | 0.681 | - | - |
| Kapanış | Ev 1.5 Üst | 805 | %64.7 ±3.3 | %56.8 | +0.109 | 0.437 | 0.627 | - | - |
| Kapanış | Dep 1.5 Üst | 805 | %67.6 ±3.2 | %64.0 | +0.093 | 0.418 | 0.605 | - | - |
| Yarı | İY (1X2) | 1016 | %45.8 ±3.1 | %37.6 | +0.066 | 0.618 | 1.020 | - | - |
| Yarı | 2Y (1X2) | 804 | %47.5 ±3.5 | %38.3 | +0.074 | 0.613 | 1.019 | - | - |
| Yarı | İY/MS | 1016 | %34.4 ±2.9 | %26.3 | +0.058 | 0.790 | 1.846 | - | - |
| Yarı | İY 1.5 Üst | 793 | %63.8 ±3.3 | %63.9 | +0.011 | 0.456 | 0.648 | - | - |
| Yarı | 2Y 1.5 Üst | 793 | %55.5 ±3.5 | %53.7 | +0.011 | 0.492 | 0.685 | - | - |
| Yarı | İki Yarıda KG | 793 | %94.2 ±1.6 | %94.2 | +0.001 | 0.109 | 0.221 | - | - |
| Yarı | 5.5 Alt/Üst | 721 | %92.5 ±1.9 | %92.5 | +0.042 | 0.133 | 0.248 | - | - |
| Yarı | 6.5 Alt/Üst | 721 | %97.5 ±1.1 | %97.5 | +0.020 | 0.048 | 0.110 | - | - |
| Yarı | İY 0.5 Üst | 198 | %77.3 ±5.8 | %77.3 | -0.017 | 0.357 | 0.542 | - | - |
| Yarı | İY KG | 198 | %76.8 ±5.9 | %76.8 | -0.015 | 0.362 | 0.549 | - | - |
| Yarı | 2Y KG | 198 | %70.7 ±6.3 | %70.7 | +0.001 | 0.414 | 0.605 | - | - |
| Yarı | İki Yarıda 1.5 Üst | 198 | %79.8 ±5.6 | %79.8 | -0.014 | 0.327 | 0.510 | - | - |
| Yarı | Gol aralığı | 198 | %43.4 ±6.9 | %44.4 | -0.010 | 0.683 | 1.239 | - | - |
| Yarı | İY skoru | 709 | %27.9 ±3.3 | %26.1 | +0.018 | 0.820 | 1.992 | - | - |
| Yarı | 2Y skoru | 709 | %21.0 ±3.0 | %21.4 | +0.006 | 0.870 | 2.278 | - | - |

Kalibrasyon tablolarında gerçekleşenin yanındaki aralık 95% Wilson aralığıdır; tahmin bu aralığın dışındaysa bant "dışında" diye işaretlenir (ortalama sapma düşük olasılık bantlarındaki hatayı gizleyebilir).

### Kalibrasyon: MS (her seçim ayrı) (ortalama sapma %0.8)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 146 | %6.5 | %2.1 (%0.7-5.9) | dışında |
| %10-20 | 426 | %16.1 | %15.7 (%12.6-19.5) | aralıkta |
| %20-30 | 1144 | %25.1 | %25.6 (%23.2-28.2) | aralıkta |
| %30-40 | 502 | %34.4 | %33.5 (%29.5-37.7) | aralıkta |
| %40-50 | 338 | %44.9 | %45.0 (%39.8-50.3) | aralıkta |
| %50-60 | 253 | %54.7 | %55.7 (%49.6-61.7) | aralıkta |
| %60-70 | 144 | %64.4 | %66.0 (%57.9-73.2) | aralıkta |
| %70-80 | 84 | %75.0 | %75.0 (%64.8-83.0) | aralıkta |
| %80-90 | 43 | %85.1 | %90.7 (%78.4-96.3) | aralıkta |
| %90-100 | 10 | %93.2 | %90.0 (%59.6-98.2) | aralıkta |

### Kalibrasyon: 2.5 Üst (ortalama sapma %2.7)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %20-30 | 6 | %29.1 | %16.7 (%3.0-56.4) | aralıkta |
| %30-40 | 44 | %36.4 | %40.9 (%27.7-55.6) | aralıkta |
| %40-50 | 172 | %46.2 | %41.9 (%34.7-49.3) | aralıkta |
| %50-60 | 336 | %54.7 | %53.0 (%47.6-58.2) | aralıkta |
| %60-70 | 176 | %64.2 | %62.5 (%55.2-69.3) | aralıkta |
| %70-80 | 61 | %73.9 | %70.5 (%58.1-80.4) | aralıkta |
| %80-90 | 10 | %82.7 | %90.0 (%59.6-98.2) | aralıkta |

### Kalibrasyon: KG Var (ortalama sapma %0.8)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %30-40 | 23 | %37.6 | %43.5 (%25.6-63.2) | aralıkta |
| %40-50 | 132 | %46.2 | %48.5 (%40.1-56.9) | aralıkta |
| %50-60 | 466 | %55.2 | %55.2 (%50.6-59.6) | aralıkta |
| %60-70 | 165 | %63.3 | %62.4 (%54.8-69.5) | aralıkta |
| %70-80 | 19 | %72.7 | %73.7 (%51.2-88.2) | aralıkta |

### Kalibrasyon: İY/MS (her seçim ayrı) (ortalama sapma %0.2)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 5187 | %4.4 | %4.4 (%3.9-5.0) | aralıkta |
| %10-20 | 2755 | %14.7 | %14.5 (%13.3-15.9) | aralıkta |
| %20-30 | 663 | %23.9 | %23.5 (%20.5-26.9) | aralıkta |
| %30-40 | 305 | %34.3 | %35.1 (%29.9-40.6) | aralıkta |
| %40-50 | 132 | %44.0 | %44.7 (%36.5-53.2) | aralıkta |
| %50-60 | 62 | %54.1 | %59.7 (%47.3-71.0) | aralıkta |
| %60-70 | 32 | %64.0 | %75.0 (%57.9-86.7) | aralıkta |
| %70-80 | 7 | %74.1 | %42.9 (%15.8-75.0) | aralıkta |
| %80-90 | 1 | %82.2 | %100.0 (%20.7-100.0) | aralıkta |

### Kalibrasyon: İki Yarıda KG Var (ortalama sapma %0.5)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 728 | %5.7 | %5.8 (%4.3-7.7) | aralıkta |
| %10-20 | 65 | %12.1 | %6.2 (%2.4-14.8) | aralıkta |

### Kalibrasyon: 5.5 Üst (ortalama sapma %0.7)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 551 | %5.8 | %5.1 (%3.5-7.2) | aralıkta |
| %10-20 | 145 | %13.3 | %13.8 (%9.1-20.3) | aralıkta |
| %20-30 | 22 | %23.0 | %22.7 (%10.1-43.4) | aralıkta |
| %30-40 | 3 | %32.0 | %33.3 (%6.1-79.2) | aralıkta |

## Seçimler: CLV ve sanal kâr/zarar (sabit 1 birim)

CLV: alınan oran × kapanış adil olasılığı − 1 (pozitif = kapanıştan iyi fiyat alındı). Uzun vadede kârı en iyi öngören ölçü budur; kâr/zarar çok daha gürültülüdür.

| Tür | Seçim | Sonuçlanan | Tutan | Ort. oran | Kâr (birim) | ROI | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 4 | 4 | 1 | 3.54 | -1.95 | −%48.8 ±100.4 | −%26.80 ±5.28 (n 2) |
| Düşük eşikli ayrı liste (EV ≥ -%8; değer değil, beklenen getiri eksi) | 12 | 11 | 1 | 6.54 | -8.05 | −%73.2 ±52.6 | −%24.53 ±9.77 (n 8) |
| Maç başına en olası seçenek (bilgi, oynanmaz) | 1180 | 998 | 519 | 1.66 | -203.29 | −%20.4 ±5.1 | −%17.86 ±0.34 (n 1080) |
| Motor değerli seçimi (kayıt anındaki eşik) | 4 | 4 | 1 | 3.54 | -1.95 | −%48.8 ±100.4 | −%26.80 ±5.28 (n 2) |
| Anlık Nesine gecikme uyarısı (taze borsa fiyatına göre ≥ %4) | 1 | 1 | 0 | 2.55 | -1.00 | −%100.0 ±0.0 | - (n 0) |
| Yarı Motoru değerli seçimi (İY, İY/MS; kayıt anındaki eşik) | 1 | 1 | 0 | 6.55 | -1.00 | −%100.0 ±0.0 | −%21.20 (n 1) |

### 1,80 dahil, 5,00 hariç seçimler

Aynı seçim farklı türlerde yer alabilir. Satırlar toplanmaz. İsabet ve ROI yalnız sonuçlanan seçimleri, CLV ise sonraki fiyatı bulunan seçimleri kapsar. Az sayıda seçimden kalıcı avantaj çıkarılamaz.

| Tür | Sonuçlanan | İsabet | ROI | CLV sayısı | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 3 | %33.3 | −%31.7 | 1 | −%29.50 |
| Düşük eşikli ayrı liste (EV ≥ -%8; değer değil, beklenen getiri eksi) | 6 | %16.7 | −%50.8 | 6 | −%22.37 |
| Maç başına en olası seçenek (bilgi, oynanmaz) | 134 | %29.9 | −%26.5 | 137 | −%20.31 |
| Motor değerli seçimi (kayıt anındaki eşik) | 3 | %33.3 | −%31.7 | 1 | −%29.50 |
| Anlık Nesine gecikme uyarısı (taze borsa fiyatına göre ≥ %4) | 1 | %0.0 | −%100.0 | 0 | - |

> Sonuçlanan seçim 200'den az olan türlerde ROI tamamen şansa açık; ± aralığı sıfırı içeriyorsa kâr da zarar da kanıt değildir.

## İlk 11 güncellemesi

Geç veya zamanı doğrulanamayan 21 maç ölçüm dışında. Maç öncesi ilk 11 kaydı olan maç: 409; eksik etkisi uygulanan (fiyat ilk 11'den önce alınmış ve düzenli oyuncu eksiği var): 7. Fark: güncel tahminin log-loss'u − ilk tahminin (negatif = güncelleme iyileştirdi). Üreten: `scripts/ilk11_guncelle.py`.

- 364: kadro öncesi olduğu doğrulanmayan fiyat.
- 38: takım geçmişi yetersiz (en az 5 önceki ilk 11 gerekli).

75 dakikalık muhafazakâr sınırı geçmek, fiyatın kadroyu kesin içerdiğini kanıtlamaz.

| Pazar | Maç | Log-loss farkı |
| --- | ---: | ---: |
| MS (1X2) | 7 | -0.0091 ±0.0271 |
| 2.5 Alt/Üst | 2 | +0.0012 ±0.0095 |
| KG | 2 | -0.0030 ±0.0001 |
| İY (1X2) | 7 | -0.0125 ±0.0196 |

### Erken fiyatla kadro deneyi

169 maç önü eşleştirme; 144 doğrulanmış sonuç. Aynı erken fiyatla kadrolu/kadrosuz tahmin; en güncel tahminle kıyas değildir. Yalnız yeni zaman damgalı kayıtlar. Ana tahmin ve seçimler değiştirilmez.

| Pazar | Maç | Log-loss farkı |
| --- | ---: | ---: |
| MS (1X2) | 144 | +0.0019 ±0.0044 |
| 2.5 Alt/Üst | 144 | +0.0015 ±0.0043 |
| KG | 144 | -0.0017 ±0.0026 |
| İY (1X2) | 144 | +0.0007 ±0.0033 |
