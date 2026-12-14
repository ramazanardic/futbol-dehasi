# İleriye dönük kayıt: tüm dönem

Maçlar başlamadan önce kaydedilen tahminlerin gerçek sonuçlarla karşılaştırması. Kaynak: `data/ileri_kayit/`, üreten: `scripts/ileri_kayit.py` (`ileri-kayit` iş akışı). Haftalık dosyalar: `haftalik/`. Aynı anda kaydedilen oran kıyası: [PIYASA.md](PIYASA.md). Pazar pazar kör test: [KOR_PAZAR.md](KOR_PAZAR.md).

**Maç önü veri kanıtı:** ESPN ilk 11 187 maç (mevki bilgisi kullanılabilir 146 maç); Premier League FPL durum bilgisi 9 maç. Ham gözlemler `mac_onu.jsonl` dosyalarında; tahmin başarısı sayımına dahil değil.

Pro Motoru maç öncesi 1X2 kaydı: 162. Sonuçlanan ortak maç: 155. Ortak maçlarda log-loss (Pro / Kapanış): 0.9835 / 0.9490.

**Pro ek lig deneyi:** 3 zaman damgalı kayıt (ARG: 1, USA: 2). Yalnız önceki skorlar; ana performansa ve seçimlere dahil değildir. Ham kayıt: `pro_golge.jsonl`.

[Günlük karneler](gunluk/) · [Haftalık karneler](haftalik/) · [Aylık karneler](aylik/) · [Motor ve oran paneli](PANEL.md)

Kayıtlı maç: 659, sonucu doğrulanan: 588, sonuç bekleyen ya da doğrulanamayan: 71. Seçim: 582.
LiveScore üzerinden doğrulanan sonuç: 337.
İki kaynak bağlantısıyla elle doğrulanan sonuç: 12.
İlk yarı skoru doğrulanan: 588/588 (İY, İY/MS ve yarı seçimleri yalnız bunlarda sonuçlanır).
Çalışma: 88; Nesine erişilemeyen: 0; ESPN günü okunamayan: 0.
Son sonuç turu (2026-12-14T15:38:26+00:00): 206 arandı, 0 eklendi; 206 bitmiş ESPN maçına eşleşmedi, 0 skor teyidi yok, 0 özet erişim hatası.

## Pazar bazında isabet ve kalibrasyon

İlk kayıtlar kullanılır. Yarı Motoru, Kapanış Motoru’nun skor dağılımını kullanır. Son iki sütun yalnızca her iki tarafta da fiyat veya tahmin bulunan aynı maçları karşılaştırır. Brier ve log-loss için düşük değer daha iyidir.

| Motor | Pazar | Maç | İsabet | Brier | Log-loss | Ortak maç | Ortak log-loss (motor / piyasa) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Kapanış | MS (1X2) | 588 | %55.3 ±4.0 | 0.562 | 0.947 | 588 | 0.947 / 0.942 |
| Kapanış | 1.5 Alt/Üst | 447 | %77.2 ±3.9 | 0.349 | 0.534 | - | - |
| Kapanış | 2.5 Alt/Üst | 447 | %57.9 ±4.6 | 0.480 | 0.673 | 358 | 0.674 / 0.680 |
| Kapanış | 3.5 Alt/Üst | 447 | %66.9 ±4.4 | 0.430 | 0.621 | - | - |
| Kapanış | KG | 447 | %54.6 ±4.6 | 0.492 | 0.685 | - | - |
| Kapanış | Ev 1.5 Üst | 447 | %65.3 ±4.4 | 0.437 | 0.627 | - | - |
| Kapanış | Dep 1.5 Üst | 447 | %67.3 ±4.3 | 0.420 | 0.609 | - | - |
| Yarı | İY (1X2) | 588 | %45.7 ±4.0 | 0.625 | 1.031 | - | - |
| Yarı | 2Y (1X2) | 377 | %49.1 ±5.0 | 0.603 | 1.000 | - | - |
| Yarı | İY/MS | 588 | %34.4 ±3.8 | 0.786 | 1.819 | - | - |
| Yarı | İY 1.5 Üst | 447 | %63.5 ±4.5 | 0.456 | 0.648 | - | - |
| Yarı | 2Y 1.5 Üst | 447 | %55.0 ±4.6 | 0.493 | 0.686 | - | - |
| Yarı | İki Yarıda KG | 447 | %93.7 ±2.2 | 0.117 | 0.233 | - | - |
| Yarı | 5.5 Alt/Üst | 364 | %92.9 ±2.6 | 0.128 | 0.240 | - | - |
| Yarı | 6.5 Alt/Üst | 364 | %98.6 ±1.2 | 0.027 | 0.073 | - | - |
| Yarı | İY skoru | 364 | %27.5 ±4.6 | 0.823 | 2.003 | - | - |
| Yarı | 2Y skoru | 364 | %22.0 ±4.3 | 0.865 | 2.237 | - | - |

### Kalibrasyon: MS (her seçim ayrı) (ortalama sapma %1.5)

| Band | n | Tahmin | Gerçekleşen |
| --- | ---: | ---: | ---: |
| %0-10 | 66 | %7.0 | %1.5 |
| %10-20 | 254 | %16.2 | %15.4 |
| %20-30 | 661 | %25.2 | %24.1 |
| %30-40 | 288 | %34.4 | %34.4 |
| %40-50 | 192 | %44.9 | %46.4 |
| %50-60 | 145 | %54.8 | %58.6 |
| %60-70 | 88 | %64.2 | %68.2 |
| %70-80 | 48 | %75.0 | %75.0 |
| %80-90 | 20 | %84.4 | %90.0 |
| %90-100 | 2 | %91.5 | %100.0 |

### Kalibrasyon: 2.5 Üst (ortalama sapma %2.9)

| Band | n | Tahmin | Gerçekleşen |
| --- | ---: | ---: | ---: |
| %20-30 | 1 | %28.7 | %0.0 |
| %30-40 | 18 | %36.5 | %38.9 |
| %40-50 | 102 | %46.3 | %42.2 |
| %50-60 | 199 | %54.5 | %52.3 |
| %60-70 | 100 | %64.4 | %66.0 |
| %70-80 | 24 | %73.2 | %66.7 |
| %80-90 | 3 | %81.0 | %66.7 |

### Kalibrasyon: KG Var (ortalama sapma %2.3)

| Band | n | Tahmin | Gerçekleşen |
| --- | ---: | ---: | ---: |
| %30-40 | 10 | %37.5 | %40.0 |
| %40-50 | 66 | %46.7 | %50.0 |
| %50-60 | 275 | %55.1 | %52.4 |
| %60-70 | 92 | %63.3 | %63.0 |
| %70-80 | 4 | %72.2 | %75.0 |

## Seçimler: CLV ve sanal kâr/zarar (sabit 1 birim)

CLV: alınan oran × kapanış adil olasılığı − 1 (pozitif = kapanıştan iyi fiyat alındı). Uzun vadede kârı en iyi öngören ölçü budur; kâr/zarar çok daha gürültülüdür.

| Tür | Seçim | Sonuçlanan | Tutan | Ort. oran | Kâr (birim) | ROI | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 3 | 3 | 1 | 2.34 | -0.95 | −%31.7 ±133.9 | −%29.50 (n 1) |
| Maç başına en güvenli tercih (Pas, oynanmaz) | 575 | 513 | 261 | 1.73 | -104.56 | −%20.4 ±7.3 | −%18.13 ±0.43 (n 499) |
| Motor değerli seçimi (≥ %3 avantaj) | 3 | 3 | 1 | 2.34 | -0.95 | −%31.7 ±133.9 | −%29.50 (n 1) |
| Anlık Nesine gecikme uyarısı (taze borsa fiyatına göre ≥ %4) | 1 | 0 | 0 | - | +0.00 | - | - (n 0) |

### 1,80 dahil, 5,00 hariç seçimler

Aynı seçim farklı türlerde yer alabilir. Satırlar toplanmaz. İsabet ve ROI yalnız sonuçlanan seçimleri, CLV ise sonraki fiyatı bulunan seçimleri kapsar. Az sayıda seçimden kalıcı avantaj çıkarılamaz.

| Tür | Sonuçlanan | İsabet | ROI | CLV sayısı | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 3 | %33.3 | −%31.7 | 1 | −%29.50 |
| Maç başına en güvenli tercih (Pas, oynanmaz) | 73 | %26.0 | −%35.2 | 79 | −%19.72 |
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
