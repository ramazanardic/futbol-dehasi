# İleriye dönük kayıt: tüm dönem

Maçlar başlamadan önce kaydedilen tahminlerin gerçek sonuçlarla karşılaştırması. Kaynak: `data/ileri_kayit/`, üreten: `scripts/ileri_kayit.py` (`ileri-kayit` iş akışı). Haftalık dosyalar: `haftalik/`. Aynı anda kaydedilen oran kıyası: [PIYASA.md](PIYASA.md). Pazar pazar kör test: [KOR_PAZAR.md](KOR_PAZAR.md).

**Maç önü veri kanıtı:** ESPN ilk 11 187 maç (mevki bilgisi kullanılabilir 146 maç); Premier League FPL durum bilgisi 9 maç. Ham gözlemler `mac_onu.jsonl` dosyalarında; tahmin başarısı sayımına dahil değil.

Pro Motoru maç öncesi 1X2 kaydı: 162. Sonuçlanan ortak maç: 158. Ortak maçlarda log-loss (Pro / Kapanış): 0.9821 / 0.9518.

**Pro ek lig deneyi:** 3 zaman damgalı kayıt (ARG: 1, USA: 2). Yalnız önceki skorlar; ana performansa ve seçimlere dahil değildir. Ham kayıt: `pro_golge.jsonl`.

[Günlük karneler](gunluk/) · [Haftalık karneler](haftalik/) · [Aylık karneler](aylik/) · [Motor ve oran paneli](PANEL.md)

Kayıtlı maç: 659, sonucu doğrulanan: 611, sonuç bekleyen ya da doğrulanamayan: 48. Seçim: 584.
LiveScore üzerinden doğrulanan sonuç: 351.
İki kaynak bağlantısıyla elle doğrulanan sonuç: 12.
İlk yarı skoru doğrulanan: 611/611 (İY, İY/MS ve yarı seçimleri yalnız bunlarda sonuçlanır).
Çalışma: 95; Nesine erişilemeyen: 0; ESPN günü okunamayan: 0.
Son sonuç turu (2026-12-14T21:53:51+00:00): 51 arandı, 5 eklendi; 48 bitmiş ESPN maçına eşleşmedi, 0 skor teyidi yok, 0 özet erişim hatası.

## Pazar bazında isabet ve kalibrasyon

İlk kayıtlar kullanılır. Yarı Motoru, Kapanış Motoru’nun skor dağılımını kullanır. Son iki sütun yalnızca her iki tarafta da fiyat veya tahmin bulunan aynı maçları karşılaştırır. Brier ve log-loss için düşük değer daha iyidir.

| Motor | Pazar | Maç | İsabet | Brier | Log-loss | Ortak maç | Ortak log-loss (motor / piyasa) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Kapanış | MS (1X2) | 611 | %55.3 ±3.9 | 0.562 | 0.947 | 611 | 0.947 / 0.942 |
| Kapanış | 1.5 Alt/Üst | 469 | %77.4 ±3.8 | 0.346 | 0.529 | - | - |
| Kapanış | 2.5 Alt/Üst | 469 | %58.4 ±4.5 | 0.477 | 0.670 | 380 | 0.670 / 0.675 |
| Kapanış | 3.5 Alt/Üst | 469 | %66.5 ±4.3 | 0.432 | 0.623 | - | - |
| Kapanış | KG | 469 | %53.9 ±4.5 | 0.495 | 0.688 | - | - |
| Kapanış | Ev 1.5 Üst | 469 | %65.2 ±4.3 | 0.435 | 0.625 | - | - |
| Kapanış | Dep 1.5 Üst | 469 | %67.4 ±4.2 | 0.421 | 0.610 | - | - |
| Yarı | İY (1X2) | 611 | %46.5 ±4.0 | 0.622 | 1.026 | - | - |
| Yarı | 2Y (1X2) | 400 | %49.8 ±4.9 | 0.601 | 0.999 | - | - |
| Yarı | İY/MS | 611 | %34.5 ±3.8 | 0.784 | 1.818 | - | - |
| Yarı | İY 1.5 Üst | 469 | %63.8 ±4.4 | 0.454 | 0.647 | - | - |
| Yarı | 2Y 1.5 Üst | 469 | %55.0 ±4.5 | 0.493 | 0.686 | - | - |
| Yarı | İki Yarıda KG | 469 | %93.8 ±2.2 | 0.116 | 0.231 | - | - |
| Yarı | 5.5 Alt/Üst | 386 | %93.3 ±2.5 | 0.122 | 0.233 | - | - |
| Yarı | 6.5 Alt/Üst | 386 | %98.7 ±1.1 | 0.026 | 0.071 | - | - |
| Yarı | İY skoru | 386 | %28.5 ±4.5 | 0.819 | 1.987 | - | - |
| Yarı | 2Y skoru | 386 | %21.8 ±4.1 | 0.867 | 2.253 | - | - |

### Kalibrasyon: MS (her seçim ayrı) (ortalama sapma %1.6)

| Band | n | Tahmin | Gerçekleşen |
| --- | ---: | ---: | ---: |
| %0-10 | 68 | %7.0 | %1.5 |
| %10-20 | 265 | %16.1 | %15.5 |
| %20-30 | 687 | %25.2 | %24.2 |
| %30-40 | 298 | %34.4 | %33.9 |
| %40-50 | 202 | %44.9 | %46.5 |
| %50-60 | 148 | %54.8 | %58.8 |
| %60-70 | 91 | %64.1 | %68.1 |
| %70-80 | 51 | %75.0 | %74.5 |
| %80-90 | 21 | %84.3 | %90.5 |
| %90-100 | 2 | %91.5 | %100.0 |

### Kalibrasyon: 2.5 Üst (ortalama sapma %2.8)

| Band | n | Tahmin | Gerçekleşen |
| --- | ---: | ---: | ---: |
| %20-30 | 1 | %28.7 | %0.0 |
| %30-40 | 18 | %36.5 | %38.9 |
| %40-50 | 108 | %46.4 | %42.6 |
| %50-60 | 207 | %54.5 | %52.7 |
| %60-70 | 103 | %64.5 | %67.0 |
| %70-80 | 29 | %73.8 | %69.0 |
| %80-90 | 3 | %81.0 | %66.7 |

### Kalibrasyon: KG Var (ortalama sapma %3.0)

| Band | n | Tahmin | Gerçekleşen |
| --- | ---: | ---: | ---: |
| %30-40 | 11 | %37.1 | %45.5 |
| %40-50 | 68 | %46.8 | %50.0 |
| %50-60 | 288 | %55.1 | %51.7 |
| %60-70 | 95 | %63.3 | %63.2 |
| %70-80 | 7 | %72.7 | %57.1 |

## Seçimler: CLV ve sanal kâr/zarar (sabit 1 birim)

CLV: alınan oran × kapanış adil olasılığı − 1 (pozitif = kapanıştan iyi fiyat alındı). Uzun vadede kârı en iyi öngören ölçü budur; kâr/zarar çok daha gürültülüdür.

| Tür | Seçim | Sonuçlanan | Tutan | Ort. oran | Kâr (birim) | ROI | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 3 | 3 | 1 | 2.34 | -0.95 | −%31.7 ±133.9 | −%29.50 (n 1) |
| Maç başına en güvenli tercih (Pas, oynanmaz) | 577 | 536 | 273 | 1.73 | -109.43 | −%20.4 ±7.1 | −%18.19 ±0.50 (n 500) |
| Motor değerli seçimi (≥ %3 avantaj) | 3 | 3 | 1 | 2.34 | -0.95 | −%31.7 ±133.9 | −%29.50 (n 1) |
| Anlık Nesine gecikme uyarısı (taze borsa fiyatına göre ≥ %4) | 1 | 0 | 0 | - | +0.00 | - | - (n 0) |

### 1,80 dahil, 5,00 hariç seçimler

Aynı seçim farklı türlerde yer alabilir. Satırlar toplanmaz. İsabet ve ROI yalnız sonuçlanan seçimleri, CLV ise sonraki fiyatı bulunan seçimleri kapsar. Az sayıda seçimden kalıcı avantaj çıkarılamaz.

| Tür | Sonuçlanan | İsabet | ROI | CLV sayısı | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 3 | %33.3 | −%31.7 | 1 | −%29.50 |
| Maç başına en güvenli tercih (Pas, oynanmaz) | 77 | %24.7 | −%38.6 | 79 | −%19.94 |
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
