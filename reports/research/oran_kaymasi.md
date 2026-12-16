# Oran kayması: erken giriş sinyali

> 16 Aralık 2026: 2,5 gol oranı kayması modelinde ev sahibi Elo beklentisi artık 2,5 Üst olasılığıyla karşılaştırılmıyor. Aynı 2019-07–2022 eğitim aralığıyla, 2023+ dönemde 22.425 maçta birleşik logit kayması MSE'si 0,0145816 → 0,0145920 oldu (yaklaşık %0,072 daha yüksek). Bu bir doğruluk artışı değil, girdi anlamı düzeltmesidir. Aşağıdaki 2,5 sonuçları eski sürümün ölçümüdür. Yalnız 2,5 model dosyaları önceki 2026-12-12 eğitim kesimiyle yeniden üretildi; günlük MS modeli değişmedi.

Soru: Pinnacle'ın erken fiyatından kapanışa olasılık nereye kayacak? Kayacağı yöne erken girmek kapanışa karşı
kazanç (CLV) getirir. Kod: `src/quantfoot/markets/oran_kaymasi.py`, ölçüm ve canlı komut: `scripts/oran_kaymasi.py`,
sayılar: `oran_kaymasi.json`. Model dosyaları: `data/calibration/oran_kaymasi/` (tüm geçmişle eğitildi).

## Yöntem

- Hedef: marjsız Pinnacle olasılığının erken (football-data PS*) → kapanış (PSC*) logit farkı.
- Girdiler yalnız erken anda bilinenler: erken Pinnacle fiyatı ve marjı, Bet365 ve piyasa en yüksek oranının
  Pinnacle'dan sapması, Elo farkı ve Elo'nun piyasadan sapması, form farkı, ay. Elo/form canlıda eksik
  olabileceği için eğitimde satırların %20'sinde boş bırakıldı. Piyasa en yüksek oranı (tüm bürolar) canlıda
  çoğu zaman bilinmediği için o sapma da ayrı %20 satırda boş bırakıldı; canlıda verilmezse boş kalır (birkaç
  büronun en yükseği onun yerine kullanılmaz). 2023+ testte bu girdi olmadan korelasyon MS 1 0,098, MS X 0,217,
  MS 2 0,095, 2,5 Üst/Alt 0,192; eski vekille (erken ve Bet365'in en yükseği) 0,095 / 0,216 / 0,090 / 0,188.
- LightGBM (sonuç başına bir regresyon). Ridge ve yalnız oran girdili sürüm denendi; ikisi de daha zayıftı
  (ör. MS 1 korelasyonu Ridge 0,087, yalnız oran 0,082, LightGBM+Elo 0,101).
- Eğitim 2019-07..2022, test 2023+ (MS 22.494, 2,5 22.425 maç). Sinyal eşikleri eğitim tahminlerinin çeyrekleri.

## Sonuç (2023+ test)

| Seçim | Korelasyon | Gerçek kayma "erken al" | Gerçek kayma "bekle" | Oran kazancı hep erken | Kurala göre |
| --- | --- | --- | --- | --- | --- |
| MS 1 | 0,10 | +0,013 | -0,025 | -%1,2 | -%0,6 |
| MS X | 0,22 | +0,036 | -0,009 | +%0,1 | +%0,5 |
| MS 2 | 0,11 | +0,001 | -0,036 | -%2,4 | -%1,1 |
| 2,5 Üst | 0,19 | +0,020 | -0,030 | -%1,1 | -%0,5 |
| 2,5 Alt | 0,19 | +0,030 | -0,020 | -%0,3 | +%0,2 |

Kayma logit cinsinden; ±%95 aralıklar ~0,003. "Kurala göre": "erken al"da erken, "bekle"de kapanışta alınca
Pinnacle oranında ortalama log kazanç. Kural kaybı her satırda yarıya indiriyor; beraberlik ve 2,5 Alt'ta kazanca
çeviriyor.

Değer seçimleriyle birlikte (en yüksek oran ≥ adil × 1,02): "erken al" sinyali olanların CLV'si daha yüksek
(MS 1 +%3,7 ±1,1'e karşı +%2,5 ±0,8; 2,5 Üst +%3,4 ±1,3'e karşı +%1,3 ±1,0), örneklem küçük olduğu için fark
kesin değil.

## Sınırlar

- Tahmin gücü küçük (R² %0–3). Tek maçta yön tutturma garantisi yok; fayda çok sayıda maçta ortalamada.
- Erken fiyat football-data'nın topladığı ana aittir (hafta sonu maçları için genelde cuma). Canlıda gerçek açılış
  oranı daha erkense kayma daha büyük olabilir; model bu ayrımı görmüyor.
- Canlı girdiler `references.json`'dan gelir; 2026/27'de Pinnacle yerine borsa fiyatı kullanılırsa sinyal Pinnacle
  üzerinde eğitildiği için daha gürültülü olabilir.
