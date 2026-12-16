# Faz 5: Zamana sadık özellik katmanı (2026-12-16)

Kod: `src/quantfoot/features/ozellik_katmani.py`. Üretim: `python scripts/ozellik_uret.py`. Katkı ölçümü:
`python scripts/ozellik_ablasyon.py`.

## Sızıntı kuralı

Her maçın özellikleri yalnız **önceki günlerde** biten maçlardan hesaplanır. Bir günün bütün maçlarının
özellikleri çıkarılır, sonuçlar ancak gün kapanınca duruma eklenir. Canlı tahmin aynı `OzellikDurumu.ozellik`
yöntemini kullanır; eğitim ile üretim arasında kod farkı yoktur. Testler bunu sınar
(`tests/test_ozellik_katmani.py`): gelecekteki bir sonucu değiştirmek geçmişteki hiçbir özelliği değiştirmez.

## Katmanlar (140 özellik, 134'ü T-60 uyumlu)

| Katman | Ön ek | İçerik | Kapsama |
|---|---|---|---:|
| Dinamik güç | `gc_` | lig kademesi ve ev avantajı ayarlı Elo, Pi, Glicko-2 (belirsizlik dahil), hücum/savunma katsayısı | %99,5 |
| Zaman ağırlıklı form | `fm_` | 3/5/10/20 maç, ağırlık 0,85^i: gol, şut vekili xG, isabetli şut, korner üretim/izin, tempo, faul, puan; iç/dış saha ayrı; güçlü rakibe karşı direnç | %81,9 |
| Yarı tempo | `yr_` | 1. ve 2. yarı attığı/yediği; ilk 15 ve son 15 dakika golleri | %67,9 |
| Lig, motivasyon, yorgunluk | `lg_` | sıra, maç başı puan, lidere/ilk 4'e/düşme hattına uzaklık, hedefsizlik, son 7/14 günde maç (kupa dahil), dinlenme | %98,4 |
| Kadro, hakem, hava | `kh_` | canlı tahminde doldurulur, arşivde yok | %0 (geçmiş) |
| Piyasa | `pz_` | açılış 1X2 ve 2,5 (power marjsız); kapanış ve hareket T-60 dışı | %83,8 |

Bilinçli eksikler (uydurulmadı):

- Ölçülmüş xG yerine şut vekili kullanılıyor: `0,30·isabetli + 0,035·isabetsiz`.
- Gol dakikası yalnız eşleşen liglerde var.
- Yolculuk mesafesi ve derbi bilgisi arşivde yok.
- Hakem, sakatlık ve hava geçmişte yok. Bu bilgiler olasılığa modelin içinden değil, Faz 6'nın sınırlı LLM
  düzeltmesinden ve PAS bayrağından etki eder.
- Polymarket'in geçmiş verisi yok, bu yüzden eğitime giremez. Faz 3'teki canlı sinyal olarak kalır.

İsim farklı veri setleri (kupa takvimi, gol dakikaları) aynı gün ve aynı skorlu maçlarda isim benzerliği oylamasıyla
eşlenir. Birden çok kulübü kapsayan adlar (ör. Santos / Santos Laguna) tespit edilip dışarıda bırakılır.

## Ölçülen katkı (2023+ walk-forward LightGBM, 36.175 maç, log-loss; düşük iyi)

| Set | 1X2 | 2,5 Üst/Alt |
|---|---:|---:|
| Pinnacle kapanışı (üst sınır) | 0,99862 | 0,67359 |
| Açılış fiyatı | 1,00088 | 0,67609 |
| Güç | 1,01892 | 0,68788 |
| + form | 1,01594 | 0,68278 |
| + yarı | 1,01603 | 0,68289 |
| + lig/yorgunluk | 1,01604 | 0,68189 |
| + açılış fiyatı | 1,00181 | 0,67773 |

Sonuç: form katmanı gerçek katkı veriyor. Yarı ve lig katmanları 1X2'de katkı vermiyor, 2,5'te küçük bir katkı
var. Hiçbir istatistik seti açılış fiyatını geçemiyor.

## Favori yanılgısı

Açılış favorisinin olasılık dilimlerinde piyasa iyi kalibre çıktı. Örneğin %75+ dilimde fiyat %81,2 diyor,
gerçekleşen %82,5. İstatistik modeli ise favoriyi **küçümsüyor** (aynı dilimde %75,8 diyor).

Yani veride "favoriye fazla güvenme" yanılgısı piyasada yok. Saf istatistik modeli tersine, favoriye fazla
şüpheyle bakıyor. Bu yüzden favori/sürpriz kararı fiyatla birleştirilmiş, kalibre topluluğa bırakılır (Faz 6);
elle bir "sürpriz" ağırlığı eklenmez.
