# Nesine – Pinnacle değer listesi

Amaç: Nesine oranı, keskin piyasanın (Pinnacle; yoksa Betfair/Smarkets/Matchbook borsası) marjsız adil oranından
yüksek olan seçimleri her gün listelemek. Kod: `src/quantfoot/markets/nesine_deger.py`, komut:
`python scripts/nesine_deger.py`, ölçüm: `python scripts/nesine_deger_backtest.py` (sayılar `nesine_deger.json`).

## Geçmiş ölçüm (vekil veri)

Geçmiş Nesine oranı yok. Aynı mantık football-data.co.uk arşivinde ölçüldü: adil olasılık Pinnacle ön kapanış
fiyatından (power devig), yumuşak oran olarak Bet365 (Nesine'ye en yakın tek büro, medyan marj %6,4) ve üst sınır
olarak piyasanın en yüksek oranı. Eşik 2019-07..2022'de bakıldı, 2023+ dokunulmamış test. Oran ≥ 1,30.

MS, 2023+ (test):

| Yumuşak oran | Eşik | Seçim | Maç payı | Getiri (±%95) | CLV (±%95) |
| --- | --- | --- | --- | --- | --- |
| Bet365 | %2 | 76 | %0,34 | -%12 (±36) | +%0,6 (±2,3) |
| Bet365 | %4 | 38 | %0,17 | -%27 (±49) | +%2,5 (±3,7) |
| En yüksek | %2 | 3.681 | %16 | -%0,4 (±5,3) | +%2,4 (±0,4) |
| En yüksek | %4 | 1.255 | %5,6 | -%2,5 (±10) | +%3,6 (±0,7) |

2,5 Alt/Üst, 2023+: Bet365 %2 eşikte 35 seçim, getiri -%35 (±34), CLV +%2,7 (±2,7); en yüksek oran %2 eşikte 687
seçim, getiri +%4,2 (±7,9), CLV +%2,7 (±0,6).

## Sonuç

- ~%6 marjlı tek bir büronun oranı Pinnacle'ın adil oranını çok nadiren geçiyor (maçların ~%0,2–0,3'ü). Nesine'nin
  marjı genelde bundan yüksek olduğu için günlük listede az sayıda seçim beklenmeli; çoğu gün "Pas" doğaldır.
- Seçimlerin getirisi hiçbir satırda sıfırdan istatistiksel olarak ayrılmıyor (örneklem küçük, aralık geniş).
  Kapanışa karşı kazanç (CLV) ise eşik %2 ve üstünde pozitif: seçilen oranlar kapanışta ortalama daha kötü fiyata
  iniyor. Uzun vadede tek güvenilir ölçü budur; tek tek seçimler garanti değildir.
- Bu ölçümde varsayılan eşik %2 idi; bugünkü eşik %4 (`markets/selection_policy.py`), üst sınır %50 (üstü çoğunlukla yanlış eşleşme veya eski fiyat).

## Canlı kullanım ve sınırlar

- Nesine bülteni `bulten.nesine.com/api/bulten/getprebultenfull` adresinden, giriş olmadan okunur. Bu ölçümün
  yapıldığı bulut makinesinden adrese erişim engelli olduğu için canlı uç nokta burada denenemedi; ayrıştırıcı kayıtlı
  biçimle test edildi. Erişim yoksa komut nedeni yazar.
- Keskin fiyat `data/global_odds/latest/references.json` dosyasından gelir. 2026/27 football-data dosyalarında
  Pinnacle sütunu yok; Pinnacle yalnız `THE_ODDS_API_KEY` tanımlıysa gelir, yoksa borsa orta fiyatı kullanılır.
- 2 saatten eski keskin fiyat (ölçüm sırasında 12 saatti), 3 saatten fazla saat farkı olan veya ad benzerliği düşük eşleşmeler atlanır.
- Şimdilik yalnız MS ve 2,5 Alt/Üst (iki tarafta da keskin fiyatı olan pazarlar).
