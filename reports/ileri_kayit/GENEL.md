# İleriye dönük kayıt: tüm dönem

Maçlar başlamadan önce kaydedilen tahminlerin gerçek sonuçlarla karşılaştırması. Kaynak: `data/ileri_kayit/`, üreten: `scripts/ileri_kayit.py` (`ileri-kayit` iş akışı). Haftalık dosyalar: `haftalik/`. Aynı anda kaydedilen oran kıyası: [PIYASA.md](PIYASA.md). Pazar pazar kör test: [KOR_PAZAR.md](KOR_PAZAR.md).

**Maç önü veri kanıtı:** ESPN ilk 11 105 maç (mevki bilgisi kullanılabilir 78 maç); Premier League FPL durum bilgisi 4 maç. Ham gözlemler `mac_onu.jsonl` dosyalarında; tahmin başarısı sayımına dahil değil.

Pro Motoru maç öncesi 1X2 kaydı: 103. Sonuçlanan ortak maç: 79. Ortak maçlarda log-loss (Pro / Kapanış): 1.0046 / 0.9506.

**Pro ek lig deneyi:** 3 zaman damgalı kayıt (ARG: 1, USA: 2). Yalnız önceki skorlar; ana performansa ve seçimlere dahil değildir. Ham kayıt: `pro_golge.jsonl`.

Kayıtlı maç: 418, sonucu doğrulanan: 132, sonuç bekleyen ya da ESPN'de bulunamayan: 286. Seçim: 371.
İlk yarı skoru doğrulanan: 132/132 (İY, İY/MS ve yarı seçimleri yalnız bunlarda sonuçlanır).
Çalışma: 37; Nesine erişilemeyen: 0; ESPN günü okunamayan: 0.
Son sonuç turu (2026-12-12T21:34:32+00:00): 252 arandı, 1 eklendi; 251 bitmiş ESPN maçına eşleşmedi, 0 skor teyidi yok, 0 özet erişim hatası.

> **Örneklem küçük (132 maç).** Aşağıdaki farklar şanstan ayırt edilemeyebilir; yorum için en az ~300 sonuçlanmış maç bekle. İsabetin yanındaki ± 95% aralıktır.

## Pazar bazında isabet ve kalibrasyon

İlk kayıtlar kullanılır. Yarı Motoru, Kapanış Motoru’nun skor dağılımını kullanır. Son iki sütun yalnızca her iki tarafta da fiyat veya tahmin bulunan aynı maçları karşılaştırır. Brier ve log-loss için düşük değer daha iyidir.

| Motor | Pazar | Maç | İsabet | Brier | Log-loss | Ortak maç | Ortak log-loss (motor / piyasa) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Kapanış | MS (1X2) | 132 | %55.3 ±8.5 | 0.565 | 0.952 | 132 | 0.952 / 0.953 |
| Kapanış | 1.5 Alt/Üst | 130 | %80.0 ±6.9 | 0.302 | 0.470 | - | - |
| Kapanış | 2.5 Alt/Üst | 130 | %61.5 ±8.4 | 0.462 | 0.653 | 88 | 0.672 / 0.679 |
| Kapanış | 3.5 Alt/Üst | 130 | %66.2 ±8.1 | 0.456 | 0.648 | - | - |
| Kapanış | KG | 130 | %56.2 ±8.5 | 0.479 | 0.671 | - | - |
| Kapanış | Ev 1.5 Üst | 130 | %61.5 ±8.4 | 0.456 | 0.647 | - | - |
| Kapanış | Dep 1.5 Üst | 130 | %66.9 ±8.1 | 0.426 | 0.614 | - | - |
| Yarı | İY (1X2) | 132 | %42.4 ±8.4 | 0.627 | 1.032 | - | - |
| Yarı | 2Y (1X2) | 19 | %47.4 ±22.5 | 0.543 | 0.905 | - | - |
| Yarı | İY/MS | 132 | %36.4 ±8.2 | 0.775 | 1.810 | - | - |
| Yarı | İY 1.5 Üst | 130 | %60.8 ±8.4 | 0.472 | 0.664 | - | - |
| Yarı | 2Y 1.5 Üst | 130 | %53.8 ±8.6 | 0.488 | 0.680 | - | - |
| Yarı | İki Yarıda KG | 130 | %89.2 ±5.3 | 0.191 | 0.341 | - | - |
| Yarı | 5.5 Alt/Üst | 91 | %87.9 ±6.7 | 0.204 | 0.351 | - | - |
| Yarı | 6.5 Alt/Üst | 91 | %97.8 ±3.0 | 0.041 | 0.094 | - | - |
| Yarı | İY skoru | 91 | %25.3 ±8.9 | 0.841 | 2.082 | - | - |
| Yarı | 2Y skoru | 91 | %24.2 ±8.8 | 0.865 | 2.280 | - | - |

### Kalibrasyon: MS (her seçim ayrı) (ortalama sapma %3.7)

| Band | n | Tahmin | Gerçekleşen |
| --- | ---: | ---: | ---: |
| %0-10 | 8 | %7.2 | %0.0 |
| %10-20 | 60 | %16.4 | %11.7 |
| %20-30 | 155 | %25.1 | %23.2 |
| %30-40 | 62 | %34.4 | %38.7 |
| %40-50 | 44 | %45.8 | %45.5 |
| %50-60 | 32 | %54.5 | %65.6 |
| %60-70 | 25 | %64.3 | %68.0 |
| %70-80 | 8 | %74.1 | %62.5 |
| %80-90 | 2 | %86.8 | %100.0 |

### Kalibrasyon: 2.5 Üst (ortalama sapma %5.3)

| Band | n | Tahmin | Gerçekleşen |
| --- | ---: | ---: | ---: |
| %30-40 | 1 | %36.0 | %0.0 |
| %40-50 | 29 | %47.0 | %41.4 |
| %50-60 | 57 | %54.6 | %56.1 |
| %60-70 | 33 | %65.2 | %60.6 |
| %70-80 | 8 | %73.3 | %100.0 |
| %80-90 | 2 | %80.9 | %100.0 |

### Kalibrasyon: KG Var (ortalama sapma %2.9)

| Band | n | Tahmin | Gerçekleşen |
| --- | ---: | ---: | ---: |
| %40-50 | 11 | %46.8 | %63.6 |
| %50-60 | 83 | %55.5 | %54.2 |
| %60-70 | 33 | %63.8 | %63.6 |
| %70-80 | 3 | %72.2 | %100.0 |

## Seçimler: CLV ve sanal kâr/zarar (sabit 1 birim)

CLV: alınan oran × kapanış adil olasılığı − 1 (pozitif = kapanıştan iyi fiyat alındı). Uzun vadede kârı en iyi öngören ölçü budur; kâr/zarar çok daha gürültülüdür.

| Tür | Seçim | Sonuçlanan | Tutan | Ort. oran | Kâr (birim) | ROI | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 3 | 0 | 0 | - | +0.00 | - | −%29.50 (n 1) |
| Maç başına en güvenli tercih (Pas, oynanmaz) | 365 | 143 | 77 | 1.64 | -25.18 | −%17.6 ±12.8 | −%18.41 ±0.53 (n 293) |
| Motor değerli seçimi (≥ %3 avantaj) | 3 | 0 | 0 | - | +0.00 | - | −%29.50 (n 1) |

### 1,80 dahil, 5,00 hariç seçimler

Aynı seçim farklı türlerde yer alabilir. Satırlar toplanmaz. İsabet ve ROI yalnız sonuçlanan seçimleri, CLV ise sonraki fiyatı bulunan seçimleri kapsar. Az sayıda seçimden kalıcı avantaj çıkarılamaz.

| Tür | Sonuçlanan | İsabet | ROI | CLV sayısı | Ort. CLV |
| --- | ---: | ---: | ---: | ---: | ---: |
| Değer listesi (Nesine > keskin adil) | 0 | - | - | 1 | −%29.50 |
| Maç başına en güvenli tercih (Pas, oynanmaz) | 9 | %22.2 | −%44.4 | 48 | −%19.12 |
| Motor değerli seçimi (≥ %3 avantaj) | 0 | - | - | 1 | −%29.50 |

> Sonuçlanan seçim 200'den az olan türlerde ROI tamamen şansa açık; ± aralığı sıfırı içeriyorsa kâr da zarar da kanıt değildir.

## İlk 11 güncellemesi

Geç veya zamanı doğrulanamayan 18 maç ölçüm dışında. Maç öncesi ilk 11 kaydı olan maç: 126; eksik etkisi uygulanan (fiyat ilk 11'den önce alınmış ve düzenli oyuncu eksiği var): 3. Fark: güncel tahminin log-loss'u − ilk tahminin (negatif = güncelleme iyileştirdi). Üreten: `scripts/ilk11_guncelle.py`.

| Pazar | Maç | Log-loss farkı |
| --- | ---: | ---: |
| MS (1X2) | 3 | +0.0031 ±0.0077 |
| 2.5 Alt/Üst | 2 | +0.0012 ±0.0095 |
| KG | 2 | -0.0030 ±0.0001 |
| İY (1X2) | 3 | +0.0035 ±0.0033 |
