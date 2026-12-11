# Yarı Motoru: yüksek oranlı yarı pazarları (11 Aralık 2026)

Pazarlar: İY/MS (özellikle 2/1, 1/2, 1/0, 0/1, 2/0, 0/2), iki yarıda karşılıklı gol, 5.5 Üst, İY skoru, 2. yarı skoru.
Kod: `src/quantfoot/models/yari_motoru.py`. Ölçüm: `scripts/yari_motoru_backtest.py` (sayılar `yari_motoru.json`).
Tek maç / bülten: `scripts/yari_tahmin.py`. 11 Ara denetimi (16 sürüm, 2026/27 kalibrasyonu, 6.5 Üst):
`yari_motoru_denetim.md`.

## Yöntem

Ortak dağılım iki parçanın çarpımı: P(MS skoru) × P(İY skoru | MS skoru). İkinci yarı skoru = MS − İY.

1. **Maç skoru: Kapanış Motoru.** Pinnacle 1X2 ve 2.5 Alt/Üst fiyatına oturtulmuş skor tablosu. 2020+ maçlarda bu
   tablo 2-2'yi az (%4.7 tahmin, %5.4 gerçek), 0-0'ı ve 3-1/4-1'i fazla, 5.5 Üst'ü fazla (%6.1, %5.5) gösteriyordu.
   Geçmiş sezonlardan öğrenilen 26 skor hücresi çarpanı uygulanıyor, sonra tablo yine Pinnacle 1X2, 2.5 Üst ve
   kalibre KG'ye oturtuluyor. Yani bu üç pazar Kapanış Motoru ile birebir aynı; değişen gol çizgisi uçları ve skorlar.
2. **İY skoru | MS skoru: veriden.** 2000'den beri İY skoru olan ~199 bin maçta her MS skoru için İY skoru
   sayılıyor (MS 7-7'ye kadar), 20 sözde-maçla binom bölüşüme (iki yarı bağımsız Poisson) büzülüyor. Bu tablo
   devre arası skoruna bağlı 2. yarıyı (geride kapatan daha çok atar; Dixon & Robinson 1998, Heuer & Rubner 2012)
   ayrı bir model kurmadan taşıyor.
3. **Dönem düzeltmesi.** İY gol payı arttı (2018: %43.1, 2022+: ~%44.8; uzayan uzatmalar 2. yarıyı büyüttü) ve
   geri dönüşler eski veride az. Tablo son 3 sezonun payına ve lig payına (800 sözde-golle büzülmüş) üstel
   eğilimle taşınıyor; ardından 9 İY/MS hücre çarpanı son 3 sezonun gerçek frekansına oturtuluyor (her MS skoru
   içinde yeniden normalize, yani MS dağılımı bozulmuyor). Son veride çarpanlar 1/2 için ~1.09, 2/1 için ~1.11.

Denenip alınmayanlar: takımın kendi İY gol payı (40 ve 120 sözde-golle; İY/MS +0.0011, İY skoru +0.0015 kötü),
favori bandına göre ayrı tablo (fark yok), 5.5 Üst için tek parametreli kuyruk inceltme (5.5'te iyi ama iki yarıda
KG'yi bozuyor; hücre çarpanı ikisini birden düzeltiyor), zaman ağırlıklı sayım (İY/MS'de fark yok).

## Doğrulama

Sızıntısız ileri-yürüyen: her sezon yalnız önceki maçlarla kurulan parametrelerle. Test: 2020/21–2025/26,
Pinnacle 1X2 + 2.5 fiyatı olan 41.995 maç (fiyat: football-data'nın topladığı anda Pinnacle, kapanış değil).
Fark: Yarı Motoru − karşılaştırılan, log-loss, 1000 bootstrap %95 aralık; eksi daha iyi.

| Pazar | Bağımsız yarılar | Eski motor* | Yarı Motoru | Fark (bağımsız) | Fark (eski) |
|---|---|---|---|---|---|
| İY/MS (9) | 1.88394 | 1.88251 | **1.88244** | −0.0015 [−0.0020, −0.0010] | −0.0001 [−0.0005, +0.0004] |
| İY skoru | 1.89725 | 1.89732 | **1.89700** | −0.0003 [−0.0007, +0.0002] | −0.0003 [−0.0009, +0.0002] |
| 2Y skoru | 2.04860 | 2.04855 | **2.04745** | −0.0012 [−0.0016, −0.0007] | −0.0011 [−0.0016, −0.0006] |
| İki yarıda KG | 0.19867 | 0.19864 | **0.19864** | −0.00003 [−0.00007, +0.00001] | 0.0000 [−0.00005, +0.00005] |
| 5.5 Üst | 0.20495 | 0.20530 | **0.20471** | −0.0002 [−0.0005, −0.00003] | −0.0006 [−0.0009, −0.0003] |

\* Eski motor = `markets/yuksek_oran_modeli` (durum-bağımlı 2. yarı + favori kovası hücre çarpanı). Kalibrasyon
dosyası 28 Kas'ta bu test dönemini de görerek kuruldu, yani eski motorun sayıları kendi lehine iyimser.

Ortalama tahmin / gerçek (%):

| | 1/2 | 2/1 | 1/0 | 0/1 | 2/0 | 0/2 | İki yarıda KG | 5.5 Üst |
|---|---|---|---|---|---|---|---|---|
| Yarı Motoru | 2.26 | 2.63 | 5.28 | 14.93 | 5.01 | 11.06 | 4.93 | 5.53 |
| Gerçek | 2.32 | 2.66 | 5.41 | 14.54 | 5.21 | 10.99 | 5.07 | 5.53 |
| Bağımsız yarılar | 1.81 | 2.29 | 4.85 | 14.64 | 4.85 | 11.11 | 4.91 | 6.06 |

Geri dönüşler favori farkına göre (MS olasılığı farkı; Yarı Motoru / bağımsız / gerçek, %):

| Seçim | Fark | n | Yarı Motoru | Bağımsız | Gerçek |
|---|---|---|---|---|---|
| 2/1, ev favori | 0.0–0.2 | 11835 | 2.59 | 2.28 | 2.53 |
| 2/1, ev favori | 0.2–0.4 | 9426 | 3.06 | 2.66 | 2.95 |
| 2/1, ev favori | 0.4+ | 7299 | 3.53 | 3.03 | 3.59 |
| 1/2, dep favori | 0.0–0.2 | 7689 | 2.87 | 2.31 | 3.10 |
| 1/2, dep favori | 0.2–0.4 | 3504 | 3.47 | 2.79 | 3.51 |
| 1/2, dep favori | 0.4+ | 2307 | 3.95 | 3.17 | 3.77 |

İki yarıda KG beş dilimde: tahmin 2.9 / 3.9 / 4.7 / 5.6 / 7.5, gerçek 3.4 / 4.3 / 4.9 / 5.4 / 7.4 (en düşük dilimde
hafif düşük). 5.5 Üst beş dilimde: 2.4 / 3.7 / 4.8 / 6.4 / 10.4, gerçek 2.1 / 3.6 / 4.9 / 6.2 / 10.8.

## Ne anlama geliyor

- Bağımsız yarı varsayımı geri dönüşleri (1/2, 2/1) ~%20–25 düşük gösteriyor. Bu bir modelin "2/1 değerli"
  demesini en sık bozan hata; Yarı Motoru bunu kapatıyor.
- Kazançlar küçük sayılar (log-loss'ta binde 1–2) ama tutarlı ve büyük örneklemde anlamlı. Bu pazarlarda bilgi
  sınırı Pinnacle fiyatı: devre arası dinamiği fiyatın söylediğinin ancak ince ayarı.
- **Getiri ölçülemedi.** Arşivde İY/MS, İY skoru, 2Y skoru, iki yarıda KG ve 5.5 Üst oranı yok; ücretsiz kaynak
  bulunamadı. 2/1'in adil oranı tipik maçta ~30–40; bayilerin 18–27 vermesi %30+ marj demek. Değer ancak bayi oranı
  `yari_tahmin.py`'nin yazdığı "en az" oranı geçtiğinde vardır; çoğu maçta geçmez. Hiçbir çıktı garanti değildir.

## Kullanım

    python scripts/yari_tahmin.py --pinnacle 2.10 3.40 3.60 --pinnacle-ou25 1.95 1.90 --lig T1 \
        --oran "İY/MS 2/1=21" --oran "İki Yarıda KG Var=6.50"
    python scripts/yari_tahmin.py --bulten --lig E0 --lig T1

Parametreleri yenilemek: `python scripts/yari_motoru_backtest.py --fit` (data/calibration/yari_motoru.json).
