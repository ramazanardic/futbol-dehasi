# İleriye dönük kayıt: tüm dönem

Maçlar başlamadan önce kaydedilen tahminlerin gerçek sonuçlarla karşılaştırması. Kaynak: `data/ileri_kayit/`, üreten: `scripts/ileri_kayit.py` (`ileri-kayit` iş akışı). Haftalık dosyalar: `haftalik/`. Aynı anda kaydedilen oran kıyası: [PIYASA.md](PIYASA.md). Pazar pazar kör test: [KOR_PAZAR.md](KOR_PAZAR.md).

**Maç önü veri kanıtı:** ESPN ilk 11 189 maç (mevki bilgisi kullanılabilir 148 maç); Premier League FPL durum bilgisi 9 maç. Ham gözlemler `mac_onu.jsonl` dosyalarında; tahmin başarısı sayımına dahil değil.

Pro Motoru maç öncesi 1X2 kaydı: 170. Aynı karar penceresinde sonuçlanan ortak maç: 67. Ortak maçlarda log-loss (Pro / Kapanış): 0.9068 / 0.9157.

**Pro ek lig deneyi:** 3 zaman damgalı kayıt (ARG: 1, USA: 2). Yalnız önceki skorlar; ana performansa ve seçimlere dahil değildir. Ham kayıt: `pro_golge.jsonl`.

[Günlük karneler](gunluk/) · [Haftalık karneler](haftalik/) · [Aylık karneler](aylik/) · [Motor ve oran paneli](PANEL.md)

Kayıtlı maç: 770, sonucu doğrulanan: 657, sonuç bekleyen ya da doğrulanamayan: 113. Seçim: 690.
LiveScore üzerinden doğrulanan sonuç: 362.
İki kaynak bağlantısıyla elle doğrulanan sonuç: 12.
İlk yarı skoru doğrulanan: 657/657 (İY, İY/MS ve yarı seçimleri yalnız bunlarda sonuçlanır).
Çalışma: 149; Nesine erişilemeyen: 0; ESPN günü okunamayan: 0.
Son sonuç turu (2026-12-16T18:57:59+00:00): 86 arandı, 1 eklendi; 85 bitmiş ESPN maçına eşleşmedi, 0 skor teyidi yok, 0 özet erişim hatası.

## Pazar bazında isabet ve kalibrasyon

İlk kayıtlar kullanılır. Yarı Motoru, Kapanış Motoru’nun skor dağılımını kullanır. Son iki sütun yalnızca her iki tarafta da fiyat veya tahmin bulunan aynı maçları karşılaştırır. Brier ve log-loss için düşük değer daha iyidir.

| Motor | Pazar | Maç | İsabet | Brier | Log-loss | Ortak maç | Ortak log-loss (motor / piyasa) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Kapanış | MS (1X2) | 657 | %54.5 ±3.8 | 0.564 | 0.949 | 643 | 0.947 / 0.943 |
| Kapanış | 1.5 Alt/Üst | 514 | %76.5 ±3.7 | 0.354 | 0.538 | - | - |
| Kapanış | 2.5 Alt/Üst | 514 | %58.8 ±4.3 | 0.476 | 0.669 | 425 | 0.669 / 0.673 |
| Kapanış | 3.5 Alt/Üst | 514 | %67.1 ±4.1 | 0.426 | 0.616 | - | - |
| Kapanış | KG | 514 | %54.5 ±4.3 | 0.494 | 0.687 | - | - |
| Kapanış | Ev 1.5 Üst | 514 | %66.5 ±4.1 | 0.431 | 0.621 | - | - |
| Kapanış | Dep 1.5 Üst | 514 | %67.7 ±4.0 | 0.419 | 0.608 | - | - |
| Yarı | İY (1X2) | 657 | %47.2 ±3.8 | 0.618 | 1.021 | - | - |
| Yarı | 2Y (1X2) | 446 | %49.1 ±4.6 | 0.607 | 1.009 | - | - |
| Yarı | İY/MS | 657 | %33.8 ±3.6 | 0.786 | 1.828 | - | - |
| Yarı | İY 1.5 Üst | 514 | %64.8 ±4.1 | 0.446 | 0.638 | - | - |
| Yarı | 2Y 1.5 Üst | 514 | %55.4 ±4.3 | 0.492 | 0.685 | - | - |
| Yarı | İki Yarıda KG | 514 | %94.2 ±2.0 | 0.110 | 0.221 | - | - |
| Yarı | 5.5 Alt/Üst | 431 | %93.3 ±2.4 | 0.122 | 0.231 | - | - |
| Yarı | 6.5 Alt/Üst | 431 | %98.6 ±1.1 | 0.028 | 0.073 | - | - |
| Yarı | İY skoru | 431 | %29.7 ±4.3 | 0.813 | 1.962 | - | - |
| Yarı | 2Y skoru | 431 | %22.0 ±3.9 | 0.866 | 2.251 | - | - |

### Kalibrasyon: MS (her seçim ayrı) (ortalama sapma %1.0)

| Band | n | Tahmin | Gerçekleşen |
| --- | ---: | ---: | ---: |
| %0-10 | 80 | %6.9 | %1.2 |
| %10-20 | 287 | %16.0 | %15.3 |
| %20-30 | 725 | %25.2 | %24.7 |
| %30-40 | 327 | %34.4 | %34.6 |
| %40-50 | 215 | %44.9 | %45.1 |
| %50-60 | 152 | %54.8 | %58.6 |
| %60-70 | 99 | %64.2 | %65.7 |
| %70-80 | 58 | %74.9 | %75.9 |
| %80-90 | 26 | %84.7 | %88.5 |
| %90-100 | 2 | %91.5 | %100.0 |

### Kalibrasyon: 2.5 Üst (ortalama sapma %3.4)

| Band | n | Tahmin | Gerçekleşen |
| --- | ---: | ---: | ---: |
| %20-30 | 2 | %29.3 | %0.0 |
| %30-40 | 25 | %36.4 | %36.0 |
| %40-50 | 117 | %46.3 | %40.2 |
| %50-60 | 220 | %54.6 | %51.8 |
| %60-70 | 114 | %64.4 | %65.8 |
| %70-80 | 32 | %73.8 | %68.8 |
| %80-90 | 4 | %81.5 | %75.0 |

### Kalibrasyon: KG Var (ortalama sapma %2.6)

| Band | n | Tahmin | Gerçekleşen |
| --- | ---: | ---: | ---: |
| %30-40 | 13 | %37.3 | %53.8 |
| %40-50 | 83 | %46.3 | %45.8 |
| %50-60 | 309 | %55.1 | %52.4 |
| %60-70 | 102 | %63.2 | %61.8 |
| %70-80 | 7 | %72.7 | %57.1 |

## Seçimler: CLV ve sanal kâr/zarar (sabit 1 birim)

CLV: alınan oran × kapanış adil olasılığı − 1 (pozitif = kapanıştan iyi fiyat alındı). Uzun vadede kârı en iyi öngören ölçü budur; kâr/zarar çok daha gürültülüdür.

| Tür | Seçim | Sonuçlanan | Tutan | Ort. oran | Kâr (birim) | ROI | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 3 | 3 | 1 | 2.34 | -0.95 | −%31.7 ±133.9 | −%29.50 (n 1) |
| Maç başına en güvenli tercih (Pas, oynanmaz) | 683 | 589 | 297 | 1.73 | -123.72 | −%21.0 ±6.9 | −%18.39 ±0.51 (n 597) |
| Motor değerli seçimi (≥ %3 avantaj) | 3 | 3 | 1 | 2.34 | -0.95 | −%31.7 ±133.9 | −%29.50 (n 1) |
| Anlık Nesine gecikme uyarısı (taze borsa fiyatına göre ≥ %4) | 1 | 0 | 0 | - | +0.00 | - | - (n 0) |

### 1,80 dahil, 5,00 hariç seçimler

Aynı seçim farklı türlerde yer alabilir. Satırlar toplanmaz. İsabet ve ROI yalnız sonuçlanan seçimleri, CLV ise sonraki fiyatı bulunan seçimleri kapsar. Az sayıda seçimden kalıcı avantaj çıkarılamaz.

| Tür | Sonuçlanan | İsabet | ROI | CLV sayısı | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 3 | %33.3 | −%31.7 | 1 | −%29.50 |
| Maç başına en güvenli tercih (Pas, oynanmaz) | 89 | %23.6 | −%38.6 | 102 | −%21.00 |
| Motor değerli seçimi (≥ %3 avantaj) | 3 | %33.3 | −%31.7 | 1 | −%29.50 |
| Anlık Nesine gecikme uyarısı (taze borsa fiyatına göre ≥ %4) | 0 | - | - | 0 | - |

> Sonuçlanan seçim 200'den az olan türlerde ROI tamamen şansa açık; ± aralığı sıfırı içeriyorsa kâr da zarar da kanıt değildir.

## İlk 11 güncellemesi

Geç veya zamanı doğrulanamayan 18 maç ölçüm dışında. Maç öncesi ilk 11 kaydı olan maç: 206; eksik etkisi uygulanan (fiyat ilk 11'den önce alınmış ve düzenli oyuncu eksiği var): 6. Fark: güncel tahminin log-loss'u − ilk tahminin (negatif = güncelleme iyileştirdi). Üreten: `scripts/ilk11_guncelle.py`.

| Pazar | Maç | Log-loss farkı |
| --- | ---: | ---: |
| MS (1X2) | 6 | +0.0017 ±0.0198 |
| 2.5 Alt/Üst | 2 | +0.0012 ±0.0095 |
| KG | 2 | -0.0030 ±0.0001 |
| İY (1X2) | 6 | -0.0038 ±0.0115 |
