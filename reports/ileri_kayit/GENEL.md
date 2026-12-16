# İleriye dönük kayıt: tüm dönem

Maçlar başlamadan önce kaydedilen tahminlerin gerçek sonuçlarla karşılaştırması. Kaynak: `data/ileri_kayit/`, üreten: `scripts/ileri_kayit.py` (`ileri-kayit` iş akışı). Haftalık dosyalar: `haftalik/`. Aynı anda kaydedilen oran kıyası: [PIYASA.md](PIYASA.md). Pazar pazar kör test: [KOR_PAZAR.md](KOR_PAZAR.md).

**Maç önü veri kanıtı:** ESPN ilk 11 188 maç (mevki bilgisi kullanılabilir 147 maç); Premier League FPL durum bilgisi 9 maç. Ham gözlemler `mac_onu.jsonl` dosyalarında; tahmin başarısı sayımına dahil değil.

Pro Motoru maç öncesi 1X2 kaydı: 170. Aynı karar penceresinde sonuçlanan ortak maç: 66. Ortak maçlarda log-loss (Pro / Kapanış): 0.9119 / 0.9233.

**Pro ek lig deneyi:** 3 zaman damgalı kayıt (ARG: 1, USA: 2). Yalnız önceki skorlar; ana performansa ve seçimlere dahil değildir. Ham kayıt: `pro_golge.jsonl`.

[Günlük karneler](gunluk/) · [Haftalık karneler](haftalik/) · [Aylık karneler](aylik/) · [Motor ve oran paneli](PANEL.md)

Kayıtlı maç: 768, sonucu doğrulanan: 649, sonuç bekleyen ya da doğrulanamayan: 119. Seçim: 688.
LiveScore üzerinden doğrulanan sonuç: 361.
İki kaynak bağlantısıyla elle doğrulanan sonuç: 12.
İlk yarı skoru doğrulanan: 649/649 (İY, İY/MS ve yarı seçimleri yalnız bunlarda sonuçlanır).
Çalışma: 146; Nesine erişilemeyen: 0; ESPN günü okunamayan: 0.
Son sonuç turu (2026-12-16T15:58:24+00:00): 83 arandı, 2 eklendi; 81 bitmiş ESPN maçına eşleşmedi, 0 skor teyidi yok, 0 özet erişim hatası.

## Pazar bazında isabet ve kalibrasyon

İlk kayıtlar kullanılır. Yarı Motoru, Kapanış Motoru’nun skor dağılımını kullanır. Son iki sütun yalnızca her iki tarafta da fiyat veya tahmin bulunan aynı maçları karşılaştırır. Brier ve log-loss için düşük değer daha iyidir.

| Motor | Pazar | Maç | İsabet | Brier | Log-loss | Ortak maç | Ortak log-loss (motor / piyasa) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Kapanış | MS (1X2) | 649 | %54.4 ±3.8 | 0.565 | 0.951 | 635 | 0.949 / 0.945 |
| Kapanış | 1.5 Alt/Üst | 506 | %76.5 ±3.7 | 0.355 | 0.539 | - | - |
| Kapanış | 2.5 Alt/Üst | 506 | %58.5 ±4.3 | 0.476 | 0.668 | 417 | 0.668 / 0.672 |
| Kapanış | 3.5 Alt/Üst | 506 | %67.4 ±4.1 | 0.424 | 0.614 | - | - |
| Kapanış | KG | 506 | %54.3 ±4.3 | 0.495 | 0.688 | - | - |
| Kapanış | Ev 1.5 Üst | 506 | %66.2 ±4.1 | 0.432 | 0.622 | - | - |
| Kapanış | Dep 1.5 Üst | 506 | %67.8 ±4.1 | 0.419 | 0.608 | - | - |
| Yarı | İY (1X2) | 649 | %47.1 ±3.8 | 0.619 | 1.022 | - | - |
| Yarı | 2Y (1X2) | 438 | %48.6 ±4.7 | 0.609 | 1.012 | - | - |
| Yarı | İY/MS | 649 | %33.9 ±3.6 | 0.786 | 1.824 | - | - |
| Yarı | İY 1.5 Üst | 506 | %64.6 ±4.2 | 0.449 | 0.640 | - | - |
| Yarı | 2Y 1.5 Üst | 506 | %55.5 ±4.3 | 0.492 | 0.685 | - | - |
| Yarı | İki Yarıda KG | 506 | %94.3 ±2.0 | 0.108 | 0.218 | - | - |
| Yarı | 5.5 Alt/Üst | 423 | %93.6 ±2.3 | 0.116 | 0.224 | - | - |
| Yarı | 6.5 Alt/Üst | 423 | %98.6 ±1.1 | 0.028 | 0.074 | - | - |
| Yarı | İY skoru | 423 | %29.3 ±4.3 | 0.814 | 1.969 | - | - |
| Yarı | 2Y skoru | 423 | %22.0 ±3.9 | 0.865 | 2.242 | - | - |

### Kalibrasyon: MS (her seçim ayrı) (ortalama sapma %1.0)

| Band | n | Tahmin | Gerçekleşen |
| --- | ---: | ---: | ---: |
| %0-10 | 77 | %6.9 | %1.3 |
| %10-20 | 285 | %16.0 | %15.4 |
| %20-30 | 719 | %25.1 | %24.6 |
| %30-40 | 318 | %34.4 | %34.9 |
| %40-50 | 214 | %44.9 | %44.9 |
| %50-60 | 152 | %54.8 | %58.6 |
| %60-70 | 98 | %64.2 | %65.3 |
| %70-80 | 57 | %74.8 | %75.4 |
| %80-90 | 25 | %84.6 | %88.0 |
| %90-100 | 2 | %91.5 | %100.0 |

### Kalibrasyon: 2.5 Üst (ortalama sapma %3.5)

| Band | n | Tahmin | Gerçekleşen |
| --- | ---: | ---: | ---: |
| %20-30 | 2 | %29.3 | %0.0 |
| %30-40 | 23 | %36.7 | %34.8 |
| %40-50 | 116 | %46.3 | %40.5 |
| %50-60 | 217 | %54.6 | %51.2 |
| %60-70 | 113 | %64.4 | %65.5 |
| %70-80 | 31 | %73.8 | %71.0 |
| %80-90 | 4 | %81.5 | %75.0 |

### Kalibrasyon: KG Var (ortalama sapma %2.6)

| Band | n | Tahmin | Gerçekleşen |
| --- | ---: | ---: | ---: |
| %30-40 | 13 | %37.3 | %53.8 |
| %40-50 | 80 | %46.4 | %46.2 |
| %50-60 | 305 | %55.1 | %52.5 |
| %60-70 | 101 | %63.3 | %61.4 |
| %70-80 | 7 | %72.7 | %57.1 |

## Seçimler: CLV ve sanal kâr/zarar (sabit 1 birim)

CLV: alınan oran × kapanış adil olasılığı − 1 (pozitif = kapanıştan iyi fiyat alındı). Uzun vadede kârı en iyi öngören ölçü budur; kâr/zarar çok daha gürültülüdür.

| Tür | Seçim | Sonuçlanan | Tutan | Ort. oran | Kâr (birim) | ROI | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 3 | 3 | 1 | 2.34 | -0.95 | −%31.7 ±133.9 | −%29.50 (n 1) |
| Maç başına en güvenli tercih (Pas, oynanmaz) | 681 | 578 | 291 | 1.73 | -122.78 | −%21.2 ±6.9 | −%18.42 ±0.50 (n 596) |
| Motor değerli seçimi (≥ %3 avantaj) | 3 | 3 | 1 | 2.34 | -0.95 | −%31.7 ±133.9 | −%29.50 (n 1) |
| Anlık Nesine gecikme uyarısı (taze borsa fiyatına göre ≥ %4) | 1 | 0 | 0 | - | +0.00 | - | - (n 0) |

### 1,80 dahil, 5,00 hariç seçimler

Aynı seçim farklı türlerde yer alabilir. Satırlar toplanmaz. İsabet ve ROI yalnız sonuçlanan seçimleri, CLV ise sonraki fiyatı bulunan seçimleri kapsar. Az sayıda seçimden kalıcı avantaj çıkarılamaz.

| Tür | Sonuçlanan | İsabet | ROI | CLV sayısı | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 3 | %33.3 | −%31.7 | 1 | −%29.50 |
| Maç başına en güvenli tercih (Pas, oynanmaz) | 84 | %23.8 | −%38.5 | 102 | −%20.92 |
| Motor değerli seçimi (≥ %3 avantaj) | 3 | %33.3 | −%31.7 | 1 | −%29.50 |
| Anlık Nesine gecikme uyarısı (taze borsa fiyatına göre ≥ %4) | 0 | - | - | 0 | - |

> Sonuçlanan seçim 200'den az olan türlerde ROI tamamen şansa açık; ± aralığı sıfırı içeriyorsa kâr da zarar da kanıt değildir.

## İlk 11 güncellemesi

Geç veya zamanı doğrulanamayan 18 maç ölçüm dışında. Maç öncesi ilk 11 kaydı olan maç: 205; eksik etkisi uygulanan (fiyat ilk 11'den önce alınmış ve düzenli oyuncu eksiği var): 6. Fark: güncel tahminin log-loss'u − ilk tahminin (negatif = güncelleme iyileştirdi). Üreten: `scripts/ilk11_guncelle.py`.

| Pazar | Maç | Log-loss farkı |
| --- | ---: | ---: |
| MS (1X2) | 6 | +0.0017 ±0.0198 |
| 2.5 Alt/Üst | 2 | +0.0012 ±0.0095 |
| KG | 2 | -0.0030 ±0.0001 |
| İY (1X2) | 6 | -0.0038 ±0.0115 |
