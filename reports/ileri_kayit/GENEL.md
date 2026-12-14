# İleriye dönük kayıt: tüm dönem

Maçlar başlamadan önce kaydedilen tahminlerin gerçek sonuçlarla karşılaştırması. Kaynak: `data/ileri_kayit/`, üreten: `scripts/ileri_kayit.py` (`ileri-kayit` iş akışı). Haftalık dosyalar: `haftalik/`. Aynı anda kaydedilen oran kıyası: [PIYASA.md](PIYASA.md). Pazar pazar kör test: [KOR_PAZAR.md](KOR_PAZAR.md).

**Maç önü veri kanıtı:** ESPN ilk 11 187 maç (mevki bilgisi kullanılabilir 146 maç); Premier League FPL durum bilgisi 9 maç. Ham gözlemler `mac_onu.jsonl` dosyalarında; tahmin başarısı sayımına dahil değil.

Pro Motoru maç öncesi 1X2 kaydı: 162. Sonuçlanan ortak maç: 155. Ortak maçlarda log-loss (Pro / Kapanış): 0.9835 / 0.9490.

**Pro ek lig deneyi:** 3 zaman damgalı kayıt (ARG: 1, USA: 2). Yalnız önceki skorlar; ana performansa ve seçimlere dahil değildir. Ham kayıt: `pro_golge.jsonl`.

[Günlük karneler](gunluk/) · [Haftalık karneler](haftalik/) · [Aylık karneler](aylik/) · [Motor ve oran paneli](PANEL.md)

Kayıtlı maç: 659, sonucu doğrulanan: 590, sonuç bekleyen ya da doğrulanamayan: 69. Seçim: 584.
LiveScore üzerinden doğrulanan sonuç: 338.
İki kaynak bağlantısıyla elle doğrulanan sonuç: 12.
İlk yarı skoru doğrulanan: 590/590 (İY, İY/MS ve yarı seçimleri yalnız bunlarda sonuçlanır).
Çalışma: 91; Nesine erişilemeyen: 0; ESPN günü okunamayan: 0.
Son sonuç turu (2026-12-14T18:38:14+00:00): 37 arandı, 1 eklendi; 37 bitmiş ESPN maçına eşleşmedi, 0 skor teyidi yok, 0 özet erişim hatası.

## Pazar bazında isabet ve kalibrasyon

İlk kayıtlar kullanılır. Yarı Motoru, Kapanış Motoru’nun skor dağılımını kullanır. Son iki sütun yalnızca her iki tarafta da fiyat veya tahmin bulunan aynı maçları karşılaştırır. Brier ve log-loss için düşük değer daha iyidir.

| Motor | Pazar | Maç | İsabet | Brier | Log-loss | Ortak maç | Ortak log-loss (motor / piyasa) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Kapanış | MS (1X2) | 590 | %55.3 ±4.0 | 0.563 | 0.948 | 590 | 0.948 / 0.942 |
| Kapanış | 1.5 Alt/Üst | 448 | %77.2 ±3.9 | 0.349 | 0.534 | - | - |
| Kapanış | 2.5 Alt/Üst | 448 | %58.0 ±4.6 | 0.480 | 0.673 | 359 | 0.674 / 0.679 |
| Kapanış | 3.5 Alt/Üst | 448 | %67.0 ±4.4 | 0.430 | 0.620 | - | - |
| Kapanış | KG | 448 | %54.5 ±4.6 | 0.492 | 0.685 | - | - |
| Kapanış | Ev 1.5 Üst | 448 | %65.2 ±4.4 | 0.438 | 0.628 | - | - |
| Kapanış | Dep 1.5 Üst | 448 | %67.4 ±4.3 | 0.420 | 0.608 | - | - |
| Yarı | İY (1X2) | 590 | %45.8 ±4.0 | 0.625 | 1.031 | - | - |
| Yarı | 2Y (1X2) | 379 | %49.1 ±5.0 | 0.603 | 1.000 | - | - |
| Yarı | İY/MS | 590 | %34.4 ±3.8 | 0.786 | 1.818 | - | - |
| Yarı | İY 1.5 Üst | 448 | %63.6 ±4.5 | 0.456 | 0.648 | - | - |
| Yarı | 2Y 1.5 Üst | 448 | %55.1 ±4.6 | 0.493 | 0.686 | - | - |
| Yarı | İki Yarıda KG | 448 | %93.8 ±2.2 | 0.117 | 0.232 | - | - |
| Yarı | 5.5 Alt/Üst | 365 | %92.9 ±2.6 | 0.127 | 0.240 | - | - |
| Yarı | 6.5 Alt/Üst | 365 | %98.6 ±1.2 | 0.027 | 0.072 | - | - |
| Yarı | İY skoru | 365 | %27.4 ±4.6 | 0.823 | 2.002 | - | - |
| Yarı | 2Y skoru | 365 | %21.9 ±4.2 | 0.865 | 2.236 | - | - |

### Kalibrasyon: MS (her seçim ayrı) (ortalama sapma %1.5)

| Band | n | Tahmin | Gerçekleşen |
| --- | ---: | ---: | ---: |
| %0-10 | 66 | %7.0 | %1.5 |
| %10-20 | 254 | %16.2 | %15.4 |
| %20-30 | 662 | %25.2 | %24.2 |
| %30-40 | 293 | %34.4 | %34.1 |
| %40-50 | 192 | %44.9 | %46.4 |
| %50-60 | 145 | %54.8 | %58.6 |
| %60-70 | 88 | %64.2 | %68.2 |
| %70-80 | 48 | %75.0 | %75.0 |
| %80-90 | 20 | %84.4 | %90.0 |
| %90-100 | 2 | %91.5 | %100.0 |

### Kalibrasyon: 2.5 Üst (ortalama sapma %3.0)

| Band | n | Tahmin | Gerçekleşen |
| --- | ---: | ---: | ---: |
| %20-30 | 1 | %28.7 | %0.0 |
| %30-40 | 18 | %36.5 | %38.9 |
| %40-50 | 103 | %46.3 | %41.7 |
| %50-60 | 199 | %54.5 | %52.3 |
| %60-70 | 100 | %64.4 | %66.0 |
| %70-80 | 24 | %73.2 | %66.7 |
| %80-90 | 3 | %81.0 | %66.7 |

### Kalibrasyon: KG Var (ortalama sapma %2.4)

| Band | n | Tahmin | Gerçekleşen |
| --- | ---: | ---: | ---: |
| %30-40 | 10 | %37.5 | %40.0 |
| %40-50 | 66 | %46.7 | %50.0 |
| %50-60 | 276 | %55.1 | %52.2 |
| %60-70 | 92 | %63.3 | %63.0 |
| %70-80 | 4 | %72.2 | %75.0 |

## Seçimler: CLV ve sanal kâr/zarar (sabit 1 birim)

CLV: alınan oran × kapanış adil olasılığı − 1 (pozitif = kapanıştan iyi fiyat alındı). Uzun vadede kârı en iyi öngören ölçü budur; kâr/zarar çok daha gürültülüdür.

| Tür | Seçim | Sonuçlanan | Tutan | Ort. oran | Kâr (birim) | ROI | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 3 | 3 | 1 | 2.34 | -0.95 | −%31.7 ±133.9 | −%29.50 (n 1) |
| Maç başına en güvenli tercih (Pas, oynanmaz) | 577 | 518 | 263 | 1.73 | -106.56 | −%20.6 ±7.3 | −%18.23 ±0.50 (n 499) |
| Motor değerli seçimi (≥ %3 avantaj) | 3 | 3 | 1 | 2.34 | -0.95 | −%31.7 ±133.9 | −%29.50 (n 1) |
| Anlık Nesine gecikme uyarısı (taze borsa fiyatına göre ≥ %4) | 1 | 0 | 0 | - | +0.00 | - | - (n 0) |

### 1,80 dahil, 5,00 hariç seçimler

Aynı seçim farklı türlerde yer alabilir. Satırlar toplanmaz. İsabet ve ROI yalnız sonuçlanan seçimleri, CLV ise sonraki fiyatı bulunan seçimleri kapsar. Az sayıda seçimden kalıcı avantaj çıkarılamaz.

| Tür | Sonuçlanan | İsabet | ROI | CLV sayısı | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 3 | %33.3 | −%31.7 | 1 | −%29.50 |
| Maç başına en güvenli tercih (Pas, oynanmaz) | 75 | %25.3 | −%36.9 | 79 | −%20.01 |
| Motor değerli seçimi (≥ %3 avantaj) | 3 | %33.3 | −%31.7 | 1 | −%29.50 |
| Anlık Nesine gecikme uyarısı (taze borsa fiyatına göre ≥ %4) | 0 | - | - | 0 | - |

> Sonuçlanan seçim 200'den az olan türlerde ROI tamamen şansa açık; ± aralığı sıfırı içeriyorsa kâr da zarar da kanıt değildir.

## İlk 11 güncellemesi

Geç veya zamanı doğrulanamayan 18 maç ölçüm dışında. Maç öncesi ilk 11 kaydı olan maç: 204; eksik etkisi uygulanan (fiyat ilk 11'den önce alınmış ve düzenli oyuncu eksiği var): 6. Fark: güncel tahminin log-loss'u − ilk tahminin (negatif = güncelleme iyileştirdi). Üreten: `scripts/ilk11_guncelle.py`.

| Pazar | Maç | Log-loss farkı |
| --- | ---: | ---: |
| MS (1X2) | 6 | +0.0017 ±0.0198 |
| 2.5 Alt/Üst | 2 | +0.0012 ±0.0095 |
| KG | 2 | -0.0030 ±0.0001 |
| İY (1X2) | 6 | -0.0038 ±0.0115 |
