# İleriye dönük kayıt: tüm dönem

Maçlar başlamadan önce kaydedilen tahminlerin gerçek sonuçlarla karşılaştırması. Kaynak: `data/ileri_kayit/`, üreten: `scripts/ileri_kayit.py` (`ileri-kayit` iş akışı). Haftalık dosyalar: `haftalik/`. Aynı anda kaydedilen oran kıyası: [PIYASA.md](PIYASA.md). Pazar pazar kör test: [KOR_PAZAR.md](KOR_PAZAR.md).

**Maç önü veri kanıtı:** ESPN ilk 11 189 maç (mevki bilgisi kullanılabilir 148 maç); Premier League FPL durum bilgisi 9 maç. Ham gözlemler `mac_onu.jsonl` dosyalarında; tahmin başarısı sayımına dahil değil.

Pro Motoru maç öncesi 1X2 kaydı: 170. Aynı karar penceresinde sonuçlanan ortak maç: 67. Ortak maçlarda log-loss (Pro / Kapanış): 0.9068 / 0.9157.

**Pro ek lig deneyi:** 3 zaman damgalı kayıt (ARG: 1, USA: 2). Yalnız önceki skorlar; ana performansa ve seçimlere dahil değildir. Ham kayıt: `pro_golge.jsonl`.

[Günlük karneler](gunluk/) · [Haftalık karneler](haftalik/) · [Aylık karneler](aylik/) · [Motor ve oran paneli](PANEL.md)

Kayıtlı maç: 819, sonucu doğrulanan: 693, sonuç bekleyen ya da doğrulanamayan: 126. Seçim: 719.
LiveScore üzerinden doğrulanan sonuç: 366.
İki kaynak bağlantısıyla elle doğrulanan sonuç: 28.
İlk yarı skoru doğrulanan: 680/693 (İY, İY/MS ve yarı seçimleri yalnız bunlarda sonuçlanır).
Çalışma: 169; Nesine erişilemeyen: 0; ESPN günü okunamayan: 0.
Son sonuç turu (2026-12-17T08:59:39+00:00): 77 arandı, 0 eklendi; 77 bitmiş ESPN maçına eşleşmedi, 0 skor teyidi yok, 0 özet erişim hatası.
Son tur saatine göre açık kayıtlar: 48 başlamamış, 1 ilk 90 dakikada, 77 arama penceresinde ama doğrulanmamış, 0 arama penceresinden eski.

## Pazar bazında isabet ve kalibrasyon

İlk kayıtlar kullanılır. Yarı Motoru, Kapanış Motoru’nun skor dağılımını kullanır. Son iki sütun yalnızca her iki tarafta da fiyat veya tahmin bulunan aynı maçları karşılaştırır. Brier ve log-loss için düşük değer daha iyidir.

| Motor | Pazar | Maç | İsabet | Brier | Log-loss | Ortak maç | Ortak log-loss (motor / piyasa) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Kapanış | MS (1X2) | 693 | %54.4 ±3.7 | 0.564 | 0.948 | 679 | 0.947 / 0.941 |
| Kapanış | 1.5 Alt/Üst | 546 | %76.7 ±3.5 | 0.349 | 0.531 | - | - |
| Kapanış | 2.5 Alt/Üst | 546 | %59.9 ±4.1 | 0.470 | 0.661 | 457 | 0.660 / 0.662 |
| Kapanış | 3.5 Alt/Üst | 546 | %68.1 ±3.9 | 0.420 | 0.609 | - | - |
| Kapanış | KG | 546 | %55.5 ±4.2 | 0.492 | 0.685 | - | - |
| Kapanış | Ev 1.5 Üst | 546 | %66.8 ±3.9 | 0.426 | 0.615 | - | - |
| Kapanış | Dep 1.5 Üst | 546 | %67.9 ±3.9 | 0.417 | 0.605 | - | - |
| Yarı | İY (1X2) | 680 | %46.8 ±3.8 | 0.619 | 1.023 | - | - |
| Yarı | 2Y (1X2) | 469 | %49.3 ±4.5 | 0.603 | 1.003 | - | - |
| Yarı | İY/MS | 680 | %34.0 ±3.6 | 0.786 | 1.829 | - | - |
| Yarı | İY 1.5 Üst | 535 | %64.9 ±4.0 | 0.447 | 0.639 | - | - |
| Yarı | 2Y 1.5 Üst | 535 | %55.7 ±4.2 | 0.489 | 0.682 | - | - |
| Yarı | İki Yarıda KG | 535 | %94.2 ±2.0 | 0.108 | 0.218 | - | - |
| Yarı | 5.5 Alt/Üst | 463 | %92.9 ±2.3 | 0.126 | 0.235 | - | - |
| Yarı | 6.5 Alt/Üst | 463 | %98.5 ±1.1 | 0.029 | 0.075 | - | - |
| Yarı | İY skoru | 452 | %29.2 ±4.2 | 0.815 | 1.969 | - | - |
| Yarı | 2Y skoru | 452 | %21.7 ±3.8 | 0.868 | 2.257 | - | - |

### Kalibrasyon: MS (her seçim ayrı) (ortalama sapma %1.0)

| Band | n | Tahmin | Gerçekleşen |
| --- | ---: | ---: | ---: |
| %0-10 | 89 | %6.9 | %1.1 |
| %10-20 | 298 | %16.0 | %16.1 |
| %20-30 | 761 | %25.1 | %24.4 |
| %30-40 | 350 | %34.4 | %34.3 |
| %40-50 | 227 | %45.0 | %46.3 |
| %50-60 | 161 | %54.8 | %57.8 |
| %60-70 | 101 | %64.3 | %65.3 |
| %70-80 | 60 | %74.8 | %75.0 |
| %80-90 | 29 | %84.8 | %89.7 |
| %90-100 | 3 | %91.6 | %100.0 |

### Kalibrasyon: 2.5 Üst (ortalama sapma %2.7)

| Band | n | Tahmin | Gerçekleşen |
| --- | ---: | ---: | ---: |
| %20-30 | 3 | %29.3 | %0.0 |
| %30-40 | 31 | %36.2 | %35.5 |
| %40-50 | 121 | %46.2 | %40.5 |
| %50-60 | 229 | %54.6 | %52.8 |
| %60-70 | 118 | %64.4 | %66.1 |
| %70-80 | 38 | %74.2 | %73.7 |
| %80-90 | 6 | %81.3 | %83.3 |

### Kalibrasyon: KG Var (ortalama sapma %1.9)

| Band | n | Tahmin | Gerçekleşen |
| --- | ---: | ---: | ---: |
| %30-40 | 14 | %37.4 | %50.0 |
| %40-50 | 93 | %46.2 | %45.2 |
| %50-60 | 323 | %55.1 | %53.6 |
| %60-70 | 104 | %63.2 | %61.5 |
| %70-80 | 12 | %73.4 | %66.7 |

## Seçimler: CLV ve sanal kâr/zarar (sabit 1 birim)

CLV: alınan oran × kapanış adil olasılığı − 1 (pozitif = kapanıştan iyi fiyat alındı). Uzun vadede kârı en iyi öngören ölçü budur; kâr/zarar çok daha gürültülüdür.

| Tür | Seçim | Sonuçlanan | Tutan | Ort. oran | Kâr (birim) | ROI | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 3 | 3 | 1 | 2.34 | -0.95 | −%31.7 ±133.9 | −%29.50 (n 1) |
| Maç başına en güvenli tercih (Pas, oynanmaz) | 712 | 627 | 316 | 1.75 | -130.27 | −%20.8 ±6.7 | −%18.43 ±0.49 (n 612) |
| Motor değerli seçimi (kayıt anındaki eşik) | 3 | 3 | 1 | 2.34 | -0.95 | −%31.7 ±133.9 | −%29.50 (n 1) |
| Anlık Nesine gecikme uyarısı (taze borsa fiyatına göre ≥ %4) | 1 | 1 | 0 | 2.55 | -1.00 | −%100.0 ±0.0 | - (n 0) |

### 1,80 dahil, 5,00 hariç seçimler

Aynı seçim farklı türlerde yer alabilir. Satırlar toplanmaz. İsabet ve ROI yalnız sonuçlanan seçimleri, CLV ise sonraki fiyatı bulunan seçimleri kapsar. Az sayıda seçimden kalıcı avantaj çıkarılamaz.

| Tür | Sonuçlanan | İsabet | ROI | CLV sayısı | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 3 | %33.3 | −%31.7 | 1 | −%29.50 |
| Maç başına en güvenli tercih (Pas, oynanmaz) | 102 | %24.5 | −%37.6 | 105 | −%21.06 |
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

