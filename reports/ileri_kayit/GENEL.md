# İleriye dönük kayıt: tüm dönem

Maçlar başlamadan önce kaydedilen tahminlerin gerçek sonuçlarla karşılaştırması. Kaynak: `data/ileri_kayit/`, üreten: `scripts/ileri_kayit.py` (`ileri-kayit` iş akışı). Haftalık dosyalar: `haftalik/`. Aynı anda kaydedilen oran kıyası: [PIYASA.md](PIYASA.md). Pazar pazar kör test: [KOR_PAZAR.md](KOR_PAZAR.md). Yarı pazarlarında Nesine oranının kapanışa göre değeri: [YARI_KAPANIS.md](YARI_KAPANIS.md).

**Maç önü veri kanıtı:** ESPN ilk 11 191 maç (mevki bilgisi kullanılabilir 150 maç); Premier League FPL durum bilgisi 9 maç. Ham gözlemler `mac_onu.jsonl` dosyalarında; tahmin başarısı sayımına dahil değil.

Pro Motoru maç öncesi 1X2 kaydı: 170. Aynı karar penceresinde sonuçlanan ortak maç: 67. Ortak maçlarda log-loss (Pro / Kapanış): 0.9068 / 0.9157.

**Pro ek lig deneyi:** 3 zaman damgalı kayıt (ARG: 1, USA: 2). Yalnız önceki skorlar; ana performansa ve seçimlere dahil değildir. Ham kayıt: `pro_golge.jsonl`.

[Günlük karneler](gunluk/) · [Haftalık karneler](haftalik/) · [Aylık karneler](aylik/) · [Motor ve oran paneli](PANEL.md)

Kayıtlı maç: 817, sonucu doğrulanan: 742, sonuç bekleyen ya da doğrulanamayan: 75. Seçim: 747.
LiveScore üzerinden doğrulanan sonuç: 373.
Nesine sonuç akışından (ev bilgisayarı, maç koduyla) doğrulanan sonuç: 36.
İki kaynak bağlantısıyla elle doğrulanan sonuç: 28.
İlk yarı skoru doğrulanan: 728/742 (İY, İY/MS ve yarı seçimleri yalnız bunlarda sonuçlanır).
Çalışma: 181; Nesine erişilemeyen: 0; ESPN günü okunamayan: 0.
Son sonuç turu (2026-12-17T18:30:25+00:00): 47 arandı, 1 eklendi; 45 bitmiş ESPN maçına eşleşmedi, 1 skor teyidi yok, 0 özet erişim hatası.
Son tur saatine göre açık kayıtlar: 26 başlamamış, 3 ilk 90 dakikada, 46 arama penceresinde ama doğrulanmamış, 0 arama penceresinden eski.

## Pazar bazında isabet ve kalibrasyon

İlk kayıtlar kullanılır. Yarı Motoru, Kapanış Motoru’nun skor dağılımını kullanır. Son iki sütun yalnızca her iki tarafta da fiyat veya tahmin bulunan aynı maçları karşılaştırır. Brier ve log-loss için düşük değer daha iyidir.

| Motor | Pazar | Maç | İsabet | Brier | Log-loss | Ortak maç | Ortak log-loss (motor / piyasa) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Kapanış | MS (1X2) | 742 | %53.9 ±3.6 | 0.567 | 0.952 | 728 | 0.951 / 0.946 |
| Kapanış | 1.5 Alt/Üst | 582 | %76.6 ±3.4 | 0.349 | 0.532 | - | - |
| Kapanış | 2.5 Alt/Üst | 582 | %59.5 ±4.0 | 0.470 | 0.662 | 492 | 0.660 / 0.662 |
| Kapanış | 3.5 Alt/Üst | 582 | %67.7 ±3.8 | 0.424 | 0.614 | - | - |
| Kapanış | KG | 582 | %55.7 ±4.0 | 0.490 | 0.683 | - | - |
| Kapanış | Ev 1.5 Üst | 582 | %66.7 ±3.8 | 0.426 | 0.616 | - | - |
| Kapanış | Dep 1.5 Üst | 582 | %67.7 ±3.8 | 0.417 | 0.605 | - | - |
| Yarı | İY (1X2) | 728 | %46.8 ±3.6 | 0.619 | 1.023 | - | - |
| Yarı | 2Y (1X2) | 516 | %49.2 ±4.3 | 0.605 | 1.007 | - | - |
| Yarı | İY/MS | 728 | %33.8 ±3.4 | 0.788 | 1.834 | - | - |
| Yarı | İY 1.5 Üst | 570 | %65.1 ±3.9 | 0.446 | 0.637 | - | - |
| Yarı | 2Y 1.5 Üst | 570 | %55.1 ±4.1 | 0.492 | 0.685 | - | - |
| Yarı | İki Yarıda KG | 570 | %94.2 ±1.9 | 0.109 | 0.219 | - | - |
| Yarı | 5.5 Alt/Üst | 498 | %93.0 ±2.2 | 0.125 | 0.235 | - | - |
| Yarı | 6.5 Alt/Üst | 498 | %98.2 ±1.2 | 0.035 | 0.087 | - | - |
| Yarı | İY skoru | 486 | %29.0 ±4.0 | 0.814 | 1.968 | - | - |
| Yarı | 2Y skoru | 486 | %22.0 ±3.7 | 0.868 | 2.257 | - | - |

### Kalibrasyon: MS (her seçim ayrı) (ortalama sapma %0.9)

| Band | n | Tahmin | Gerçekleşen |
| --- | ---: | ---: | ---: |
| %0-10 | 99 | %6.7 | %1.0 |
| %10-20 | 321 | %16.0 | %16.5 |
| %20-30 | 812 | %25.1 | %24.8 |
| %30-40 | 370 | %34.4 | %34.6 |
| %40-50 | 241 | %45.0 | %46.1 |
| %50-60 | 175 | %54.7 | %55.4 |
| %60-70 | 106 | %64.3 | %66.0 |
| %70-80 | 66 | %74.7 | %72.7 |
| %80-90 | 32 | %85.0 | %90.6 |
| %90-100 | 4 | %92.1 | %100.0 |

### Kalibrasyon: 2.5 Üst (ortalama sapma %2.1)

| Band | n | Tahmin | Gerçekleşen |
| --- | ---: | ---: | ---: |
| %20-30 | 5 | %29.1 | %0.0 |
| %30-40 | 35 | %36.3 | %37.1 |
| %40-50 | 130 | %46.1 | %42.3 |
| %50-60 | 240 | %54.7 | %52.9 |
| %60-70 | 121 | %64.4 | %65.3 |
| %70-80 | 45 | %74.2 | %73.3 |
| %80-90 | 6 | %81.3 | %83.3 |

### Kalibrasyon: KG Var (ortalama sapma %1.5)

| Band | n | Tahmin | Gerçekleşen |
| --- | ---: | ---: | ---: |
| %30-40 | 18 | %37.8 | %44.4 |
| %40-50 | 105 | %46.2 | %45.7 |
| %50-60 | 337 | %55.1 | %53.4 |
| %60-70 | 108 | %63.3 | %62.0 |
| %70-80 | 14 | %73.4 | %71.4 |

## Seçimler: CLV ve sanal kâr/zarar (sabit 1 birim)

CLV: alınan oran × kapanış adil olasılığı − 1 (pozitif = kapanıştan iyi fiyat alındı). Uzun vadede kârı en iyi öngören ölçü budur; kâr/zarar çok daha gürültülüdür.

| Tür | Seçim | Sonuçlanan | Tutan | Ort. oran | Kâr (birim) | ROI | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 4 | 3 | 1 | 2.34 | -0.95 | −%31.7 ±133.9 | −%29.79 ±0.58 (n 2) |
| Maç başına en olası seçenek (bilgi, oynanmaz) | 737 | 694 | 338 | 1.76 | -159.50 | −%23.0 ±6.4 | −%18.27 ±0.48 (n 651) |
| Motor değerli seçimi (kayıt anındaki eşik) | 4 | 3 | 1 | 2.34 | -0.95 | −%31.7 ±133.9 | −%29.79 ±0.58 (n 2) |
| Anlık Nesine gecikme uyarısı (taze borsa fiyatına göre ≥ %4) | 1 | 1 | 0 | 2.55 | -1.00 | −%100.0 ±0.0 | - (n 0) |
| Yarı Motoru değerli seçimi (İY, İY/MS; kayıt anındaki eşik) | 1 | 0 | 0 | - | +0.00 | - | −%19.05 (n 1) |

### 1,80 dahil, 5,00 hariç seçimler

Aynı seçim farklı türlerde yer alabilir. Satırlar toplanmaz. İsabet ve ROI yalnız sonuçlanan seçimleri, CLV ise sonraki fiyatı bulunan seçimleri kapsar. Az sayıda seçimden kalıcı avantaj çıkarılamaz.

| Tür | Sonuçlanan | İsabet | ROI | CLV sayısı | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 3 | %33.3 | −%31.7 | 1 | −%29.50 |
| Maç başına en olası seçenek (bilgi, oynanmaz) | 115 | %24.3 | −%35.9 | 111 | −%21.20 |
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

2 maç önü eşleştirme; 2 doğrulanmış sonuç. Aynı erken fiyatla kadrolu/kadrosuz tahmin; en güncel tahminle kıyas değildir. Yalnız yeni zaman damgalı kayıtlar. Ana tahmin ve seçimler değiştirilmez.

| Pazar | Maç | Log-loss farkı |
| --- | ---: | ---: |
| MS (1X2) | 2 | -0.0160 ±0.0016 |
| 2.5 Alt/Üst | 2 | +0.0085 ±0.0042 |
| KG | 2 | -0.0043 ±0.0008 |
| İY (1X2) | 2 | -0.0245 ±0.0197 |
