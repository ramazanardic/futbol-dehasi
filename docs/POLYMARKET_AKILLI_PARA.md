# Polymarket akıllı para motoru (Faz 3)

Polymarket artık yalnız fiyat çeken bir kaynak değil; her maç için üç sinyal grubu üretir. Hiçbiri örneklem dışı
fayda ölçülmeden olasılığa ya da tercihe karışmaz (AGENTS.md: deney motoru otomatik üretime alınmaz).

| Sinyal | Nerede | Ne ölçer |
|---|---|---|
| Likidite ağırlığı (0–1) | `quantfoot.markets.akilli_para.likidite_agirligi` | Spread ≤ %4, derinlik ≥ 1.500 $, hacim ≥ 5.000 $ kapıları; üstünde spread, ±3 sent derinlik ve hacimden doygun çarpım. Sığ/geniş aralıklı piyasa 0. |
| Çapraz sapma | `akilli_para.capraz_sapma` | 1X2'de Polymarket − keskin büro (power devig), iç model − keskin, Polymarket − iç model (puan). Polymarket ile keskin fark yarım spread'i (en az 1 puan) aşarsa `akilli_para_yonu`. |
| Momentum | `akilli_para.momentum` | CLOB `/prices-history` ile son 24/6/1 saat olasılık kayması ve üç pencerenin yön tutarlılığı (`data.polymarket.fetch_price_history_deltas`, maç önü 24 saat). |
| Sezon motivasyonu | `quantfoot.markets.motivasyon` | Şampiyonluk, ilk 4, küme düşme, tur atlama sözleşmelerinin evet fiyatı `p`; skor = en belirsiz hedefin `4·p·(1−p)` değeri (0 = hedefsiz/işi bitmiş, 1 = tamamen açık). |

## Ölçüm

* **Kör test** (`evaluation/poly_kor.py`, `poly-para-akisi` işi): maçtan en az 30 dk önce dondurulan kayıtlarda
  `poly-price-flow-v2` sürümü dört kolu aynı maçlarda kıyaslar: keskin fiyat modeli, sabit %20 Polymarket karışımı,
  para akışı kolu ve **likidite kolu** (Polymarket ağırlığı `0,4 × likidite ağırlığı`; 0,5 ağırlıkta sabit kolla
  aynı). Kayıt ayrıca çapraz sapmayı ve 24/6/1 saat momentumunu taşır. Rapor: `data/poly_radar/kor_rapor.md`.
* **Gölge kayıt** (`data/ileri_kayit/<ay>/polymarket_golge.jsonl`): her 15 dakikalık dilimde `akilli_para`
  alanı (likidite ağırlığı, derinlik, Polymarket olasılığı, momentum).
* **Motivasyon** (`scripts/poly_motivasyon.py` → `data/poly_radar/motivasyon.json`, 6 saatte bir).

Likidite ağırlığının biçimi (doygunluk ölçekleri taban kapıların 10 katı) bir tasarım kararıdır; bu yüzden üretim
olasılığına değil, kör testin ayrı koluna bağlıdır. Kol, sabit kolu yeterli örneklemde log-loss'ta geçmedikçe
kullanılmaz.

## Diğer piyasa ve veri kaynakları (durum)

| Kaynak | Durum |
|---|---|
| Kalshi | `markets/kalshi_client.py`, `scripts/kalshi_tarama.py`; `poly_para_akisi` aynı tekil pazarda çift borsa karşılaştırması yapar. |
| Betfair/Smarkets/Matchbook borsası | `data/sharp_sources.py`, keskin fiyat sırası (Pinnacle → borsa → football-data). |
| Pinnacle kapanış ve Asya handikapı | The Odds API (`global-odds` işi) ve football-data `PSC*`/`AHC*` sütunları. |
| Understat / football-data xG | `data/xg_arsiv.py` (`xg-guncelle` işi). FBref erişimi `soccerdata_bridge` üzerinden isteğe bağlıdır. |
| Open-Meteo hava durumu | `data/weather.py` (anahtarsız; şiddetli yağmur/rüzgâr/kar uyarısı, rapor notu). |
| Hakem istatistikleri | `data/rfef_referees.py`, `data/avrupa_eksik_hakem.py`, korner/kart modeli. |

Yeni bir kaynak ancak aynı kör test düzeninde ölçülebilir katkı gösterirse olasılığa bağlanır.
