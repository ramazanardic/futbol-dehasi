# İleriye dönük kayıt: tüm dönem

Maçlar başlamadan önce kaydedilen tahminlerin gerçek sonuçlarla karşılaştırması. Kaynak: `data/ileri_kayit/`, üreten: `scripts/ileri_kayit.py` (`ileri-kayit` iş akışı). Haftalık dosyalar: `haftalik/`. Aynı anda kaydedilen oran kıyası: [PIYASA.md](PIYASA.md). Pazar pazar kör test: [KOR_PAZAR.md](KOR_PAZAR.md).

**Maç önü veri kanıtı:** ESPN ilk 11 187 maç (mevki bilgisi kullanılabilir 146 maç); Premier League FPL durum bilgisi 9 maç. Ham gözlemler `mac_onu.jsonl` dosyalarında; tahmin başarısı sayımına dahil değil.

Pro Motoru maç öncesi 1X2 kaydı: 156. Sonuçlanan ortak maç: 139. Ortak maçlarda log-loss (Pro / Kapanış): 0.9851 / 0.9560.

**Pro ek lig deneyi:** 3 zaman damgalı kayıt (ARG: 1, USA: 2). Yalnız önceki skorlar; ana performansa ve seçimlere dahil değildir. Ham kayıt: `pro_golge.jsonl`.

[Günlük karneler](gunluk/) · [Haftalık karneler](haftalik/) · [Aylık karneler](aylik/) · [Motor ve oran paneli](PANEL.md)

Kayıtlı maç: 598, sonucu doğrulanan: 380, sonuç bekleyen ya da doğrulanamayan: 218. Seçim: 520.
LiveScore üzerinden doğrulanan sonuç: 161.
İlk yarı skoru doğrulanan: 380/380 (İY, İY/MS ve yarı seçimleri yalnız bunlarda sonuçlanır).
Çalışma: 65; Nesine erişilemeyen: 0; ESPN günü okunamayan: 0.
Son sonuç turu (2026-12-13T20:36:25+00:00): 357 arandı, 165 eklendi; 353 bitmiş ESPN maçına eşleşmedi, 0 skor teyidi yok, 0 özet erişim hatası.

## Pazar bazında isabet ve kalibrasyon

İlk kayıtlar kullanılır. Yarı Motoru, Kapanış Motoru’nun skor dağılımını kullanır. Son iki sütun yalnızca her iki tarafta da fiyat veya tahmin bulunan aynı maçları karşılaştırır. Brier ve log-loss için düşük değer daha iyidir.

| Motor | Pazar | Maç | İsabet | Brier | Log-loss | Ortak maç | Ortak log-loss (motor / piyasa) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Kapanış | MS (1X2) | 380 | %54.7 ±5.0 | 0.563 | 0.948 | 380 | 0.948 / 0.945 |
| Kapanış | 1.5 Alt/Üst | 289 | %78.9 ±4.7 | 0.325 | 0.503 | - | - |
| Kapanış | 2.5 Alt/Üst | 289 | %57.1 ±5.7 | 0.481 | 0.673 | 222 | 0.677 / 0.681 |
| Kapanış | 3.5 Alt/Üst | 289 | %66.8 ±5.4 | 0.445 | 0.637 | - | - |
| Kapanış | KG | 289 | %56.1 ±5.7 | 0.483 | 0.676 | - | - |
| Kapanış | Ev 1.5 Üst | 289 | %62.6 ±5.6 | 0.444 | 0.634 | - | - |
| Kapanış | Dep 1.5 Üst | 289 | %65.1 ±5.5 | 0.429 | 0.617 | - | - |
| Yarı | İY (1X2) | 380 | %43.9 ±5.0 | 0.627 | 1.033 | - | - |
| Yarı | 2Y (1X2) | 219 | %50.7 ±6.6 | 0.586 | 0.978 | - | - |
| Yarı | İY/MS | 380 | %33.4 ±4.7 | 0.787 | 1.810 | - | - |
| Yarı | İY 1.5 Üst | 289 | %65.4 ±5.5 | 0.452 | 0.644 | - | - |
| Yarı | 2Y 1.5 Üst | 289 | %54.7 ±5.7 | 0.494 | 0.688 | - | - |
| Yarı | İki Yarıda KG | 289 | %92.7 ±3.0 | 0.134 | 0.257 | - | - |
| Yarı | 5.5 Alt/Üst | 224 | %92.9 ±3.4 | 0.128 | 0.242 | - | - |
| Yarı | 6.5 Alt/Üst | 224 | %99.1 ±1.2 | 0.018 | 0.057 | - | - |
| Yarı | İY skoru | 224 | %27.2 ±5.8 | 0.810 | 1.941 | - | - |
| Yarı | 2Y skoru | 224 | %21.9 ±5.4 | 0.866 | 2.249 | - | - |

### Kalibrasyon: MS (her seçim ayrı) (ortalama sapma %1.9)

| Band | n | Tahmin | Gerçekleşen |
| --- | ---: | ---: | ---: |
| %0-10 | 38 | %6.8 | %0.0 |
| %10-20 | 164 | %16.4 | %14.6 |
| %20-30 | 429 | %25.1 | %24.0 |
| %30-40 | 193 | %34.5 | %36.3 |
| %40-50 | 121 | %45.1 | %45.5 |
| %50-60 | 98 | %54.9 | %57.1 |
| %60-70 | 57 | %64.2 | %70.2 |
| %70-80 | 25 | %74.4 | %72.0 |
| %80-90 | 13 | %84.4 | %92.3 |
| %90-100 | 2 | %91.5 | %100.0 |

### Kalibrasyon: 2.5 Üst (ortalama sapma %2.7)

| Band | n | Tahmin | Gerçekleşen |
| --- | ---: | ---: | ---: |
| %30-40 | 8 | %36.7 | %37.5 |
| %40-50 | 70 | %46.6 | %44.3 |
| %50-60 | 127 | %54.6 | %51.2 |
| %60-70 | 63 | %64.4 | %63.5 |
| %70-80 | 18 | %73.1 | %77.8 |
| %80-90 | 3 | %81.0 | %66.7 |

### Kalibrasyon: KG Var (ortalama sapma %2.9)

| Band | n | Tahmin | Gerçekleşen |
| --- | ---: | ---: | ---: |
| %30-40 | 5 | %37.0 | %20.0 |
| %40-50 | 36 | %46.6 | %50.0 |
| %50-60 | 177 | %55.1 | %52.5 |
| %60-70 | 67 | %63.3 | %65.7 |
| %70-80 | 4 | %72.2 | %75.0 |

## Seçimler: CLV ve sanal kâr/zarar (sabit 1 birim)

CLV: alınan oran × kapanış adil olasılığı − 1 (pozitif = kapanıştan iyi fiyat alındı). Uzun vadede kârı en iyi öngören ölçü budur; kâr/zarar çok daha gürültülüdür.

| Tür | Seçim | Sonuçlanan | Tutan | Ort. oran | Kâr (birim) | ROI | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 3 | 1 | 0 | 2.75 | -1.00 | −%100.0 ±0.0 | −%29.50 (n 1) |
| Maç başına en güvenli tercih (Pas, oynanmaz) | 514 | 368 | 199 | 1.71 | -58.64 | −%15.9 ±8.4 | −%18.26 ±0.46 (n 438) |
| Motor değerli seçimi (≥ %3 avantaj) | 3 | 1 | 0 | 2.75 | -1.00 | −%100.0 ±0.0 | −%29.50 (n 1) |

### 1,80 dahil, 5,00 hariç seçimler

Aynı seçim farklı türlerde yer alabilir. Satırlar toplanmaz. İsabet ve ROI yalnız sonuçlanan seçimleri, CLV ise sonraki fiyatı bulunan seçimleri kapsar. Az sayıda seçimden kalıcı avantaj çıkarılamaz.

| Tür | Sonuçlanan | İsabet | ROI | CLV sayısı | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 1 | %0.0 | −%100.0 | 1 | −%29.50 |
| Maç başına en güvenli tercih (Pas, oynanmaz) | 47 | %29.8 | −%25.3 | 68 | −%20.04 |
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
