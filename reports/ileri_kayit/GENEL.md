# İleriye dönük kayıt: tüm dönem

Maçlar başlamadan önce kaydedilen tahminlerin gerçek sonuçlarla karşılaştırması. Kaynak: `data/ileri_kayit/`, üreten: `scripts/ileri_kayit.py` (`ileri-kayit` iş akışı). Haftalık dosyalar: `haftalik/`. Aynı anda kaydedilen oran kıyası: [PIYASA.md](PIYASA.md). Pazar pazar kör test: [KOR_PAZAR.md](KOR_PAZAR.md). Yarı pazarlarında Nesine oranının kapanışa göre değeri: [YARI_KAPANIS.md](YARI_KAPANIS.md).

**Maç önü veri kanıtı:** ESPN ilk 11 192 maç (mevki bilgisi kullanılabilir 151 maç); Premier League FPL durum bilgisi 9 maç. Ham gözlemler `mac_onu.jsonl` dosyalarında; tahmin başarısı sayımına dahil değil.

Pro Motoru maç öncesi 1X2 kaydı: 173. Aynı karar penceresinde sonuçlanan ortak maç: 67. Ortak maçlarda log-loss (Pro / Kapanış): 0.9068 / 0.9157. Eşli fark: örneklem küçük (en az 500 eşli maç gerekir): üstünlük iddiası yok.

**Pro ek lig deneyi:** 3 zaman damgalı kayıt (ARG: 1, USA: 2). Yalnız önceki skorlar; ana performansa ve seçimlere dahil değildir. Ham kayıt: `pro_golge.jsonl`.

[Günlük karneler](gunluk/) · [Haftalık karneler](haftalik/) · [Aylık karneler](aylik/) · [Motor ve oran paneli](PANEL.md)

Kayıtlı maç: 915, sonucu doğrulanan: 772, sonuç bekleyen ya da doğrulanamayan: 143. Seçim: 805.
LiveScore üzerinden doğrulanan sonuç: 373.
Nesine sonuç akışından (ev bilgisayarı, maç koduyla) doğrulanan sonuç: 37.
İki kaynak bağlantısıyla elle doğrulanan sonuç: 28.
İlk yarı skoru doğrulanan: 758/772 (İY, İY/MS ve yarı seçimleri yalnız bunlarda sonuçlanır).
Çalışma: 202; Nesine erişilemeyen: 0; ESPN günü okunamayan: 0.
Son sonuç turu (2026-12-18T09:18:57+00:00): 45 arandı, 0 eklendi; 44 bitmiş ESPN maçına eşleşmedi, 1 skor teyidi yok, 0 özet erişim hatası.
Son tur saatine göre açık kayıtlar: 92 başlamamış, 6 ilk 90 dakikada, 45 arama penceresinde ama doğrulanmamış, 0 arama penceresinden eski.

## Pazar bazında isabet ve kalibrasyon

İlk kayıtlar kullanılır. Yarı Motoru, Kapanış Motoru’nun skor dağılımını kullanır. Son iki sütun yalnızca her iki tarafta da fiyat veya tahmin bulunan aynı maçları karşılaştırır. Brier ve log-loss için düşük değer daha iyidir. Taban: hep en sık sonucu söyleyen tahminin isabeti; nadir pazarlarda (5.5/6.5 Üst gibi) isabet bu tabandan ibaret olabilir. Beceri: dönemin gerçek frekanslarını sabit tahmin etmeye göre Brier beceri skoru (0 = tabandan iyi değil, pozitif = daha iyi).

| Motor | Pazar | Maç | İsabet | Taban | Beceri | Brier | Log-loss | Ortak maç | Ortak log-loss (motor / piyasa) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Kapanış | MS (1X2) | 772 | %54.1 ±3.5 | %43.5 | +0.136 | 0.562 | 0.945 | 758 | 0.944 / 0.938 |
| Kapanış | 1.5 Alt/Üst | 607 | %76.9 ±3.4 | %76.9 | +0.024 | 0.346 | 0.529 | - | - |
| Kapanış | 2.5 Alt/Üst | 607 | %59.5 ±3.9 | %53.7 | +0.058 | 0.468 | 0.660 | 517 | 0.658 / 0.658 |
| Kapanış | 3.5 Alt/Üst | 607 | %68.2 ±3.7 | %66.2 | +0.058 | 0.421 | 0.611 | - | - |
| Kapanış | KG | 607 | %55.7 ±4.0 | %53.7 | +0.014 | 0.491 | 0.684 | - | - |
| Kapanış | Ev 1.5 Üst | 607 | %67.1 ±3.7 | %57.3 | +0.132 | 0.424 | 0.614 | - | - |
| Kapanış | Dep 1.5 Üst | 607 | %67.9 ±3.7 | %63.6 | +0.104 | 0.415 | 0.602 | - | - |
| Yarı | İY (1X2) | 758 | %46.4 ±3.6 | %37.6 | +0.063 | 0.619 | 1.023 | - | - |
| Yarı | 2Y (1X2) | 546 | %49.3 ±4.2 | %38.8 | +0.091 | 0.601 | 1.001 | - | - |
| Yarı | İY/MS | 758 | %33.9 ±3.4 | %26.9 | +0.060 | 0.787 | 1.837 | - | - |
| Yarı | İY 1.5 Üst | 595 | %65.7 ±3.8 | %65.2 | +0.023 | 0.443 | 0.635 | - | - |
| Yarı | 2Y 1.5 Üst | 595 | %55.6 ±4.0 | %53.3 | +0.013 | 0.492 | 0.685 | - | - |
| Yarı | İki Yarıda KG | 595 | %94.3 ±1.9 | %94.3 | +0.005 | 0.107 | 0.217 | - | - |
| Yarı | 5.5 Alt/Üst | 523 | %92.4 ±2.3 | %92.4 | +0.062 | 0.133 | 0.244 | - | - |
| Yarı | 6.5 Alt/Üst | 523 | %98.1 ±1.2 | %98.1 | +0.028 | 0.036 | 0.088 | - | - |
| Yarı | İY skoru | 511 | %28.8 ±3.9 | %27.4 | +0.021 | 0.814 | 1.968 | - | - |
| Yarı | 2Y skoru | 511 | %21.7 ±3.6 | %22.3 | +0.008 | 0.868 | 2.258 | - | - |

Kalibrasyon tablolarında gerçekleşenin yanındaki aralık 95% Wilson aralığıdır; tahmin bu aralığın dışındaysa bant "dışında" diye işaretlenir (ortalama sapma düşük olasılık bantlarındaki hatayı gizleyebilir).

### Kalibrasyon: MS (her seçim ayrı) (ortalama sapma %0.7)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 116 | %6.6 | %0.9 (%0.2-4.7) | dışında |
| %10-20 | 335 | %16.0 | %16.4 (%12.8-20.8) | aralıkta |
| %20-30 | 835 | %25.1 | %25.0 (%22.2-28.1) | aralıkta |
| %30-40 | 378 | %34.4 | %34.4 (%29.8-39.3) | aralıkta |
| %40-50 | 248 | %45.0 | %46.0 (%39.9-52.2) | aralıkta |
| %50-60 | 181 | %54.7 | %55.2 (%48.0-62.3) | aralıkta |
| %60-70 | 110 | %64.3 | %64.5 (%55.3-72.9) | aralıkta |
| %70-80 | 69 | %74.9 | %73.9 (%62.5-82.8) | aralıkta |
| %80-90 | 38 | %85.2 | %92.1 (%79.2-97.3) | aralıkta |
| %90-100 | 6 | %92.8 | %100.0 (%61.0-100.0) | aralıkta |

### Kalibrasyon: 2.5 Üst (ortalama sapma %2.2)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %20-30 | 5 | %29.1 | %0.0 (%0.0-43.4) | aralıkta |
| %30-40 | 35 | %36.3 | %37.1 (%23.2-53.7) | aralıkta |
| %40-50 | 133 | %46.1 | %42.1 (%34.1-50.6) | aralıkta |
| %50-60 | 247 | %54.7 | %52.6 (%46.4-58.8) | aralıkta |
| %60-70 | 129 | %64.2 | %64.3 (%55.8-72.1) | aralıkta |
| %70-80 | 49 | %74.1 | %73.5 (%59.7-83.8) | aralıkta |
| %80-90 | 9 | %82.5 | %88.9 (%56.5-98.0) | aralıkta |

### Kalibrasyon: KG Var (ortalama sapma %1.4)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %30-40 | 19 | %37.8 | %42.1 (%23.1-63.7) | aralıkta |
| %40-50 | 113 | %46.1 | %46.0 (%37.1-55.2) | aralıkta |
| %50-60 | 348 | %55.1 | %53.7 (%48.5-58.9) | aralıkta |
| %60-70 | 113 | %63.3 | %61.1 (%51.8-69.5) | aralıkta |
| %70-80 | 14 | %73.4 | %71.4 (%45.4-88.3) | aralıkta |

### Kalibrasyon: İY/MS (her seçim ayrı) (ortalama sapma %0.2)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 3895 | %4.4 | %4.4 (%3.8-5.1) | aralıkta |
| %10-20 | 2029 | %14.7 | %14.6 (%13.2-16.2) | aralıkta |
| %20-30 | 493 | %23.9 | %23.1 (%19.6-27.0) | aralıkta |
| %30-40 | 222 | %34.5 | %35.1 (%29.2-41.6) | aralıkta |
| %40-50 | 100 | %44.1 | %44.0 (%34.7-53.8) | aralıkta |
| %50-60 | 50 | %54.2 | %60.0 (%46.2-72.4) | aralıkta |
| %60-70 | 29 | %64.1 | %72.4 (%54.3-85.3) | aralıkta |
| %70-80 | 4 | %73.3 | %50.0 (%15.0-85.0) | aralıkta |

### Kalibrasyon: İki Yarıda KG Var (ortalama sapma %0.4)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 550 | %5.6 | %5.5 (%3.8-7.7) | aralıkta |
| %10-20 | 45 | %12.2 | %8.9 (%3.5-20.7) | aralıkta |

### Kalibrasyon: 5.5 Üst (ortalama sapma %1.5)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 399 | %5.7 | %4.5 (%2.9-7.0) | aralıkta |
| %10-20 | 103 | %13.4 | %15.5 (%9.8-23.8) | aralıkta |
| %20-30 | 19 | %23.1 | %26.3 (%11.8-48.8) | aralıkta |
| %30-40 | 2 | %32.5 | %50.0 (%9.5-90.5) | aralıkta |

## Seçimler: CLV ve sanal kâr/zarar (sabit 1 birim)

CLV: alınan oran × kapanış adil olasılığı − 1 (pozitif = kapanıştan iyi fiyat alındı). Uzun vadede kârı en iyi öngören ölçü budur; kâr/zarar çok daha gürültülüdür.

| Tür | Seçim | Sonuçlanan | Tutan | Ort. oran | Kâr (birim) | ROI | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 4 | 4 | 1 | 3.54 | -1.95 | −%48.8 ±100.4 | −%26.80 ±5.28 (n 2) |
| Maç başına en olası seçenek (bilgi, oynanmaz) | 795 | 733 | 357 | 1.75 | -171.34 | −%23.4 ±6.2 | −%18.18 ±0.47 (n 676) |
| Motor değerli seçimi (kayıt anındaki eşik) | 4 | 4 | 1 | 3.54 | -1.95 | −%48.8 ±100.4 | −%26.80 ±5.28 (n 2) |
| Anlık Nesine gecikme uyarısı (taze borsa fiyatına göre ≥ %4) | 1 | 1 | 0 | 2.55 | -1.00 | −%100.0 ±0.0 | - (n 0) |
| Yarı Motoru değerli seçimi (İY, İY/MS; kayıt anındaki eşik) | 1 | 1 | 0 | 6.55 | -1.00 | −%100.0 ±0.0 | −%21.20 (n 1) |

### 1,80 dahil, 5,00 hariç seçimler

Aynı seçim farklı türlerde yer alabilir. Satırlar toplanmaz. İsabet ve ROI yalnız sonuçlanan seçimleri, CLV ise sonraki fiyatı bulunan seçimleri kapsar. Az sayıda seçimden kalıcı avantaj çıkarılamaz.

| Tür | Sonuçlanan | İsabet | ROI | CLV sayısı | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 3 | %33.3 | −%31.7 | 1 | −%29.50 |
| Maç başına en olası seçenek (bilgi, oynanmaz) | 120 | %25.0 | −%34.6 | 115 | −%21.00 |
| Motor değerli seçimi (kayıt anındaki eşik) | 3 | %33.3 | −%31.7 | 1 | −%29.50 |
| Anlık Nesine gecikme uyarısı (taze borsa fiyatına göre ≥ %4) | 1 | %0.0 | −%100.0 | 0 | - |

> Sonuçlanan seçim 200'den az olan türlerde ROI tamamen şansa açık; ± aralığı sıfırı içeriyorsa kâr da zarar da kanıt değildir.

## İlk 11 güncellemesi

Geç veya zamanı doğrulanamayan 19 maç ölçüm dışında. Maç öncesi ilk 11 kaydı olan maç: 209; eksik etkisi uygulanan (fiyat ilk 11'den önce alınmış ve düzenli oyuncu eksiği var): 6. Fark: güncel tahminin log-loss'u − ilk tahminin (negatif = güncelleme iyileştirdi). Üreten: `scripts/ilk11_guncelle.py`.

- 197: kadro öncesi olduğu doğrulanmayan fiyat.
- 6: takım geçmişi yetersiz (en az 5 önceki ilk 11 gerekli).

75 dakikalık muhafazakâr sınırı geçmek, fiyatın kadroyu kesin içerdiğini kanıtlamaz.

| Pazar | Maç | Log-loss farkı |
| --- | ---: | ---: |
| MS (1X2) | 6 | +0.0017 ±0.0198 |
| 2.5 Alt/Üst | 2 | +0.0012 ±0.0095 |
| KG | 2 | -0.0030 ±0.0001 |
| İY (1X2) | 6 | -0.0038 ±0.0115 |

### Erken fiyatla kadro deneyi

3 maç önü eşleştirme; 2 doğrulanmış sonuç. Aynı erken fiyatla kadrolu/kadrosuz tahmin; en güncel tahminle kıyas değildir. Yalnız yeni zaman damgalı kayıtlar. Ana tahmin ve seçimler değiştirilmez.

| Pazar | Maç | Log-loss farkı |
| --- | ---: | ---: |
| MS (1X2) | 2 | -0.0160 ±0.0016 |
| 2.5 Alt/Üst | 2 | +0.0085 ±0.0042 |
| KG | 2 | -0.0043 ±0.0008 |
| İY (1X2) | 2 | -0.0245 ±0.0197 |
