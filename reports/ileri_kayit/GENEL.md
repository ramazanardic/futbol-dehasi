# İleriye dönük kayıt: tüm dönem

Maçlar başlamadan önce kaydedilen tahminlerin gerçek sonuçlarla karşılaştırması. Kaynak: `data/ileri_kayit/`, üreten: `scripts/ileri_kayit.py` (`ileri-kayit` iş akışı). Haftalık dosyalar: `haftalik/`. Aynı anda kaydedilen oran kıyası: [PIYASA.md](PIYASA.md). Pazar pazar kör test: [KOR_PAZAR.md](KOR_PAZAR.md).

**Maç önü veri kanıtı:** ESPN ilk 11 188 maç (mevki bilgisi kullanılabilir 147 maç); Premier League FPL durum bilgisi 9 maç. Ham gözlemler `mac_onu.jsonl` dosyalarında; tahmin başarısı sayımına dahil değil.

Pro Motoru maç öncesi 1X2 kaydı: 169. Sonuçlanan ortak maç: 161. Ortak maçlarda log-loss (Pro / Kapanış): 0.9797 / 0.9532.

**Pro ek lig deneyi:** 3 zaman damgalı kayıt (ARG: 1, USA: 2). Yalnız önceki skorlar; ana performansa ve seçimlere dahil değildir. Ham kayıt: `pro_golge.jsonl`.

[Günlük karneler](gunluk/) · [Haftalık karneler](haftalik/) · [Aylık karneler](aylik/) · [Motor ve oran paneli](PANEL.md)

Kayıtlı maç: 711, sonucu doğrulanan: 618, sonuç bekleyen ya da doğrulanamayan: 93. Seçim: 635.
LiveScore üzerinden doğrulanan sonuç: 353.
İki kaynak bağlantısıyla elle doğrulanan sonuç: 12.
İlk yarı skoru doğrulanan: 618/618 (İY, İY/MS ve yarı seçimleri yalnız bunlarda sonuçlanır).
Çalışma: 120; Nesine erişilemeyen: 0; ESPN günü okunamayan: 0.
Son sonuç turu (2026-12-15T18:55:40+00:00): 66 arandı, 2 eklendi; 66 bitmiş ESPN maçına eşleşmedi, 0 skor teyidi yok, 0 özet erişim hatası.

## Pazar bazında isabet ve kalibrasyon

İlk kayıtlar kullanılır. Yarı Motoru, Kapanış Motoru’nun skor dağılımını kullanır. Son iki sütun yalnızca her iki tarafta da fiyat veya tahmin bulunan aynı maçları karşılaştırır. Brier ve log-loss için düşük değer daha iyidir.

| Motor | Pazar | Maç | İsabet | Brier | Log-loss | Ortak maç | Ortak log-loss (motor / piyasa) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Kapanış | MS (1X2) | 618 | %55.0 ±3.9 | 0.564 | 0.950 | 618 | 0.950 / 0.944 |
| Kapanış | 1.5 Alt/Üst | 476 | %77.5 ±3.8 | 0.345 | 0.528 | - | - |
| Kapanış | 2.5 Alt/Üst | 476 | %58.8 ±4.4 | 0.476 | 0.668 | 387 | 0.668 / 0.673 |
| Kapanış | 3.5 Alt/Üst | 476 | %66.4 ±4.2 | 0.431 | 0.622 | - | - |
| Kapanış | KG | 476 | %53.8 ±4.5 | 0.496 | 0.689 | - | - |
| Kapanış | Ev 1.5 Üst | 476 | %65.1 ±4.3 | 0.438 | 0.629 | - | - |
| Kapanış | Dep 1.5 Üst | 476 | %67.6 ±4.2 | 0.420 | 0.609 | - | - |
| Yarı | İY (1X2) | 618 | %46.6 ±3.9 | 0.621 | 1.025 | - | - |
| Yarı | 2Y (1X2) | 407 | %49.4 ±4.9 | 0.604 | 1.003 | - | - |
| Yarı | İY/MS | 618 | %34.5 ±3.7 | 0.784 | 1.820 | - | - |
| Yarı | İY 1.5 Üst | 476 | %63.7 ±4.3 | 0.456 | 0.648 | - | - |
| Yarı | 2Y 1.5 Üst | 476 | %55.5 ±4.5 | 0.492 | 0.685 | - | - |
| Yarı | İki Yarıda KG | 476 | %93.9 ±2.1 | 0.114 | 0.229 | - | - |
| Yarı | 5.5 Alt/Üst | 393 | %93.1 ±2.5 | 0.124 | 0.234 | - | - |
| Yarı | 6.5 Alt/Üst | 393 | %98.5 ±1.2 | 0.030 | 0.077 | - | - |
| Yarı | İY skoru | 393 | %28.5 ±4.5 | 0.820 | 1.991 | - | - |
| Yarı | 2Y skoru | 393 | %22.1 ±4.1 | 0.867 | 2.258 | - | - |

### Kalibrasyon: MS (her seçim ayrı) (ortalama sapma %1.3)

| Band | n | Tahmin | Gerçekleşen |
| --- | ---: | ---: | ---: |
| %0-10 | 69 | %6.9 | %1.4 |
| %10-20 | 270 | %16.1 | %15.6 |
| %20-30 | 691 | %25.2 | %24.2 |
| %30-40 | 303 | %34.4 | %34.3 |
| %40-50 | 204 | %44.9 | %46.1 |
| %50-60 | 149 | %54.8 | %58.4 |
| %60-70 | 92 | %64.2 | %68.5 |
| %70-80 | 52 | %75.0 | %75.0 |
| %80-90 | 22 | %84.3 | %86.4 |
| %90-100 | 2 | %91.5 | %100.0 |

### Kalibrasyon: 2.5 Üst (ortalama sapma %2.8)

| Band | n | Tahmin | Gerçekleşen |
| --- | ---: | ---: | ---: |
| %20-30 | 1 | %28.7 | %0.0 |
| %30-40 | 19 | %36.6 | %36.8 |
| %40-50 | 110 | %46.4 | %41.8 |
| %50-60 | 207 | %54.5 | %52.7 |
| %60-70 | 106 | %64.4 | %67.0 |
| %70-80 | 30 | %73.7 | %70.0 |
| %80-90 | 3 | %81.0 | %66.7 |

### Kalibrasyon: KG Var (ortalama sapma %3.1)

| Band | n | Tahmin | Gerçekleşen |
| --- | ---: | ---: | ---: |
| %30-40 | 12 | %37.4 | %50.0 |
| %40-50 | 69 | %46.8 | %50.7 |
| %50-60 | 292 | %55.1 | %52.1 |
| %60-70 | 96 | %63.3 | %62.5 |
| %70-80 | 7 | %72.7 | %57.1 |

## Seçimler: CLV ve sanal kâr/zarar (sabit 1 birim)

CLV: alınan oran × kapanış adil olasılığı − 1 (pozitif = kapanıştan iyi fiyat alındı). Uzun vadede kârı en iyi öngören ölçü budur; kâr/zarar çok daha gürültülüdür.

| Tür | Seçim | Sonuçlanan | Tutan | Ort. oran | Kâr (birim) | ROI | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 3 | 3 | 1 | 2.34 | -0.95 | −%31.7 ±133.9 | −%29.50 (n 1) |
| Maç başına en güvenli tercih (Pas, oynanmaz) | 628 | 545 | 278 | 1.73 | -111.37 | −%20.4 ±7.1 | −%18.28 ±0.52 (n 547) |
| Motor değerli seçimi (≥ %3 avantaj) | 3 | 3 | 1 | 2.34 | -0.95 | −%31.7 ±133.9 | −%29.50 (n 1) |
| Anlık Nesine gecikme uyarısı (taze borsa fiyatına göre ≥ %4) | 1 | 0 | 0 | - | +0.00 | - | - (n 0) |

### 1,80 dahil, 5,00 hariç seçimler

Aynı seçim farklı türlerde yer alabilir. Satırlar toplanmaz. İsabet ve ROI yalnız sonuçlanan seçimleri, CLV ise sonraki fiyatı bulunan seçimleri kapsar. Az sayıda seçimden kalıcı avantaj çıkarılamaz.

| Tür | Sonuçlanan | İsabet | ROI | CLV sayısı | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 3 | %33.3 | −%31.7 | 1 | −%29.50 |
| Maç başına en güvenli tercih (Pas, oynanmaz) | 79 | %24.1 | −%40.1 | 93 | −%20.39 |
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
