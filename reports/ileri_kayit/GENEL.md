# İleriye dönük kayıt: tüm dönem

Maçlar başlamadan önce kaydedilen tahminlerin gerçek sonuçlarla karşılaştırması. Kaynak: `data/ileri_kayit/`, üreten: `scripts/ileri_kayit.py` (`ileri-kayit` iş akışı). Haftalık dosyalar: `haftalik/`. Aynı anda kaydedilen oran kıyası: [PIYASA.md](PIYASA.md). Pazar pazar kör test: [KOR_PAZAR.md](KOR_PAZAR.md).

**Maç önü veri kanıtı:** ESPN ilk 11 187 maç (mevki bilgisi kullanılabilir 146 maç); Premier League FPL durum bilgisi 9 maç. Ham gözlemler `mac_onu.jsonl` dosyalarında; tahmin başarısı sayımına dahil değil.

Pro Motoru maç öncesi 1X2 kaydı: 162. Sonuçlanan ortak maç: 146. Ortak maçlarda log-loss (Pro / Kapanış): 0.9740 / 0.9443.

**Pro ek lig deneyi:** 3 zaman damgalı kayıt (ARG: 1, USA: 2). Yalnız önceki skorlar; ana performansa ve seçimlere dahil değildir. Ham kayıt: `pro_golge.jsonl`.

[Günlük karneler](gunluk/) · [Haftalık karneler](haftalik/) · [Aylık karneler](aylik/) · [Motor ve oran paneli](PANEL.md)

Kayıtlı maç: 668, sonucu doğrulanan: 409, sonuç bekleyen ya da doğrulanamayan: 259. Seçim: 582.
LiveScore üzerinden doğrulanan sonuç: 170.
İlk yarı skoru doğrulanan: 409/409 (İY, İY/MS ve yarı seçimleri yalnız bunlarda sonuçlanır).
Çalışma: 87; Nesine erişilemeyen: 0; ESPN günü okunamayan: 0.
Son sonuç turu (2026-12-14T15:23:05+00:00): 204 arandı, 0 eklendi; 204 bitmiş ESPN maçına eşleşmedi, 0 skor teyidi yok, 0 özet erişim hatası.

## Pazar bazında isabet ve kalibrasyon

İlk kayıtlar kullanılır. Yarı Motoru, Kapanış Motoru’nun skor dağılımını kullanır. Son iki sütun yalnızca her iki tarafta da fiyat veya tahmin bulunan aynı maçları karşılaştırır. Brier ve log-loss için düşük değer daha iyidir.

| Motor | Pazar | Maç | İsabet | Brier | Log-loss | Ortak maç | Ortak log-loss (motor / piyasa) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Kapanış | MS (1X2) | 409 | %54.8 ±4.8 | 0.561 | 0.945 | 409 | 0.945 / 0.940 |
| Kapanış | 1.5 Alt/Üst | 307 | %79.5 ±4.5 | 0.316 | 0.492 | - | - |
| Kapanış | 2.5 Alt/Üst | 307 | %57.7 ±5.5 | 0.478 | 0.670 | 240 | 0.673 / 0.679 |
| Kapanış | 3.5 Alt/Üst | 307 | %66.1 ±5.3 | 0.443 | 0.636 | - | - |
| Kapanış | KG | 307 | %56.4 ±5.5 | 0.483 | 0.675 | - | - |
| Kapanış | Ev 1.5 Üst | 307 | %63.8 ±5.4 | 0.438 | 0.627 | - | - |
| Kapanış | Dep 1.5 Üst | 307 | %65.8 ±5.3 | 0.427 | 0.617 | - | - |
| Yarı | İY (1X2) | 409 | %44.7 ±4.8 | 0.624 | 1.028 | - | - |
| Yarı | 2Y (1X2) | 248 | %50.0 ±6.2 | 0.591 | 0.984 | - | - |
| Yarı | İY/MS | 409 | %33.5 ±4.6 | 0.785 | 1.803 | - | - |
| Yarı | İY 1.5 Üst | 307 | %63.8 ±5.4 | 0.457 | 0.649 | - | - |
| Yarı | 2Y 1.5 Üst | 307 | %54.7 ±5.6 | 0.492 | 0.685 | - | - |
| Yarı | İki Yarıda KG | 307 | %92.8 ±2.9 | 0.132 | 0.257 | - | - |
| Yarı | 5.5 Alt/Üst | 242 | %93.0 ±3.2 | 0.125 | 0.238 | - | - |
| Yarı | 6.5 Alt/Üst | 242 | %99.2 ±1.1 | 0.017 | 0.055 | - | - |
| Yarı | İY skoru | 242 | %27.7 ±5.6 | 0.815 | 1.966 | - | - |
| Yarı | 2Y skoru | 242 | %21.5 ±5.2 | 0.865 | 2.234 | - | - |

### Kalibrasyon: MS (her seçim ayrı) (ortalama sapma %1.7)

| Band | n | Tahmin | Gerçekleşen |
| --- | ---: | ---: | ---: |
| %0-10 | 47 | %6.8 | %0.0 |
| %10-20 | 180 | %16.2 | %15.0 |
| %20-30 | 457 | %25.2 | %24.5 |
| %30-40 | 200 | %34.5 | %35.5 |
| %40-50 | 132 | %45.2 | %44.7 |
| %50-60 | 101 | %54.8 | %58.4 |
| %60-70 | 59 | %64.1 | %69.5 |
| %70-80 | 34 | %74.6 | %70.6 |
| %80-90 | 15 | %84.7 | %93.3 |
| %90-100 | 2 | %91.5 | %100.0 |

### Kalibrasyon: 2.5 Üst (ortalama sapma %2.0)

| Band | n | Tahmin | Gerçekleşen |
| --- | ---: | ---: | ---: |
| %30-40 | 9 | %36.2 | %33.3 |
| %40-50 | 75 | %46.4 | %45.3 |
| %50-60 | 133 | %54.6 | %51.9 |
| %60-70 | 67 | %64.6 | %65.7 |
| %70-80 | 20 | %73.3 | %75.0 |
| %80-90 | 3 | %81.0 | %66.7 |

### Kalibrasyon: KG Var (ortalama sapma %1.9)

| Band | n | Tahmin | Gerçekleşen |
| --- | ---: | ---: | ---: |
| %30-40 | 6 | %37.4 | %33.3 |
| %40-50 | 44 | %46.7 | %50.0 |
| %50-60 | 186 | %55.0 | %53.8 |
| %60-70 | 67 | %63.3 | %65.7 |
| %70-80 | 4 | %72.2 | %75.0 |

## Seçimler: CLV ve sanal kâr/zarar (sabit 1 birim)

CLV: alınan oran × kapanış adil olasılığı − 1 (pozitif = kapanıştan iyi fiyat alındı). Uzun vadede kârı en iyi öngören ölçü budur; kâr/zarar çok daha gürültülüdür.

| Tür | Seçim | Sonuçlanan | Tutan | Ort. oran | Kâr (birim) | ROI | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 3 | 1 | 0 | 2.75 | -1.00 | −%100.0 ±0.0 | −%29.50 (n 1) |
| Maç başına en güvenli tercih (Pas, oynanmaz) | 575 | 388 | 209 | 1.72 | -61.25 | −%15.8 ±8.3 | −%18.17 ±0.44 (n 496) |
| Motor değerli seçimi (≥ %3 avantaj) | 3 | 1 | 0 | 2.75 | -1.00 | −%100.0 ±0.0 | −%29.50 (n 1) |
| Anlık Nesine gecikme uyarısı (taze borsa fiyatına göre ≥ %4) | 1 | 0 | 0 | - | +0.00 | - | - (n 0) |

### 1,80 dahil, 5,00 hariç seçimler

Aynı seçim farklı türlerde yer alabilir. Satırlar toplanmaz. İsabet ve ROI yalnız sonuçlanan seçimleri, CLV ise sonraki fiyatı bulunan seçimleri kapsar. Az sayıda seçimden kalıcı avantaj çıkarılamaz.

| Tür | Sonuçlanan | İsabet | ROI | CLV sayısı | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 1 | %0.0 | −%100.0 | 1 | −%29.50 |
| Maç başına en güvenli tercih (Pas, oynanmaz) | 52 | %28.8 | −%24.3 | 78 | −%19.75 |
| Motor değerli seçimi (≥ %3 avantaj) | 1 | %0.0 | −%100.0 | 1 | −%29.50 |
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
