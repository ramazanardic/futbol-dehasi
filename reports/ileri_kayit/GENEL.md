# İleriye dönük kayıt: tüm dönem

Maçlar başlamadan önce kaydedilen tahminlerin gerçek sonuçlarla karşılaştırması. Kaynak: `data/ileri_kayit/`, üreten: `scripts/ileri_kayit.py` (`ileri-kayit` iş akışı). Haftalık dosyalar: `haftalik/`. Aynı anda kaydedilen oran kıyası: [PIYASA.md](PIYASA.md). Pazar pazar kör test: [KOR_PAZAR.md](KOR_PAZAR.md).

**Maç önü veri kanıtı:** ESPN ilk 11 187 maç (mevki bilgisi kullanılabilir 146 maç); Premier League FPL durum bilgisi 9 maç. Ham gözlemler `mac_onu.jsonl` dosyalarında; tahmin başarısı sayımına dahil değil.

Pro Motoru maç öncesi 1X2 kaydı: 156. Sonuçlanan ortak maç: 146. Ortak maçlarda log-loss (Pro / Kapanış): 0.9740 / 0.9443.

**Pro ek lig deneyi:** 3 zaman damgalı kayıt (ARG: 1, USA: 2). Yalnız önceki skorlar; ana performansa ve seçimlere dahil değildir. Ham kayıt: `pro_golge.jsonl`.

[Günlük karneler](gunluk/) · [Haftalık karneler](haftalik/) · [Aylık karneler](aylik/) · [Motor ve oran paneli](PANEL.md)

Kayıtlı maç: 598, sonucu doğrulanan: 394, sonuç bekleyen ya da doğrulanamayan: 204. Seçim: 520.
LiveScore üzerinden doğrulanan sonuç: 163.
İlk yarı skoru doğrulanan: 394/394 (İY, İY/MS ve yarı seçimleri yalnız bunlarda sonuçlanır).
Çalışma: 67; Nesine erişilemeyen: 0; ESPN günü okunamayan: 0.
Son sonuç turu (2026-12-13T22:36:29+00:00): 205 arandı, 11 eklendi; 196 bitmiş ESPN maçına eşleşmedi, 0 skor teyidi yok, 0 özet erişim hatası.

## Pazar bazında isabet ve kalibrasyon

İlk kayıtlar kullanılır. Yarı Motoru, Kapanış Motoru’nun skor dağılımını kullanır. Son iki sütun yalnızca her iki tarafta da fiyat veya tahmin bulunan aynı maçları karşılaştırır. Brier ve log-loss için düşük değer daha iyidir.

| Motor | Pazar | Maç | İsabet | Brier | Log-loss | Ortak maç | Ortak log-loss (motor / piyasa) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Kapanış | MS (1X2) | 394 | %54.8 ±4.9 | 0.561 | 0.945 | 394 | 0.945 / 0.942 |
| Kapanış | 1.5 Alt/Üst | 297 | %79.1 ±4.6 | 0.320 | 0.497 | - | - |
| Kapanış | 2.5 Alt/Üst | 297 | %57.6 ±5.6 | 0.479 | 0.671 | 230 | 0.674 / 0.678 |
| Kapanış | 3.5 Alt/Üst | 297 | %66.3 ±5.4 | 0.443 | 0.636 | - | - |
| Kapanış | KG | 297 | %56.2 ±5.6 | 0.483 | 0.676 | - | - |
| Kapanış | Ev 1.5 Üst | 297 | %63.3 ±5.5 | 0.437 | 0.626 | - | - |
| Kapanış | Dep 1.5 Üst | 297 | %65.3 ±5.4 | 0.431 | 0.620 | - | - |
| Yarı | İY (1X2) | 394 | %44.4 ±4.9 | 0.625 | 1.029 | - | - |
| Yarı | 2Y (1X2) | 233 | %50.6 ±6.4 | 0.586 | 0.978 | - | - |
| Yarı | İY/MS | 394 | %33.5 ±4.7 | 0.784 | 1.801 | - | - |
| Yarı | İY 1.5 Üst | 297 | %64.6 ±5.4 | 0.453 | 0.646 | - | - |
| Yarı | 2Y 1.5 Üst | 297 | %54.9 ±5.7 | 0.493 | 0.686 | - | - |
| Yarı | İki Yarıda KG | 297 | %92.6 ±3.0 | 0.137 | 0.264 | - | - |
| Yarı | 5.5 Alt/Üst | 232 | %93.1 ±3.3 | 0.124 | 0.238 | - | - |
| Yarı | 6.5 Alt/Üst | 232 | %99.1 ±1.2 | 0.018 | 0.057 | - | - |
| Yarı | İY skoru | 232 | %28.0 ±5.8 | 0.810 | 1.940 | - | - |
| Yarı | 2Y skoru | 232 | %22.0 ±5.3 | 0.867 | 2.250 | - | - |

### Kalibrasyon: MS (her seçim ayrı) (ortalama sapma %1.8)

| Band | n | Tahmin | Gerçekleşen |
| --- | ---: | ---: | ---: |
| %0-10 | 44 | %6.8 | %0.0 |
| %10-20 | 173 | %16.3 | %15.0 |
| %20-30 | 440 | %25.1 | %24.3 |
| %30-40 | 196 | %34.5 | %35.7 |
| %40-50 | 125 | %45.1 | %44.8 |
| %50-60 | 100 | %54.8 | %58.0 |
| %60-70 | 57 | %64.2 | %70.2 |
| %70-80 | 30 | %74.5 | %70.0 |
| %80-90 | 15 | %84.7 | %93.3 |
| %90-100 | 2 | %91.5 | %100.0 |

### Kalibrasyon: 2.5 Üst (ortalama sapma %2.1)

| Band | n | Tahmin | Gerçekleşen |
| --- | ---: | ---: | ---: |
| %30-40 | 9 | %36.2 | %33.3 |
| %40-50 | 71 | %46.6 | %45.1 |
| %50-60 | 128 | %54.5 | %51.6 |
| %60-70 | 66 | %64.5 | %65.2 |
| %70-80 | 20 | %73.3 | %75.0 |
| %80-90 | 3 | %81.0 | %66.7 |

### Kalibrasyon: KG Var (ortalama sapma %2.2)

| Band | n | Tahmin | Gerçekleşen |
| --- | ---: | ---: | ---: |
| %30-40 | 6 | %37.4 | %33.3 |
| %40-50 | 39 | %46.6 | %48.7 |
| %50-60 | 181 | %55.1 | %53.0 |
| %60-70 | 67 | %63.3 | %65.7 |
| %70-80 | 4 | %72.2 | %75.0 |

## Seçimler: CLV ve sanal kâr/zarar (sabit 1 birim)

CLV: alınan oran × kapanış adil olasılığı − 1 (pozitif = kapanıştan iyi fiyat alındı). Uzun vadede kârı en iyi öngören ölçü budur; kâr/zarar çok daha gürültülüdür.

| Tür | Seçim | Sonuçlanan | Tutan | Ort. oran | Kâr (birim) | ROI | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 3 | 1 | 0 | 2.75 | -1.00 | −%100.0 ±0.0 | −%29.50 (n 1) |
| Maç başına en güvenli tercih (Pas, oynanmaz) | 514 | 378 | 203 | 1.73 | -60.25 | −%15.9 ±8.4 | −%18.24 ±0.46 (n 439) |
| Motor değerli seçimi (≥ %3 avantaj) | 3 | 1 | 0 | 2.75 | -1.00 | −%100.0 ±0.0 | −%29.50 (n 1) |

### 1,80 dahil, 5,00 hariç seçimler

Aynı seçim farklı türlerde yer alabilir. Satırlar toplanmaz. İsabet ve ROI yalnız sonuçlanan seçimleri, CLV ise sonraki fiyatı bulunan seçimleri kapsar. Az sayıda seçimden kalıcı avantaj çıkarılamaz.

| Tür | Sonuçlanan | İsabet | ROI | CLV sayısı | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 1 | %0.0 | −%100.0 | 1 | −%29.50 |
| Maç başına en güvenli tercih (Pas, oynanmaz) | 52 | %28.8 | −%24.3 | 68 | −%20.04 |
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
