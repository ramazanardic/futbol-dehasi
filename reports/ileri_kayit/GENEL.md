# İleriye dönük kayıt: tüm dönem

Maçlar başlamadan önce kaydedilen tahminlerin gerçek sonuçlarla karşılaştırması. Kaynak: `data/ileri_kayit/`, üreten: `scripts/ileri_kayit.py` (`ileri-kayit` iş akışı). Haftalık dosyalar: `haftalik/`. Aynı anda kaydedilen oran kıyası: [PIYASA.md](PIYASA.md). Pazar pazar kör test: [KOR_PAZAR.md](KOR_PAZAR.md).

**Maç önü veri kanıtı:** ESPN ilk 11 188 maç (mevki bilgisi kullanılabilir 147 maç); Premier League FPL durum bilgisi 9 maç. Ham gözlemler `mac_onu.jsonl` dosyalarında; tahmin başarısı sayımına dahil değil.

Pro Motoru maç öncesi 1X2 kaydı: 170. Aynı karar penceresinde sonuçlanan ortak maç: 66. Ortak maçlarda log-loss (Pro / Kapanış): 0.9119 / 0.9233.

**Pro ek lig deneyi:** 3 zaman damgalı kayıt (ARG: 1, USA: 2). Yalnız önceki skorlar; ana performansa ve seçimlere dahil değildir. Ham kayıt: `pro_golge.jsonl`.

[Günlük karneler](gunluk/) · [Haftalık karneler](haftalik/) · [Aylık karneler](aylik/) · [Motor ve oran paneli](PANEL.md)

Kayıtlı maç: 768, sonucu doğrulanan: 647, sonuç bekleyen ya da doğrulanamayan: 121. Seçim: 686.
LiveScore üzerinden doğrulanan sonuç: 361.
İki kaynak bağlantısıyla elle doğrulanan sonuç: 12.
İlk yarı skoru doğrulanan: 647/647 (İY, İY/MS ve yarı seçimleri yalnız bunlarda sonuçlanır).
Çalışma: 145; Nesine erişilemeyen: 0; ESPN günü okunamayan: 0.
Son sonuç turu (2026-12-16T14:57:57+00:00): 79 arandı, 0 eklendi; 79 bitmiş ESPN maçına eşleşmedi, 0 skor teyidi yok, 0 özet erişim hatası.

## Pazar bazında isabet ve kalibrasyon

İlk kayıtlar kullanılır. Yarı Motoru, Kapanış Motoru’nun skor dağılımını kullanır. Son iki sütun yalnızca her iki tarafta da fiyat veya tahmin bulunan aynı maçları karşılaştırır. Brier ve log-loss için düşük değer daha iyidir.

| Motor | Pazar | Maç | İsabet | Brier | Log-loss | Ortak maç | Ortak log-loss (motor / piyasa) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Kapanış | MS (1X2) | 647 | %54.6 ±3.8 | 0.564 | 0.950 | 633 | 0.948 / 0.944 |
| Kapanış | 1.5 Alt/Üst | 504 | %76.8 ±3.7 | 0.352 | 0.535 | - | - |
| Kapanış | 2.5 Alt/Üst | 504 | %58.5 ±4.3 | 0.475 | 0.668 | 415 | 0.668 / 0.671 |
| Kapanış | 3.5 Alt/Üst | 504 | %67.3 ±4.1 | 0.425 | 0.615 | - | - |
| Kapanış | KG | 504 | %54.4 ±4.3 | 0.495 | 0.688 | - | - |
| Kapanış | Ev 1.5 Üst | 504 | %66.1 ±4.1 | 0.433 | 0.623 | - | - |
| Kapanış | Dep 1.5 Üst | 504 | %67.9 ±4.1 | 0.419 | 0.607 | - | - |
| Yarı | İY (1X2) | 647 | %47.3 ±3.8 | 0.619 | 1.022 | - | - |
| Yarı | 2Y (1X2) | 436 | %48.9 ±4.7 | 0.609 | 1.011 | - | - |
| Yarı | İY/MS | 647 | %34.0 ±3.7 | 0.785 | 1.824 | - | - |
| Yarı | İY 1.5 Üst | 504 | %64.5 ±4.2 | 0.449 | 0.641 | - | - |
| Yarı | 2Y 1.5 Üst | 504 | %55.6 ±4.3 | 0.492 | 0.685 | - | - |
| Yarı | İki Yarıda KG | 504 | %94.2 ±2.0 | 0.108 | 0.219 | - | - |
| Yarı | 5.5 Alt/Üst | 421 | %93.6 ±2.3 | 0.117 | 0.224 | - | - |
| Yarı | 6.5 Alt/Üst | 421 | %98.6 ±1.1 | 0.028 | 0.074 | - | - |
| Yarı | İY skoru | 421 | %29.2 ±4.3 | 0.815 | 1.971 | - | - |
| Yarı | 2Y skoru | 421 | %21.9 ±3.9 | 0.866 | 2.245 | - | - |

### Kalibrasyon: MS (her seçim ayrı) (ortalama sapma %1.1)

| Band | n | Tahmin | Gerçekleşen |
| --- | ---: | ---: | ---: |
| %0-10 | 77 | %6.9 | %1.3 |
| %10-20 | 284 | %16.0 | %15.5 |
| %20-30 | 717 | %25.2 | %24.5 |
| %30-40 | 316 | %34.4 | %34.8 |
| %40-50 | 214 | %44.9 | %44.9 |
| %50-60 | 152 | %54.8 | %58.6 |
| %60-70 | 97 | %64.2 | %66.0 |
| %70-80 | 57 | %74.8 | %75.4 |
| %80-90 | 25 | %84.6 | %88.0 |
| %90-100 | 2 | %91.5 | %100.0 |

### Kalibrasyon: 2.5 Üst (ortalama sapma %3.3)

| Band | n | Tahmin | Gerçekleşen |
| --- | ---: | ---: | ---: |
| %20-30 | 2 | %29.3 | %0.0 |
| %30-40 | 23 | %36.7 | %34.8 |
| %40-50 | 115 | %46.2 | %40.9 |
| %50-60 | 216 | %54.5 | %51.4 |
| %60-70 | 113 | %64.4 | %65.5 |
| %70-80 | 31 | %73.8 | %71.0 |
| %80-90 | 4 | %81.5 | %75.0 |

### Kalibrasyon: KG Var (ortalama sapma %2.5)

| Band | n | Tahmin | Gerçekleşen |
| --- | ---: | ---: | ---: |
| %30-40 | 13 | %37.3 | %53.8 |
| %40-50 | 79 | %46.4 | %46.8 |
| %50-60 | 305 | %55.1 | %52.5 |
| %60-70 | 100 | %63.3 | %62.0 |
| %70-80 | 7 | %72.7 | %57.1 |

## Seçimler: CLV ve sanal kâr/zarar (sabit 1 birim)

CLV: alınan oran × kapanış adil olasılığı − 1 (pozitif = kapanıştan iyi fiyat alındı). Uzun vadede kârı en iyi öngören ölçü budur; kâr/zarar çok daha gürültülüdür.

| Tür | Seçim | Sonuçlanan | Tutan | Ort. oran | Kâr (birim) | ROI | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 3 | 3 | 1 | 2.34 | -0.95 | −%31.7 ±133.9 | −%29.50 (n 1) |
| Maç başına en güvenli tercih (Pas, oynanmaz) | 679 | 577 | 290 | 1.73 | -123.33 | −%21.4 ±6.9 | −%18.35 ±0.49 (n 596) |
| Motor değerli seçimi (≥ %3 avantaj) | 3 | 3 | 1 | 2.34 | -0.95 | −%31.7 ±133.9 | −%29.50 (n 1) |
| Anlık Nesine gecikme uyarısı (taze borsa fiyatına göre ≥ %4) | 1 | 0 | 0 | - | +0.00 | - | - (n 0) |

### 1,80 dahil, 5,00 hariç seçimler

Aynı seçim farklı türlerde yer alabilir. Satırlar toplanmaz. İsabet ve ROI yalnız sonuçlanan seçimleri, CLV ise sonraki fiyatı bulunan seçimleri kapsar. Az sayıda seçimden kalıcı avantaj çıkarılamaz.

| Tür | Sonuçlanan | İsabet | ROI | CLV sayısı | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 3 | %33.3 | −%31.7 | 1 | −%29.50 |
| Maç başına en güvenli tercih (Pas, oynanmaz) | 84 | %23.8 | −%38.5 | 102 | −%20.69 |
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
