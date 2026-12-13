# İleriye dönük kayıt: tüm dönem

Maçlar başlamadan önce kaydedilen tahminlerin gerçek sonuçlarla karşılaştırması. Kaynak: `data/ileri_kayit/`, üreten: `scripts/ileri_kayit.py` (`ileri-kayit` iş akışı). Haftalık dosyalar: `haftalik/`. Aynı anda kaydedilen oran kıyası: [PIYASA.md](PIYASA.md). Pazar pazar kör test: [KOR_PAZAR.md](KOR_PAZAR.md).

**Maç önü veri kanıtı:** ESPN ilk 11 174 maç (mevki bilgisi kullanılabilir 136 maç); Premier League FPL durum bilgisi 8 maç. Ham gözlemler `mac_onu.jsonl` dosyalarında; tahmin başarısı sayımına dahil değil.

Pro Motoru maç öncesi 1X2 kaydı: 157. Sonuçlanan ortak maç: 113. Ortak maçlarda log-loss (Pro / Kapanış): 1.0037 / 0.9706.

**Pro ek lig deneyi:** 3 zaman damgalı kayıt (ARG: 1, USA: 2). Yalnız önceki skorlar; ana performansa ve seçimlere dahil değildir. Ham kayıt: `pro_golge.jsonl`.

[Günlük karneler](gunluk/) · [Haftalık karneler](haftalik/) · [Aylık karneler](aylik/) · [Motor ve oran paneli](PANEL.md)

Kayıtlı maç: 618, sonucu doğrulanan: 198, sonuç bekleyen ya da ESPN'de bulunamayan: 420. Seçim: 517.
İlk yarı skoru doğrulanan: 198/198 (İY, İY/MS ve yarı seçimleri yalnız bunlarda sonuçlanır).
Çalışma: 61; Nesine erişilemeyen: 0; ESPN günü okunamayan: 0.
Son sonuç turu (2026-12-13T17:21:05+00:00): 339 arandı, 5 eklendi; 334 bitmiş ESPN maçına eşleşmedi, 0 skor teyidi yok, 0 özet erişim hatası.

> **Örneklem küçük (198 maç).** Aşağıdaki farklar şanstan ayırt edilemeyebilir; yorum için en az ~300 sonuçlanmış maç bekle. İsabetin yanındaki ± 95% aralıktır.

## Pazar bazında isabet ve kalibrasyon

İlk kayıtlar kullanılır. Yarı Motoru, Kapanış Motoru’nun skor dağılımını kullanır. Son iki sütun yalnızca her iki tarafta da fiyat veya tahmin bulunan aynı maçları karşılaştırır. Brier ve log-loss için düşük değer daha iyidir.

| Motor | Pazar | Maç | İsabet | Brier | Log-loss | Ortak maç | Ortak log-loss (motor / piyasa) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Kapanış | MS (1X2) | 198 | %53.5 ±6.9 | 0.573 | 0.961 | 198 | 0.961 / 0.960 |
| Kapanış | 1.5 Alt/Üst | 164 | %79.9 ±6.1 | 0.307 | 0.477 | - | - |
| Kapanış | 2.5 Alt/Üst | 164 | %59.8 ±7.5 | 0.468 | 0.659 | 122 | 0.675 / 0.683 |
| Kapanış | 3.5 Alt/Üst | 164 | %65.2 ±7.3 | 0.459 | 0.652 | - | - |
| Kapanış | KG | 164 | %56.1 ±7.6 | 0.483 | 0.676 | - | - |
| Kapanış | Ev 1.5 Üst | 164 | %60.4 ±7.5 | 0.464 | 0.656 | - | - |
| Kapanış | Dep 1.5 Üst | 164 | %65.9 ±7.3 | 0.432 | 0.621 | - | - |
| Yarı | İY (1X2) | 198 | %42.4 ±6.9 | 0.632 | 1.045 | - | - |
| Yarı | 2Y (1X2) | 85 | %50.6 ±10.6 | 0.572 | 0.957 | - | - |
| Yarı | İY/MS | 198 | %35.4 ±6.7 | 0.779 | 1.812 | - | - |
| Yarı | İY 1.5 Üst | 164 | %61.6 ±7.4 | 0.464 | 0.657 | - | - |
| Yarı | 2Y 1.5 Üst | 164 | %53.0 ±7.6 | 0.494 | 0.687 | - | - |
| Yarı | İki Yarıda KG | 164 | %89.0 ±4.8 | 0.196 | 0.352 | - | - |
| Yarı | 5.5 Alt/Üst | 125 | %88.8 ±5.5 | 0.188 | 0.325 | - | - |
| Yarı | 6.5 Alt/Üst | 125 | %98.4 ±2.2 | 0.030 | 0.076 | - | - |
| Yarı | İY skoru | 125 | %25.6 ±7.7 | 0.838 | 2.081 | - | - |
| Yarı | 2Y skoru | 125 | %22.4 ±7.3 | 0.872 | 2.287 | - | - |

### Kalibrasyon: MS (her seçim ayrı) (ortalama sapma %4.8)

| Band | n | Tahmin | Gerçekleşen |
| --- | ---: | ---: | ---: |
| %0-10 | 19 | %7.5 | %0.0 |
| %10-20 | 86 | %16.4 | %16.3 |
| %20-30 | 229 | %25.1 | %22.7 |
| %30-40 | 94 | %34.4 | %40.4 |
| %40-50 | 63 | %45.8 | %39.7 |
| %50-60 | 50 | %54.6 | %64.0 |
| %60-70 | 34 | %64.0 | %73.5 |
| %70-80 | 14 | %74.8 | %50.0 |
| %80-90 | 5 | %85.7 | %100.0 |

### Kalibrasyon: 2.5 Üst (ortalama sapma %2.9)

| Band | n | Tahmin | Gerçekleşen |
| --- | ---: | ---: | ---: |
| %30-40 | 3 | %38.1 | %33.3 |
| %40-50 | 38 | %46.9 | %42.1 |
| %50-60 | 76 | %54.5 | %53.9 |
| %60-70 | 36 | %65.3 | %63.9 |
| %70-80 | 9 | %73.6 | %88.9 |
| %80-90 | 2 | %80.9 | %100.0 |

### Kalibrasyon: KG Var (ortalama sapma %2.3)

| Band | n | Tahmin | Gerçekleşen |
| --- | ---: | ---: | ---: |
| %40-50 | 16 | %46.5 | %56.2 |
| %50-60 | 108 | %55.4 | %54.6 |
| %60-70 | 37 | %63.8 | %62.2 |
| %70-80 | 3 | %72.2 | %100.0 |

## Seçimler: CLV ve sanal kâr/zarar (sabit 1 birim)

CLV: alınan oran × kapanış adil olasılığı − 1 (pozitif = kapanıştan iyi fiyat alındı). Uzun vadede kârı en iyi öngören ölçü budur; kâr/zarar çok daha gürültülüdür.

| Tür | Seçim | Sonuçlanan | Tutan | Ort. oran | Kâr (birim) | ROI | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 3 | 0 | 0 | - | +0.00 | - | −%29.50 (n 1) |
| Maç başına en güvenli tercih (Pas, oynanmaz) | 511 | 199 | 109 | 1.67 | -31.55 | −%15.9 ±10.9 | −%18.23 ±0.45 (n 435) |
| Motor değerli seçimi (≥ %3 avantaj) | 3 | 0 | 0 | - | +0.00 | - | −%29.50 (n 1) |

### 1,80 dahil, 5,00 hariç seçimler

Aynı seçim farklı türlerde yer alabilir. Satırlar toplanmaz. İsabet ve ROI yalnız sonuçlanan seçimleri, CLV ise sonraki fiyatı bulunan seçimleri kapsar. Az sayıda seçimden kalıcı avantaj çıkarılamaz.

| Tür | Sonuçlanan | İsabet | ROI | CLV sayısı | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 0 | - | - | 1 | −%29.50 |
| Maç başına en güvenli tercih (Pas, oynanmaz) | 15 | %26.7 | −%32.5 | 67 | −%19.90 |
| Motor değerli seçimi (≥ %3 avantaj) | 0 | - | - | 1 | −%29.50 |

> Sonuçlanan seçim 200'den az olan türlerde ROI tamamen şansa açık; ± aralığı sıfırı içeriyorsa kâr da zarar da kanıt değildir.

## İlk 11 güncellemesi

Geç veya zamanı doğrulanamayan 18 maç ölçüm dışında. Maç öncesi ilk 11 kaydı olan maç: 202; eksik etkisi uygulanan (fiyat ilk 11'den önce alınmış ve düzenli oyuncu eksiği var): 6. Fark: güncel tahminin log-loss'u − ilk tahminin (negatif = güncelleme iyileştirdi). Üreten: `scripts/ilk11_guncelle.py`.

| Pazar | Maç | Log-loss farkı |
| --- | ---: | ---: |
| MS (1X2) | 5 | +0.0099 ±0.0143 |
| 2.5 Alt/Üst | 2 | +0.0012 ±0.0095 |
| KG | 2 | -0.0030 ±0.0001 |
| İY (1X2) | 5 | +0.0019 ±0.0032 |
