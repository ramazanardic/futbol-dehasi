# Gerçek xG ilk motoru iyileştiriyor mu?

Sonuç: Evet. Understat'ın gerçek xG'si, bugün kullanılan şut tahmininden (şut + isabetli şut) anlamlı olarak daha iyi
tahmin veriyor. Bu yüzden fiyatsız maçlarda kullanılan ilk motora bağlandı ve açık. Piyasa fiyatını geçmiyor;
Kapanış Motoru ve değer listesi değişmedi.

## Veri

- Kaynak: Understat maç xG'si. Understat sitesi şu an bakımda ("We will come back soon"), bu yüzden geçmiş, aynı
  Understat şutlarının ücretsiz worldfootballR_data GitHub arşivinden alındı (şutlar maç başına toplandı).
- Kapsam: 6 lig, 2014/15'ten 14 Eylül 2025'e, 22.698 maç: Premier League (E0), La Liga (SP1), Bundesliga (D1),
  Serie A (I1), Ligue 1 (F1), Rusya Premier Ligi (RUS). Takım adlarının tamamı `matches.csv` adlarıyla eşleşti.
- Dosya: `data/xg/understat_maclar.csv.gz`. `xg-guncelle` işi her gün Understat'ı dener (site açılınca bu sezon ve
  geçen sezon gelir), pazartesileri arşivi de indirir.
- Başka ücretsiz kaynak yok: FBref'in xG'si artık yok, FotMob repoda bilerek kapalı, diğerleri ücretli ya da üyelik ister.

## Test

Hibrit Dixon-Coles her lig için haftada bir, yalnız o güne kadarki maçlarla yeniden kuruldu (sızıntı yok).
xG ağırlığı 2019/20 – 2020/21'de seçildi, ölçüm 2021/22'den sonrası (10.789 maç; %77'sinde gerçek xG var, kalanında
şut tahmini).

| | şut tahmini | gerçek xG (ağırlık 0,75) | fark ve %95 güven aralığı |
|---|---|---|---|
| 1X2 RPS (düşük iyi) | 0,20145 | 0,20020 | −0,00126 (−0,00170 – −0,00080) |
| Gol log-olabilirliği | −2,9221 | −2,9129 | +0,0092 (+0,0066 – +0,0118) |
| 2.5 Alt/Üst log-loss | −0,6809 | −0,6781 | +0,0028 (+0,0011 – +0,0045) |

Lig bazında RPS farkı: SP1 −0,0020, D1 −0,0016, I1 −0,0012, F1 −0,0011, E0 −0,0010, RUS +0,0002 (fark yok).

Piyasa ile karışım: hem şut tahmini hem gerçek xG için doğrulamada seçilen model payı 0. Yani Pinnacle'ın erken ve
kapanış fiyatına model eklemek tahmini iyileştirmiyor; fiyatlı maçlar Kapanış Motoru'nda kalmalı.

## Üretime bağlantı

- `quantfoot.data.xg_arsiv.real_xg_lookup`: ilk motorun oynanmış maçlarını Understat maçlarıyla aynı gün (±1) ve
  aynı skordan oylayarak eşler; eşleşmeyen maçta şut tahmini kalır.
- `open_matchday.parse_results_csv` bunu Premier League, La Liga, Bundesliga, Serie A ve Ligue 1'de kullanır
  (Rusya ligi ilk motorun lig listesinde yok). Kapatmak için `QUANTFOOT_GERCEK_XG=0`.
- Not: İlk motor yalnız bu sezonun maçlarını kullanıyor. Understat bakımda olduğu sürece 2026/27 maçlarının xG'si
  yok, yani etki Understat yeniden açılıp günlük iş veriyi çekmeye başlayınca görülecek. O zamana kadar davranış
  bugünküyle aynı.
- xG ağırlığı değiştirilmedi.

Betik: `scripts/xg_etki_olcum.py`, sonuç `reports/research/xg_etki.json`.
