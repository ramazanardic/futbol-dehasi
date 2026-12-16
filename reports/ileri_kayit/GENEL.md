# İleriye dönük kayıt: tüm dönem

Maçlar başlamadan önce kaydedilen tahminlerin gerçek sonuçlarla karşılaştırması. Kaynak: `data/ileri_kayit/`, üreten: `scripts/ileri_kayit.py` (`ileri-kayit` iş akışı). Haftalık dosyalar: `haftalik/`. Aynı anda kaydedilen oran kıyası: [PIYASA.md](PIYASA.md). Pazar pazar kör test: [KOR_PAZAR.md](KOR_PAZAR.md).

**Maç önü veri kanıtı:** ESPN ilk 11 188 maç (mevki bilgisi kullanılabilir 147 maç); Premier League FPL durum bilgisi 9 maç. Ham gözlemler `mac_onu.jsonl` dosyalarında; tahmin başarısı sayımına dahil değil.

Pro Motoru maç öncesi 1X2 kaydı: 170. Sonuçlanan ortak maç: 168. Ortak maçlarda log-loss (Pro / Kapanış): 0.9793 / 0.9527.

**Pro ek lig deneyi:** 3 zaman damgalı kayıt (ARG: 1, USA: 2). Yalnız önceki skorlar; ana performansa ve seçimlere dahil değildir. Ham kayıt: `pro_golge.jsonl`.

[Günlük karneler](gunluk/) · [Haftalık karneler](haftalik/) · [Aylık karneler](aylik/) · [Motor ve oran paneli](PANEL.md)

Kayıtlı maç: 760, sonucu doğrulanan: 643, sonuç bekleyen ya da doğrulanamayan: 117. Seçim: 678.
LiveScore üzerinden doğrulanan sonuç: 360.
İki kaynak bağlantısıyla elle doğrulanan sonuç: 12.
İlk yarı skoru doğrulanan: 643/643 (İY, İY/MS ve yarı seçimleri yalnız bunlarda sonuçlanır).
Çalışma: 139; Nesine erişilemeyen: 0; ESPN günü okunamayan: 0.
Son sonuç turu (2026-12-16T10:42:24+00:00): 70 arandı, 1 eklendi; 70 bitmiş ESPN maçına eşleşmedi, 0 skor teyidi yok, 0 özet erişim hatası.

## Pazar bazında isabet ve kalibrasyon

İlk kayıtlar kullanılır. Yarı Motoru, Kapanış Motoru’nun skor dağılımını kullanır. Son iki sütun yalnızca her iki tarafta da fiyat veya tahmin bulunan aynı maçları karşılaştırır. Brier ve log-loss için düşük değer daha iyidir.

| Motor | Pazar | Maç | İsabet | Brier | Log-loss | Ortak maç | Ortak log-loss (motor / piyasa) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Kapanış | MS (1X2) | 643 | %54.4 ±3.8 | 0.565 | 0.951 | 629 | 0.950 / 0.945 |
| Kapanış | 1.5 Alt/Üst | 500 | %77.2 ±3.7 | 0.347 | 0.530 | - | - |
| Kapanış | 2.5 Alt/Üst | 500 | %58.8 ±4.3 | 0.474 | 0.666 | 411 | 0.666 / 0.670 |
| Kapanış | 3.5 Alt/Üst | 500 | %67.0 ±4.1 | 0.427 | 0.617 | - | - |
| Kapanış | KG | 500 | %54.6 ±4.4 | 0.494 | 0.688 | - | - |
| Kapanış | Ev 1.5 Üst | 500 | %66.0 ±4.2 | 0.433 | 0.624 | - | - |
| Kapanış | Dep 1.5 Üst | 500 | %67.8 ±4.1 | 0.420 | 0.609 | - | - |
| Yarı | İY (1X2) | 643 | %47.0 ±3.9 | 0.620 | 1.024 | - | - |
| Yarı | 2Y (1X2) | 432 | %49.3 ±4.7 | 0.607 | 1.009 | - | - |
| Yarı | İY/MS | 643 | %33.9 ±3.7 | 0.787 | 1.827 | - | - |
| Yarı | İY 1.5 Üst | 500 | %64.4 ±4.2 | 0.450 | 0.642 | - | - |
| Yarı | 2Y 1.5 Üst | 500 | %55.6 ±4.4 | 0.492 | 0.685 | - | - |
| Yarı | İki Yarıda KG | 500 | %94.2 ±2.0 | 0.109 | 0.220 | - | - |
| Yarı | 5.5 Alt/Üst | 417 | %93.5 ±2.4 | 0.118 | 0.226 | - | - |
| Yarı | 6.5 Alt/Üst | 417 | %98.6 ±1.1 | 0.029 | 0.075 | - | - |
| Yarı | İY skoru | 417 | %28.8 ±4.3 | 0.816 | 1.977 | - | - |
| Yarı | 2Y skoru | 417 | %22.1 ±4.0 | 0.866 | 2.249 | - | - |

### Kalibrasyon: MS (her seçim ayrı) (ortalama sapma %1.0)

| Band | n | Tahmin | Gerçekleşen |
| --- | ---: | ---: | ---: |
| %0-10 | 76 | %6.9 | %1.3 |
| %10-20 | 282 | %16.0 | %15.6 |
| %20-30 | 713 | %25.2 | %24.5 |
| %30-40 | 314 | %34.3 | %34.7 |
| %40-50 | 213 | %44.9 | %45.1 |
| %50-60 | 152 | %54.8 | %58.6 |
| %60-70 | 96 | %64.1 | %65.6 |
| %70-80 | 57 | %74.8 | %75.4 |
| %80-90 | 24 | %84.6 | %87.5 |
| %90-100 | 2 | %91.5 | %100.0 |

### Kalibrasyon: 2.5 Üst (ortalama sapma %3.1)

| Band | n | Tahmin | Gerçekleşen |
| --- | ---: | ---: | ---: |
| %20-30 | 2 | %29.3 | %0.0 |
| %30-40 | 23 | %36.7 | %34.8 |
| %40-50 | 114 | %46.2 | %41.2 |
| %50-60 | 214 | %54.5 | %51.9 |
| %60-70 | 112 | %64.4 | %66.1 |
| %70-80 | 31 | %73.8 | %71.0 |
| %80-90 | 4 | %81.5 | %75.0 |

### Kalibrasyon: KG Var (ortalama sapma %2.3)

| Band | n | Tahmin | Gerçekleşen |
| --- | ---: | ---: | ---: |
| %30-40 | 13 | %37.3 | %53.8 |
| %40-50 | 78 | %46.5 | %47.4 |
| %50-60 | 303 | %55.1 | %52.8 |
| %60-70 | 99 | %63.3 | %62.6 |
| %70-80 | 7 | %72.7 | %57.1 |

## Seçimler: CLV ve sanal kâr/zarar (sabit 1 birim)

CLV: alınan oran × kapanış adil olasılığı − 1 (pozitif = kapanıştan iyi fiyat alındı). Uzun vadede kârı en iyi öngören ölçü budur; kâr/zarar çok daha gürültülüdür.

| Tür | Seçim | Sonuçlanan | Tutan | Ort. oran | Kâr (birim) | ROI | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 3 | 3 | 1 | 2.34 | -0.95 | −%31.7 ±133.9 | −%29.50 (n 1) |
| Maç başına en güvenli tercih (Pas, oynanmaz) | 671 | 573 | 289 | 1.73 | -120.88 | −%21.1 ±7.0 | −%18.35 ±0.50 (n 580) |
| Motor değerli seçimi (≥ %3 avantaj) | 3 | 3 | 1 | 2.34 | -0.95 | −%31.7 ±133.9 | −%29.50 (n 1) |
| Anlık Nesine gecikme uyarısı (taze borsa fiyatına göre ≥ %4) | 1 | 0 | 0 | - | +0.00 | - | - (n 0) |

### 1,80 dahil, 5,00 hariç seçimler

Aynı seçim farklı türlerde yer alabilir. Satırlar toplanmaz. İsabet ve ROI yalnız sonuçlanan seçimleri, CLV ise sonraki fiyatı bulunan seçimleri kapsar. Az sayıda seçimden kalıcı avantaj çıkarılamaz.

| Tür | Sonuçlanan | İsabet | ROI | CLV sayısı | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 3 | %33.3 | −%31.7 | 1 | −%29.50 |
| Maç başına en güvenli tercih (Pas, oynanmaz) | 84 | %23.8 | −%38.5 | 100 | −%20.50 |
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
