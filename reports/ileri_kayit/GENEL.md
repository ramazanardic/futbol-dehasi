# İleriye dönük kayıt: tüm dönem

Maçlar başlamadan önce kaydedilen tahminlerin gerçek sonuçlarla karşılaştırması. Kaynak: `data/ileri_kayit/`, üreten: `scripts/ileri_kayit.py` (`ileri-kayit` iş akışı). Haftalık dosyalar: `haftalik/`. Aynı anda kaydedilen oran kıyası: [PIYASA.md](PIYASA.md). Pazar pazar kör test: [KOR_PAZAR.md](KOR_PAZAR.md).

**Maç önü veri kanıtı:** ESPN ilk 11 187 maç (mevki bilgisi kullanılabilir 146 maç); Premier League FPL durum bilgisi 9 maç. Ham gözlemler `mac_onu.jsonl` dosyalarında; tahmin başarısı sayımına dahil değil.

Pro Motoru maç öncesi 1X2 kaydı: 158. Sonuçlanan ortak maç: 146. Ortak maçlarda log-loss (Pro / Kapanış): 0.9740 / 0.9443.

**Pro ek lig deneyi:** 3 zaman damgalı kayıt (ARG: 1, USA: 2). Yalnız önceki skorlar; ana performansa ve seçimlere dahil değildir. Ham kayıt: `pro_golge.jsonl`.

[Günlük karneler](gunluk/) · [Haftalık karneler](haftalik/) · [Aylık karneler](aylik/) · [Motor ve oran paneli](PANEL.md)

Kayıtlı maç: 658, sonucu doğrulanan: 404, sonuç bekleyen ya da doğrulanamayan: 254. Seçim: 563.
LiveScore üzerinden doğrulanan sonuç: 165.
İlk yarı skoru doğrulanan: 404/404 (İY, İY/MS ve yarı seçimleri yalnız bunlarda sonuçlanır).
Çalışma: 83; Nesine erişilemeyen: 0; ESPN günü okunamayan: 0.
Son sonuç turu (2026-12-14T11:22:55+00:00): 197 arandı, 2 eklendi; 197 bitmiş ESPN maçına eşleşmedi, 0 skor teyidi yok, 0 özet erişim hatası.

## Pazar bazında isabet ve kalibrasyon

İlk kayıtlar kullanılır. Yarı Motoru, Kapanış Motoru’nun skor dağılımını kullanır. Son iki sütun yalnızca her iki tarafta da fiyat veya tahmin bulunan aynı maçları karşılaştırır. Brier ve log-loss için düşük değer daha iyidir.

| Motor | Pazar | Maç | İsabet | Brier | Log-loss | Ortak maç | Ortak log-loss (motor / piyasa) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Kapanış | MS (1X2) | 404 | %54.7 ±4.9 | 0.562 | 0.946 | 404 | 0.946 / 0.943 |
| Kapanış | 1.5 Alt/Üst | 302 | %79.1 ±4.6 | 0.319 | 0.496 | - | - |
| Kapanış | 2.5 Alt/Üst | 302 | %57.6 ±5.6 | 0.478 | 0.671 | 235 | 0.674 / 0.680 |
| Kapanış | 3.5 Alt/Üst | 302 | %66.9 ±5.3 | 0.439 | 0.631 | - | - |
| Kapanış | KG | 302 | %56.6 ±5.6 | 0.483 | 0.675 | - | - |
| Kapanış | Ev 1.5 Üst | 302 | %63.9 ±5.4 | 0.435 | 0.623 | - | - |
| Kapanış | Dep 1.5 Üst | 302 | %65.6 ±5.4 | 0.428 | 0.617 | - | - |
| Yarı | İY (1X2) | 404 | %44.8 ±4.8 | 0.623 | 1.026 | - | - |
| Yarı | 2Y (1X2) | 243 | %49.8 ±6.3 | 0.591 | 0.987 | - | - |
| Yarı | İY/MS | 404 | %33.4 ±4.6 | 0.786 | 1.805 | - | - |
| Yarı | İY 1.5 Üst | 302 | %64.9 ±5.4 | 0.452 | 0.644 | - | - |
| Yarı | 2Y 1.5 Üst | 302 | %55.0 ±5.6 | 0.492 | 0.685 | - | - |
| Yarı | İki Yarıda KG | 302 | %92.7 ±2.9 | 0.135 | 0.260 | - | - |
| Yarı | 5.5 Alt/Üst | 237 | %93.2 ±3.2 | 0.122 | 0.234 | - | - |
| Yarı | 6.5 Alt/Üst | 237 | %99.2 ±1.2 | 0.017 | 0.056 | - | - |
| Yarı | İY skoru | 237 | %28.3 ±5.7 | 0.809 | 1.934 | - | - |
| Yarı | 2Y skoru | 237 | %21.5 ±5.2 | 0.866 | 2.242 | - | - |

### Kalibrasyon: MS (her seçim ayrı) (ortalama sapma %1.7)

| Band | n | Tahmin | Gerçekleşen |
| --- | ---: | ---: | ---: |
| %0-10 | 44 | %6.8 | %0.0 |
| %10-20 | 175 | %16.2 | %14.9 |
| %20-30 | 455 | %25.2 | %24.4 |
| %30-40 | 200 | %34.5 | %35.5 |
| %40-50 | 131 | %45.2 | %45.0 |
| %50-60 | 101 | %54.8 | %58.4 |
| %60-70 | 59 | %64.1 | %69.5 |
| %70-80 | 30 | %74.5 | %70.0 |
| %80-90 | 15 | %84.7 | %93.3 |
| %90-100 | 2 | %91.5 | %100.0 |

### Kalibrasyon: 2.5 Üst (ortalama sapma %2.2)

| Band | n | Tahmin | Gerçekleşen |
| --- | ---: | ---: | ---: |
| %30-40 | 9 | %36.2 | %33.3 |
| %40-50 | 74 | %46.5 | %44.6 |
| %50-60 | 130 | %54.6 | %51.5 |
| %60-70 | 66 | %64.5 | %65.2 |
| %70-80 | 20 | %73.3 | %75.0 |
| %80-90 | 3 | %81.0 | %66.7 |

### Kalibrasyon: KG Var (ortalama sapma %1.7)

| Band | n | Tahmin | Gerçekleşen |
| --- | ---: | ---: | ---: |
| %30-40 | 6 | %37.4 | %33.3 |
| %40-50 | 40 | %46.7 | %47.5 |
| %50-60 | 185 | %55.0 | %53.5 |
| %60-70 | 67 | %63.3 | %65.7 |
| %70-80 | 4 | %72.2 | %75.0 |

## Seçimler: CLV ve sanal kâr/zarar (sabit 1 birim)

CLV: alınan oran × kapanış adil olasılığı − 1 (pozitif = kapanıştan iyi fiyat alındı). Uzun vadede kârı en iyi öngören ölçü budur; kâr/zarar çok daha gürültülüdür.

| Tür | Seçim | Sonuçlanan | Tutan | Ort. oran | Kâr (birim) | ROI | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 3 | 1 | 0 | 2.75 | -1.00 | −%100.0 ±0.0 | −%29.50 (n 1) |
| Maç başına en güvenli tercih (Pas, oynanmaz) | 557 | 387 | 208 | 1.73 | -61.63 | −%15.9 ±8.3 | −%18.26 ±0.44 (n 468) |
| Motor değerli seçimi (≥ %3 avantaj) | 3 | 1 | 0 | 2.75 | -1.00 | −%100.0 ±0.0 | −%29.50 (n 1) |

### 1,80 dahil, 5,00 hariç seçimler

Aynı seçim farklı türlerde yer alabilir. Satırlar toplanmaz. İsabet ve ROI yalnız sonuçlanan seçimleri, CLV ise sonraki fiyatı bulunan seçimleri kapsar. Az sayıda seçimden kalıcı avantaj çıkarılamaz.

| Tür | Sonuçlanan | İsabet | ROI | CLV sayısı | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 1 | %0.0 | −%100.0 | 1 | −%29.50 |
| Maç başına en güvenli tercih (Pas, oynanmaz) | 52 | %28.8 | −%24.3 | 74 | −%19.94 |
| Motor değerli seçimi (≥ %3 avantaj) | 1 | %0.0 | −%100.0 | 1 | −%29.50 |

> Sonuçlanan seçim 200'den az olan türlerde ROI tamamen şansa açık; ± aralığı sıfırı içeriyorsa kâr da zarar da kanıt değildir.

## İlk 11 güncellemesi

Geç veya zamanı doğrulanamayan 18 maç ölçüm dışında. Maç öncesi ilk 11 kaydı olan maç: 204; eksik etkisi uygulanan (fiyat ilk 11'den önce alınmış ve düzenli oyuncu eksiği var): 6. Fark: güncel tahminin log-loss'u − ilk tahminin (negatif = güncelleme iyileştirdi). Üreten: `scripts/ilk11_guncelle.py`.

| Pazar | Maç | Log-loss farkı |
| --- | ---: | ---: |
| MS (1X2) | 6 | +0.0017 ±0.0198 |
| 2.5 Alt/Üst | 2 | +0.0012 ±0.0095 |
| KG | 2 | -0.0030 ±0.0001 |
| İY (1X2) | 6 | -0.0038 ±0.0115 |
