# İleriye dönük kayıt: tüm dönem

Maçlar başlamadan önce kaydedilen tahminlerin gerçek sonuçlarla karşılaştırması. Kaynak: `data/ileri_kayit/`, üreten: `scripts/ileri_kayit.py` (`ileri-kayit` iş akışı). Haftalık dosyalar: `haftalik/`. Aynı anda kaydedilen oran kıyası: [PIYASA.md](PIYASA.md). [Günlük ilk 1, 3, 5 ve 10](GUNLUK_SIRALAMA.md). Pazar pazar kör test: [KOR_PAZAR.md](KOR_PAZAR.md). Yarı pazarlarında Nesine oranının kapanışa göre değeri: [YARI_KAPANIS.md](YARI_KAPANIS.md).

**Maç önü veri kanıtı:** ESPN ilk 11 386 maç (mevki bilgisi kullanılabilir 309 maç); Premier League FPL durum bilgisi 16 maç. Ham gözlemler `mac_onu.jsonl` dosyalarında; tahmin başarısı sayımına dahil değil.

Pro Motoru maç öncesi 1X2 kaydı: 267. Aynı karar penceresinde sonuçlanan ortak maç: 129. Ortak maçlarda log-loss (Pro / Kapanış): 0.9597 / 0.9612. Eşli fark: örneklem küçük (en az 500 eşli maç gerekir): üstünlük iddiası yok.

**Pro ek lig deneyi:** 4 zaman damgalı kayıt (ARG: 1, USA: 3). Yalnız önceki skorlar; ana performansa ve seçimlere dahil değildir. Ham kayıt: `pro_golge.jsonl`.

[Günlük karneler](gunluk/) · [Haftalık karneler](haftalik/) · [Aylık karneler](aylik/) · [Motor ve oran paneli](PANEL.md)

Kayıtlı maç: 1354, sonucu doğrulanan: 1026, sonuç bekleyen ya da doğrulanamayan: 328. Seçim: 1202.
LiveScore üzerinden doğrulanan sonuç: 456.
Nesine sonuç akışından (ev bilgisayarı, maç koduyla) doğrulanan sonuç: 37.
İki kaynak bağlantısıyla elle doğrulanan sonuç: 28.
İlk yarı skoru doğrulanan: 1012/1026 (İY, İY/MS ve yarı seçimleri yalnız bunlarda sonuçlanır).
Çalışma: 281; Nesine erişilemeyen: 0; ESPN günü okunamayan: 0.
Son sonuç turu (2026-12-20T13:49:38+00:00): 205 arandı, 3 eklendi; 199 bitmiş ESPN maçına eşleşmedi, 4 skor teyidi yok, 0 özet erişim hatası.
Son tur saatine göre açık kayıtlar: 92 başlamamış, 34 ilk 90 dakikada, 202 arama penceresinde ama doğrulanmamış, 0 arama penceresinden eski.

## Pazar bazında isabet ve kalibrasyon

İlk kayıtlar kullanılır. Yarı Motoru, Kapanış Motoru’nun skor dağılımını kullanır. Son iki sütun yalnızca her iki tarafta da fiyat veya tahmin bulunan aynı maçları karşılaştırır. Brier ve log-loss için düşük değer daha iyidir. Taban: hep en sık sonucu söyleyen tahminin isabeti; nadir pazarlarda (5.5/6.5 Üst gibi) isabet bu tabandan ibaret olabilir. Beceri: dönemin gerçek frekanslarını sabit tahmin etmeye göre Brier beceri skoru (0 = tabandan iyi değil, pozitif = daha iyi).

| Motor | Pazar | Maç | İsabet | Taban | Beceri | Brier | Log-loss | Ortak maç | Ortak log-loss (motor / piyasa) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Kapanış | MS (1X2) | 1026 | %53.8 ±3.1 | %43.4 | +0.126 | 0.569 | 0.955 | 1012 | 0.954 / 0.948 |
| Kapanış | 1.5 Alt/Üst | 802 | %77.7 ±2.9 | %77.7 | +0.019 | 0.340 | 0.522 | - | - |
| Kapanış | 2.5 Alt/Üst | 802 | %58.5 ±3.4 | %53.5 | +0.040 | 0.478 | 0.670 | 712 | 0.670 / 0.671 |
| Kapanış | 3.5 Alt/Üst | 802 | %66.8 ±3.3 | %65.6 | +0.038 | 0.434 | 0.625 | - | - |
| Kapanış | KG | 802 | %56.6 ±3.4 | %55.7 | +0.012 | 0.488 | 0.681 | - | - |
| Kapanış | Ev 1.5 Üst | 802 | %64.6 ±3.3 | %56.9 | +0.107 | 0.438 | 0.628 | - | - |
| Kapanış | Dep 1.5 Üst | 802 | %67.5 ±3.2 | %64.0 | +0.091 | 0.419 | 0.606 | - | - |
| Yarı | İY (1X2) | 1012 | %45.8 ±3.1 | %37.7 | +0.065 | 0.618 | 1.020 | - | - |
| Yarı | 2Y (1X2) | 800 | %47.2 ±3.5 | %38.2 | +0.072 | 0.615 | 1.021 | - | - |
| Yarı | İY/MS | 1012 | %34.2 ±2.9 | %26.3 | +0.057 | 0.791 | 1.847 | - | - |
| Yarı | İY 1.5 Üst | 790 | %63.8 ±3.4 | %63.9 | +0.011 | 0.456 | 0.648 | - | - |
| Yarı | 2Y 1.5 Üst | 790 | %55.6 ±3.5 | %53.7 | +0.012 | 0.491 | 0.684 | - | - |
| Yarı | İki Yarıda KG | 790 | %94.2 ±1.6 | %94.2 | +0.001 | 0.110 | 0.221 | - | - |
| Yarı | 5.5 Alt/Üst | 718 | %92.5 ±1.9 | %92.5 | +0.042 | 0.133 | 0.249 | - | - |
| Yarı | 6.5 Alt/Üst | 718 | %97.5 ±1.1 | %97.5 | +0.021 | 0.048 | 0.110 | - | - |
| Yarı | İY 0.5 Üst | 195 | %76.9 ±5.9 | %76.9 | -0.018 | 0.361 | 0.547 | - | - |
| Yarı | İY KG | 195 | %76.4 ±6.0 | %76.4 | -0.015 | 0.366 | 0.554 | - | - |
| Yarı | 2Y KG | 195 | %70.3 ±6.4 | %70.3 | +0.002 | 0.417 | 0.608 | - | - |
| Yarı | İki Yarıda 1.5 Üst | 195 | %79.5 ±5.7 | %79.5 | -0.012 | 0.330 | 0.513 | - | - |
| Yarı | Gol aralığı | 195 | %42.6 ±6.9 | %43.6 | -0.010 | 0.686 | 1.245 | - | - |
| Yarı | İY skoru | 706 | %27.9 ±3.3 | %26.2 | +0.018 | 0.820 | 1.993 | - | - |
| Yarı | 2Y skoru | 706 | %20.8 ±3.0 | %21.5 | +0.005 | 0.871 | 2.280 | - | - |

Kalibrasyon tablolarında gerçekleşenin yanındaki aralık 95% Wilson aralığıdır; tahmin bu aralığın dışındaysa bant "dışında" diye işaretlenir (ortalama sapma düşük olasılık bantlarındaki hatayı gizleyebilir).

### Kalibrasyon: MS (her seçim ayrı) (ortalama sapma %0.8)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 145 | %6.5 | %2.1 (%0.7-5.9) | dışında |
| %10-20 | 422 | %16.1 | %15.9 (%12.7-19.7) | aralıkta |
| %20-30 | 1141 | %25.1 | %25.7 (%23.2-28.3) | aralıkta |
| %30-40 | 502 | %34.4 | %33.5 (%29.5-37.7) | aralıkta |
| %40-50 | 338 | %44.9 | %45.0 (%39.8-50.3) | aralıkta |
| %50-60 | 251 | %54.7 | %55.4 (%49.2-61.4) | aralıkta |
| %60-70 | 143 | %64.4 | %65.7 (%57.6-73.0) | aralıkta |
| %70-80 | 83 | %75.0 | %74.7 (%64.4-82.8) | aralıkta |
| %80-90 | 43 | %85.1 | %90.7 (%78.4-96.3) | aralıkta |
| %90-100 | 10 | %93.2 | %90.0 (%59.6-98.2) | aralıkta |

### Kalibrasyon: 2.5 Üst (ortalama sapma %2.7)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %20-30 | 6 | %29.1 | %16.7 (%3.0-56.4) | aralıkta |
| %30-40 | 44 | %36.4 | %40.9 (%27.7-55.6) | aralıkta |
| %40-50 | 172 | %46.2 | %41.9 (%34.7-49.3) | aralıkta |
| %50-60 | 336 | %54.7 | %53.0 (%47.6-58.2) | aralıkta |
| %60-70 | 174 | %64.2 | %62.1 (%54.7-68.9) | aralıkta |
| %70-80 | 60 | %74.0 | %71.7 (%59.2-81.5) | aralıkta |
| %80-90 | 10 | %82.7 | %90.0 (%59.6-98.2) | aralıkta |

### Kalibrasyon: KG Var (ortalama sapma %0.9)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %30-40 | 23 | %37.6 | %43.5 (%25.6-63.2) | aralıkta |
| %40-50 | 132 | %46.2 | %48.5 (%40.1-56.9) | aralıkta |
| %50-60 | 464 | %55.2 | %55.4 (%50.8-59.8) | aralıkta |
| %60-70 | 164 | %63.3 | %62.2 (%54.6-69.3) | aralıkta |
| %70-80 | 19 | %72.7 | %73.7 (%51.2-88.2) | aralıkta |

### Kalibrasyon: İY/MS (her seçim ayrı) (ortalama sapma %0.2)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 5162 | %4.4 | %4.4 (%3.9-5.0) | aralıkta |
| %10-20 | 2749 | %14.7 | %14.6 (%13.3-15.9) | aralıkta |
| %20-30 | 662 | %23.9 | %23.6 (%20.5-26.9) | aralıkta |
| %30-40 | 303 | %34.3 | %35.0 (%29.8-40.5) | aralıkta |
| %40-50 | 131 | %44.0 | %44.3 (%36.1-52.8) | aralıkta |
| %50-60 | 61 | %54.1 | %59.0 (%46.5-70.5) | aralıkta |
| %60-70 | 32 | %64.0 | %75.0 (%57.9-86.7) | aralıkta |
| %70-80 | 7 | %74.1 | %42.9 (%15.8-75.0) | aralıkta |
| %80-90 | 1 | %82.2 | %100.0 (%20.7-100.0) | aralıkta |

### Kalibrasyon: İki Yarıda KG Var (ortalama sapma %0.5)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 725 | %5.7 | %5.8 (%4.3-7.7) | aralıkta |
| %10-20 | 65 | %12.1 | %6.2 (%2.4-14.8) | aralıkta |

### Kalibrasyon: 5.5 Üst (ortalama sapma %0.7)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 551 | %5.8 | %5.1 (%3.5-7.2) | aralıkta |
| %10-20 | 142 | %13.3 | %14.1 (%9.3-20.8) | aralıkta |
| %20-30 | 22 | %23.0 | %22.7 (%10.1-43.4) | aralıkta |
| %30-40 | 3 | %32.0 | %33.3 (%6.1-79.2) | aralıkta |

## Seçimler: CLV ve sanal kâr/zarar (sabit 1 birim)

CLV: alınan oran × kapanış adil olasılığı − 1 (pozitif = kapanıştan iyi fiyat alındı). Uzun vadede kârı en iyi öngören ölçü budur; kâr/zarar çok daha gürültülüdür.

| Tür | Seçim | Sonuçlanan | Tutan | Ort. oran | Kâr (birim) | ROI | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 4 | 4 | 1 | 3.54 | -1.95 | −%48.8 ±100.4 | −%26.80 ±5.28 (n 2) |
| Düşük eşikli ayrı liste (EV ≥ -%8; değer değil, beklenen getiri eksi) | 12 | 11 | 1 | 6.54 | -8.05 | −%73.2 ±52.6 | −%24.53 ±9.77 (n 8) |
| Maç başına en olası seçenek (bilgi, oynanmaz) | 1180 | 993 | 514 | 1.67 | -204.66 | −%20.6 ±5.1 | −%17.85 ±0.34 (n 1080) |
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

Geç veya zamanı doğrulanamayan 21 maç ölçüm dışında. Maç öncesi ilk 11 kaydı olan maç: 408; eksik etkisi uygulanan (fiyat ilk 11'den önce alınmış ve düzenli oyuncu eksiği var): 7. Fark: güncel tahminin log-loss'u − ilk tahminin (negatif = güncelleme iyileştirdi). Üreten: `scripts/ilk11_guncelle.py`.

- 363: kadro öncesi olduğu doğrulanmayan fiyat.
- 38: takım geçmişi yetersiz (en az 5 önceki ilk 11 gerekli).

75 dakikalık muhafazakâr sınırı geçmek, fiyatın kadroyu kesin içerdiğini kanıtlamaz.

| Pazar | Maç | Log-loss farkı |
| --- | ---: | ---: |
| MS (1X2) | 7 | -0.0091 ±0.0271 |
| 2.5 Alt/Üst | 2 | +0.0012 ±0.0095 |
| KG | 2 | -0.0030 ±0.0001 |
| İY (1X2) | 7 | -0.0125 ±0.0196 |

### Erken fiyatla kadro deneyi

168 maç önü eşleştirme; 142 doğrulanmış sonuç. Aynı erken fiyatla kadrolu/kadrosuz tahmin; en güncel tahminle kıyas değildir. Yalnız yeni zaman damgalı kayıtlar. Ana tahmin ve seçimler değiştirilmez.

| Pazar | Maç | Log-loss farkı |
| --- | ---: | ---: |
| MS (1X2) | 142 | +0.0020 ±0.0045 |
| 2.5 Alt/Üst | 142 | +0.0016 ±0.0043 |
| KG | 142 | -0.0015 ±0.0026 |
| İY (1X2) | 142 | +0.0006 ±0.0033 |
