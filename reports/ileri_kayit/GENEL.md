# İleriye dönük kayıt: tüm dönem

Maçlar başlamadan önce kaydedilen tahminlerin gerçek sonuçlarla karşılaştırması. Kaynak: `data/ileri_kayit/`, üreten: `scripts/ileri_kayit.py` (`ileri-kayit` iş akışı). Haftalık dosyalar: `haftalik/`. Aynı anda kaydedilen oran kıyası: [PIYASA.md](PIYASA.md). Pazar pazar kör test: [KOR_PAZAR.md](KOR_PAZAR.md).

**Maç önü veri kanıtı:** ESPN ilk 11 187 maç (mevki bilgisi kullanılabilir 146 maç); Premier League FPL durum bilgisi 9 maç. Ham gözlemler `mac_onu.jsonl` dosyalarında; tahmin başarısı sayımına dahil değil.

Pro Motoru maç öncesi 1X2 kaydı: 156. Sonuçlanan ortak maç: 146. Ortak maçlarda log-loss (Pro / Kapanış): 0.9740 / 0.9443.

**Pro ek lig deneyi:** 3 zaman damgalı kayıt (ARG: 1, USA: 2). Yalnız önceki skorlar; ana performansa ve seçimlere dahil değildir. Ham kayıt: `pro_golge.jsonl`.

[Günlük karneler](gunluk/) · [Haftalık karneler](haftalik/) · [Aylık karneler](aylik/) · [Motor ve oran paneli](PANEL.md)

Kayıtlı maç: 611, sonucu doğrulanan: 401, sonuç bekleyen ya da doğrulanamayan: 210. Seçim: 529.
LiveScore üzerinden doğrulanan sonuç: 163.
İlk yarı skoru doğrulanan: 401/401 (İY, İY/MS ve yarı seçimleri yalnız bunlarda sonuçlanır).
Çalışma: 74; Nesine erişilemeyen: 0; ESPN günü okunamayan: 0.
Son sonuç turu (2026-12-14T04:51:46+00:00): 196 arandı, 0 eklendi; 196 bitmiş ESPN maçına eşleşmedi, 0 skor teyidi yok, 0 özet erişim hatası.

## Pazar bazında isabet ve kalibrasyon

İlk kayıtlar kullanılır. Yarı Motoru, Kapanış Motoru’nun skor dağılımını kullanır. Son iki sütun yalnızca her iki tarafta da fiyat veya tahmin bulunan aynı maçları karşılaştırır. Brier ve log-loss için düşük değer daha iyidir.

| Motor | Pazar | Maç | İsabet | Brier | Log-loss | Ortak maç | Ortak log-loss (motor / piyasa) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Kapanış | MS (1X2) | 401 | %54.6 ±4.9 | 0.562 | 0.946 | 401 | 0.946 / 0.943 |
| Kapanış | 1.5 Alt/Üst | 301 | %79.1 ±4.6 | 0.320 | 0.497 | - | - |
| Kapanış | 2.5 Alt/Üst | 301 | %57.8 ±5.6 | 0.478 | 0.670 | 234 | 0.673 / 0.679 |
| Kapanış | 3.5 Alt/Üst | 301 | %66.8 ±5.3 | 0.439 | 0.631 | - | - |
| Kapanış | KG | 301 | %56.5 ±5.6 | 0.483 | 0.676 | - | - |
| Kapanış | Ev 1.5 Üst | 301 | %63.8 ±5.4 | 0.435 | 0.623 | - | - |
| Kapanış | Dep 1.5 Üst | 301 | %65.4 ±5.4 | 0.429 | 0.618 | - | - |
| Yarı | İY (1X2) | 401 | %44.6 ±4.9 | 0.623 | 1.027 | - | - |
| Yarı | 2Y (1X2) | 240 | %50.0 ±6.3 | 0.591 | 0.987 | - | - |
| Yarı | İY/MS | 401 | %33.4 ±4.6 | 0.786 | 1.806 | - | - |
| Yarı | İY 1.5 Üst | 301 | %64.8 ±5.4 | 0.452 | 0.645 | - | - |
| Yarı | 2Y 1.5 Üst | 301 | %55.1 ±5.6 | 0.491 | 0.684 | - | - |
| Yarı | İki Yarıda KG | 301 | %92.7 ±2.9 | 0.135 | 0.261 | - | - |
| Yarı | 5.5 Alt/Üst | 236 | %93.2 ±3.2 | 0.122 | 0.235 | - | - |
| Yarı | 6.5 Alt/Üst | 236 | %99.2 ±1.2 | 0.018 | 0.056 | - | - |
| Yarı | İY skoru | 236 | %28.0 ±5.7 | 0.810 | 1.936 | - | - |
| Yarı | 2Y skoru | 236 | %21.6 ±5.3 | 0.866 | 2.243 | - | - |

### Kalibrasyon: MS (her seçim ayrı) (ortalama sapma %1.8)

| Band | n | Tahmin | Gerçekleşen |
| --- | ---: | ---: | ---: |
| %0-10 | 44 | %6.8 | %0.0 |
| %10-20 | 175 | %16.2 | %14.9 |
| %20-30 | 450 | %25.1 | %24.4 |
| %30-40 | 199 | %34.5 | %35.7 |
| %40-50 | 128 | %45.2 | %44.5 |
| %50-60 | 101 | %54.8 | %58.4 |
| %60-70 | 59 | %64.1 | %69.5 |
| %70-80 | 30 | %74.5 | %70.0 |
| %80-90 | 15 | %84.7 | %93.3 |
| %90-100 | 2 | %91.5 | %100.0 |

### Kalibrasyon: 2.5 Üst (ortalama sapma %2.1)

| Band | n | Tahmin | Gerçekleşen |
| --- | ---: | ---: | ---: |
| %30-40 | 9 | %36.2 | %33.3 |
| %40-50 | 74 | %46.5 | %44.6 |
| %50-60 | 129 | %54.6 | %51.9 |
| %60-70 | 66 | %64.5 | %65.2 |
| %70-80 | 20 | %73.3 | %75.0 |
| %80-90 | 3 | %81.0 | %66.7 |

### Kalibrasyon: KG Var (ortalama sapma %1.8)

| Band | n | Tahmin | Gerçekleşen |
| --- | ---: | ---: | ---: |
| %30-40 | 6 | %37.4 | %33.3 |
| %40-50 | 40 | %46.7 | %47.5 |
| %50-60 | 184 | %55.0 | %53.3 |
| %60-70 | 67 | %63.3 | %65.7 |
| %70-80 | 4 | %72.2 | %75.0 |

## Seçimler: CLV ve sanal kâr/zarar (sabit 1 birim)

CLV: alınan oran × kapanış adil olasılığı − 1 (pozitif = kapanıştan iyi fiyat alındı). Uzun vadede kârı en iyi öngören ölçü budur; kâr/zarar çok daha gürültülüdür.

| Tür | Seçim | Sonuçlanan | Tutan | Ort. oran | Kâr (birim) | ROI | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 3 | 1 | 0 | 2.75 | -1.00 | −%100.0 ±0.0 | −%29.50 (n 1) |
| Maç başına en güvenli tercih (Pas, oynanmaz) | 523 | 382 | 206 | 1.73 | -59.97 | −%15.7 ±8.4 | −%18.29 ±0.46 (n 446) |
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
