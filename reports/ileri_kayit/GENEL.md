# İleriye dönük kayıt: tüm dönem

Maçlar başlamadan önce kaydedilen tahminlerin gerçek sonuçlarla karşılaştırması. Kaynak: `data/ileri_kayit/`, üreten: `scripts/ileri_kayit.py` (`ileri-kayit` iş akışı). Haftalık dosyalar: `haftalik/`. Aynı anda kaydedilen oran kıyası: [PIYASA.md](PIYASA.md). [Günlük ilk 1, 3, 5 ve 10](GUNLUK_SIRALAMA.md). Pazar pazar kör test: [KOR_PAZAR.md](KOR_PAZAR.md). Yarı pazarlarında Nesine oranının kapanışa göre değeri: [YARI_KAPANIS.md](YARI_KAPANIS.md).

**Maç önü veri kanıtı:** ESPN ilk 11 446 maç (mevki bilgisi kullanılabilir 360 maç); Premier League FPL durum bilgisi 18 maç. Ham gözlemler `mac_onu.jsonl` dosyalarında; tahmin başarısı sayımına dahil değil.

Pro Motoru maç öncesi 1X2 kaydı: 281. Aynı karar penceresinde sonuçlanan ortak maç: 177. Ortak maçlarda log-loss (Pro / Kapanış): 0.9753 / 0.9674. Eşli fark: örneklem küçük (en az 500 eşli maç gerekir): üstünlük iddiası yok.

**Pro ek lig deneyi:** 4 zaman damgalı kayıt (ARG: 1, USA: 3). Yalnız önceki skorlar; ana performansa ve seçimlere dahil değildir. Ham kayıt: `pro_golge.jsonl`.

[Günlük karneler](gunluk/) · [Haftalık karneler](haftalik/) · [Aylık karneler](aylik/) · [Motor ve oran paneli](PANEL.md)

Kayıtlı maç: 1546, sonucu doğrulanan: 1443, sonuç bekleyen ya da doğrulanamayan: 103. Seçim: 1418.
LiveScore üzerinden doğrulanan sonuç: 695.
Nesine sonuç akışından (maç koduyla) doğrulanan sonuç: 119.
Depodaki football-data lig dosyalarından doğrulanan sonuç: 2.
İki kaynak bağlantısıyla elle doğrulanan sonuç: 28.
İlk yarı skoru doğrulanan: 1424/1443 (İY, İY/MS ve yarı seçimleri yalnız bunlarda sonuçlanır).
Çalışma: 446; Nesine erişilemeyen: 1; ESPN günü okunamayan: 0.
Son sonuç turu (2026-12-25T17:24:46+00:00): 87 arandı, 0 eklendi; 86 bitmiş ESPN maçına eşleşmedi, 1 skor teyidi yok, 0 özet erişim hatası.
Son tur saatine göre açık kayıtlar: 0 başlamamış, 4 ilk 90 dakikada, 87 arama penceresinde ama doğrulanmamış, 12 arama penceresinden eski.

## Pazar bazında isabet ve kalibrasyon

İlk kayıtlar kullanılır. Yarı Motoru, Kapanış Motoru’nun skor dağılımını kullanır. Son iki sütun yalnızca her iki tarafta da fiyat veya tahmin bulunan aynı maçları karşılaştırır. Brier ve log-loss için düşük değer daha iyidir. Taban: hep en sık sonucu söyleyen tahminin isabeti; nadir pazarlarda (5.5/6.5 Üst gibi) isabet bu tabandan ibaret olabilir. Beceri: dönemin gerçek frekanslarını sabit tahmin etmeye göre Brier beceri skoru (0 = tabandan iyi değil, pozitif = daha iyi).

| Motor | Pazar | Maç | İsabet | Taban | Beceri | Brier | Log-loss | Ortak maç | Ortak log-loss (motor / piyasa) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Kapanış | MS (1X2) | 1443 | %53.8 ±2.6 | %43.6 | +0.128 | 0.566 | 0.952 | 1430 | 0.951 / 0.945 |
| Kapanış | 1.5 Alt/Üst | 1074 | %77.5 ±2.5 | %77.5 | +0.025 | 0.340 | 0.522 | - | - |
| Kapanış | 2.5 Alt/Üst | 1074 | %59.7 ±2.9 | %53.3 | +0.048 | 0.474 | 0.666 | 985 | 0.666 / 0.666 |
| Kapanış | 3.5 Alt/Üst | 1074 | %66.7 ±2.8 | %65.5 | +0.052 | 0.428 | 0.618 | - | - |
| Kapanış | KG | 1074 | %56.6 ±3.0 | %55.1 | +0.017 | 0.486 | 0.679 | - | - |
| Kapanış | Ev 1.5 Üst | 1074 | %64.2 ±2.9 | %56.1 | +0.101 | 0.443 | 0.633 | - | - |
| Kapanış | Dep 1.5 Üst | 1074 | %68.0 ±2.8 | %63.2 | +0.101 | 0.418 | 0.606 | - | - |
| Yarı | İY (1X2) | 1424 | %47.1 ±2.6 | %38.1 | +0.074 | 0.611 | 1.011 | - | - |
| Yarı | 2Y (1X2) | 1212 | %46.5 ±2.8 | %38.4 | +0.069 | 0.617 | 1.024 | - | - |
| Yarı | İY/MS | 1424 | %34.5 ±2.5 | %26.2 | +0.062 | 0.785 | 1.835 | - | - |
| Yarı | İY 1.5 Üst | 1057 | %64.7 ±2.9 | %64.5 | +0.020 | 0.448 | 0.640 | - | - |
| Yarı | 2Y 1.5 Üst | 1057 | %56.7 ±3.0 | %53.1 | +0.018 | 0.489 | 0.682 | - | - |
| Yarı | İki Yarıda KG | 1057 | %94.1 ±1.4 | %94.1 | +0.004 | 0.110 | 0.221 | - | - |
| Yarı | 5.5 Alt/Üst | 990 | %92.5 ±1.6 | %92.5 | +0.046 | 0.132 | 0.246 | - | - |
| Yarı | 6.5 Alt/Üst | 990 | %97.3 ±1.0 | %97.3 | +0.028 | 0.052 | 0.116 | - | - |
| Yarı | İY 0.5 Üst | 452 | %71.7 ±4.2 | %71.7 | +0.021 | 0.397 | 0.586 | - | - |
| Yarı | İY KG | 452 | %79.4 ±3.7 | %79.4 | +0.008 | 0.324 | 0.504 | - | - |
| Yarı | 2Y KG | 452 | %71.9 ±4.1 | %71.9 | +0.008 | 0.401 | 0.590 | - | - |
| Yarı | İki Yarıda 1.5 Üst | 452 | %81.2 ±3.6 | %81.2 | +0.024 | 0.298 | 0.471 | - | - |
| Yarı | Gol aralığı | 457 | %42.7 ±4.5 | %43.3 | +0.014 | 0.674 | 1.217 | - | - |
| Yarı | İY skoru | 973 | %29.4 ±2.9 | %27.5 | +0.021 | 0.816 | 1.988 | - | - |
| Yarı | 2Y skoru | 973 | %19.9 ±2.5 | %20.8 | +0.008 | 0.871 | 2.271 | - | - |

Kalibrasyon tablolarında gerçekleşenin yanındaki aralık 95% Wilson aralığıdır; tahmin bu aralığın dışındaysa bant "dışında" diye işaretlenir (ortalama sapma düşük olasılık bantlarındaki hatayı gizleyebilir).

### Kalibrasyon: MS (her seçim ayrı) (ortalama sapma %1.0)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 228 | %6.5 | %3.9 (%2.1-7.3) | aralıkta |
| %10-20 | 597 | %16.1 | %14.9 (%12.3-18.0) | aralıkta |
| %20-30 | 1570 | %25.2 | %26.0 (%23.9-28.2) | aralıkta |
| %30-40 | 712 | %34.3 | %33.7 (%30.3-37.3) | aralıkta |
| %40-50 | 466 | %44.7 | %43.8 (%39.3-48.3) | aralıkta |
| %50-60 | 352 | %54.6 | %55.4 (%50.2-60.5) | aralıkta |
| %60-70 | 198 | %64.4 | %64.6 (%57.8-71.0) | aralıkta |
| %70-80 | 123 | %75.1 | %77.2 (%69.1-83.8) | aralıkta |
| %80-90 | 64 | %84.9 | %90.6 (%81.0-95.6) | aralıkta |
| %90-100 | 19 | %92.7 | %89.5 (%68.6-97.1) | aralıkta |

### Kalibrasyon: 2.5 Üst (ortalama sapma %2.4)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %20-30 | 8 | %29.1 | %12.5 (%2.2-47.1) | aralıkta |
| %30-40 | 59 | %36.2 | %37.3 (%26.1-50.0) | aralıkta |
| %40-50 | 232 | %46.1 | %39.7 (%33.6-46.1) | aralıkta |
| %50-60 | 448 | %54.8 | %53.6 (%48.9-58.1) | aralıkta |
| %60-70 | 240 | %64.3 | %64.6 (%58.3-70.4) | aralıkta |
| %70-80 | 75 | %73.9 | %69.3 (%58.2-78.6) | aralıkta |
| %80-90 | 12 | %82.6 | %83.3 (%55.2-95.3) | aralıkta |

### Kalibrasyon: KG Var (ortalama sapma %0.6)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %20-30 | 1 | %28.1 | %0.0 (%0.0-79.3) | aralıkta |
| %30-40 | 29 | %37.8 | %41.4 (%25.5-59.3) | aralıkta |
| %40-50 | 192 | %46.3 | %47.4 (%40.5-54.4) | aralıkta |
| %50-60 | 614 | %55.2 | %54.7 (%50.8-58.6) | aralıkta |
| %60-70 | 218 | %63.4 | %63.3 (%56.7-69.4) | aralıkta |
| %70-80 | 20 | %72.6 | %75.0 (%53.1-88.8) | aralıkta |

### Kalibrasyon: İY/MS (her seçim ayrı) (ortalama sapma %0.2)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 7289 | %4.4 | %4.3 (%3.9-4.8) | aralıkta |
| %10-20 | 3832 | %14.7 | %14.6 (%13.5-15.8) | aralıkta |
| %20-30 | 940 | %23.8 | %23.4 (%20.8-26.2) | aralıkta |
| %30-40 | 417 | %34.2 | %34.1 (%29.7-38.7) | aralıkta |
| %40-50 | 183 | %44.1 | %45.9 (%38.8-53.1) | aralıkta |
| %50-60 | 92 | %54.0 | %62.0 (%51.7-71.2) | aralıkta |
| %60-70 | 48 | %64.3 | %72.9 (%59.0-83.4) | aralıkta |
| %70-80 | 14 | %74.4 | %64.3 (%38.8-83.7) | aralıkta |
| %80-90 | 1 | %82.2 | %100.0 (%20.7-100.0) | aralıkta |

### Kalibrasyon: İki Yarıda KG Var (ortalama sapma %0.8)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 976 | %5.7 | %5.9 (%4.6-7.6) | aralıkta |
| %10-20 | 81 | %11.9 | %4.9 (%1.9-12.0) | aralıkta |

### Kalibrasyon: 5.5 Üst (ortalama sapma %0.8)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 758 | %5.8 | %5.0 (%3.7-6.8) | aralıkta |
| %10-20 | 203 | %13.3 | %13.8 (%9.7-19.2) | aralıkta |
| %20-30 | 26 | %23.4 | %26.9 (%13.7-46.1) | aralıkta |
| %30-40 | 3 | %32.0 | %33.3 (%6.1-79.2) | aralıkta |

## Seçimler: CLV ve sanal kâr/zarar (sabit 1 birim)

CLV: alınan oran × kapanış adil olasılığı − 1 (pozitif = kapanıştan iyi fiyat alındı). Uzun vadede kârı en iyi öngören ölçü budur; kâr/zarar çok daha gürültülüdür.

| Tür | Seçim | Sonuçlanan | Tutan | Ort. oran | Kâr (birim) | ROI | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 4 | 4 | 1 | 3.54 | -1.95 | −%48.8 ±100.4 | −%26.80 ±5.28 (n 2) |
| Düşük eşikli ayrı liste (EV ≥ -%8; değer değil, beklenen getiri eksi) | 19 | 19 | 4 | 5.45 | -8.67 | −%45.6 ±53.2 | −%20.05 ±6.22 (n 15) |
| Maç başına en olası seçenek (bilgi, oynanmaz) | 1389 | 1375 | 736 | 1.61 | -270.72 | −%19.7 ±4.2 | −%17.71 ±0.32 (n 1274) |
| Motor değerli seçimi (kayıt anındaki eşik) | 4 | 4 | 1 | 3.54 | -1.95 | −%48.8 ±100.4 | −%26.80 ±5.28 (n 2) |
| Anlık Nesine gecikme uyarısı (taze borsa fiyatına göre ≥ %4) | 1 | 1 | 0 | 2.55 | -1.00 | −%100.0 ±0.0 | - (n 0) |
| Yarı Motoru değerli seçimi (İY, İY/MS; kayıt anındaki eşik) | 1 | 1 | 0 | 6.55 | -1.00 | −%100.0 ±0.0 | −%21.20 (n 1) |

### 1,80 dahil, 5,00 hariç seçimler

Aynı seçim farklı türlerde yer alabilir. Satırlar toplanmaz. İsabet ve ROI yalnız sonuçlanan seçimleri, CLV ise sonraki fiyatı bulunan seçimleri kapsar. Az sayıda seçimden kalıcı avantaj çıkarılamaz.

| Tür | Sonuçlanan | İsabet | ROI | CLV sayısı | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 3 | %33.3 | −%31.7 | 1 | −%29.50 |
| Düşük eşikli ayrı liste (EV ≥ -%8; değer değil, beklenen getiri eksi) | 10 | %20.0 | −%29.7 | 10 | −%18.82 |
| Maç başına en olası seçenek (bilgi, oynanmaz) | 175 | %31.4 | −%26.0 | 165 | −%19.59 |
| Motor değerli seçimi (kayıt anındaki eşik) | 3 | %33.3 | −%31.7 | 1 | −%29.50 |
| Anlık Nesine gecikme uyarısı (taze borsa fiyatına göre ≥ %4) | 1 | %0.0 | −%100.0 | 0 | - |

> Sonuçlanan seçim 200'den az olan türlerde ROI tamamen şansa açık; ± aralığı sıfırı içeriyorsa kâr da zarar da kanıt değildir.

## İlk 11 güncellemesi

Geç veya zamanı doğrulanamayan 24 maç ölçüm dışında. Maç öncesi ilk 11 kaydı olan maç: 464; eksik etkisi uygulanan (fiyat ilk 11'den önce alınmış ve düzenli oyuncu eksiği var): 7. Fark: güncel tahminin log-loss'u − ilk tahminin (negatif = güncelleme iyileştirdi). Üreten: `scripts/ilk11_guncelle.py`.

- 408: kadro öncesi olduğu doğrulanmayan fiyat.
- 49: takım geçmişi yetersiz (en az 5 önceki ilk 11 gerekli).

75 dakikalık muhafazakâr sınırı geçmek, fiyatın kadroyu kesin içerdiğini kanıtlamaz.

| Pazar | Maç | Log-loss farkı |
| --- | ---: | ---: |
| MS (1X2) | 7 | -0.0091 ±0.0271 |
| 2.5 Alt/Üst | 2 | +0.0012 ±0.0095 |
| KG | 2 | -0.0030 ±0.0001 |
| İY (1X2) | 7 | -0.0125 ±0.0196 |

### Erken fiyatla kadro deneyi

210 maç önü eşleştirme; 208 doğrulanmış sonuç. Aynı erken fiyatla kadrolu/kadrosuz tahmin; en güncel tahminle kıyas değildir. Yalnız yeni zaman damgalı kayıtlar. Ana tahmin ve seçimler değiştirilmez.

| Pazar | Maç | Log-loss farkı |
| --- | ---: | ---: |
| MS (1X2) | 208 | +0.0021 ±0.0034 |
| 2.5 Alt/Üst | 207 | +0.0004 ±0.0035 |
| KG | 207 | -0.0017 ±0.0021 |
| 2.5 Üst + KG Var | 23 | -0.0020 ±0.0061 |
| İY (1X2) | 208 | +0.0012 ±0.0028 |

Birleşik pazar yalnız ilk 11 öncesi gol fiyatı ve iki kayıtlı ortak olasılık varsa ölçülür. Eski kayıtlar tekil olasılıkların çarpımıyla tamamlanmaz.

### Düzenli kalecisi eksik takımların maçları

Aynı maçta başka eksikler de olabilir. Fark tüm kadro güncellemesini ölçer. Küçük örneklemlerden kaleci etkisi çıkarılamaz.

| Kayıt | Pazar | Maç | Log-loss farkı |
|---|---|---:|---:|
| Erken fiyat | 2.5 Alt/Üst | 47 | -0.0018 |
| Erken fiyat | KG | 47 | -0.0052 |
| Erken fiyat | 2.5 Üst + KG Var | 2 | +0.0070 |
