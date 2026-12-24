# Futbol Dehası (QuantFoot Pro)

Büro ve kupon kurallarından tamamen bağımsız, saf olasılık odaklı futbol karşılaşması tahmin motoru.

**Ölçülen durum (Aralık 2026):** motorun olasılıkları tutuyor (%70 dediği yaklaşık %70 gerçekleşiyor), ama Nesine'nin
payı kabaca %25 olduğu için Nesine oranlarıyla kârlı çıkan hiçbir pazar, oran bandı ya da kupon biçimi yok. Güncel
sayılar: [İleri kayıt](reports/ileri_kayit/GENEL.md), [Nesine karşılaştırması](docs/MOTOR_KANIT.md).

## Hangi maçta hangi motor
| Maç | Motor |
| --- | --- |
| Keskin fiyatı (borsa, Pinnacle) olan | **Kapanış Motoru** + **Yarı Motoru**: skor tablosu yalnız fiyattan |
| Fiyatı olmayan bülten maçı (günlük rapor, uygulama) | **İlk Motor**: `src/quantfoot/models/gol_modeli.py`, takımların 2023+ geçmişinden |
| Elle girilen maç (`mac_tahmin.py`), Open-Matchday, `quantfoot` komutu | **Birleşik motor**: `src/quantfoot/predictor.py`, aşağıdaki takım modellerinin füzyonu |

## Birleşik motorun parçaları
- **Hibrit Gol + xG Dixon-Coles (`src/quantfoot/models/xg_dixon_coles.py`):** Zaman sönümlemeli (`exp(-xi * gün)`), gol ve penaltısız xG karışımlı, yüksek skor uç değerlerini törpüleyen, küçük örneklemde Bayes büzmeli ve yeni yükselen takım öncüllü skor matrisi motoru.
- **Karlis-Ntzoufras Bivariate Poisson (`src/quantfoot/models/bivariate_poisson.py`):** Paylaşılan maç temposu kovaryansı (`lambda3`) ve çapraz şişirme ile yüksek tempolu/açık maçlarda doğru skor ve beklenen puan (`xPTS`) dağılımı.
- **Dinamik Durum-Uzayı GAS-Poisson (`src/quantfoot/models/dynamic_gas_poisson.py`):** Koopman & Lit (2019) skor-güdümlü çevrimiçi durum-uzayı modeli; her maç sonrası hücum/savunma durumlarını Poisson skor artığı ve AR(1) ortalama-dönüşüyle güncelleyerek rejim kırılmalarını anında yakalar.
- **Piyasa-Türevli Reyting (`src/quantfoot/models/market_ratings.py`):** Oynanmış maçların marjsız kapanış fiyatlarından (1X2 + Alt/Üst 2.5) çözülen gol oranlarıyla eğitilen, hızlı sönümlemeli Dixon-Coles. Tahmin edilen maçın kendi fiyatını asla görmez. Fiyatı olmayan maçlarda en güçlü model: walk-forward'da Pinnacle kapanışına farkı %3,4'ten %1,7'ye indirir.
- **Constantinou-Fenton Pi-Ratings (`src/quantfoot/models/pi_ratings.py`):** Her takım için ayrı Ev ve Deplasman reytingi, logaritmik fark törpüsü ve çapraz saha yayılımı.
- **Kulüp Elo'su, Şut xG ve Yerel Sakatlık/Kadro Katmanı (`src/quantfoot/data/shot_xg_lineup.py`, `src/quantfoot/data/elo_context.py`):** Çapraz lig Elo köprüsü (Club Elo GitHub sunucularına kapalı olduğu için arşivden kurulan ve ESPN sonuçlarıyla her gün ilerletilen yerel Elo, `data/clubelo_fallback.json`), StatsBomb/Understat/ESPN açık veri adaptörleri.
- **Otomatik OOS Kalibreli Log-Havuzu Füzyonu & Belirsizlik (`src/quantfoot/models/probability_fusion.py`, `src/quantfoot/evaluation/walk_forward.py`):** Her ligde sıfır sızıntılı kronolojik walk-forward artıklarından otomatik öğrenilen model ağırlıkları ve Sıcaklık Ölçekleme ($T$), Power marj arındırma, 20 büro piyasa füzyonu, RPS / Log-Loss / Brier / ECE kıyaslaması ve Shannon entropi güven profili.
- **Kapanış ve Yarı Motoru (`src/quantfoot/models/kapanis_motoru.py`, `src/quantfoot/models/yari_motoru.py`):** 1X2 ve 2.5 Alt/Üst fiyatı olan maçlarda skor tablosunu yalnız fiyattan kurar; tam maç pazarları, İY/MS, devre skorları, iki yarıda KG ve 5.5 Üst buradan gelir. Günlük rapor, uygulama ve ileri kayıt bu ikisini kullanır.
- **Canlı Fikstürler ve Open-Matchday (100+ Lig) (`src/quantfoot/data/live_espn.py`, `src/quantfoot/data/open_matchday.py`, `src/quantfoot/predictor.py`):** 11 majör lig canlı ESPN bülteni + `oladeeayo/open-matchday` 100+ lig günlük CSV (sonuçlar, şut tabanlı proxy xG, 20 büro konsensüs oranları, açılış–güncel steam hareketi, korner ve kart beklentileri) ile tam sezon 5-model eğitimi ve tahmini.

## Ölçülen Performans
[`reports/research/model_vs_piyasa.md`](reports/research/model_vs_piyasa.md): 22 lig, 2023/24–2024/25, 15.474 maç; her model kronolojik walk-forward ile Pinnacle kapanışına karşı (RPS, log-loss, eşleştirilmiş bootstrap, havuzlama testi). Aynı rapor, keskin fiyat varken füzyonda modele verilecek ağırlığı da ölçer: bu tarihsel koşuda açılış fiyatına model eklemek tahmini iyileştirmedi. Güncel varsayılan piyasa ağırlığı `FusionConfig.market_weight = 0.97`; bu sayı, tek başına testte kanıtlanmış bir performans kazancı değildir. Yeniden üretmek için: `PYTHONPATH=src python3 scripts/model_piyasa_karsilastirma.py`.

[`reports/research/ilk11_piyasa.md`](reports/research/ilk11_piyasa.md): 5 büyük lig, 10.267 maç; kesin ilk 11 Pinnacle kapanışına bilgi eklemiyor, açılıştan kapanışa olan iyileşmenin ≈ %23'ünü açıklıyor. İlk 11'in değeri zamanlamada: erken fiyatla yapılan tahmin kadro açıklanınca yenilenmeli.

[`reports/research/motor_denetimi.md`](reports/research/motor_denetimi.md): tam motor 48.502 maçta Pinnacle kapanışıyla çalıştırıldı. Skor matrisi artık füzyonun 1X2'sine ve 2.5 alt/üst hedefine tam oturtuluyor (motorun 1X2'si fiyatla aynı); ilk yarı beraberliği düzeltildi; kalan sapma (uç gol sayıları ≈ 1 puan geniş) raporda.
[`reports/research/iyms_tek_motor.md`](reports/research/iyms_tek_motor.md): İY/MS ve bütün yarı pazarlarını tek kaynak, Yarı Motoru fiyatlar (`markets["ht_ft"]`).

## Belgeler
- [Sistem Haritası](docs/SISTEM_HARITASI.md): veri → motorlar → rapor → Actions, hangi motor hangi pazarı besliyor
- [İleriye dönük kayıt](reports/ileri_kayit/GENEL.md): maç öncesi kaydedilen tahminlerin gerçek sonuçlarla karnesi (saatte bir güncellenir)
- [Kullanım Rehberi](docs/REHBER.md)
- [Mimari ve Matematiksel Modeller](docs/MIMARI_VE_MODELLER.md)
- [Pazar Tanımları](docs/markets.md)
- [Script Kataloğu](scripts/README.md): script'ler amacına göre gruplu
- [Lisans Notu](docs/LISANS_NOTU.md): depo her zaman açık ve ticari olmayan kullanımda; Open Matchday ve Nesine kaynakları kalıyor

## Hızlı Kullanım

Günün tüm maçları tek komutla (herhangi bir yapay zekâ aracında "bugün oynanacak tüm maçları araştır" demek yeterli;
adımlar [docs/GUNLUK_ARASTIRMA.md](docs/GUNLUK_ARASTIRMA.md)'de):

```bash
python scripts/gunun_maclari.py            # → tahminler/gunluk/<tarih>/rapor.md + arastirma.json
```

```bash
# Kurulum (testlerin geçtiği sabit sürümlerle)
pip install -c requirements-lock.txt -e . pytest ruff

# Tek maç Pro tahmini (CLI)
PYTHONPATH=src python3 scripts/mac_tahmin.py \
  --home "Arsenal" --away "Chelsea" --league "Premier League" \
  --home-xg 1.85 --away-xg 1.05 \
  --home-elo 1980 --away-elo 1860 \
  --sharp-1x2 1.72 3.85 4.90 --sharp-ou25 1.82 2.02

# Open-Matchday 100+ ligden birini eğit & gelecek fikstürleri tahmin et (ör. Süper Lig)
make open-matchday LEAGUE=TUR_1_super-lig

# Gerçek sezon verisi üzerinde kronolojik walk-forward backtest (ör. Premier League)
make open-matchday-backtest LEAGUE=ENG_1_premier-league

# Tüm testler
make test
```

## Veri ve Açık Kaynak Ekosistemi
- `data/arsiv/maclar.csv.gz` (yaklaşık 380 bin ayrık kulüp maçı arşivi), `data/international_results.csv`, `data/global_odds/latest/` (keskin piyasa anlıkları).
- İsteğe bağlı açık veri kütüphaneleri: `pip install -e ".[opendata]"` (`soccerdata`, `statsbombpy`, `understatapi`).

## Günlük sıralamanın ölçümü

`python scripts/ileri_kayit.py --adim ozet` yerel defterden `reports/ileri_kayit/GUNLUK_SIRALAMA.md` dosyasını üretir.
Aynı rapor otomatik ileri kayıt turunda yenilenir. TSİ 12.00 ve 18.00 için ayrı ayrı, o gün henüz başlamamış
maçların pazar başına ilk 1, 3, 5 ve 10 tahmini ölçülür. Her liste, kesim saatine kadar kaydedilen ilk
tahminlerden oluşur. Eksik sonuçlar sıralamadan düşmez. En son listenin maç kimlikleri ayrıntılarda bulunur.

İY 1, X veya 2 ile İY 1.5 Üst birleşimleri ortak devre skor dağılımından hesaplanır.
Örneğin 1-1 yalnızca X ve Üst birleşimini tutturur. 6+ gol ile iki yarıda KG için gerçekleşen olaylar sayılır.
Bu ölçümler seçim eşiğini değiştirmez. Özellikle az örnekli listelerde isabeti Wilson aralığı ve eksik sonuç
sayısıyla beraber okuyun.

## Motor performansı ve oran hareketleri

[Performans paneli](reports/ileri_kayit/PANEL.md) · [2026/27 dönem dışı test](reports/research/sezon_2627_oran_karnesi.md) · [Motorların hata dağılımı](reports/ileri_kayit/HATALAR.md) · [Nesine gün içi hareketleri](reports/ileri_kayit/nesine_hareket/) (bilgisayardaki oran kaydı 19 Aralık 2026'dan beri kapalı; yeni sayfa yazılmıyor)
