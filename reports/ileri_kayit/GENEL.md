# İleriye dönük kayıt: tüm dönem

Maçlar başlamadan önce kaydedilen tahminlerin gerçek sonuçlarla karşılaştırması. Kaynak: `data/ileri_kayit/`, üreten: `scripts/ileri_kayit.py` (`ileri-kayit` iş akışı). Haftalık dosyalar: `haftalik/`. Aynı anda kaydedilen oran kıyası: [PIYASA.md](PIYASA.md). Pazar pazar kör test: [KOR_PAZAR.md](KOR_PAZAR.md).

**Maç önü veri kanıtı:** ESPN ilk 11 189 maç (mevki bilgisi kullanılabilir 148 maç); Premier League FPL durum bilgisi 9 maç. Ham gözlemler `mac_onu.jsonl` dosyalarında; tahmin başarısı sayımına dahil değil.

Pro Motoru maç öncesi 1X2 kaydı: 170. Aynı karar penceresinde sonuçlanan ortak maç: 67. Ortak maçlarda log-loss (Pro / Kapanış): 0.9068 / 0.9157.

**Pro ek lig deneyi:** 3 zaman damgalı kayıt (ARG: 1, USA: 2). Yalnız önceki skorlar; ana performansa ve seçimlere dahil değildir. Ham kayıt: `pro_golge.jsonl`.

[Günlük karneler](gunluk/) · [Haftalık karneler](haftalik/) · [Aylık karneler](aylik/) · [Motor ve oran paneli](PANEL.md)

Kayıtlı maç: 771, sonucu doğrulanan: 666, sonuç bekleyen ya da doğrulanamayan: 105. Seçim: 691.
LiveScore üzerinden doğrulanan sonuç: 364.
İki kaynak bağlantısıyla elle doğrulanan sonuç: 12.
İlk yarı skoru doğrulanan: 666/666 (İY, İY/MS ve yarı seçimleri yalnız bunlarda sonuçlanır).
Çalışma: 153; Nesine erişilemeyen: 0; ESPN günü okunamayan: 0.
Son sonuç turu (2026-12-16T21:28:45+00:00): 90 arandı, 0 eklendi; 90 bitmiş ESPN maçına eşleşmedi, 0 skor teyidi yok, 0 özet erişim hatası.

## Pazar bazında isabet ve kalibrasyon

İlk kayıtlar kullanılır. Yarı Motoru, Kapanış Motoru’nun skor dağılımını kullanır. Son iki sütun yalnızca her iki tarafta da fiyat veya tahmin bulunan aynı maçları karşılaştırır. Brier ve log-loss için düşük değer daha iyidir.

| Motor | Pazar | Maç | İsabet | Brier | Log-loss | Ortak maç | Ortak log-loss (motor / piyasa) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Kapanış | MS (1X2) | 666 | %55.0 ±3.8 | 0.560 | 0.944 | 652 | 0.942 / 0.938 |
| Kapanış | 1.5 Alt/Üst | 522 | %76.2 ±3.7 | 0.355 | 0.539 | - | - |
| Kapanış | 2.5 Alt/Üst | 522 | %59.2 ±4.2 | 0.475 | 0.667 | 433 | 0.667 / 0.670 |
| Kapanış | 3.5 Alt/Üst | 522 | %67.2 ±4.0 | 0.426 | 0.616 | - | - |
| Kapanış | KG | 522 | %54.6 ±4.3 | 0.494 | 0.688 | - | - |
| Kapanış | Ev 1.5 Üst | 522 | %66.7 ±4.0 | 0.429 | 0.619 | - | - |
| Kapanış | Dep 1.5 Üst | 522 | %68.0 ±4.0 | 0.416 | 0.604 | - | - |
| Yarı | İY (1X2) | 666 | %46.8 ±3.8 | 0.618 | 1.021 | - | - |
| Yarı | 2Y (1X2) | 455 | %49.2 ±4.6 | 0.604 | 1.005 | - | - |
| Yarı | İY/MS | 666 | %34.1 ±3.6 | 0.785 | 1.825 | - | - |
| Yarı | İY 1.5 Üst | 522 | %64.6 ±4.1 | 0.447 | 0.639 | - | - |
| Yarı | 2Y 1.5 Üst | 522 | %55.7 ±4.3 | 0.491 | 0.684 | - | - |
| Yarı | İki Yarıda KG | 522 | %94.3 ±2.0 | 0.108 | 0.218 | - | - |
| Yarı | 5.5 Alt/Üst | 439 | %93.4 ±2.3 | 0.120 | 0.229 | - | - |
| Yarı | 6.5 Alt/Üst | 439 | %98.6 ±1.1 | 0.027 | 0.072 | - | - |
| Yarı | İY skoru | 439 | %29.4 ±4.3 | 0.813 | 1.964 | - | - |
| Yarı | 2Y skoru | 439 | %21.9 ±3.9 | 0.866 | 2.246 | - | - |

### Kalibrasyon: MS (her seçim ayrı) (ortalama sapma %1.2)

| Band | n | Tahmin | Gerçekleşen |
| --- | ---: | ---: | ---: |
| %0-10 | 84 | %6.9 | %1.2 |
| %10-20 | 290 | %16.0 | %15.2 |
| %20-30 | 733 | %25.2 | %24.4 |
| %30-40 | 332 | %34.4 | %34.6 |
| %40-50 | 217 | %44.9 | %45.6 |
| %50-60 | 153 | %54.8 | %58.8 |
| %60-70 | 100 | %64.2 | %66.0 |
| %70-80 | 59 | %74.9 | %76.3 |
| %80-90 | 28 | %84.7 | %89.3 |
| %90-100 | 2 | %91.5 | %100.0 |

### Kalibrasyon: 2.5 Üst (ortalama sapma %3.3)

| Band | n | Tahmin | Gerçekleşen |
| --- | ---: | ---: | ---: |
| %20-30 | 2 | %29.3 | %0.0 |
| %30-40 | 26 | %36.2 | %34.6 |
| %40-50 | 118 | %46.3 | %39.8 |
| %50-60 | 224 | %54.6 | %52.2 |
| %60-70 | 115 | %64.4 | %66.1 |
| %70-80 | 33 | %73.9 | %69.7 |
| %80-90 | 4 | %81.5 | %75.0 |

### Kalibrasyon: KG Var (ortalama sapma %2.6)

| Band | n | Tahmin | Gerçekleşen |
| --- | ---: | ---: | ---: |
| %30-40 | 13 | %37.3 | %53.8 |
| %40-50 | 84 | %46.2 | %45.2 |
| %50-60 | 316 | %55.0 | %52.5 |
| %60-70 | 102 | %63.2 | %61.8 |
| %70-80 | 7 | %72.7 | %57.1 |

## Seçimler: CLV ve sanal kâr/zarar (sabit 1 birim)

CLV: alınan oran × kapanış adil olasılığı − 1 (pozitif = kapanıştan iyi fiyat alındı). Uzun vadede kârı en iyi öngören ölçü budur; kâr/zarar çok daha gürültülüdür.

| Tür | Seçim | Sonuçlanan | Tutan | Ort. oran | Kâr (birim) | ROI | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 3 | 3 | 1 | 2.34 | -0.95 | −%31.7 ±133.9 | −%29.50 (n 1) |
| Maç başına en güvenli tercih (Pas, oynanmaz) | 684 | 598 | 302 | 1.74 | -124.90 | −%20.9 ±6.8 | −%18.41 ±0.50 (n 599) |
| Motor değerli seçimi (kayıt anındaki eşik) | 3 | 3 | 1 | 2.34 | -0.95 | −%31.7 ±133.9 | −%29.50 (n 1) |
| Anlık Nesine gecikme uyarısı (taze borsa fiyatına göre ≥ %4) | 1 | 0 | 0 | - | +0.00 | - | - (n 0) |

### 1,80 dahil, 5,00 hariç seçimler

Aynı seçim farklı türlerde yer alabilir. Satırlar toplanmaz. İsabet ve ROI yalnız sonuçlanan seçimleri, CLV ise sonraki fiyatı bulunan seçimleri kapsar. Az sayıda seçimden kalıcı avantaj çıkarılamaz.

| Tür | Sonuçlanan | İsabet | ROI | CLV sayısı | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 3 | %33.3 | −%31.7 | 1 | −%29.50 |
| Maç başına en güvenli tercih (Pas, oynanmaz) | 90 | %23.3 | −%39.3 | 103 | −%20.92 |
| Motor değerli seçimi (kayıt anındaki eşik) | 3 | %33.3 | −%31.7 | 1 | −%29.50 |
| Anlık Nesine gecikme uyarısı (taze borsa fiyatına göre ≥ %4) | 0 | - | - | 0 | - |

> Sonuçlanan seçim 200'den az olan türlerde ROI tamamen şansa açık; ± aralığı sıfırı içeriyorsa kâr da zarar da kanıt değildir.

## İlk 11 güncellemesi

Geç veya zamanı doğrulanamayan 18 maç ölçüm dışında. Maç öncesi ilk 11 kaydı olan maç: 206; eksik etkisi uygulanan (fiyat ilk 11'den önce alınmış ve düzenli oyuncu eksiği var): 6. Fark: güncel tahminin log-loss'u − ilk tahminin (negatif = güncelleme iyileştirdi). Üreten: `scripts/ilk11_guncelle.py`.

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

