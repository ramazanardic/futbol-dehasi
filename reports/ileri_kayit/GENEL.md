# İleriye dönük kayıt: tüm dönem

Maçlar başlamadan önce kaydedilen tahminlerin gerçek sonuçlarla karşılaştırması. Kaynak: `data/ileri_kayit/`, üreten: `scripts/ileri_kayit.py` (`ileri-kayit` iş akışı). Haftalık dosyalar: `haftalik/`. Aynı anda kaydedilen oran kıyası: [PIYASA.md](PIYASA.md). Pazar pazar kör test: [KOR_PAZAR.md](KOR_PAZAR.md).

**Maç önü veri kanıtı:** ESPN ilk 11 187 maç (mevki bilgisi kullanılabilir 146 maç); Premier League FPL durum bilgisi 9 maç. Ham gözlemler `mac_onu.jsonl` dosyalarında; tahmin başarısı sayımına dahil değil.

Pro Motoru maç öncesi 1X2 kaydı: 162. Sonuçlanan ortak maç: 157. Ortak maçlarda log-loss (Pro / Kapanış): 0.9784 / 0.9439.

**Pro ek lig deneyi:** 3 zaman damgalı kayıt (ARG: 1, USA: 2). Yalnız önceki skorlar; ana performansa ve seçimlere dahil değildir. Ham kayıt: `pro_golge.jsonl`.

[Günlük karneler](gunluk/) · [Haftalık karneler](haftalik/) · [Aylık karneler](aylik/) · [Motor ve oran paneli](PANEL.md)

Kayıtlı maç: 659, sonucu doğrulanan: 602, sonuç bekleyen ya da doğrulanamayan: 57. Seçim: 584.
LiveScore üzerinden doğrulanan sonuç: 347.
İki kaynak bağlantısıyla elle doğrulanan sonuç: 12.
İlk yarı skoru doğrulanan: 602/602 (İY, İY/MS ve yarı seçimleri yalnız bunlarda sonuçlanır).
Çalışma: 93; Nesine erişilemeyen: 0; ESPN günü okunamayan: 0.
Son sonuç turu (2026-12-14T20:38:30+00:00): 52 arandı, 5 eklendi; 52 bitmiş ESPN maçına eşleşmedi, 0 skor teyidi yok, 0 özet erişim hatası.

## Pazar bazında isabet ve kalibrasyon

İlk kayıtlar kullanılır. Yarı Motoru, Kapanış Motoru’nun skor dağılımını kullanır. Son iki sütun yalnızca her iki tarafta da fiyat veya tahmin bulunan aynı maçları karşılaştırır. Brier ve log-loss için düşük değer daha iyidir.

| Motor | Pazar | Maç | İsabet | Brier | Log-loss | Ortak maç | Ortak log-loss (motor / piyasa) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Kapanış | MS (1X2) | 602 | %55.6 ±4.0 | 0.560 | 0.944 | 602 | 0.944 / 0.938 |
| Kapanış | 1.5 Alt/Üst | 460 | %77.2 ±3.8 | 0.349 | 0.534 | - | - |
| Kapanış | 2.5 Alt/Üst | 460 | %58.0 ±4.5 | 0.479 | 0.672 | 371 | 0.673 / 0.678 |
| Kapanış | 3.5 Alt/Üst | 460 | %66.5 ±4.3 | 0.433 | 0.624 | - | - |
| Kapanış | KG | 460 | %54.1 ±4.6 | 0.494 | 0.687 | - | - |
| Kapanış | Ev 1.5 Üst | 460 | %65.2 ±4.4 | 0.437 | 0.626 | - | - |
| Kapanış | Dep 1.5 Üst | 460 | %67.8 ±4.3 | 0.417 | 0.605 | - | - |
| Yarı | İY (1X2) | 602 | %46.2 ±4.0 | 0.623 | 1.028 | - | - |
| Yarı | 2Y (1X2) | 391 | %49.9 ±5.0 | 0.600 | 0.997 | - | - |
| Yarı | İY/MS | 602 | %34.7 ±3.8 | 0.783 | 1.812 | - | - |
| Yarı | İY 1.5 Üst | 460 | %64.1 ±4.4 | 0.454 | 0.646 | - | - |
| Yarı | 2Y 1.5 Üst | 460 | %55.0 ±4.5 | 0.493 | 0.686 | - | - |
| Yarı | İki Yarıda KG | 460 | %93.7 ±2.2 | 0.118 | 0.234 | - | - |
| Yarı | 5.5 Alt/Üst | 377 | %93.1 ±2.6 | 0.124 | 0.234 | - | - |
| Yarı | 6.5 Alt/Üst | 377 | %98.7 ±1.2 | 0.026 | 0.071 | - | - |
| Yarı | İY skoru | 377 | %28.4 ±4.6 | 0.819 | 1.990 | - | - |
| Yarı | 2Y skoru | 377 | %21.8 ±4.2 | 0.867 | 2.246 | - | - |

### Kalibrasyon: MS (her seçim ayrı) (ortalama sapma %1.7)

| Band | n | Tahmin | Gerçekleşen |
| --- | ---: | ---: | ---: |
| %0-10 | 68 | %7.0 | %1.5 |
| %10-20 | 259 | %16.2 | %15.1 |
| %20-30 | 678 | %25.2 | %24.0 |
| %30-40 | 294 | %34.4 | %34.0 |
| %40-50 | 199 | %44.9 | %46.7 |
| %50-60 | 146 | %54.8 | %58.9 |
| %60-70 | 90 | %64.1 | %68.9 |
| %70-80 | 49 | %75.0 | %75.5 |
| %80-90 | 21 | %84.3 | %90.5 |
| %90-100 | 2 | %91.5 | %100.0 |

### Kalibrasyon: 2.5 Üst (ortalama sapma %2.9)

| Band | n | Tahmin | Gerçekleşen |
| --- | ---: | ---: | ---: |
| %20-30 | 1 | %28.7 | %0.0 |
| %30-40 | 18 | %36.5 | %38.9 |
| %40-50 | 106 | %46.4 | %42.5 |
| %50-60 | 206 | %54.5 | %52.4 |
| %60-70 | 102 | %64.5 | %66.7 |
| %70-80 | 24 | %73.2 | %66.7 |
| %80-90 | 3 | %81.0 | %66.7 |

### Kalibrasyon: KG Var (ortalama sapma %2.7)

| Band | n | Tahmin | Gerçekleşen |
| --- | ---: | ---: | ---: |
| %30-40 | 11 | %37.1 | %45.5 |
| %40-50 | 67 | %46.8 | %49.3 |
| %50-60 | 286 | %55.1 | %51.7 |
| %60-70 | 92 | %63.3 | %63.0 |
| %70-80 | 4 | %72.2 | %75.0 |

## Seçimler: CLV ve sanal kâr/zarar (sabit 1 birim)

CLV: alınan oran × kapanış adil olasılığı − 1 (pozitif = kapanıştan iyi fiyat alındı). Uzun vadede kârı en iyi öngören ölçü budur; kâr/zarar çok daha gürültülüdür.

| Tür | Seçim | Sonuçlanan | Tutan | Ort. oran | Kâr (birim) | ROI | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 3 | 3 | 1 | 2.34 | -0.95 | −%31.7 ±133.9 | −%29.50 (n 1) |
| Maç başına en güvenli tercih (Pas, oynanmaz) | 577 | 526 | 269 | 1.72 | -105.65 | −%20.1 ±7.2 | −%18.19 ±0.50 (n 500) |
| Motor değerli seçimi (≥ %3 avantaj) | 3 | 3 | 1 | 2.34 | -0.95 | −%31.7 ±133.9 | −%29.50 (n 1) |
| Anlık Nesine gecikme uyarısı (taze borsa fiyatına göre ≥ %4) | 1 | 0 | 0 | - | +0.00 | - | - (n 0) |

### 1,80 dahil, 5,00 hariç seçimler

Aynı seçim farklı türlerde yer alabilir. Satırlar toplanmaz. İsabet ve ROI yalnız sonuçlanan seçimleri, CLV ise sonraki fiyatı bulunan seçimleri kapsar. Az sayıda seçimden kalıcı avantaj çıkarılamaz.

| Tür | Sonuçlanan | İsabet | ROI | CLV sayısı | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 3 | %33.3 | −%31.7 | 1 | −%29.50 |
| Maç başına en güvenli tercih (Pas, oynanmaz) | 75 | %25.3 | −%36.9 | 79 | −%19.94 |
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
