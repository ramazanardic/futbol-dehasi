# İleriye dönük kayıt: tüm dönem

Maçlar başlamadan önce kaydedilen tahminlerin gerçek sonuçlarla karşılaştırması. Kaynak: `data/ileri_kayit/`, üreten: `scripts/ileri_kayit.py` (`ileri-kayit` iş akışı). Haftalık dosyalar: `haftalik/`. Aynı anda kaydedilen oran kıyası: [PIYASA.md](PIYASA.md). [Günlük ilk 1, 3, 5 ve 10](GUNLUK_SIRALAMA.md). Pazar pazar kör test: [KOR_PAZAR.md](KOR_PAZAR.md). Yarı pazarlarında Nesine oranının kapanışa göre değeri: [YARI_KAPANIS.md](YARI_KAPANIS.md).

**Maç önü veri kanıtı:** ESPN ilk 11 422 maç (mevki bilgisi kullanılabilir 341 maç); Premier League FPL durum bilgisi 17 maç. Ham gözlemler `mac_onu.jsonl` dosyalarında; tahmin başarısı sayımına dahil değil.

Pro Motoru maç öncesi 1X2 kaydı: 267. Aynı karar penceresinde sonuçlanan ortak maç: 157. Ortak maçlarda log-loss (Pro / Kapanış): 0.9556 / 0.9470. Eşli fark: örneklem küçük (en az 500 eşli maç gerekir): üstünlük iddiası yok.

**Pro ek lig deneyi:** 4 zaman damgalı kayıt (ARG: 1, USA: 3). Yalnız önceki skorlar; ana performansa ve seçimlere dahil değildir. Ham kayıt: `pro_golge.jsonl`.

[Günlük karneler](gunluk/) · [Haftalık karneler](haftalik/) · [Aylık karneler](aylik/) · [Motor ve oran paneli](PANEL.md)

Kayıtlı maç: 1359, sonucu doğrulanan: 1107, sonuç bekleyen ya da doğrulanamayan: 252. Seçim: 1210.
LiveScore üzerinden doğrulanan sonuç: 476.
Nesine sonuç akışından (ev bilgisayarı, maç koduyla) doğrulanan sonuç: 37.
İki kaynak bağlantısıyla elle doğrulanan sonuç: 28.
İlk yarı skoru doğrulanan: 1093/1107 (İY, İY/MS ve yarı seçimleri yalnız bunlarda sonuçlanır).
Çalışma: 293; Nesine erişilemeyen: 1; ESPN günü okunamayan: 0.
Son sonuç turu (2026-12-20T21:24:36+00:00): 244 arandı, 3 eklendi; 236 bitmiş ESPN maçına eşleşmedi, 5 skor teyidi yok, 0 özet erişim hatası.
Son tur saatine göre açık kayıtlar: 2 başlamamış, 9 ilk 90 dakikada, 241 arama penceresinde ama doğrulanmamış, 0 arama penceresinden eski.

## Pazar bazında isabet ve kalibrasyon

İlk kayıtlar kullanılır. Yarı Motoru, Kapanış Motoru’nun skor dağılımını kullanır. Son iki sütun yalnızca her iki tarafta da fiyat veya tahmin bulunan aynı maçları karşılaştırır. Brier ve log-loss için düşük değer daha iyidir. Taban: hep en sık sonucu söyleyen tahminin isabeti; nadir pazarlarda (5.5/6.5 Üst gibi) isabet bu tabandan ibaret olabilir. Beceri: dönemin gerçek frekanslarını sabit tahmin etmeye göre Brier beceri skoru (0 = tabandan iyi değil, pozitif = daha iyi).

| Motor | Pazar | Maç | İsabet | Taban | Beceri | Brier | Log-loss | Ortak maç | Ortak log-loss (motor / piyasa) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Kapanış | MS (1X2) | 1107 | %54.7 ±2.9 | %43.6 | +0.135 | 0.562 | 0.945 | 1093 | 0.944 / 0.938 |
| Kapanış | 1.5 Alt/Üst | 870 | %77.8 ±2.8 | %77.8 | +0.023 | 0.337 | 0.519 | - | - |
| Kapanış | 2.5 Alt/Üst | 870 | %59.7 ±3.3 | %53.8 | +0.047 | 0.474 | 0.666 | 780 | 0.666 / 0.667 |
| Kapanış | 3.5 Alt/Üst | 870 | %66.3 ±3.1 | %65.3 | +0.043 | 0.434 | 0.625 | - | - |
| Kapanış | KG | 870 | %57.1 ±3.3 | %55.9 | +0.016 | 0.485 | 0.678 | - | - |
| Kapanış | Ev 1.5 Üst | 870 | %65.4 ±3.2 | %56.3 | +0.117 | 0.434 | 0.624 | - | - |
| Kapanış | Dep 1.5 Üst | 870 | %67.4 ±3.1 | %63.6 | +0.094 | 0.420 | 0.607 | - | - |
| Yarı | İY (1X2) | 1093 | %45.7 ±3.0 | %37.3 | +0.069 | 0.616 | 1.017 | - | - |
| Yarı | 2Y (1X2) | 881 | %48.6 ±3.3 | %38.9 | +0.080 | 0.609 | 1.013 | - | - |
| Yarı | İY/MS | 1093 | %34.7 ±2.8 | %26.3 | +0.061 | 0.787 | 1.839 | - | - |
| Yarı | İY 1.5 Üst | 858 | %64.0 ±3.2 | %64.2 | +0.013 | 0.454 | 0.646 | - | - |
| Yarı | 2Y 1.5 Üst | 858 | %56.4 ±3.3 | %53.1 | +0.016 | 0.490 | 0.683 | - | - |
| Yarı | İki Yarıda KG | 858 | %94.2 ±1.6 | %94.2 | +0.003 | 0.109 | 0.220 | - | - |
| Yarı | 5.5 Alt/Üst | 786 | %92.7 ±1.8 | %92.7 | +0.042 | 0.129 | 0.242 | - | - |
| Yarı | 6.5 Alt/Üst | 786 | %97.6 ±1.1 | %97.6 | +0.019 | 0.046 | 0.107 | - | - |
| Yarı | İY 0.5 Üst | 263 | %75.7 ±5.2 | %75.7 | +0.001 | 0.368 | 0.555 | - | - |
| Yarı | İY KG | 263 | %79.5 ±4.9 | %79.5 | -0.003 | 0.327 | 0.508 | - | - |
| Yarı | 2Y KG | 263 | %68.8 ±5.6 | %68.8 | +0.009 | 0.425 | 0.616 | - | - |
| Yarı | İki Yarıda 1.5 Üst | 263 | %79.5 ±4.9 | %79.5 | -0.004 | 0.328 | 0.508 | - | - |
| Yarı | Gol aralığı | 263 | %42.2 ±6.0 | %43.0 | +0.002 | 0.677 | 1.222 | - | - |
| Yarı | İY skoru | 774 | %28.3 ±3.2 | %26.4 | +0.019 | 0.819 | 1.985 | - | - |
| Yarı | 2Y skoru | 774 | %20.3 ±2.8 | %20.5 | +0.008 | 0.871 | 2.275 | - | - |

Kalibrasyon tablolarında gerçekleşenin yanındaki aralık 95% Wilson aralığıdır; tahmin bu aralığın dışındaysa bant "dışında" diye işaretlenir (ortalama sapma düşük olasılık bantlarındaki hatayı gizleyebilir).

### Kalibrasyon: MS (her seçim ayrı) (ortalama sapma %1.1)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 162 | %6.5 | %2.5 (%1.0-6.2) | dışında |
| %10-20 | 456 | %16.0 | %14.9 (%11.9-18.5) | aralıkta |
| %20-30 | 1222 | %25.2 | %25.4 (%23.0-27.9) | aralıkta |
| %30-40 | 546 | %34.4 | %33.2 (%29.3-37.2) | aralıkta |
| %40-50 | 365 | %44.9 | %46.0 (%41.0-51.2) | aralıkta |
| %50-60 | 266 | %54.7 | %56.4 (%50.4-62.2) | aralıkta |
| %60-70 | 153 | %64.5 | %67.3 (%59.5-74.2) | aralıkta |
| %70-80 | 91 | %74.8 | %75.8 (%66.1-83.5) | aralıkta |
| %80-90 | 47 | %85.1 | %89.4 (%77.4-95.4) | aralıkta |
| %90-100 | 13 | %92.9 | %92.3 (%66.7-98.6) | aralıkta |

### Kalibrasyon: 2.5 Üst (ortalama sapma %2.7)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %20-30 | 6 | %29.1 | %16.7 (%3.0-56.4) | aralıkta |
| %30-40 | 47 | %36.4 | %38.3 (%25.8-52.6) | aralıkta |
| %40-50 | 190 | %46.1 | %40.5 (%33.8-47.6) | aralıkta |
| %50-60 | 356 | %54.7 | %53.4 (%48.2-58.5) | aralıkta |
| %60-70 | 197 | %64.4 | %66.0 (%59.1-72.2) | aralıkta |
| %70-80 | 63 | %73.9 | %68.3 (%56.0-78.4) | aralıkta |
| %80-90 | 11 | %82.6 | %81.8 (%52.3-94.9) | aralıkta |

### Kalibrasyon: KG Var (ortalama sapma %0.7)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %20-30 | 1 | %28.1 | %0.0 (%0.0-79.3) | aralıkta |
| %30-40 | 23 | %37.6 | %43.5 (%25.6-63.2) | aralıkta |
| %40-50 | 147 | %46.3 | %47.6 (%39.7-55.7) | aralıkta |
| %50-60 | 499 | %55.2 | %55.3 (%50.9-59.6) | aralıkta |
| %60-70 | 181 | %63.4 | %64.1 (%56.9-70.7) | aralıkta |
| %70-80 | 19 | %72.7 | %73.7 (%51.2-88.2) | aralıkta |

### Kalibrasyon: İY/MS (her seçim ayrı) (ortalama sapma %0.3)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 5586 | %4.4 | %4.4 (%3.9-5.0) | aralıkta |
| %10-20 | 2958 | %14.7 | %14.4 (%13.2-15.7) | aralıkta |
| %20-30 | 718 | %23.9 | %24.2 (%21.2-27.5) | aralıkta |
| %30-40 | 320 | %34.3 | %35.0 (%30.0-40.4) | aralıkta |
| %40-50 | 143 | %44.1 | %45.5 (%37.5-53.6) | aralıkta |
| %50-60 | 66 | %54.0 | %59.1 (%47.0-70.1) | aralıkta |
| %60-70 | 36 | %64.2 | %72.2 (%56.0-84.2) | aralıkta |
| %70-80 | 9 | %74.0 | %55.6 (%26.7-81.1) | aralıkta |
| %80-90 | 1 | %82.2 | %100.0 (%20.7-100.0) | aralıkta |

### Kalibrasyon: İki Yarıda KG Var (ortalama sapma %0.7)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 785 | %5.7 | %5.9 (%4.4-7.7) | aralıkta |
| %10-20 | 73 | %12.0 | %5.5 (%2.2-13.3) | aralıkta |

### Kalibrasyon: 5.5 Üst (ortalama sapma %1.0)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 595 | %5.8 | %4.7 (%3.3-6.7) | aralıkta |
| %10-20 | 165 | %13.3 | %13.9 (%9.5-20.0) | aralıkta |
| %20-30 | 23 | %23.2 | %21.7 (%9.7-41.9) | aralıkta |
| %30-40 | 3 | %32.0 | %33.3 (%6.1-79.2) | aralıkta |

## Seçimler: CLV ve sanal kâr/zarar (sabit 1 birim)

CLV: alınan oran × kapanış adil olasılığı − 1 (pozitif = kapanıştan iyi fiyat alındı). Uzun vadede kârı en iyi öngören ölçü budur; kâr/zarar çok daha gürültülüdür.

| Tür | Seçim | Sonuçlanan | Tutan | Ort. oran | Kâr (birim) | ROI | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 4 | 4 | 1 | 3.54 | -1.95 | −%48.8 ±100.4 | −%26.80 ±5.28 (n 2) |
| Düşük eşikli ayrı liste (EV ≥ -%8; değer değil, beklenen getiri eksi) | 12 | 11 | 1 | 6.54 | -8.05 | −%73.2 ±52.6 | −%24.53 ±9.77 (n 8) |
| Maç başına en olası seçenek (bilgi, oynanmaz) | 1188 | 1067 | 567 | 1.65 | -205.03 | −%19.2 ±4.9 | −%17.85 ±0.34 (n 1085) |
| Motor değerli seçimi (kayıt anındaki eşik) | 4 | 4 | 1 | 3.54 | -1.95 | −%48.8 ±100.4 | −%26.80 ±5.28 (n 2) |
| Anlık Nesine gecikme uyarısı (taze borsa fiyatına göre ≥ %4) | 1 | 1 | 0 | 2.55 | -1.00 | −%100.0 ±0.0 | - (n 0) |
| Yarı Motoru değerli seçimi (İY, İY/MS; kayıt anındaki eşik) | 1 | 1 | 0 | 6.55 | -1.00 | −%100.0 ±0.0 | −%21.20 (n 1) |

### 1,80 dahil, 5,00 hariç seçimler

Aynı seçim farklı türlerde yer alabilir. Satırlar toplanmaz. İsabet ve ROI yalnız sonuçlanan seçimleri, CLV ise sonraki fiyatı bulunan seçimleri kapsar. Az sayıda seçimden kalıcı avantaj çıkarılamaz.

| Tür | Sonuçlanan | İsabet | ROI | CLV sayısı | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 3 | %33.3 | −%31.7 | 1 | −%29.50 |
| Düşük eşikli ayrı liste (EV ≥ -%8; değer değil, beklenen getiri eksi) | 6 | %16.7 | −%50.8 | 6 | −%22.37 |
| Maç başına en olası seçenek (bilgi, oynanmaz) | 137 | %30.7 | −%25.0 | 137 | −%20.31 |
| Motor değerli seçimi (kayıt anındaki eşik) | 3 | %33.3 | −%31.7 | 1 | −%29.50 |
| Anlık Nesine gecikme uyarısı (taze borsa fiyatına göre ≥ %4) | 1 | %0.0 | −%100.0 | 0 | - |

> Sonuçlanan seçim 200'den az olan türlerde ROI tamamen şansa açık; ± aralığı sıfırı içeriyorsa kâr da zarar da kanıt değildir.

## İlk 11 güncellemesi

Geç veya zamanı doğrulanamayan 24 maç ölçüm dışında. Maç öncesi ilk 11 kaydı olan maç: 445; eksik etkisi uygulanan (fiyat ilk 11'den önce alınmış ve düzenli oyuncu eksiği var): 7. Fark: güncel tahminin log-loss'u − ilk tahminin (negatif = güncelleme iyileştirdi). Üreten: `scripts/ilk11_guncelle.py`.

- 392: kadro öncesi olduğu doğrulanmayan fiyat.
- 46: takım geçmişi yetersiz (en az 5 önceki ilk 11 gerekli).

75 dakikalık muhafazakâr sınırı geçmek, fiyatın kadroyu kesin içerdiğini kanıtlamaz.

| Pazar | Maç | Log-loss farkı |
| --- | ---: | ---: |
| MS (1X2) | 7 | -0.0091 ±0.0271 |
| 2.5 Alt/Üst | 2 | +0.0012 ±0.0095 |
| KG | 2 | -0.0030 ±0.0001 |
| İY (1X2) | 7 | -0.0125 ±0.0196 |

### Erken fiyatla kadro deneyi

197 maç önü eşleştirme; 189 doğrulanmış sonuç. Aynı erken fiyatla kadrolu/kadrosuz tahmin; en güncel tahminle kıyas değildir. Yalnız yeni zaman damgalı kayıtlar. Ana tahmin ve seçimler değiştirilmez.

| Pazar | Maç | Log-loss farkı |
| --- | ---: | ---: |
| MS (1X2) | 189 | +0.0022 ±0.0037 |
| 2.5 Alt/Üst | 188 | +0.0008 ±0.0038 |
| KG | 188 | -0.0017 ±0.0023 |
| 2.5 Üst + KG Var | 4 | -0.0085 ±0.0257 |
| İY (1X2) | 189 | +0.0015 ±0.0030 |

Birleşik pazar yalnız ilk 11 öncesi gol fiyatı ve iki kayıtlı ortak olasılık varsa ölçülür. Eski kayıtlar tekil olasılıkların çarpımıyla tamamlanmaz.

### Düzenli kalecisi eksik takımların maçları

Aynı maçta başka eksikler de olabilir. Fark tüm kadro güncellemesini ölçer. Küçük örneklemlerden kaleci etkisi çıkarılamaz.

| Kayıt | Pazar | Maç | Log-loss farkı |
|---|---|---:|---:|
| Erken fiyat | 2.5 Alt/Üst | 46 | -0.0017 |
| Erken fiyat | KG | 46 | -0.0051 |
| Erken fiyat | 2.5 Üst + KG Var | 1 | +0.0281 |
