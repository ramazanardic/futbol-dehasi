# İleriye dönük kayıt: tüm dönem

Maçlar başlamadan önce kaydedilen tahminlerin gerçek sonuçlarla karşılaştırması. Kaynak: `data/ileri_kayit/`, üreten: `scripts/ileri_kayit.py` (`ileri-kayit` iş akışı). Haftalık dosyalar: `haftalik/`. Aynı anda kaydedilen oran kıyası: [PIYASA.md](PIYASA.md). Pazar pazar kör test: [KOR_PAZAR.md](KOR_PAZAR.md). Yarı pazarlarında Nesine oranının kapanışa göre değeri: [YARI_KAPANIS.md](YARI_KAPANIS.md).

**Maç önü veri kanıtı:** ESPN ilk 11 191 maç (mevki bilgisi kullanılabilir 150 maç); Premier League FPL durum bilgisi 9 maç. Ham gözlemler `mac_onu.jsonl` dosyalarında; tahmin başarısı sayımına dahil değil.

Pro Motoru maç öncesi 1X2 kaydı: 170. Aynı karar penceresinde sonuçlanan ortak maç: 67. Ortak maçlarda log-loss (Pro / Kapanış): 0.9068 / 0.9157.

**Pro ek lig deneyi:** 3 zaman damgalı kayıt (ARG: 1, USA: 2). Yalnız önceki skorlar; ana performansa ve seçimlere dahil değildir. Ham kayıt: `pro_golge.jsonl`.

[Günlük karneler](gunluk/) · [Haftalık karneler](haftalik/) · [Aylık karneler](aylik/) · [Motor ve oran paneli](PANEL.md)

Kayıtlı maç: 818, sonucu doğrulanan: 704, sonuç bekleyen ya da doğrulanamayan: 114. Seçim: 747.
LiveScore üzerinden doğrulanan sonuç: 373.
İki kaynak bağlantısıyla elle doğrulanan sonuç: 28.
İlk yarı skoru doğrulanan: 690/704 (İY, İY/MS ve yarı seçimleri yalnız bunlarda sonuçlanır).
Çalışma: 179; Nesine erişilemeyen: 0; ESPN günü okunamayan: 0.
Son sonuç turu (2026-12-17T16:30:47+00:00): 81 arandı, 1 eklendi; 80 bitmiş ESPN maçına eşleşmedi, 1 skor teyidi yok, 0 özet erişim hatası.
Son tur saatine göre açık kayıtlar: 31 başlamamış, 3 ilk 90 dakikada, 80 arama penceresinde ama doğrulanmamış, 0 arama penceresinden eski.

## Pazar bazında isabet ve kalibrasyon

İlk kayıtlar kullanılır. Yarı Motoru, Kapanış Motoru’nun skor dağılımını kullanır. Son iki sütun yalnızca her iki tarafta da fiyat veya tahmin bulunan aynı maçları karşılaştırır. Brier ve log-loss için düşük değer daha iyidir.

| Motor | Pazar | Maç | İsabet | Brier | Log-loss | Ortak maç | Ortak log-loss (motor / piyasa) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Kapanış | MS (1X2) | 704 | %54.4 ±3.7 | 0.564 | 0.949 | 690 | 0.948 / 0.943 |
| Kapanış | 1.5 Alt/Üst | 550 | %77.1 ±3.5 | 0.345 | 0.526 | - | - |
| Kapanış | 2.5 Alt/Üst | 550 | %60.0 ±4.1 | 0.468 | 0.660 | 461 | 0.659 / 0.660 |
| Kapanış | 3.5 Alt/Üst | 550 | %67.8 ±3.9 | 0.422 | 0.612 | - | - |
| Kapanış | KG | 550 | %55.6 ±4.2 | 0.491 | 0.684 | - | - |
| Kapanış | Ev 1.5 Üst | 550 | %66.9 ±3.9 | 0.425 | 0.614 | - | - |
| Kapanış | Dep 1.5 Üst | 550 | %67.8 ±3.9 | 0.417 | 0.605 | - | - |
| Yarı | İY (1X2) | 690 | %46.7 ±3.7 | 0.620 | 1.024 | - | - |
| Yarı | 2Y (1X2) | 479 | %49.7 ±4.5 | 0.600 | 0.999 | - | - |
| Yarı | İY/MS | 690 | %34.1 ±3.5 | 0.787 | 1.835 | - | - |
| Yarı | İY 1.5 Üst | 538 | %64.7 ±4.0 | 0.447 | 0.638 | - | - |
| Yarı | 2Y 1.5 Üst | 538 | %55.8 ±4.2 | 0.489 | 0.682 | - | - |
| Yarı | İki Yarıda KG | 538 | %94.2 ±2.0 | 0.108 | 0.217 | - | - |
| Yarı | 5.5 Alt/Üst | 467 | %92.7 ±2.4 | 0.128 | 0.238 | - | - |
| Yarı | 6.5 Alt/Üst | 467 | %98.3 ±1.2 | 0.033 | 0.080 | - | - |
| Yarı | İY skoru | 455 | %29.0 ±4.2 | 0.816 | 1.974 | - | - |
| Yarı | 2Y skoru | 455 | %21.5 ±3.8 | 0.868 | 2.261 | - | - |

### Kalibrasyon: MS (her seçim ayrı) (ortalama sapma %1.1)

| Band | n | Tahmin | Gerçekleşen |
| --- | ---: | ---: | ---: |
| %0-10 | 94 | %6.8 | %1.1 |
| %10-20 | 305 | %16.0 | %16.4 |
| %20-30 | 770 | %25.1 | %24.5 |
| %30-40 | 352 | %34.4 | %34.4 |
| %40-50 | 227 | %45.0 | %46.3 |
| %50-60 | 165 | %54.8 | %57.0 |
| %60-70 | 102 | %64.3 | %65.7 |
| %70-80 | 63 | %74.9 | %73.0 |
| %80-90 | 31 | %84.9 | %90.3 |
| %90-100 | 3 | %91.6 | %100.0 |

### Kalibrasyon: 2.5 Üst (ortalama sapma %2.5)

| Band | n | Tahmin | Gerçekleşen |
| --- | ---: | ---: | ---: |
| %20-30 | 3 | %29.3 | %0.0 |
| %30-40 | 31 | %36.2 | %35.5 |
| %40-50 | 122 | %46.2 | %41.0 |
| %50-60 | 230 | %54.6 | %53.0 |
| %60-70 | 119 | %64.4 | %66.4 |
| %70-80 | 39 | %74.2 | %74.4 |
| %80-90 | 6 | %81.3 | %83.3 |

### Kalibrasyon: KG Var (ortalama sapma %1.7)

| Band | n | Tahmin | Gerçekleşen |
| --- | ---: | ---: | ---: |
| %30-40 | 15 | %37.6 | %53.3 |
| %40-50 | 95 | %46.1 | %45.3 |
| %50-60 | 324 | %55.1 | %53.7 |
| %60-70 | 104 | %63.2 | %62.5 |
| %70-80 | 12 | %73.4 | %66.7 |

## Seçimler: CLV ve sanal kâr/zarar (sabit 1 birim)

CLV: alınan oran × kapanış adil olasılığı − 1 (pozitif = kapanıştan iyi fiyat alındı). Uzun vadede kârı en iyi öngören ölçü budur; kâr/zarar çok daha gürültülüdür.

| Tür | Seçim | Sonuçlanan | Tutan | Ort. oran | Kâr (birim) | ROI | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 4 | 3 | 1 | 2.34 | -0.95 | −%31.7 ±133.9 | −%28.27 ±2.41 (n 2) |
| Maç başına en olası seçenek (bilgi, oynanmaz) | 737 | 639 | 320 | 1.76 | -132.77 | −%20.8 ±6.7 | −%18.29 ±0.48 (n 651) |
| Motor değerli seçimi (kayıt anındaki eşik) | 4 | 3 | 1 | 2.34 | -0.95 | −%31.7 ±133.9 | −%28.27 ±2.41 (n 2) |
| Anlık Nesine gecikme uyarısı (taze borsa fiyatına göre ≥ %4) | 1 | 1 | 0 | 2.55 | -1.00 | −%100.0 ±0.0 | - (n 0) |
| Yarı Motoru değerli seçimi (İY, İY/MS; kayıt anındaki eşik) | 1 | 0 | 0 | - | +0.00 | - | −%19.97 (n 1) |

### 1,80 dahil, 5,00 hariç seçimler

Aynı seçim farklı türlerde yer alabilir. Satırlar toplanmaz. İsabet ve ROI yalnız sonuçlanan seçimleri, CLV ise sonraki fiyatı bulunan seçimleri kapsar. Az sayıda seçimden kalıcı avantaj çıkarılamaz.

| Tür | Sonuçlanan | İsabet | ROI | CLV sayısı | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 3 | %33.3 | −%31.7 | 1 | −%29.50 |
| Maç başına en olası seçenek (bilgi, oynanmaz) | 106 | %24.5 | −%35.3 | 111 | −%21.17 |
| Motor değerli seçimi (kayıt anındaki eşik) | 3 | %33.3 | −%31.7 | 1 | −%29.50 |
| Anlık Nesine gecikme uyarısı (taze borsa fiyatına göre ≥ %4) | 1 | %0.0 | −%100.0 | 0 | - |

> Sonuçlanan seçim 200'den az olan türlerde ROI tamamen şansa açık; ± aralığı sıfırı içeriyorsa kâr da zarar da kanıt değildir.

## İlk 11 güncellemesi

Geç veya zamanı doğrulanamayan 19 maç ölçüm dışında. Maç öncesi ilk 11 kaydı olan maç: 208; eksik etkisi uygulanan (fiyat ilk 11'den önce alınmış ve düzenli oyuncu eksiği var): 6. Fark: güncel tahminin log-loss'u − ilk tahminin (negatif = güncelleme iyileştirdi). Üreten: `scripts/ilk11_guncelle.py`.

- 196: kadro öncesi olduğu doğrulanmayan fiyat.
- 6: takım geçmişi yetersiz (en az 5 önceki ilk 11 gerekli).

75 dakikalık muhafazakâr sınırı geçmek, fiyatın kadroyu kesin içerdiğini kanıtlamaz.

| Pazar | Maç | Log-loss farkı |
| --- | ---: | ---: |
| MS (1X2) | 6 | +0.0017 ±0.0198 |
| 2.5 Alt/Üst | 2 | +0.0012 ±0.0095 |
| KG | 2 | -0.0030 ±0.0001 |
| İY (1X2) | 6 | -0.0038 ±0.0115 |

### Erken fiyatla kadro deneyi

2 maç önü eşleştirme; 1 doğrulanmış sonuç. Aynı erken fiyatla kadrolu/kadrosuz tahmin; en güncel tahminle kıyas değildir. Yalnız yeni zaman damgalı kayıtlar. Ana tahmin ve seçimler değiştirilmez.

| Pazar | Maç | Log-loss farkı |
| --- | ---: | ---: |
| MS (1X2) | 1 | -0.0168 ±0.0000 |
| 2.5 Alt/Üst | 1 | +0.0063 ±0.0000 |
| KG | 1 | -0.0048 ±0.0000 |
| İY (1X2) | 1 | -0.0345 ±0.0000 |
