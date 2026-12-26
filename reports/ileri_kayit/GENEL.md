# İleriye dönük kayıt: tüm dönem

Maçlar başlamadan önce kaydedilen tahminlerin gerçek sonuçlarla karşılaştırması. Kaynak: `data/ileri_kayit/`, üreten: `scripts/ileri_kayit.py` (`ileri-kayit` iş akışı). Haftalık dosyalar: `haftalik/`. Aynı anda kaydedilen oran kıyası: [PIYASA.md](PIYASA.md). [Günlük ilk 1, 3, 5 ve 10](GUNLUK_SIRALAMA.md). Pazar pazar kör test: [KOR_PAZAR.md](KOR_PAZAR.md). Yarı pazarlarında Nesine oranının kapanışa göre değeri: [YARI_KAPANIS.md](YARI_KAPANIS.md).

**Maç önü veri kanıtı:** ESPN ilk 11 453 maç (mevki bilgisi kullanılabilir 366 maç); Premier League FPL durum bilgisi 23 maç. Ham gözlemler `mac_onu.jsonl` dosyalarında; tahmin başarısı sayımına dahil değil.

Pro Motoru maç öncesi 1X2 kaydı: 331. Aynı karar penceresinde sonuçlanan ortak maç: 177. Ortak maçlarda log-loss (Pro / Kapanış): 0.9753 / 0.9674. Eşli fark: örneklem küçük (en az 500 eşli maç gerekir): üstünlük iddiası yok.

**Pro ek lig deneyi:** 4 zaman damgalı kayıt (ARG: 1, USA: 3). Yalnız önceki skorlar; ana performansa ve seçimlere dahil değildir. Ham kayıt: `pro_golge.jsonl`.

[Günlük karneler](gunluk/) · [Haftalık karneler](haftalik/) · [Aylık karneler](aylik/) · [Motor ve oran paneli](PANEL.md)

Kayıtlı maç: 1689, sonucu doğrulanan: 1458, sonuç bekleyen ya da doğrulanamayan: 231. Seçim: 1581.
LiveScore üzerinden doğrulanan sonuç: 696.
Nesine sonuç akışından (maç koduyla) doğrulanan sonuç: 132.
Depodaki football-data lig dosyalarından doğrulanan sonuç: 2.
İki kaynak bağlantısıyla elle doğrulanan sonuç: 28.
İlk yarı skoru doğrulanan: 1439/1458 (İY, İY/MS ve yarı seçimleri yalnız bunlarda sonuçlanır).
Çalışma: 472; Nesine erişilemeyen: 1; ESPN günü okunamayan: 0.
Son sonuç turu (2026-12-26T14:13:49+00:00): 102 arandı, 8 eklendi; 101 bitmiş ESPN maçına eşleşmedi, 1 skor teyidi yok, 0 özet erişim hatası.
Son tur saatine göre açık kayıtlar: 107 başlamamış, 13 ilk 90 dakikada, 94 arama penceresinde ama doğrulanmamış, 17 arama penceresinden eski.

## Pazar bazında isabet ve kalibrasyon

İlk kayıtlar kullanılır. Yarı Motoru, Kapanış Motoru’nun skor dağılımını kullanır. Son iki sütun yalnızca her iki tarafta da fiyat veya tahmin bulunan aynı maçları karşılaştırır. Brier ve log-loss için düşük değer daha iyidir. Taban: hep en sık sonucu söyleyen tahminin isabeti; nadir pazarlarda (5.5/6.5 Üst gibi) isabet bu tabandan ibaret olabilir. Beceri: dönemin gerçek frekanslarını sabit tahmin etmeye göre Brier beceri skoru (0 = tabandan iyi değil, pozitif = daha iyi).

| Motor | Pazar | Maç | İsabet | Taban | Beceri | Brier | Log-loss | Ortak maç | Ortak log-loss (motor / piyasa) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Kapanış | MS (1X2) | 1458 | %53.8 ±2.6 | %43.5 | +0.127 | 0.567 | 0.953 | 1445 | 0.952 / 0.946 |
| Kapanış | 1.5 Alt/Üst | 1085 | %77.4 ±2.5 | %77.4 | +0.025 | 0.341 | 0.523 | - | - |
| Kapanış | 2.5 Alt/Üst | 1085 | %59.9 ±2.9 | %53.5 | +0.049 | 0.473 | 0.666 | 996 | 0.665 / 0.665 |
| Kapanış | 3.5 Alt/Üst | 1085 | %66.7 ±2.8 | %65.5 | +0.053 | 0.428 | 0.618 | - | - |
| Kapanış | KG | 1085 | %56.7 ±2.9 | %55.0 | +0.018 | 0.486 | 0.679 | - | - |
| Kapanış | Ev 1.5 Üst | 1085 | %64.1 ±2.9 | %56.1 | +0.100 | 0.443 | 0.634 | - | - |
| Kapanış | Dep 1.5 Üst | 1085 | %68.0 ±2.8 | %63.1 | +0.102 | 0.418 | 0.606 | - | - |
| Yarı | İY (1X2) | 1439 | %47.4 ±2.6 | %38.2 | +0.075 | 0.611 | 1.010 | - | - |
| Yarı | 2Y (1X2) | 1227 | %46.6 ±2.8 | %38.5 | +0.068 | 0.617 | 1.026 | - | - |
| Yarı | İY/MS | 1439 | %34.5 ±2.5 | %26.3 | +0.062 | 0.785 | 1.835 | - | - |
| Yarı | İY 1.5 Üst | 1068 | %64.7 ±2.9 | %64.4 | +0.021 | 0.449 | 0.641 | - | - |
| Yarı | 2Y 1.5 Üst | 1068 | %56.8 ±3.0 | %53.1 | +0.019 | 0.489 | 0.682 | - | - |
| Yarı | İki Yarıda KG | 1068 | %94.1 ±1.4 | %94.1 | +0.006 | 0.110 | 0.221 | - | - |
| Yarı | 5.5 Alt/Üst | 1001 | %92.5 ±1.6 | %92.5 | +0.048 | 0.132 | 0.245 | - | - |
| Yarı | 6.5 Alt/Üst | 1001 | %97.3 ±1.0 | %97.3 | +0.028 | 0.051 | 0.115 | - | - |
| Yarı | İY 0.5 Üst | 463 | %71.5 ±4.1 | %71.5 | +0.021 | 0.399 | 0.588 | - | - |
| Yarı | İY KG | 463 | %79.3 ±3.7 | %79.3 | +0.010 | 0.326 | 0.505 | - | - |
| Yarı | 2Y KG | 463 | %71.9 ±4.1 | %71.9 | +0.010 | 0.400 | 0.589 | - | - |
| Yarı | İki Yarıda 1.5 Üst | 463 | %81.2 ±3.6 | %81.2 | +0.026 | 0.297 | 0.470 | - | - |
| Yarı | Gol aralığı | 468 | %42.5 ±4.5 | %43.2 | +0.015 | 0.674 | 1.217 | - | - |
| Yarı | İY skoru | 984 | %29.5 ±2.8 | %27.6 | +0.021 | 0.816 | 1.989 | - | - |
| Yarı | 2Y skoru | 984 | %20.0 ±2.5 | %20.6 | +0.008 | 0.871 | 2.270 | - | - |

Kalibrasyon tablolarında gerçekleşenin yanındaki aralık 95% Wilson aralığıdır; tahmin bu aralığın dışındaysa bant "dışında" diye işaretlenir (ortalama sapma düşük olasılık bantlarındaki hatayı gizleyebilir).

### Kalibrasyon: MS (her seçim ayrı) (ortalama sapma %1.1)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 228 | %6.5 | %3.9 (%2.1-7.3) | aralıkta |
| %10-20 | 606 | %16.1 | %15.2 (%12.5-18.3) | aralıkta |
| %20-30 | 1587 | %25.2 | %25.9 (%23.8-28.1) | aralıkta |
| %30-40 | 718 | %34.4 | %33.7 (%30.3-37.2) | aralıkta |
| %40-50 | 469 | %44.7 | %43.5 (%39.1-48.0) | aralıkta |
| %50-60 | 358 | %54.6 | %56.1 (%51.0-61.2) | aralıkta |
| %60-70 | 202 | %64.5 | %63.9 (%57.0-70.2) | aralıkta |
| %70-80 | 123 | %75.1 | %77.2 (%69.1-83.8) | aralıkta |
| %80-90 | 64 | %84.9 | %90.6 (%81.0-95.6) | aralıkta |
| %90-100 | 19 | %92.7 | %89.5 (%68.6-97.1) | aralıkta |

### Kalibrasyon: 2.5 Üst (ortalama sapma %2.3)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %20-30 | 8 | %29.1 | %12.5 (%2.2-47.1) | aralıkta |
| %30-40 | 59 | %36.2 | %37.3 (%26.1-50.0) | aralıkta |
| %40-50 | 233 | %46.0 | %39.5 (%33.4-45.9) | dışında |
| %50-60 | 454 | %54.8 | %54.0 (%49.4-58.5) | aralıkta |
| %60-70 | 243 | %64.3 | %64.6 (%58.4-70.4) | aralıkta |
| %70-80 | 76 | %73.9 | %69.7 (%58.7-78.9) | aralıkta |
| %80-90 | 12 | %82.6 | %83.3 (%55.2-95.3) | aralıkta |

### Kalibrasyon: KG Var (ortalama sapma %0.6)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %20-30 | 1 | %28.1 | %0.0 (%0.0-79.3) | aralıkta |
| %30-40 | 29 | %37.8 | %41.4 (%25.5-59.3) | aralıkta |
| %40-50 | 194 | %46.3 | %46.9 (%40.0-53.9) | aralıkta |
| %50-60 | 622 | %55.2 | %54.7 (%50.7-58.5) | aralıkta |
| %60-70 | 219 | %63.4 | %63.5 (%56.9-69.6) | aralıkta |
| %70-80 | 20 | %72.6 | %75.0 (%53.1-88.8) | aralıkta |

### Kalibrasyon: İY/MS (her seçim ayrı) (ortalama sapma %0.2)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 7367 | %4.4 | %4.3 (%3.9-4.8) | aralıkta |
| %10-20 | 3870 | %14.7 | %14.6 (%13.5-15.7) | aralıkta |
| %20-30 | 949 | %23.8 | %23.4 (%20.8-26.2) | aralıkta |
| %30-40 | 423 | %34.2 | %34.5 (%30.1-39.2) | aralıkta |
| %40-50 | 187 | %44.1 | %45.5 (%38.5-52.6) | aralıkta |
| %50-60 | 92 | %54.0 | %62.0 (%51.7-71.2) | aralıkta |
| %60-70 | 48 | %64.3 | %72.9 (%59.0-83.4) | aralıkta |
| %70-80 | 14 | %74.4 | %64.3 (%38.8-83.7) | aralıkta |
| %80-90 | 1 | %82.2 | %100.0 (%20.7-100.0) | aralıkta |

### Kalibrasyon: İki Yarıda KG Var (ortalama sapma %0.6)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 986 | %5.7 | %5.9 (%4.6-7.5) | aralıkta |
| %10-20 | 82 | %11.9 | %6.1 (%2.6-13.5) | aralıkta |

### Kalibrasyon: 5.5 Üst (ortalama sapma %0.9)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 766 | %5.8 | %5.0 (%3.6-6.7) | aralıkta |
| %10-20 | 206 | %13.3 | %14.1 (%10.0-19.5) | aralıkta |
| %20-30 | 26 | %23.4 | %26.9 (%13.7-46.1) | aralıkta |
| %30-40 | 3 | %32.0 | %33.3 (%6.1-79.2) | aralıkta |

## Seçimler: CLV ve sanal kâr/zarar (sabit 1 birim)

CLV: alınan oran × kapanış adil olasılığı − 1 (pozitif = kapanıştan iyi fiyat alındı). Uzun vadede kârı en iyi öngören ölçü budur; kâr/zarar çok daha gürültülüdür.

| Tür | Seçim | Sonuçlanan | Tutan | Ort. oran | Kâr (birim) | ROI | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 4 | 4 | 1 | 3.54 | -1.95 | −%48.8 ±100.4 | −%26.80 ±5.28 (n 2) |
| Düşük eşikli ayrı liste (EV ≥ -%8; değer değil, beklenen getiri eksi) | 21 | 19 | 4 | 5.45 | -8.67 | −%45.6 ±53.2 | −%20.18 ±5.47 (n 17) |
| Maç başına en olası seçenek (bilgi, oynanmaz) | 1550 | 1392 | 747 | 1.61 | -271.33 | −%19.5 ±4.2 | −%17.67 ±0.29 (n 1429) |
| Motor değerli seçimi (kayıt anındaki eşik) | 4 | 4 | 1 | 3.54 | -1.95 | −%48.8 ±100.4 | −%26.80 ±5.28 (n 2) |
| Anlık Nesine gecikme uyarısı (taze borsa fiyatına göre ≥ %4) | 1 | 1 | 0 | 2.55 | -1.00 | −%100.0 ±0.0 | - (n 0) |
| Yarı Motoru değerli seçimi (İY, İY/MS; kayıt anındaki eşik) | 1 | 1 | 0 | 6.55 | -1.00 | −%100.0 ±0.0 | −%21.20 (n 1) |

### 1,80 dahil, 5,00 hariç seçimler

Aynı seçim farklı türlerde yer alabilir. Satırlar toplanmaz. İsabet ve ROI yalnız sonuçlanan seçimleri, CLV ise sonraki fiyatı bulunan seçimleri kapsar. Az sayıda seçimden kalıcı avantaj çıkarılamaz.

| Tür | Sonuçlanan | İsabet | ROI | CLV sayısı | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 3 | %33.3 | −%31.7 | 1 | −%29.50 |
| Düşük eşikli ayrı liste (EV ≥ -%8; değer değil, beklenen getiri eksi) | 10 | %20.0 | −%29.7 | 12 | −%19.20 |
| Maç başına en olası seçenek (bilgi, oynanmaz) | 179 | %31.3 | −%26.4 | 176 | −%19.57 |
| Motor değerli seçimi (kayıt anındaki eşik) | 3 | %33.3 | −%31.7 | 1 | −%29.50 |
| Anlık Nesine gecikme uyarısı (taze borsa fiyatına göre ≥ %4) | 1 | %0.0 | −%100.0 | 0 | - |

> Sonuçlanan seçim 200'den az olan türlerde ROI tamamen şansa açık; ± aralığı sıfırı içeriyorsa kâr da zarar da kanıt değildir.

## İlk 11 güncellemesi

Geç veya zamanı doğrulanamayan 24 maç ölçüm dışında. Maç öncesi ilk 11 kaydı olan maç: 471; eksik etkisi uygulanan (fiyat ilk 11'den önce alınmış ve düzenli oyuncu eksiği var): 7. Fark: güncel tahminin log-loss'u − ilk tahminin (negatif = güncelleme iyileştirdi). Üreten: `scripts/ilk11_guncelle.py`.

- 415: kadro öncesi olduğu doğrulanmayan fiyat.
- 49: takım geçmişi yetersiz (en az 5 önceki ilk 11 gerekli).

75 dakikalık muhafazakâr sınırı geçmek, fiyatın kadroyu kesin içerdiğini kanıtlamaz.

| Pazar | Maç | Log-loss farkı |
| --- | ---: | ---: |
| MS (1X2) | 7 | -0.0091 ±0.0271 |
| 2.5 Alt/Üst | 2 | +0.0012 ±0.0095 |
| KG | 2 | -0.0030 ±0.0001 |
| İY (1X2) | 7 | -0.0125 ±0.0196 |

### Erken fiyatla kadro deneyi

217 maç önü eşleştirme; 209 doğrulanmış sonuç. Aynı erken fiyatla kadrolu/kadrosuz tahmin; en güncel tahminle kıyas değildir. Yalnız yeni zaman damgalı kayıtlar. Ana tahmin ve seçimler değiştirilmez.

| Pazar | Maç | Log-loss farkı |
| --- | ---: | ---: |
| MS (1X2) | 209 | +0.0020 ±0.0034 |
| 2.5 Alt/Üst | 208 | +0.0001 ±0.0036 |
| KG | 208 | -0.0019 ±0.0022 |
| 2.5 Üst + KG Var | 24 | -0.0047 ±0.0079 |
| İY (1X2) | 209 | +0.0011 ±0.0028 |

Birleşik pazar yalnız ilk 11 öncesi gol fiyatı ve iki kayıtlı ortak olasılık varsa ölçülür. Eski kayıtlar tekil olasılıkların çarpımıyla tamamlanmaz.

### Düzenli kalecisi eksik takımların maçları

Aynı maçta başka eksikler de olabilir. Fark tüm kadro güncellemesini ölçer. Küçük örneklemlerden kaleci etkisi çıkarılamaz.

| Kayıt | Pazar | Maç | Log-loss farkı |
|---|---|---:|---:|
| Erken fiyat | 2.5 Alt/Üst | 48 | -0.0030 |
| Erken fiyat | KG | 48 | -0.0060 |
| Erken fiyat | 2.5 Üst + KG Var | 3 | -0.0181 |
