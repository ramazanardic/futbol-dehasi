# İleriye dönük kayıt: tüm dönem

Maçlar başlamadan önce kaydedilen tahminlerin gerçek sonuçlarla karşılaştırması. Kaynak: `data/ileri_kayit/`, üreten: `scripts/ileri_kayit.py` (`ileri-kayit` iş akışı). Haftalık dosyalar: `haftalik/`. Aynı anda kaydedilen oran kıyası: [PIYASA.md](PIYASA.md). Pazar pazar kör test: [KOR_PAZAR.md](KOR_PAZAR.md).

**Maç önü veri kanıtı:** ESPN ilk 11 187 maç (mevki bilgisi kullanılabilir 146 maç); Premier League FPL durum bilgisi 9 maç. Ham gözlemler `mac_onu.jsonl` dosyalarında; tahmin başarısı sayımına dahil değil.

Pro Motoru maç öncesi 1X2 kaydı: 162. Sonuçlanan ortak maç: 157. Ortak maçlarda log-loss (Pro / Kapanış): 0.9784 / 0.9439.

**Pro ek lig deneyi:** 3 zaman damgalı kayıt (ARG: 1, USA: 2). Yalnız önceki skorlar; ana performansa ve seçimlere dahil değildir. Ham kayıt: `pro_golge.jsonl`.

[Günlük karneler](gunluk/) · [Haftalık karneler](haftalik/) · [Aylık karneler](aylik/) · [Motor ve oran paneli](PANEL.md)

Kayıtlı maç: 659, sonucu doğrulanan: 597, sonuç bekleyen ya da doğrulanamayan: 62. Seçim: 584.
LiveScore üzerinden doğrulanan sonuç: 342.
İki kaynak bağlantısıyla elle doğrulanan sonuç: 12.
İlk yarı skoru doğrulanan: 597/597 (İY, İY/MS ve yarı seçimleri yalnız bunlarda sonuçlanır).
Çalışma: 92; Nesine erişilemeyen: 0; ESPN günü okunamayan: 0.
Son sonuç turu (2026-12-14T19:38:16+00:00): 45 arandı, 7 eklendi; 42 bitmiş ESPN maçına eşleşmedi, 0 skor teyidi yok, 0 özet erişim hatası.

## Pazar bazında isabet ve kalibrasyon

İlk kayıtlar kullanılır. Yarı Motoru, Kapanış Motoru’nun skor dağılımını kullanır. Son iki sütun yalnızca her iki tarafta da fiyat veya tahmin bulunan aynı maçları karşılaştırır. Brier ve log-loss için düşük değer daha iyidir.

| Motor | Pazar | Maç | İsabet | Brier | Log-loss | Ortak maç | Ortak log-loss (motor / piyasa) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Kapanış | MS (1X2) | 597 | %55.4 ±4.0 | 0.561 | 0.946 | 597 | 0.946 / 0.941 |
| Kapanış | 1.5 Alt/Üst | 455 | %77.1 ±3.9 | 0.350 | 0.534 | - | - |
| Kapanış | 2.5 Alt/Üst | 455 | %58.2 ±4.5 | 0.479 | 0.672 | 366 | 0.673 / 0.678 |
| Kapanış | 3.5 Alt/Üst | 455 | %66.8 ±4.3 | 0.430 | 0.621 | - | - |
| Kapanış | KG | 455 | %54.1 ±4.6 | 0.493 | 0.686 | - | - |
| Kapanış | Ev 1.5 Üst | 455 | %65.3 ±4.4 | 0.437 | 0.627 | - | - |
| Kapanış | Dep 1.5 Üst | 455 | %67.7 ±4.3 | 0.418 | 0.607 | - | - |
| Yarı | İY (1X2) | 597 | %45.9 ±4.0 | 0.624 | 1.030 | - | - |
| Yarı | 2Y (1X2) | 386 | %49.7 ±5.0 | 0.601 | 0.998 | - | - |
| Yarı | İY/MS | 597 | %34.5 ±3.8 | 0.785 | 1.816 | - | - |
| Yarı | İY 1.5 Üst | 455 | %64.0 ±4.4 | 0.454 | 0.647 | - | - |
| Yarı | 2Y 1.5 Üst | 455 | %55.2 ±4.6 | 0.493 | 0.686 | - | - |
| Yarı | İki Yarıda KG | 455 | %93.8 ±2.2 | 0.115 | 0.229 | - | - |
| Yarı | 5.5 Alt/Üst | 372 | %93.0 ±2.6 | 0.125 | 0.237 | - | - |
| Yarı | 6.5 Alt/Üst | 372 | %98.7 ±1.2 | 0.027 | 0.072 | - | - |
| Yarı | İY skoru | 372 | %28.0 ±4.6 | 0.821 | 1.994 | - | - |
| Yarı | 2Y skoru | 372 | %21.8 ±4.2 | 0.866 | 2.240 | - | - |

### Kalibrasyon: MS (her seçim ayrı) (ortalama sapma %1.6)

| Band | n | Tahmin | Gerçekleşen |
| --- | ---: | ---: | ---: |
| %0-10 | 67 | %7.0 | %1.5 |
| %10-20 | 257 | %16.2 | %15.2 |
| %20-30 | 671 | %25.2 | %24.1 |
| %30-40 | 294 | %34.4 | %34.0 |
| %40-50 | 196 | %44.9 | %46.4 |
| %50-60 | 146 | %54.8 | %58.9 |
| %60-70 | 89 | %64.2 | %68.5 |
| %70-80 | 49 | %75.0 | %75.5 |
| %80-90 | 20 | %84.4 | %90.0 |
| %90-100 | 2 | %91.5 | %100.0 |

### Kalibrasyon: 2.5 Üst (ortalama sapma %3.0)

| Band | n | Tahmin | Gerçekleşen |
| --- | ---: | ---: | ---: |
| %20-30 | 1 | %28.7 | %0.0 |
| %30-40 | 18 | %36.5 | %38.9 |
| %40-50 | 105 | %46.3 | %41.9 |
| %50-60 | 202 | %54.5 | %52.5 |
| %60-70 | 102 | %64.5 | %66.7 |
| %70-80 | 24 | %73.2 | %66.7 |
| %80-90 | 3 | %81.0 | %66.7 |

### Kalibrasyon: KG Var (ortalama sapma %2.8)

| Band | n | Tahmin | Gerçekleşen |
| --- | ---: | ---: | ---: |
| %30-40 | 10 | %37.5 | %40.0 |
| %40-50 | 66 | %46.7 | %50.0 |
| %50-60 | 283 | %55.1 | %51.6 |
| %60-70 | 92 | %63.3 | %63.0 |
| %70-80 | 4 | %72.2 | %75.0 |

## Seçimler: CLV ve sanal kâr/zarar (sabit 1 birim)

CLV: alınan oran × kapanış adil olasılığı − 1 (pozitif = kapanıştan iyi fiyat alındı). Uzun vadede kârı en iyi öngören ölçü budur; kâr/zarar çok daha gürültülüdür.

| Tür | Seçim | Sonuçlanan | Tutan | Ort. oran | Kâr (birim) | ROI | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 3 | 3 | 1 | 2.34 | -0.95 | −%31.7 ±133.9 | −%29.50 (n 1) |
| Maç başına en güvenli tercih (Pas, oynanmaz) | 577 | 523 | 267 | 1.73 | -105.80 | −%20.2 ±7.2 | −%18.19 ±0.50 (n 500) |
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
