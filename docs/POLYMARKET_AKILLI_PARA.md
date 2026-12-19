# Polymarket akıllı para motoru (Faz 3)

> **Not (Aralık 2026):** `poly-para-akisi` radarı, kör test (`poly_kor`), motivasyon ve Kalshi kaydı sadeleştirmede
> kaldırıldı; `data/poly_radar/` geçmiş veri olarak kalır. `polymarket_golge.jsonl` gölge kaydı da durduruldu: Polymarket fiyatının motora katkısı hiç ölçülmedi, tek okuyan
> ölçümde (`scripts/gec_fiyat_olcum.py`) yön sinyalinin CLV'si eksi çıktı. Geçmiş satırlar defterde kalır; `polymarket_takip.py --kaydet` elle yazabilir.

Polymarket artık yalnız fiyat çeken bir kaynak değil; her maç için üç sinyal grubu üretir. Hiçbiri örneklem dışı
fayda ölçülmeden olasılığa ya da tercihe karışmaz (AGENTS.md: deney motoru otomatik üretime alınmaz).

| Sinyal | Nerede | Ne ölçer |
|---|---|---|
| Likidite ağırlığı (0–1) | `quantfoot.markets.akilli_para.likidite_agirligi` | Spread ≤ %4, derinlik ≥ 1.500 $, hacim ≥ 5.000 $ kapıları; üstünde spread, ±3 sent derinlik ve hacimden doygun çarpım. Sığ/geniş aralıklı piyasa 0. |
| Çapraz sapma | `akilli_para.capraz_sapma` | 1X2'de Polymarket − keskin büro (power devig), iç model − keskin, Polymarket − iç model (puan). Polymarket ile keskin fark yarım spread'i (en az 1 puan) aşarsa `akilli_para_yonu`. |
| Momentum | `akilli_para.momentum` | CLOB `/prices-history` ile son 24/6/1 saat olasılık kayması ve üç pencerenin yön tutarlılığı (`data.polymarket.fetch_price_history_deltas`, maç önü 24 saat). |

## Ölçüm

* **Kör test** (kaldırıldı; eski `evaluation/poly_kor.py`, `poly-para-akisi` işi): maçtan en az 30 dk önce dondurulan kayıtlarda
  `poly-price-flow-v2` sürümü dört kolu aynı maçlarda kıyaslar: keskin fiyat modeli, sabit %20 Polymarket karışımı,
  para akışı kolu ve **likidite kolu** (Polymarket ağırlığı `0,4 × likidite ağırlığı`; 0,5 ağırlıkta sabit kolla
  aynı). Kayıt ayrıca çapraz sapmayı ve 24/6/1 saat momentumunu taşır. Rapor: `data/poly_radar/kor_rapor.md`.
* **Gölge kayıt** (durduruldu; geçmiş `data/ileri_kayit/<ay>/polymarket_golge.jsonl`): her 15 dakikalık dilimde `akilli_para`
  alanı (likidite ağırlığı, derinlik, Polymarket olasılığı, momentum).
* **Motivasyon** (kaldırıldı; geçmiş çıktı `data/poly_radar/motivasyon.json`).

Likidite ağırlığının biçimi (doygunluk ölçekleri taban kapıların 10 katı) bir tasarım kararıdır; bu yüzden üretim
olasılığına değil, kör testin ayrı koluna bağlıdır. Kol, sabit kolu yeterli örneklemde log-loss'ta geçmedikçe
kullanılmaz.

## Diğer piyasa ve veri kaynakları (durum)

| Kaynak | Durum |
|---|---|
| Kalshi | Radar ve kayıt (`kalshi_client`, `kalshi_tarama`, `poly_para_akisi`) Aralık 2026'da kaldırıldı; geçmiş veri `data/` altında. |
| Betfair/Smarkets/Matchbook borsası | `data/sharp_sources.py`, keskin fiyat sırası (Pinnacle → borsa → football-data). |
| Pinnacle kapanış ve Asya handikapı | The Odds API (`global-odds` işi) ve football-data `PSC*`/`AHC*` sütunları. |
| Understat / football-data xG | `data/xg_arsiv.py` (`xg-guncelle` işi). FBref erişimi `soccerdata_bridge` üzerinden isteğe bağlıdır. |
| Open-Meteo hava durumu | `data/weather.py` (anahtarsız; şiddetli yağmur/rüzgâr/kar uyarısı, rapor notu). |
| Hakem istatistikleri | `data/rfef_referees.py`, `data/avrupa_eksik_hakem.py`, korner/kart modeli. |

Yeni bir kaynak ancak aynı kör test düzeninde ölçülebilir katkı gösterirse olasılığa bağlanır.
