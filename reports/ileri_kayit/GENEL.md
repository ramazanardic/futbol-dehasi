# İleriye dönük kayıt: tüm dönem

Maçlar başlamadan önce kaydedilen tahminlerin gerçek sonuçlarla karşılaştırması. Kaynak: `data/ileri_kayit/`, üreten: `scripts/ileri_kayit.py` (`ileri-kayit` iş akışı). Haftalık dosyalar: `haftalik/`. Aynı anda kaydedilen oran kıyası: [PIYASA.md](PIYASA.md). Pazar pazar kör test: [KOR_PAZAR.md](KOR_PAZAR.md).

**Maç önü veri kanıtı:** ESPN ilk 11 187 maç (mevki bilgisi kullanılabilir 146 maç); Premier League FPL durum bilgisi 9 maç. Ham gözlemler `mac_onu.jsonl` dosyalarında; tahmin başarısı sayımına dahil değil.

Pro Motoru maç öncesi 1X2 kaydı: 162. Sonuçlanan ortak maç: 146. Ortak maçlarda log-loss (Pro / Kapanış): 0.9740 / 0.9443.

**Pro ek lig deneyi:** 3 zaman damgalı kayıt (ARG: 1, USA: 2). Yalnız önceki skorlar; ana performansa ve seçimlere dahil değildir. Ham kayıt: `pro_golge.jsonl`.

[Günlük karneler](gunluk/) · [Haftalık karneler](haftalik/) · [Aylık karneler](aylik/) · [Motor ve oran paneli](PANEL.md)

Kayıtlı maç: 668, sonucu doğrulanan: 407, sonuç bekleyen ya da doğrulanamayan: 261. Seçim: 578.
LiveScore üzerinden doğrulanan sonuç: 168.
İlk yarı skoru doğrulanan: 407/407 (İY, İY/MS ve yarı seçimleri yalnız bunlarda sonuçlanır).
Çalışma: 85; Nesine erişilemeyen: 0; ESPN günü okunamayan: 0.
Son sonuç turu (2026-12-14T13:23:00+00:00): 198 arandı, 3 eklendi; 198 bitmiş ESPN maçına eşleşmedi, 0 skor teyidi yok, 0 özet erişim hatası.

## Pazar bazında isabet ve kalibrasyon

İlk kayıtlar kullanılır. Yarı Motoru, Kapanış Motoru’nun skor dağılımını kullanır. Son iki sütun yalnızca her iki tarafta da fiyat veya tahmin bulunan aynı maçları karşılaştırır. Brier ve log-loss için düşük değer daha iyidir.

| Motor | Pazar | Maç | İsabet | Brier | Log-loss | Ortak maç | Ortak log-loss (motor / piyasa) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Kapanış | MS (1X2) | 407 | %54.5 ±4.8 | 0.564 | 0.948 | 407 | 0.948 / 0.944 |
| Kapanış | 1.5 Alt/Üst | 305 | %79.3 ±4.5 | 0.317 | 0.494 | - | - |
| Kapanış | 2.5 Alt/Üst | 305 | %57.4 ±5.6 | 0.479 | 0.671 | 238 | 0.675 / 0.681 |
| Kapanış | 3.5 Alt/Üst | 305 | %66.6 ±5.3 | 0.442 | 0.634 | - | - |
| Kapanış | KG | 305 | %56.4 ±5.6 | 0.483 | 0.675 | - | - |
| Kapanış | Ev 1.5 Üst | 305 | %63.6 ±5.4 | 0.439 | 0.629 | - | - |
| Kapanış | Dep 1.5 Üst | 305 | %65.9 ±5.3 | 0.426 | 0.615 | - | - |
| Yarı | İY (1X2) | 407 | %44.7 ±4.8 | 0.624 | 1.029 | - | - |
| Yarı | 2Y (1X2) | 246 | %50.0 ±6.2 | 0.591 | 0.986 | - | - |
| Yarı | İY/MS | 407 | %33.4 ±4.6 | 0.786 | 1.806 | - | - |
| Yarı | İY 1.5 Üst | 305 | %64.3 ±5.4 | 0.456 | 0.648 | - | - |
| Yarı | 2Y 1.5 Üst | 305 | %54.8 ±5.6 | 0.493 | 0.686 | - | - |
| Yarı | İki Yarıda KG | 305 | %92.8 ±2.9 | 0.133 | 0.258 | - | - |
| Yarı | 5.5 Alt/Üst | 240 | %93.3 ±3.2 | 0.120 | 0.232 | - | - |
| Yarı | 6.5 Alt/Üst | 240 | %99.2 ±1.2 | 0.017 | 0.055 | - | - |
| Yarı | İY skoru | 240 | %27.9 ±5.7 | 0.812 | 1.950 | - | - |
| Yarı | 2Y skoru | 240 | %21.7 ±5.2 | 0.865 | 2.236 | - | - |

### Kalibrasyon: MS (her seçim ayrı) (ortalama sapma %1.7)

| Band | n | Tahmin | Gerçekleşen |
| --- | ---: | ---: | ---: |
| %0-10 | 46 | %6.8 | %0.0 |
| %10-20 | 177 | %16.2 | %15.3 |
| %20-30 | 457 | %25.2 | %24.5 |
| %30-40 | 200 | %34.5 | %35.5 |
| %40-50 | 132 | %45.2 | %44.7 |
| %50-60 | 101 | %54.8 | %58.4 |
| %60-70 | 59 | %64.1 | %69.5 |
| %70-80 | 32 | %74.6 | %68.8 |
| %80-90 | 15 | %84.7 | %93.3 |
| %90-100 | 2 | %91.5 | %100.0 |

### Kalibrasyon: 2.5 Üst (ortalama sapma %2.1)

| Band | n | Tahmin | Gerçekleşen |
| --- | ---: | ---: | ---: |
| %30-40 | 9 | %36.2 | %33.3 |
| %40-50 | 75 | %46.4 | %45.3 |
| %50-60 | 132 | %54.6 | %51.5 |
| %60-70 | 66 | %64.5 | %65.2 |
| %70-80 | 20 | %73.3 | %75.0 |
| %80-90 | 3 | %81.0 | %66.7 |

### Kalibrasyon: KG Var (ortalama sapma %1.9)

| Band | n | Tahmin | Gerçekleşen |
| --- | ---: | ---: | ---: |
| %30-40 | 6 | %37.4 | %33.3 |
| %40-50 | 43 | %46.6 | %48.8 |
| %50-60 | 185 | %55.0 | %53.5 |
| %60-70 | 67 | %63.3 | %65.7 |
| %70-80 | 4 | %72.2 | %75.0 |

## Seçimler: CLV ve sanal kâr/zarar (sabit 1 birim)

CLV: alınan oran × kapanış adil olasılığı − 1 (pozitif = kapanıştan iyi fiyat alındı). Uzun vadede kârı en iyi öngören ölçü budur; kâr/zarar çok daha gürültülüdür.

| Tür | Seçim | Sonuçlanan | Tutan | Ort. oran | Kâr (birim) | ROI | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 3 | 1 | 0 | 2.75 | -1.00 | −%100.0 ±0.0 | −%29.50 (n 1) |
| Maç başına en güvenli tercih (Pas, oynanmaz) | 571 | 387 | 208 | 1.73 | -61.63 | −%15.9 ±8.3 | −%18.18 ±0.43 (n 493) |
| Motor değerli seçimi (≥ %3 avantaj) | 3 | 1 | 0 | 2.75 | -1.00 | −%100.0 ±0.0 | −%29.50 (n 1) |
| Anlık Nesine gecikme uyarısı (taze borsa fiyatına göre ≥ %4) | 1 | 0 | 0 | - | +0.00 | - | - (n 0) |

### 1,80 dahil, 5,00 hariç seçimler

Aynı seçim farklı türlerde yer alabilir. Satırlar toplanmaz. İsabet ve ROI yalnız sonuçlanan seçimleri, CLV ise sonraki fiyatı bulunan seçimleri kapsar. Az sayıda seçimden kalıcı avantaj çıkarılamaz.

| Tür | Sonuçlanan | İsabet | ROI | CLV sayısı | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 1 | %0.0 | −%100.0 | 1 | −%29.50 |
| Maç başına en güvenli tercih (Pas, oynanmaz) | 52 | %28.8 | −%24.3 | 77 | −%19.96 |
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
