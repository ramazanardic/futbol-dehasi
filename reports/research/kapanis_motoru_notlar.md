# Kapanış Motoru: araştırma özeti ve kod incelemesi

Ölçümler için bkz. `kapanis_motoru.md` (üreten komut: `python scripts/kapanis_motoru_backtest.py --eski-motor 4000`).

## Dünyadaki yöntemler, kısa karşılaştırma

1. **Dixon-Coles / Poisson ailesi**: skor tablosu verir, tüm pazarları tutarlı fiyatlar; maç sonucunda piyasanın gerisinde kalır. Bu motor tabloyu modelden değil piyasa fiyatından kurar.
2. **Pi-ratings, Elo, GBM (CatBoost/LightGBM)**: 2023 Soccer Prediction Challenge'ın en iyisi CatBoost + pi-ratings oldu (RPS 0.2085, Yeung ve ark. 2024, Machine Learning). Bu repo verisinde Pinnacle bahis anı RPS 0.2023, kapanış 0.2013; yani yarışmanın en iyi modeli bile bu fiyatların gerisinde.
3. **Piyasa + model birleşimi**: 2026 tarihli arXiv 2604.17194 odds-only modele karşı yaklaşık 0.001 log-loss kazanç buluyor; bu repodaki önceki çalışma (`model_vs_piyasa.md`) en iyi model ağırlığını 0 buldu. Burada 10 sinyalli ofset düzeltmesi de istatistiksel olarak sıfırdan ayırt edilemedi.
4. **Kapanış fiyatı verimliliği**: kapanış, bahis anı fiyatından belirgin şekilde daha iyi (Δ log-loss -0.0035). Ücretsiz veriyle en büyük kazanç model değil, fiyatın maça yakın ve taze alınması.
5. **Kelly**: çeyrek Kelly yalnız değerli tercih için gösterilir; avantaj tahmini gürültülü olduğu için tam Kelly önerilmez.

Seçilen yaklaşım: 1X2 ve 2,5 gol için en taze Pinnacle fiyatı (power devig) olduğu gibi; diğer pazarlar bu fiyata oturtulan tek bir skor tablosundan; KG'deki ölçülmüş sistematik sapma geçmiş sezonlardan öğrenilen iki parametreli düzeltmeyle giderildi.

## Bu dalda düzeltilen hatalar

- `daily_clv_loop.py`: `log_opinion_pool` sözlük alıyordu, kalibrasyon adımı `KeyError: 0` ile çöküyordu.
- `predictor.py`: piyasa ağırlığı 0 iken (yalnız model) 2,5 gol olasılığı yine de piyasaya eşitleniyordu.
- `walk_forward.py`: aynı gün oynanan maçların sonuçları sonraki maçın tahminine sızıyordu; çevrimiçi kalibrasyon aynı günün sonuçlarını görüyordu; lig kalibrasyonu kendi fit verisinde değerlendiriliyordu (artık %30 ayrılmış örnekle).
- `backtest.py`: `15:00:00` biçimli başlama saatleri okunmuyordu; "Pin Close vs BestSoft" satırı ileriye bakış içerdiğini belirtmiyordu (etiket düzeltildi).
- `ratings.py`: farkla galibiyet Elo çarpanı mutlak fark kullanıyordu, sürpriz galibiyetleri yanlış ağırlıklandırıyordu.

## Bulunan ama bu dalda düzeltilmeyenler

- `predictor.py`: xG, ilk yarı ve İY/MS çıktıları piyasaya oturtulmadan önceki oranlardan yayınlanıyor.
- `consensus.precision_weighted_consensus` varsayılanı Goto devig; uzak sürprizleri neredeyse sıfıra itiyor.
- `self_improve.py` `fetch_results` her zaman boş döndürüyor; `scripts/oz_gelistirme.py` denetimi bu yüzden hep 0 sonuç görüyor.
- `dynamic_gas_poisson` / `gas_poisson`: tahmin anında ara dönüş sönümlemesi uygulanmıyor.
- Şüpheli (doğrulanmadı): backtest en yüksek oranla bahis aldığı için getiri olduğundan iyi görünüyor; 400 satırdan küçük ensemble'larda sıcaklık kendi verisinde fit ediliyor; CLI'da TSİ/UTC gün kayması; `bivariate_poisson` kovaryans yedeği 0.10.
