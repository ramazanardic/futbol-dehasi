# Faz 6: Ortak olasılık matrisi ve çoklu pazar motoru (2026-12-17)

Ölçümler: `reports/research/faz7_dogrulama.md` (Faz 7). Burada mimari ve üretime alınan parçalar anlatılır.

## Katman 1: Yarı bazlı ortak skor dağılımı — `quantfoot.models.ortak_matris`

```
P(MS=(H, A), İY=(h1, a1)) = P(MS) · P(İY | MS)
```

**Maç sonu tablosu.** Kalibre 1X2 ve 2,5 olasılığına oturtulmuş Dixon-Coles tablosudur.

**Yarılar.** Yarı Motoru'nun koşullu tablosundan gelir. Tablo ~190 bin maçtan öğrenildi; skor durumuna göre
tempo değişimini taşır. İkinci yarı skoru (H − h1, A − a1) olduğundan İY, 2Y ve MS aynı 4 boyutlu dağılımın
kenarlarıdır.

**Pazarlar.** Hepsi bu dağılımdan türetilir:
- 1X2
- Alt/Üst 1,5 – 5,5
- KG
- İki Yarıda KG
- İY ve 2Y 1X2
- İY 0,5 / 1,5 ve 2Y 0,5 / 1,5 (0,5 çizgisi bu fazda eklendi)
- İY/MS
- en olası 3 skor

**Tutarlılık.** `tutarlilik_hatasi` pazar kimliklerini denetler; ölçülen hata 1e-15, yani çapraz tutarsızlık
sıfır.

## Katman 2: Korner

Üretimdeki `korner_kart_piyasa` zaten bu yapıdadır: LightGBM Poisson + Negatif Binom (aşırı yayılım ~1,4).

Faz 7'de aynı yapı Faz 5 özellikleriyle yeniden kuruldu ve iki modelle kıyaslandı:
- Eski takım oranı modelinden iyi çıktı: 9,5 çizgisinde log-loss 0,6870 → 0,6850, ECE 0,023 → 0,002.
- Üretim modelinin kendi raporundaki değerle (0,6851) aynı seviyede. Test kümeleri farklı olduğu için bu kıyas
  yaklaşık.

Üretim modeli değiştirilmedi.

## Katman 3: Stacking + kalibrasyon — `quantfoot.models.stacking`

**Tabanlar.**
- Dixon-Coles: lig başına aylık walk-forward, `dc_walk_forward`.
- LightGBM: Faz 5 özellikleriyle, `ozellik_gbm`.
- Marjsız piyasa: açılış ya da kapanış fiyatı.

**Meta model.** Log-olasılıklar üzerinde L2 cezalı çok sınıflı lojistik regresyon. Bu, Dirichlet kalibrasyonunun
çok girdili hâlidir: tek adımda hem ağırlıklandırır hem kalibre eder. Meta model yalnız önceki blokların
örneklem dışı tahminleriyle eğitilir. Taban eksikse en geniş mevcut alt küme kullanılır.

Polymarket'in geçmiş verisi olmadığı için stacking'e giremez; Faz 3'teki canlı sinyal olarak kalır.

## Katman 4: LLM bağlam ve risk — `quantfoot.models.llm_baglam`

**Girdi.** Araştırma ajanı `arastirma.json` içindeki isteğe bağlı `baglam` alanına `BaglamRaporu` yazar
(Pydantic şeması). Her faktörde kaynak URL'si ve yayın zamanı zorunludur. Maçtan 60 dakika sonra yayımlanmış
faktör yok sayılır.

**Düzeltmenin sınırları.**
- Faktör başına 0,04 × şiddet log-odds.
- Toplam en fazla ±0,15 log-odds.
- Her olasılık en fazla ±3 puan değişir.

**Üretimdeki davranış.** `AGENTS.md`'ye göre kişisel yorum olasılığı değiştirmez. Bu yüzden üretimde düzeltme
yalnız **önizleme** olarak gösterilir. `no_bet` ya da yüksek risk güven kademesini PAS yapar.

## Çıktı: güven kademesi — `quantfoot.models.guven_kademesi`

**Kademeler.**
- Tier A: en az %75 isabet. Seçim ayrıca %80 konformal kümesinin tek elemanı olmalı.
- Tier B: en az %65.
- Tier C: en az %55.
- PAS: geri kalan her şey.

**Eşikler nasıl öğrenilir.** Eşik, isabetin olasılığa göre izotonik eğrisinden ve Wilson alt sınırından çıkar.
Faz 7'de her çeyrek yalnız geçmişle öğrenildi.

**Günlük rapor.** `scripts/gunun_maclari.py` içindeki `guven` adımı fiyatlı her maçta MS, 2,5 ve KG için en olası
seçimin kademesini yazar. Eşikler `data/calibration/guven_kademesi.json` dosyasından okunur (Kapanış Motoru
olasılıklarına göre öğrenildi). Araştırmayla çelişen seçim ve bağlam PAS'ı kademeyi PAS yapar.

Kademe bir **güven etiketidir, değer onayı değildir**. Resmî kasa onayı `AGENTS.md` kurallarıyla verilir.

## Üretime alınmayan parça

Stacking motorunun kendisi üretime alınmadı (Faz 7 kanıtı):
- Fiyatlı maçta kapanış fiyatını geçmiyor.
- T-60 sürümü açılış fiyatıyla eşit.

Fiyatsız maçta Dixon-Coles'a karşı ölçülen katkı Faz 7 raporundadır. Canlı kullanım için önce gölge kayıt
gerekir; `AGENTS.md` deney motorunun otomatik üretime alınmasını yasaklar.

## Canlı gölge kayıt (fiyatsız maç motoru)

Fiyatsız maç motoru (Dixon-Coles + LightGBM stacking) canlıda **yalnız kaydedilir**. Hiçbir rapora seçim, onay ya da
olasılık olarak girmez. Amaç, İlk Motor (`pro`) ve Kapanış ile aynı maçlarda ileriye dönük ölçmek.

- **Günlük paket** (`faz6-golge.yml`, `scripts/faz6_golge.py --adim hazirla`):
  - Veri: `data/matches.csv` ve en yeni sezon dosyalarındaki daha yeni maçlar.
  - Gün kapanışlı özellik durumu, son LightGBM modelleri (1X2, 2,5).
  - 2024-07'den beri walk-forward DC ve GBM tahminleri üzerinde eğitilen stacking meta modelleri.
  - Paket commit edilmez; actions/cache'e yazılır.
- **Saatlik kayıt** (`ileri-kayit.yml`):
  - `pro` kaydı olan ve başlamamış maçlar için DC ve DC+GBM olasılıkları `faz6_golge.jsonl` dosyasına eklenir.
  - Paketin eğitim sınırı gününde ya da öncesinde başlayan maç yazılmaz (sızıntı yok).
  - Ligde son iki yılda maçı olmayan takım için sayı uydurulmaz.
  - Takım adı eşleşmezse de kayıt yapılmaz.
- **Ölçüm** (`reports/ileri_kayit/FAZ6_GOLGE.md`): yalnız doğrulanmış sonuçlu ve bütün motorların kaydı olan ortak
  maçlarda log-loss ve Brier.

Üretime alma kararı en az 300 ortak maçtan sonra, örneklem dışı fayda ve kalibrasyon görüldüğünde ve yalnız insan
onayıyla verilir.
