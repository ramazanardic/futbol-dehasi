# İleriye dönük kayıt: tüm dönem

Maçlar başlamadan önce kaydedilen tahminlerin gerçek sonuçlarla karşılaştırması. Kaynak: `data/ileri_kayit/`, üreten: `scripts/ileri_kayit.py` (`ileri-kayit` iş akışı). Haftalık dosyalar: `haftalik/`. Aynı anda kaydedilen oran kıyası: [PIYASA.md](PIYASA.md). Pazar pazar kör test: [KOR_PAZAR.md](KOR_PAZAR.md).

**Maç önü veri kanıtı:** ESPN ilk 11 188 maç (mevki bilgisi kullanılabilir 147 maç); Premier League FPL durum bilgisi 9 maç. Ham gözlemler `mac_onu.jsonl` dosyalarında; tahmin başarısı sayımına dahil değil.

Pro Motoru maç öncesi 1X2 kaydı: 169. Sonuçlanan ortak maç: 168. Ortak maçlarda log-loss (Pro / Kapanış): 0.9793 / 0.9527.

**Pro ek lig deneyi:** 3 zaman damgalı kayıt (ARG: 1, USA: 2). Yalnız önceki skorlar; ana performansa ve seçimlere dahil değildir. Ham kayıt: `pro_golge.jsonl`.

[Günlük karneler](gunluk/) · [Haftalık karneler](haftalik/) · [Aylık karneler](aylik/) · [Motor ve oran paneli](PANEL.md)

Kayıtlı maç: 712, sonucu doğrulanan: 638, sonuç bekleyen ya da doğrulanamayan: 74. Seçim: 636.
LiveScore üzerinden doğrulanan sonuç: 358.
İki kaynak bağlantısıyla elle doğrulanan sonuç: 12.
İlk yarı skoru doğrulanan: 638/638 (İY, İY/MS ve yarı seçimleri yalnız bunlarda sonuçlanır).
Çalışma: 123; Nesine erişilemeyen: 0; ESPN günü okunamayan: 0.
Son sonuç turu (2026-12-15T21:55:36+00:00): 83 arandı, 11 eklendi; 76 bitmiş ESPN maçına eşleşmedi, 0 skor teyidi yok, 0 özet erişim hatası.

## Pazar bazında isabet ve kalibrasyon

İlk kayıtlar kullanılır. Yarı Motoru, Kapanış Motoru’nun skor dağılımını kullanır. Son iki sütun yalnızca her iki tarafta da fiyat veya tahmin bulunan aynı maçları karşılaştırır. Brier ve log-loss için düşük değer daha iyidir.

| Motor | Pazar | Maç | İsabet | Brier | Log-loss | Ortak maç | Ortak log-loss (motor / piyasa) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Kapanış | MS (1X2) | 638 | %54.5 ±3.9 | 0.564 | 0.950 | 638 | 0.950 / 0.944 |
| Kapanış | 1.5 Alt/Üst | 495 | %77.4 ±3.7 | 0.346 | 0.529 | - | - |
| Kapanış | 2.5 Alt/Üst | 495 | %59.2 ±4.3 | 0.473 | 0.665 | 406 | 0.664 / 0.668 |
| Kapanış | 3.5 Alt/Üst | 495 | %66.7 ±4.2 | 0.429 | 0.619 | - | - |
| Kapanış | KG | 495 | %54.1 ±4.4 | 0.495 | 0.688 | - | - |
| Kapanış | Ev 1.5 Üst | 495 | %66.1 ±4.2 | 0.433 | 0.624 | - | - |
| Kapanış | Dep 1.5 Üst | 495 | %67.9 ±4.1 | 0.421 | 0.610 | - | - |
| Yarı | İY (1X2) | 638 | %46.9 ±3.9 | 0.620 | 1.025 | - | - |
| Yarı | 2Y (1X2) | 427 | %49.4 ±4.7 | 0.604 | 1.005 | - | - |
| Yarı | İY/MS | 638 | %34.0 ±3.7 | 0.785 | 1.822 | - | - |
| Yarı | İY 1.5 Üst | 495 | %64.0 ±4.2 | 0.452 | 0.644 | - | - |
| Yarı | 2Y 1.5 Üst | 495 | %55.6 ±4.4 | 0.492 | 0.685 | - | - |
| Yarı | İki Yarıda KG | 495 | %94.1 ±2.1 | 0.110 | 0.222 | - | - |
| Yarı | 5.5 Alt/Üst | 412 | %93.4 ±2.4 | 0.119 | 0.228 | - | - |
| Yarı | 6.5 Alt/Üst | 412 | %98.5 ±1.2 | 0.029 | 0.075 | - | - |
| Yarı | İY skoru | 412 | %28.9 ±4.4 | 0.818 | 1.984 | - | - |
| Yarı | 2Y skoru | 412 | %21.8 ±4.0 | 0.867 | 2.253 | - | - |

### Kalibrasyon: MS (her seçim ayrı) (ortalama sapma %1.2)

| Band | n | Tahmin | Gerçekleşen |
| --- | ---: | ---: | ---: |
| %0-10 | 75 | %6.9 | %1.3 |
| %10-20 | 277 | %16.0 | %15.5 |
| %20-30 | 710 | %25.2 | %24.4 |
| %30-40 | 313 | %34.4 | %34.8 |
| %40-50 | 212 | %44.9 | %44.8 |
| %50-60 | 151 | %54.8 | %58.9 |
| %60-70 | 95 | %64.2 | %66.3 |
| %70-80 | 55 | %74.9 | %76.4 |
| %80-90 | 24 | %84.6 | %87.5 |
| %90-100 | 2 | %91.5 | %100.0 |

### Kalibrasyon: 2.5 Üst (ortalama sapma %3.1)

| Band | n | Tahmin | Gerçekleşen |
| --- | ---: | ---: | ---: |
| %20-30 | 2 | %29.3 | %0.0 |
| %30-40 | 22 | %36.6 | %36.4 |
| %40-50 | 114 | %46.2 | %41.2 |
| %50-60 | 212 | %54.5 | %52.4 |
| %60-70 | 110 | %64.4 | %67.3 |
| %70-80 | 31 | %73.8 | %71.0 |
| %80-90 | 4 | %81.5 | %75.0 |

### Kalibrasyon: KG Var (ortalama sapma %2.8)

| Band | n | Tahmin | Gerçekleşen |
| --- | ---: | ---: | ---: |
| %30-40 | 13 | %37.3 | %53.8 |
| %40-50 | 76 | %46.5 | %48.7 |
| %50-60 | 300 | %55.1 | %52.3 |
| %60-70 | 99 | %63.3 | %62.6 |
| %70-80 | 7 | %72.7 | %57.1 |

## Seçimler: CLV ve sanal kâr/zarar (sabit 1 birim)

CLV: alınan oran × kapanış adil olasılığı − 1 (pozitif = kapanıştan iyi fiyat alındı). Uzun vadede kârı en iyi öngören ölçü budur; kâr/zarar çok daha gürültülüdür.

| Tür | Seçim | Sonuçlanan | Tutan | Ort. oran | Kâr (birim) | ROI | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 3 | 3 | 1 | 2.34 | -0.95 | −%31.7 ±133.9 | −%29.50 (n 1) |
| Maç başına en güvenli tercih (Pas, oynanmaz) | 629 | 566 | 287 | 1.73 | -119.57 | −%21.1 ±6.9 | −%18.27 ±0.52 (n 547) |
| Motor değerli seçimi (≥ %3 avantaj) | 3 | 3 | 1 | 2.34 | -0.95 | −%31.7 ±133.9 | −%29.50 (n 1) |
| Anlık Nesine gecikme uyarısı (taze borsa fiyatına göre ≥ %4) | 1 | 0 | 0 | - | +0.00 | - | - (n 0) |

### 1,80 dahil, 5,00 hariç seçimler

Aynı seçim farklı türlerde yer alabilir. Satırlar toplanmaz. İsabet ve ROI yalnız sonuçlanan seçimleri, CLV ise sonraki fiyatı bulunan seçimleri kapsar. Az sayıda seçimden kalıcı avantaj çıkarılamaz.

| Tür | Sonuçlanan | İsabet | ROI | CLV sayısı | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 3 | %33.3 | −%31.7 | 1 | −%29.50 |
| Maç başına en güvenli tercih (Pas, oynanmaz) | 82 | %23.2 | −%42.3 | 93 | −%20.45 |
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
