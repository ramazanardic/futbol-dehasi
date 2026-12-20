# İleriye dönük kayıt: tüm dönem

Maçlar başlamadan önce kaydedilen tahminlerin gerçek sonuçlarla karşılaştırması. Kaynak: `data/ileri_kayit/`, üreten: `scripts/ileri_kayit.py` (`ileri-kayit` iş akışı). Haftalık dosyalar: `haftalik/`. Aynı anda kaydedilen oran kıyası: [PIYASA.md](PIYASA.md). [Günlük ilk 1, 3, 5 ve 10](GUNLUK_SIRALAMA.md). Pazar pazar kör test: [KOR_PAZAR.md](KOR_PAZAR.md). Yarı pazarlarında Nesine oranının kapanışa göre değeri: [YARI_KAPANIS.md](YARI_KAPANIS.md).

**Maç önü veri kanıtı:** ESPN ilk 11 391 maç (mevki bilgisi kullanılabilir 313 maç); Premier League FPL durum bilgisi 16 maç. Ham gözlemler `mac_onu.jsonl` dosyalarında; tahmin başarısı sayımına dahil değil.

Pro Motoru maç öncesi 1X2 kaydı: 267. Aynı karar penceresinde sonuçlanan ortak maç: 132. Ortak maçlarda log-loss (Pro / Kapanış): 0.9511 / 0.9526. Eşli fark: örneklem küçük (en az 500 eşli maç gerekir): üstünlük iddiası yok.

**Pro ek lig deneyi:** 4 zaman damgalı kayıt (ARG: 1, USA: 3). Yalnız önceki skorlar; ana performansa ve seçimlere dahil değildir. Ham kayıt: `pro_golge.jsonl`.

[Günlük karneler](gunluk/) · [Haftalık karneler](haftalik/) · [Aylık karneler](aylik/) · [Motor ve oran paneli](PANEL.md)

Kayıtlı maç: 1355, sonucu doğrulanan: 1035, sonuç bekleyen ya da doğrulanamayan: 320. Seçim: 1203.
LiveScore üzerinden doğrulanan sonuç: 459.
Nesine sonuç akışından (ev bilgisayarı, maç koduyla) doğrulanan sonuç: 37.
İki kaynak bağlantısıyla elle doğrulanan sonuç: 28.
İlk yarı skoru doğrulanan: 1021/1035 (İY, İY/MS ve yarı seçimleri yalnız bunlarda sonuçlanır).
Çalışma: 283; Nesine erişilemeyen: 0; ESPN günü okunamayan: 0.
Son sonuç turu (2026-12-20T14:40:31+00:00): 214 arandı, 5 eklendi; 206 bitmiş ESPN maçına eşleşmedi, 4 skor teyidi yok, 0 özet erişim hatası.
Son tur saatine göre açık kayıtlar: 80 başlamamış, 31 ilk 90 dakikada, 209 arama penceresinde ama doğrulanmamış, 0 arama penceresinden eski.

## Pazar bazında isabet ve kalibrasyon

İlk kayıtlar kullanılır. Yarı Motoru, Kapanış Motoru’nun skor dağılımını kullanır. Son iki sütun yalnızca her iki tarafta da fiyat veya tahmin bulunan aynı maçları karşılaştırır. Brier ve log-loss için düşük değer daha iyidir. Taban: hep en sık sonucu söyleyen tahminin isabeti; nadir pazarlarda (5.5/6.5 Üst gibi) isabet bu tabandan ibaret olabilir. Beceri: dönemin gerçek frekanslarını sabit tahmin etmeye göre Brier beceri skoru (0 = tabandan iyi değil, pozitif = daha iyi).

| Motor | Pazar | Maç | İsabet | Taban | Beceri | Brier | Log-loss | Ortak maç | Ortak log-loss (motor / piyasa) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Kapanış | MS (1X2) | 1035 | %54.1 ±3.0 | %43.5 | +0.128 | 0.567 | 0.952 | 1021 | 0.951 / 0.945 |
| Kapanış | 1.5 Alt/Üst | 810 | %77.9 ±2.9 | %77.9 | +0.020 | 0.337 | 0.518 | - | - |
| Kapanış | 2.5 Alt/Üst | 810 | %58.4 ±3.4 | %53.5 | +0.039 | 0.478 | 0.670 | 720 | 0.671 / 0.672 |
| Kapanış | 3.5 Alt/Üst | 810 | %66.9 ±3.2 | %65.7 | +0.037 | 0.434 | 0.625 | - | - |
| Kapanış | KG | 810 | %56.4 ±3.4 | %55.6 | +0.011 | 0.488 | 0.681 | - | - |
| Kapanış | Ev 1.5 Üst | 810 | %64.7 ±3.3 | %56.7 | +0.109 | 0.437 | 0.627 | - | - |
| Kapanış | Dep 1.5 Üst | 810 | %67.5 ±3.2 | %63.8 | +0.094 | 0.418 | 0.606 | - | - |
| Yarı | İY (1X2) | 1021 | %45.5 ±3.1 | %37.5 | +0.066 | 0.618 | 1.020 | - | - |
| Yarı | 2Y (1X2) | 809 | %47.7 ±3.4 | %38.3 | +0.075 | 0.613 | 1.019 | - | - |
| Yarı | İY/MS | 1021 | %34.5 ±2.9 | %26.3 | +0.058 | 0.789 | 1.844 | - | - |
| Yarı | İY 1.5 Üst | 798 | %63.5 ±3.3 | %63.7 | +0.012 | 0.457 | 0.649 | - | - |
| Yarı | 2Y 1.5 Üst | 798 | %55.5 ±3.4 | %53.9 | +0.011 | 0.492 | 0.685 | - | - |
| Yarı | İki Yarıda KG | 798 | %94.1 ±1.6 | %94.1 | +0.002 | 0.111 | 0.223 | - | - |
| Yarı | 5.5 Alt/Üst | 726 | %92.6 ±1.9 | %92.6 | +0.041 | 0.132 | 0.247 | - | - |
| Yarı | 6.5 Alt/Üst | 726 | %97.5 ±1.1 | %97.5 | +0.020 | 0.047 | 0.110 | - | - |
| Yarı | İY 0.5 Üst | 203 | %77.8 ±5.7 | %77.8 | -0.018 | 0.351 | 0.536 | - | - |
| Yarı | İY KG | 203 | %76.4 ±5.8 | %76.4 | -0.013 | 0.366 | 0.553 | - | - |
| Yarı | 2Y KG | 203 | %70.9 ±6.2 | %70.9 | +0.001 | 0.412 | 0.603 | - | - |
| Yarı | İki Yarıda 1.5 Üst | 203 | %79.8 ±5.5 | %79.8 | -0.012 | 0.326 | 0.509 | - | - |
| Yarı | Gol aralığı | 203 | %43.8 ±6.8 | %44.8 | -0.009 | 0.679 | 1.232 | - | - |
| Yarı | İY skoru | 714 | %27.7 ±3.3 | %25.9 | +0.019 | 0.821 | 1.996 | - | - |
| Yarı | 2Y skoru | 714 | %21.1 ±3.0 | %21.6 | +0.006 | 0.870 | 2.275 | - | - |

Kalibrasyon tablolarında gerçekleşenin yanındaki aralık 95% Wilson aralığıdır; tahmin bu aralığın dışındaysa bant "dışında" diye işaretlenir (ortalama sapma düşük olasılık bantlarındaki hatayı gizleyebilir).

### Kalibrasyon: MS (her seçim ayrı) (ortalama sapma %0.9)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 146 | %6.5 | %2.1 (%0.7-5.9) | dışında |
| %10-20 | 426 | %16.1 | %15.7 (%12.6-19.5) | aralıkta |
| %20-30 | 1151 | %25.1 | %25.5 (%23.0-28.1) | aralıkta |
| %30-40 | 506 | %34.4 | %33.4 (%29.4-37.6) | aralıkta |
| %40-50 | 341 | %44.9 | %45.5 (%40.2-50.8) | aralıkta |
| %50-60 | 254 | %54.7 | %55.9 (%49.8-61.9) | aralıkta |
| %60-70 | 144 | %64.4 | %66.0 (%57.9-73.2) | aralıkta |
| %70-80 | 84 | %75.0 | %75.0 (%64.8-83.0) | aralıkta |
| %80-90 | 43 | %85.1 | %90.7 (%78.4-96.3) | aralıkta |
| %90-100 | 10 | %93.2 | %90.0 (%59.6-98.2) | aralıkta |

### Kalibrasyon: 2.5 Üst (ortalama sapma %2.8)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %20-30 | 6 | %29.1 | %16.7 (%3.0-56.4) | aralıkta |
| %30-40 | 44 | %36.4 | %40.9 (%27.7-55.6) | aralıkta |
| %40-50 | 172 | %46.2 | %41.9 (%34.7-49.3) | aralıkta |
| %50-60 | 338 | %54.7 | %52.7 (%47.3-57.9) | aralıkta |
| %60-70 | 179 | %64.2 | %62.6 (%55.3-69.3) | aralıkta |
| %70-80 | 61 | %73.9 | %70.5 (%58.1-80.4) | aralıkta |
| %80-90 | 10 | %82.7 | %90.0 (%59.6-98.2) | aralıkta |

### Kalibrasyon: KG Var (ortalama sapma %0.9)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %30-40 | 23 | %37.6 | %43.5 (%25.6-63.2) | aralıkta |
| %40-50 | 132 | %46.2 | %48.5 (%40.1-56.9) | aralıkta |
| %50-60 | 468 | %55.2 | %54.9 (%50.4-59.4) | aralıkta |
| %60-70 | 168 | %63.3 | %62.5 (%55.0-69.5) | aralıkta |
| %70-80 | 19 | %72.7 | %73.7 (%51.2-88.2) | aralıkta |

### Kalibrasyon: İY/MS (her seçim ayrı) (ortalama sapma %0.2)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 5209 | %4.4 | %4.4 (%3.9-5.0) | aralıkta |
| %10-20 | 2772 | %14.7 | %14.5 (%13.2-15.8) | aralıkta |
| %20-30 | 668 | %23.9 | %24.0 (%20.9-27.3) | aralıkta |
| %30-40 | 306 | %34.3 | %35.0 (%29.8-40.5) | aralıkta |
| %40-50 | 132 | %44.0 | %44.7 (%36.5-53.2) | aralıkta |
| %50-60 | 62 | %54.1 | %59.7 (%47.3-71.0) | aralıkta |
| %60-70 | 32 | %64.0 | %75.0 (%57.9-86.7) | aralıkta |
| %70-80 | 7 | %74.1 | %42.9 (%15.8-75.0) | aralıkta |
| %80-90 | 1 | %82.2 | %100.0 (%20.7-100.0) | aralıkta |

### Kalibrasyon: İki Yarıda KG Var (ortalama sapma %0.6)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 732 | %5.7 | %5.9 (%4.4-7.8) | aralıkta |
| %10-20 | 66 | %12.1 | %6.1 (%2.4-14.6) | aralıkta |

### Kalibrasyon: 5.5 Üst (ortalama sapma %0.7)

| Band | n | Tahmin | Gerçekleşen (95% aralık) | Uyum |
| --- | ---: | ---: | ---: | --- |
| %0-10 | 554 | %5.8 | %5.1 (%3.5-7.2) | aralıkta |
| %10-20 | 147 | %13.3 | %13.6 (%9.0-20.1) | aralıkta |
| %20-30 | 22 | %23.0 | %22.7 (%10.1-43.4) | aralıkta |
| %30-40 | 3 | %32.0 | %33.3 (%6.1-79.2) | aralıkta |

## Seçimler: CLV ve sanal kâr/zarar (sabit 1 birim)

CLV: alınan oran × kapanış adil olasılığı − 1 (pozitif = kapanıştan iyi fiyat alındı). Uzun vadede kârı en iyi öngören ölçü budur; kâr/zarar çok daha gürültülüdür.

| Tür | Seçim | Sonuçlanan | Tutan | Ort. oran | Kâr (birim) | ROI | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 4 | 4 | 1 | 3.54 | -1.95 | −%48.8 ±100.4 | −%26.80 ±5.28 (n 2) |
| Düşük eşikli ayrı liste (EV ≥ -%8; değer değil, beklenen getiri eksi) | 12 | 11 | 1 | 6.54 | -8.05 | −%73.2 ±52.6 | −%24.53 ±9.77 (n 8) |
| Maç başına en olası seçenek (bilgi, oynanmaz) | 1181 | 1002 | 521 | 1.66 | -204.64 | −%20.4 ±5.1 | −%17.86 ±0.34 (n 1080) |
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

Geç veya zamanı doğrulanamayan 21 maç ölçüm dışında. Maç öncesi ilk 11 kaydı olan maç: 413; eksik etkisi uygulanan (fiyat ilk 11'den önce alınmış ve düzenli oyuncu eksiği var): 7. Fark: güncel tahminin log-loss'u − ilk tahminin (negatif = güncelleme iyileştirdi). Üreten: `scripts/ilk11_guncelle.py`.

- 368: kadro öncesi olduğu doğrulanmayan fiyat.
- 38: takım geçmişi yetersiz (en az 5 önceki ilk 11 gerekli).

75 dakikalık muhafazakâr sınırı geçmek, fiyatın kadroyu kesin içerdiğini kanıtlamaz.

| Pazar | Maç | Log-loss farkı |
| --- | ---: | ---: |
| MS (1X2) | 7 | -0.0091 ±0.0271 |
| 2.5 Alt/Üst | 2 | +0.0012 ±0.0095 |
| KG | 2 | -0.0030 ±0.0001 |
| İY (1X2) | 7 | -0.0125 ±0.0196 |

### Erken fiyatla kadro deneyi

173 maç önü eşleştirme; 148 doğrulanmış sonuç. Aynı erken fiyatla kadrolu/kadrosuz tahmin; en güncel tahminle kıyas değildir. Yalnız yeni zaman damgalı kayıtlar. Ana tahmin ve seçimler değiştirilmez.

| Pazar | Maç | Log-loss farkı |
| --- | ---: | ---: |
| MS (1X2) | 148 | +0.0018 ±0.0043 |
| 2.5 Alt/Üst | 148 | +0.0014 ±0.0042 |
| KG | 148 | -0.0017 ±0.0026 |
| İY (1X2) | 148 | +0.0007 ±0.0032 |
