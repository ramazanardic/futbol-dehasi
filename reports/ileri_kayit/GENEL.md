# İleriye dönük kayıt: tüm dönem

Maçlar başlamadan önce kaydedilen tahminlerin gerçek sonuçlarla karşılaştırması. Kaynak: `data/ileri_kayit/`, üreten: `scripts/ileri_kayit.py` (`ileri-kayit` iş akışı). Haftalık dosyalar: `haftalik/`. Aynı anda kaydedilen oran kıyası: [PIYASA.md](PIYASA.md). Pazar pazar kör test: [KOR_PAZAR.md](KOR_PAZAR.md).

**Maç önü veri kanıtı:** ESPN ilk 11 189 maç (mevki bilgisi kullanılabilir 148 maç); Premier League FPL durum bilgisi 9 maç. Ham gözlemler `mac_onu.jsonl` dosyalarında; tahmin başarısı sayımına dahil değil.

Pro Motoru maç öncesi 1X2 kaydı: 170. Aynı karar penceresinde sonuçlanan ortak maç: 67. Ortak maçlarda log-loss (Pro / Kapanış): 0.9068 / 0.9157.

**Pro ek lig deneyi:** 3 zaman damgalı kayıt (ARG: 1, USA: 2). Yalnız önceki skorlar; ana performansa ve seçimlere dahil değildir. Ham kayıt: `pro_golge.jsonl`.

[Günlük karneler](gunluk/) · [Haftalık karneler](haftalik/) · [Aylık karneler](aylik/) · [Motor ve oran paneli](PANEL.md)

Kayıtlı maç: 817, sonucu doğrulanan: 696, sonuç bekleyen ya da doğrulanamayan: 121. Seçim: 721.
LiveScore üzerinden doğrulanan sonuç: 367.
İki kaynak bağlantısıyla elle doğrulanan sonuç: 28.
İlk yarı skoru doğrulanan: 682/696 (İY, İY/MS ve yarı seçimleri yalnız bunlarda sonuçlanır).
Çalışma: 171; Nesine erişilemeyen: 0; ESPN günü okunamayan: 0.
Son sonuç turu (2026-12-17T10:59:54+00:00): 76 arandı, 3 eklendi; 73 bitmiş ESPN maçına eşleşmedi, 1 skor teyidi yok, 0 özet erişim hatası.
Son tur saatine göre açık kayıtlar: 46 başlamamış, 2 ilk 90 dakikada, 73 arama penceresinde ama doğrulanmamış, 0 arama penceresinden eski.

## Pazar bazında isabet ve kalibrasyon

İlk kayıtlar kullanılır. Yarı Motoru, Kapanış Motoru’nun skor dağılımını kullanır. Son iki sütun yalnızca her iki tarafta da fiyat veya tahmin bulunan aynı maçları karşılaştırır. Brier ve log-loss için düşük değer daha iyidir.

| Motor | Pazar | Maç | İsabet | Brier | Log-loss | Ortak maç | Ortak log-loss (motor / piyasa) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Kapanış | MS (1X2) | 696 | %54.5 ±3.7 | 0.563 | 0.948 | 682 | 0.946 / 0.941 |
| Kapanış | 1.5 Alt/Üst | 547 | %77.0 ±3.5 | 0.346 | 0.528 | - | - |
| Kapanış | 2.5 Alt/Üst | 547 | %60.1 ±4.1 | 0.468 | 0.660 | 458 | 0.659 / 0.660 |
| Kapanış | 3.5 Alt/Üst | 547 | %68.0 ±3.9 | 0.421 | 0.611 | - | - |
| Kapanış | KG | 547 | %55.6 ±4.2 | 0.491 | 0.685 | - | - |
| Kapanış | Ev 1.5 Üst | 547 | %66.9 ±3.9 | 0.425 | 0.614 | - | - |
| Kapanış | Dep 1.5 Üst | 547 | %67.8 ±3.9 | 0.417 | 0.605 | - | - |
| Yarı | İY (1X2) | 682 | %46.8 ±3.7 | 0.619 | 1.022 | - | - |
| Yarı | 2Y (1X2) | 471 | %49.3 ±4.5 | 0.603 | 1.003 | - | - |
| Yarı | İY/MS | 682 | %34.0 ±3.6 | 0.786 | 1.830 | - | - |
| Yarı | İY 1.5 Üst | 535 | %64.7 ±4.1 | 0.447 | 0.639 | - | - |
| Yarı | 2Y 1.5 Üst | 535 | %55.9 ±4.2 | 0.489 | 0.682 | - | - |
| Yarı | İki Yarıda KG | 535 | %94.2 ±2.0 | 0.108 | 0.218 | - | - |
| Yarı | 5.5 Alt/Üst | 464 | %92.7 ±2.4 | 0.129 | 0.239 | - | - |
| Yarı | 6.5 Alt/Üst | 464 | %98.3 ±1.2 | 0.033 | 0.081 | - | - |
| Yarı | İY skoru | 452 | %29.2 ±4.2 | 0.815 | 1.972 | - | - |
| Yarı | 2Y skoru | 452 | %21.5 ±3.8 | 0.868 | 2.258 | - | - |

### Kalibrasyon: MS (her seçim ayrı) (ortalama sapma %1.0)

| Band | n | Tahmin | Gerçekleşen |
| --- | ---: | ---: | ---: |
| %0-10 | 91 | %6.8 | %1.1 |
| %10-20 | 298 | %16.0 | %16.1 |
| %20-30 | 764 | %25.1 | %24.5 |
| %30-40 | 352 | %34.4 | %34.4 |
| %40-50 | 227 | %45.0 | %46.3 |
| %50-60 | 162 | %54.8 | %57.4 |
| %60-70 | 101 | %64.3 | %65.3 |
| %70-80 | 60 | %74.8 | %75.0 |
| %80-90 | 30 | %85.0 | %90.0 |
| %90-100 | 3 | %91.6 | %100.0 |

### Kalibrasyon: 2.5 Üst (ortalama sapma %2.4)

| Band | n | Tahmin | Gerçekleşen |
| --- | ---: | ---: | ---: |
| %20-30 | 3 | %29.3 | %0.0 |
| %30-40 | 31 | %36.2 | %35.5 |
| %40-50 | 121 | %46.2 | %40.5 |
| %50-60 | 229 | %54.6 | %53.3 |
| %60-70 | 118 | %64.4 | %66.1 |
| %70-80 | 39 | %74.2 | %74.4 |
| %80-90 | 6 | %81.3 | %83.3 |

### Kalibrasyon: KG Var (ortalama sapma %1.8)

| Band | n | Tahmin | Gerçekleşen |
| --- | ---: | ---: | ---: |
| %30-40 | 15 | %37.6 | %53.3 |
| %40-50 | 93 | %46.2 | %45.2 |
| %50-60 | 323 | %55.1 | %53.6 |
| %60-70 | 104 | %63.2 | %62.5 |
| %70-80 | 12 | %73.4 | %66.7 |

## Seçimler: CLV ve sanal kâr/zarar (sabit 1 birim)

CLV: alınan oran × kapanış adil olasılığı − 1 (pozitif = kapanıştan iyi fiyat alındı). Uzun vadede kârı en iyi öngören ölçü budur; kâr/zarar çok daha gürültülüdür.

| Tür | Seçim | Sonuçlanan | Tutan | Ort. oran | Kâr (birim) | ROI | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 3 | 3 | 1 | 2.34 | -0.95 | −%31.7 ±133.9 | −%29.50 (n 1) |
| Maç başına en güvenli tercih (Pas, oynanmaz) | 714 | 631 | 317 | 1.75 | -132.79 | −%21.0 ±6.6 | −%18.43 ±0.49 (n 613) |
| Motor değerli seçimi (kayıt anındaki eşik) | 3 | 3 | 1 | 2.34 | -0.95 | −%31.7 ±133.9 | −%29.50 (n 1) |
| Anlık Nesine gecikme uyarısı (taze borsa fiyatına göre ≥ %4) | 1 | 1 | 0 | 2.55 | -1.00 | −%100.0 ±0.0 | - (n 0) |

### 1,80 dahil, 5,00 hariç seçimler

Aynı seçim farklı türlerde yer alabilir. Satırlar toplanmaz. İsabet ve ROI yalnız sonuçlanan seçimleri, CLV ise sonraki fiyatı bulunan seçimleri kapsar. Az sayıda seçimden kalıcı avantaj çıkarılamaz.

| Tür | Sonuçlanan | İsabet | ROI | CLV sayısı | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 3 | %33.3 | −%31.7 | 1 | −%29.50 |
| Maç başına en güvenli tercih (Pas, oynanmaz) | 103 | %24.3 | −%38.2 | 105 | −%21.07 |
| Motor değerli seçimi (kayıt anındaki eşik) | 3 | %33.3 | −%31.7 | 1 | −%29.50 |
| Anlık Nesine gecikme uyarısı (taze borsa fiyatına göre ≥ %4) | 1 | %0.0 | −%100.0 | 0 | - |

> Sonuçlanan seçim 200'den az olan türlerde ROI tamamen şansa açık; ± aralığı sıfırı içeriyorsa kâr da zarar da kanıt değildir.

## İlk 11 güncellemesi

Geç veya zamanı doğrulanamayan 19 maç ölçüm dışında. Maç öncesi ilk 11 kaydı olan maç: 206; eksik etkisi uygulanan (fiyat ilk 11'den önce alınmış ve düzenli oyuncu eksiği var): 6. Fark: güncel tahminin log-loss'u − ilk tahminin (negatif = güncelleme iyileştirdi). Üreten: `scripts/ilk11_guncelle.py`.

- 194: kadro öncesi olduğu doğrulanmayan fiyat.
- 6: takım geçmişi yetersiz (en az 5 önceki ilk 11 gerekli).

75 dakikalık muhafazakâr sınırı geçmek, fiyatın kadroyu kesin içerdiğini kanıtlamaz.

| Pazar | Maç | Log-loss farkı |
| --- | ---: | ---: |
| MS (1X2) | 6 | +0.0017 ±0.0198 |
| 2.5 Alt/Üst | 2 | +0.0012 ±0.0095 |
| KG | 2 | -0.0030 ±0.0001 |
| İY (1X2) | 6 | -0.0038 ±0.0115 |

### Erken fiyatla kadro deneyi

0 maç önü eşleştirme; 0 doğrulanmış sonuç. Aynı erken fiyatla kadrolu/kadrosuz tahmin; en güncel tahminle kıyas değildir. Yalnız yeni zaman damgalı kayıtlar. Ana tahmin ve seçimler değiştirilmez.

