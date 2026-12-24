# Kod haritası

Modül adına tıklayarak kaynak dosyasını açabilirsiniz. Paket başlatıcıları (`__init__.py`) listelenmez.
Çalışma akışı için [sistem haritasına](SISTEM_HARITASI.md), komutlar ve araştırma araçları için [betik kataloğuna](../scripts/README.md) bakın.
Yeni bir modül eklediğinizde açıklamasını bu tabloya ekleyin. Depo denetimi eksik ve kaldırılmış modülleri bildirir.

## quantfoot

| Modül | Görevi |
| --- | --- |
| [`quantfoot.cli`](../src/quantfoot/cli.py) | Command-line interface for QuantFoot backtesting, matchup analysis, and portfolio Kelly. |
| [`quantfoot.config`](../src/quantfoot/config.py) | Centralized, immutable default hyperparameters for the QuantFoot Pro 5-model engine. |
| [`quantfoot.paths`](../src/quantfoot/paths.py) | AI output paths. Every writer must resolve the area through this module. |
| [`quantfoot.predictor`](../src/quantfoot/predictor.py) | Unified bookmaker-agnostic match forecasting pipeline (QuantFoot Pro Engine). |
| [`quantfoot.settings`](../src/quantfoot/settings.py) | Shared operational settings for QuantFoot daily / Nesine flows. |

## quantfoot.data

| Modül | Görevi |
| --- | --- |
| [`quantfoot.data.ad_anahtari`](../src/quantfoot/data/ad_anahtari.py) | Takım/oyuncu adları için tek ortak ASCII katlama. |
| [`quantfoot.data.api_budget`](../src/quantfoot/data/api_budget.py) | Daily request budget for API-Football (free plan: 100 requests/day, shared by every script and every AI). |
| [`quantfoot.data.archive_quality`](../src/quantfoot/data/archive_quality.py) | Non-destructive quality gate for match archives used as model inputs. |
| [`quantfoot.data.archive_team_aliases`](../src/quantfoot/data/archive_team_aliases.py) | Exact provider renames that refer to the same club in the same division. |
| [`quantfoot.data.arsiv`](../src/quantfoot/data/arsiv.py) | Geniş maç arşivi: açık/izinli kaynaklardan ayrıştırıcılar, ortak şema, tekrar ayıklama. |
| [`quantfoot.data.avrupa_eksik_hakem`](../src/quantfoot/data/avrupa_eksik_hakem.py) | Avrupa geneli sakat/cezalı oyuncu ve hakem kart ortalaması toplayıcısı (0 TL). |
| [`quantfoot.data.clubelo_understat`](../src/quantfoot/data/clubelo_understat.py) | Günlük ücretsiz ClubElo CSV ve Understat 5 büyük lig xG/xGA akışı. |
| [`quantfoot.data.disabled_sources`](../src/quantfoot/data/disabled_sources.py) | Source exclusions for current analysis. historical files are left intact. |
| [`quantfoot.data.elo_context`](../src/quantfoot/data/elo_context.py) | Live Cross-League ClubElo Bridge. |
| [`quantfoot.data.engine_archive`](../src/quantfoot/data/engine_archive.py) | League-scoped history for independent daily estimates. |
| [`quantfoot.data.espn_eslestir`](../src/quantfoot/data/espn_eslestir.py) | ESPN günlük maç listesi ve kayıtlı maçla eşleştirme (ileri kayıt sonuçları ve ilk 11 güncellemesi için). |
| [`quantfoot.data.espn_goal_timeline`](../src/quantfoot/data/espn_goal_timeline.py) | Cross-check ESPN regulation half scores against observed goal events. |
| [`quantfoot.data.espn_istatistik`](../src/quantfoot/data/espn_istatistik.py) | ESPN maç özetlerinden arşiv istatistiklerini toplar. |
| [`quantfoot.data.espn_lig`](../src/quantfoot/data/espn_lig.py) | Maçın lig etiketini ESPN arşivindeki kendi yarışmasına ve kıtasına bağlar. |
| [`quantfoot.data.espn_prior_features`](../src/quantfoot/data/espn_prior_features.py) | Verified regulation player facts and optional reconciled half shots from ESPN. |
| [`quantfoot.data.ev_toplama`](../src/quantfoot/data/ev_toplama.py) | Yerel Nesine sonuçlarını ve kapanış teyitlerini işler. |
| [`quantfoot.data.fixture_identity`](../src/quantfoot/data/fixture_identity.py) | Provider aliases and kickoff tolerance for fixture matching. |
| [`quantfoot.data.fixture_scope`](../src/quantfoot/data/fixture_scope.py) | Shared eligibility rule for football research, predictions and reporting. |
| [`quantfoot.data.fixture_time`](../src/quantfoot/data/fixture_time.py) | Fixture clocks: source timezone is not the calendar used for user-facing days. |
| [`quantfoot.data.free_absences`](../src/quantfoot/data/free_absences.py) | Ücretsiz ve izinli kaynaklardan sakat/cezalı ve kadro bilgisi. |
| [`quantfoot.data.iki_ayak`](../src/quantfoot/data/iki_ayak.py) | Kupa / iki ayaklı eşleşme bağlamı (5 Ara, Ramazan onayı). |
| [`quantfoot.data.kadro_kontrol`](../src/quantfoot/data/kadro_kontrol.py) | Maç öncesi sakat/kadro kontrolü: yalnız uyarı notu. |
| [`quantfoot.data.live_espn`](../src/quantfoot/data/live_espn.py) | Live ESPN international + club fixture/odds fetcher and match history synchronizer. |
| [`quantfoot.data.livescore_pairs`](../src/quantfoot/data/livescore_pairs.py) | Reviewed provider spellings. Both clubs and exact kickoff must match. |
| [`quantfoot.data.loader`](../src/quantfoot/data/loader.py) | Dataset fetching, caching, and hygiene for historical football matches and odds. |
| [`quantfoot.data.match_dossier`](../src/quantfoot/data/match_dossier.py) | Tam maç dosyası (dossier): bir maçın oran dışındaki bütün bilgisini güvenilir kaynaklardan toplar. |
| [`quantfoot.data.match_research`](../src/quantfoot/data/match_research.py) | Match research from ESPN's free keyless site API: form, rest, head-to-head, table, line-ups, absences. |
| [`quantfoot.data.match_results`](../src/quantfoot/data/match_results.py) | Bookmaker-agnostic match result validation, score parsing, and timezone helpers. |
| [`quantfoot.data.oddsmath`](../src/quantfoot/data/oddsmath.py) | Live OddsMath sharp bookmaker odds, verified O/U totals, and opening-to-live steam feed. |
| [`quantfoot.data.open_matchday`](../src/quantfoot/data/open_matchday.py) | Adapter for `oladeeayo/open-matchday` (100+ leagues daily CSVs: results, fixtures, odds, shots, corners, cards |
| [`quantfoot.data.oto_arastirma`](../src/quantfoot/data/oto_arastirma.py) | Günün maçları için ücretsiz yerel arşiv ve açık kaynaklardan otomatik ön araştırma. |
| [`quantfoot.data.polymarket`](../src/quantfoot/data/polymarket.py) | Polymarket futbol piyasaları çekici (Gamma API + CLOB emir defteri + Data API). |
| [`quantfoot.data.protected_team_names`](../src/quantfoot/data/protected_team_names.py) | Exact aliases for high-risk team-name collisions across model inputs. |
| [`quantfoot.data.recent_form`](../src/quantfoot/data/recent_form.py) | Son ~120 günün sonuç havuzu ve takım formu (küçük/özel Nesine ligleri dahil). |
| [`quantfoot.data.rfef_fixture_evidence`](../src/quantfoot/data/rfef_fixture_evidence.py) | Audited Spanish men's U19 calendar links, kept separate from odds and scores. |
| [`quantfoot.data.rfef_referees`](../src/quantfoot/data/rfef_referees.py) | Reviewed RFEF appointments. Exact one-day evidence, never a selection input. |
| [`quantfoot.data.sema`](../src/quantfoot/data/sema.py) | Maç ve arşiv satırlarını Pydantic şemalarıyla doğrular. |
| [`quantfoot.data.sezon`](../src/quantfoot/data/sezon.py) | Tarihe göre kulüp sezon kodunu belirler. |
| [`quantfoot.data.sharp_sources`](../src/quantfoot/data/sharp_sources.py) | Unified sharp odds aggregation: The Odds API v4, football-data fixtures, and freshness merging. |
| [`quantfoot.data.shot_xg_lineup`](../src/quantfoot/data/shot_xg_lineup.py) | Shot-level geometric xG model, confirmed lineup/fatigue impact, and open-data adapters. |
| [`quantfoot.data.soccerdata_bridge`](../src/quantfoot/data/soccerdata_bridge.py) | Integration bridge for probberechts/soccerdata (https://github.com/probberechts/soccerdata). |
| [`quantfoot.data.takim_arastirmasi`](../src/quantfoot/data/takim_arastirmasi.py) | Takımların ESPN arşivindeki son maçlarından form, devre, oyuncu, eksik ve hedef bilgisi. |
| [`quantfoot.data.takim_karantina`](../src/quantfoot/data/takim_karantina.py) | Eşleşmeyen takım adları için hafif karantina kuyruğu. |
| [`quantfoot.data.ulke`](../src/quantfoot/data/ulke.py) | Yarışma kodu, ESPN lig kodu ve Nesine lig adından ülke; aynı adlı kulüpleri ayırmak için. |
| [`quantfoot.data.understat`](../src/quantfoot/data/understat.py) | Understat gerçek xG — sayfadaki gömülü ``JSON.parse('...')`` bloklarını çözer (resmî API yok). |
| [`quantfoot.data.uzak_veri`](../src/quantfoot/data/uzak_veri.py) | Uzak daldaki veri dosyalarını çalışma ağacına ve dallara dokunmadan okur. |
| [`quantfoot.data.veri_kesimi`](../src/quantfoot/data/veri_kesimi.py) | Ortak veri başlangıcından eski maç ve sezonları eler. |
| [`quantfoot.data.verified_fixture_pairs`](../src/quantfoot/data/verified_fixture_pairs.py) | Source-checked exceptions for exact provider pairs, never global aliases. |
| [`quantfoot.data.verified_results`](../src/quantfoot/data/verified_results.py) | Secondary FT evidence for fixtures absent from the ESPN scoreboard. |
| [`quantfoot.data.weather`](../src/quantfoot/data/weather.py) | Free, zero-key Open-Meteo match-time severe weather checker (heavy rain, high wind, snow). |
| [`quantfoot.data.web_research`](../src/quantfoot/data/web_research.py) | Maç başına web-araştırma adımı: herkese açık kaynaklardan takım bilgisi toplar. |
| [`quantfoot.data.xg_arsiv`](../src/quantfoot/data/xg_arsiv.py) | Ücretsiz maç xG arşivi: Understat (EPL, La Liga, Bundesliga, Serie A, Ligue 1, RFPL), 2014/15'ten bugüne. |
| [`quantfoot.data.xg_proxy`](../src/quantfoot/data/xg_proxy.py) | Causal box-score Expected Goals (xG) estimator trained strictly on past matches. |

## quantfoot.evaluation

| Modül | Görevi |
| --- | --- |
| [`quantfoot.evaluation.backtest`](../src/quantfoot/evaluation/backtest.py) | Strict zero-leakage walk-forward v4 backtester across Pyramid club leagues and Pinnacle 2026 feeds. |
| [`quantfoot.evaluation.espn_score_cache`](../src/quantfoot/evaluation/espn_score_cache.py) | Read legacy ESPN results safely, without changing regulation scores or receipts. |
| [`quantfoot.evaluation.forecast_timing`](../src/quantfoot/evaluation/forecast_timing.py) | Classify reported publication timing without treating missing metadata as evidence. |
| [`quantfoot.evaluation.gol_deneyi`](../src/quantfoot/evaluation/gol_deneyi.py) | Şut ve xG modellerini aynı günlerde sınar, seçim yapılmayan günleri sayar. |
| [`quantfoot.evaluation.gunluk_siralama`](../src/quantfoot/evaluation/gunluk_siralama.py) | Sabit saatlerde ilk 1, 3, 5 ve 10 seçimin gerçekleşen isabetini ölçer. |
| [`quantfoot.evaluation.haftalik_karne`](../src/quantfoot/evaluation/haftalik_karne.py) | Haftalık karne: ileri kayıttan geçen haftanın (pazartesi–pazar, TSİ) kısa özeti. |
| [`quantfoot.evaluation.hata_analizi`](../src/quantfoot/evaluation/hata_analizi.py) | Tutmayan seçimlerin hata analizi: her kaybın olası nedeni ve tekrarlayan hata kalıpları. |
| [`quantfoot.evaluation.ileri_kayit`](../src/quantfoot/evaluation/ileri_kayit.py) | İleriye dönük tahmin defteri: motorun gerçek (maç öncesi kaydedilmiş) başarısı. |
| [`quantfoot.evaluation.ileri_piyasa`](../src/quantfoot/evaluation/ileri_piyasa.py) | İleri defterdeki tek satırdan motor–Nesine kıyası. tahmin veya seçim üretmez. |
| [`quantfoot.evaluation.konformal`](../src/quantfoot/evaluation/konformal.py) | Kayan pencereyle konformal tahmin kümeleri kurar. |
| [`quantfoot.evaluation.kor_pazar`](../src/quantfoot/evaluation/kor_pazar.py) | Forward-only evaluation of goal-market selections from a frozen prematch forecast. |
| [`quantfoot.evaluation.lig_karnesi`](../src/quantfoot/evaluation/lig_karnesi.py) | Lig karnesi: ileriye dönük kayıttaki Nesine değer seçimlerinin lig lig ölçümü ve kaybettiren ligi dışlama kura |
| [`quantfoot.evaluation.market_benchmark`](../src/quantfoot/evaluation/market_benchmark.py) | Does the model add information to the market? Pooling-weight test and closing-line value. |
| [`quantfoot.evaluation.metrics`](../src/quantfoot/evaluation/metrics.py) | Strictly proper scoring rules, calibration diagnostics, and betting risk-return metrics. |
| [`quantfoot.evaluation.nesine_kayit`](../src/quantfoot/evaluation/nesine_kayit.py) | Sık Nesine oran kaydının GitHub kopyası (``data/nesine_kayit``): yazma, okuma, kapanış oranı. |
| [`quantfoot.evaluation.performans_paneli`](../src/quantfoot/evaluation/performans_paneli.py) | Shared-fixture forward comparison and first-to-last observed Nesine movements. |
| [`quantfoot.evaluation.pro_expanded`](../src/quantfoot/evaluation/pro_expanded.py) | Separate prospective Pro ledger for explicitly verified calendar-year leagues. |
| [`quantfoot.evaluation.pro_forward`](../src/quantfoot/evaluation/pro_forward.py) | Freeze native Pro market probabilities using only earlier league results. |
| [`quantfoot.evaluation.pro_xg_shadow`](../src/quantfoot/evaluation/pro_xg_shadow.py) | Research-only, pre-match Pro 1X2 and goal markets with vs without historical xG. |
| [`quantfoot.evaluation.reporting`](../src/quantfoot/evaluation/reporting.py) | Publication-grade analytics plots for model validation, calibration, and equity curves. |
| [`quantfoot.evaluation.settlement`](../src/quantfoot/evaluation/settlement.py) | Result fetching and bet settlement shared by the daily pipeline and the bet ledger. |
| [`quantfoot.evaluation.walk_forward`](../src/quantfoot/evaluation/walk_forward.py) | Chronological Walk-Forward Backtester & Out-of-Sample Calibration Learner. |
| [`quantfoot.evaluation.yari_kapanis`](../src/quantfoot/evaluation/yari_kapanis.py) | Yarı pazarı oranlarını kapanış fiyatıyla karşılaştırır. |
| [`quantfoot.evaluation.yuksek_oran_backtest`](../src/quantfoot/evaluation/yuksek_oran_backtest.py) | Yüksek oranlı pazarlar için sızıntısız ileri-yürüyen (walk-forward) geriye dönük test. |
| [`quantfoot.evaluation.zaman_kapisi`](../src/quantfoot/evaluation/zaman_kapisi.py) | Zaman kapısı: eğitim ve tahmin girdilerinde geleceğe bakma (look-ahead) sızıntısını otomatik durdurur. |

## quantfoot.features

| Modül | Görevi |
| --- | --- |
| [`quantfoot.features.ozellik_katmani`](../src/quantfoot/features/ozellik_katmani.py) | Her gün için yalnız önceki günlerden gelen maç özelliklerini üretir. |
| [`quantfoot.features.sezon_sonu`](../src/quantfoot/features/sezon_sonu.py) | Ligin son haftalarındaki gol fiyatlarını araştırır. |

## quantfoot.markets

| Modül | Görevi |
| --- | --- |
| [`quantfoot.markets.akilli_para`](../src/quantfoot/markets/akilli_para.py) | Polymarket likiditesini, fiyat değişimini ve piyasalar arası farkı ölçer. |
| [`quantfoot.markets.bet_builder`](../src/quantfoot/markets/bet_builder.py) | Same-game combinations (Bet Builder / Kombine) priced from one coherent model. |
| [`quantfoot.markets.corners_cards`](../src/quantfoot/markets/corners_cards.py) | Corner and card markets with team ratings calibrated on `data/matches.csv`. |
| [`quantfoot.markets.devig`](../src/quantfoot/markets/devig.py) | Bookmaker overround removal (devigging) solvers. |
| [`quantfoot.markets.gfi_priors`](../src/quantfoot/markets/gfi_priors.py) | GLOBAL FOOTBALL INTELLIGENCE türetilmiş öncülleri (data/gfi/*.csv, scripts/gfi_turet.py). |
| [`quantfoot.markets.global_fiyat`](../src/quantfoot/markets/global_fiyat.py) | Global fiyatları Pinnacle'ın marjı çıkarılmış olasılıklarıyla karşılaştırır. |
| [`quantfoot.markets.goal_markets`](../src/quantfoot/markets/goal_markets.py) | Every goal-based betting market priced exactly from one coherent joint distribution. |
| [`quantfoot.markets.goal_timing`](../src/quantfoot/markets/goal_timing.py) | Goal-timing markets (İlk gol, son gol, gol dakikası aralığı) from a non-homogeneous Poisson model. |
| [`quantfoot.markets.hakem_kart`](../src/quantfoot/markets/hakem_kart.py) | Hakem kart çarpanı: sızıntısız hakem tablosu ve `fixtures.csv` hakem ataması. |
| [`quantfoot.markets.halves_btts`](../src/quantfoot/markets/halves_btts.py) | Correlated Gamma-Poisson half-split pricing for 1H BTTS, 2H BTTS, and Both-Halves BTTS (fiyatlamada kullanılmıyor. yarı KG Yarı Motoru ortak dağılımından). |
| [`quantfoot.markets.ilk11_guncelleme`](../src/quantfoot/markets/ilk11_guncelleme.py) | Kesin ilk 11 açıklanınca Kapanış ve Yarı Motoru tahminlerini güncelleme. |
| [`quantfoot.markets.kadro_haber`](../src/quantfoot/markets/kadro_haber.py) | Eksik oyuncunun fiyata etkisi: ilk 11 güncellemesinin kullandığı hesaplar. |
| [`quantfoot.markets.korner_kart_piyasa`](../src/quantfoot/markets/korner_kart_piyasa.py) | Piyasa bilgili korner ve kart modeli. |
| [`quantfoot.markets.league_halves`](../src/quantfoot/markets/league_halves.py) | League first-half goal share from data/lig_yari_oranlari.csv (scripts/gfi_yari_oranlari.py). |
| [`quantfoot.markets.market_book`](../src/quantfoot/markets/market_book.py) | One call that prices all 20 market families for a match. |
| [`quantfoot.markets.nesine_deger`](../src/quantfoot/markets/nesine_deger.py) | Nesine oranlarını keskin piyasanın (Pinnacle / borsa) marjsız adil olasılığıyla karşılaştırır. |
| [`quantfoot.markets.nesine_uyari`](../src/quantfoot/markets/nesine_uyari.py) | Borsa adil fiyatı ve kaynak kalitesi yardımcıları (günün maçları değer listesi). uyarı işi Aralık 2026'da kaldırıldı. |
| [`quantfoot.markets.omni_markets`](../src/quantfoot/markets/omni_markets.py) | Omni-market probability engine covering all FT, 1H, 2H, HT/FT, Goal Band, BTTS, and Exact Score markets (yarılar Yarı Motoru tablosundan). |
| [`quantfoot.markets.oran_kaymasi`](../src/quantfoot/markets/oran_kaymasi.py) | Erken oran → kapanış oranı kaymasını tahmin eder ve erken giriş sinyali verir. |
| [`quantfoot.markets.player_markets`](../src/quantfoot/markets/player_markets.py) | Goalscorer and player-prop markets (golcü, asist, şut, isabetli şut, pas, kart). |
| [`quantfoot.markets.pricing`](../src/quantfoot/markets/pricing.py) | Unified bivariate score-matrix pricing, Skellam goal-difference distribution, and AH settlement. |
| [`quantfoot.markets.selection_policy`](../src/quantfoot/markets/selection_policy.py) | Common selection thresholds. these never alter a motor's probabilities. |
| [`quantfoot.markets.tail_goals`](../src/quantfoot/markets/tail_goals.py) | Overdispersed bivariate tail-goal pricing for high-total (5.5+ / 6+ goals) research. |
| [`quantfoot.markets.xg_formu`](../src/quantfoot/markets/xg_formu.py) | Geçmiş xG farkının 1X2 tahminine etkisini hesaplar. |
| [`quantfoot.markets.yuksek_oran_modeli`](../src/quantfoot/markets/yuksek_oran_modeli.py) | Yüksek oranlı pazarlar için yarı-bazlı skor modeli (İY/MS fiyatlamada artık kullanılmıyor. araştırma/kıyas). |

## quantfoot.models

| Modül | Görevi |
| --- | --- |
| [`quantfoot.models.baslangic_durumu`](../src/quantfoot/models/baslangic_durumu.py) | Millî maç modelleri için başlangıç durumunu yükler. |
| [`quantfoot.models.bivariate_poisson`](../src/quantfoot/models/bivariate_poisson.py) | Bivariate Poisson & Diagonal-Inflated Football Goal Model (Karlis & Ntzoufras 2003). |
| [`quantfoot.models.consensus_engine`](../src/quantfoot/models/consensus_engine.py) | Source-weighted price diagnostics, causal log-pool and model-risk diagnostics. |
| [`quantfoot.models.dc_walk_forward`](../src/quantfoot/models/dc_walk_forward.py) | Dixon–Coles modelini lig bazında geçmiş aylarla eğitir. |
| [`quantfoot.models.dixon_coles`](../src/quantfoot/models/dixon_coles.py) | Vectorized Time-Decayed Dixon-Coles (1997) model with optional xG-blended likelihood. |
| [`quantfoot.models.dynamic_gas_poisson`](../src/quantfoot/models/dynamic_gas_poisson.py) | Pure-Python Score-Driven Dynamic GAS-Poisson Football Model (Koopman & Lit 2019). |
| [`quantfoot.models.ensemble`](../src/quantfoot/models/ensemble.py) | Probability calibration (Temperature & Dirichlet ODIR) and v4 Pyramid Super-Ensemble. |
| [`quantfoot.models.fiyatsiz_tablo`](../src/quantfoot/models/fiyatsiz_tablo.py) | Fiyatı olmayan maçta İlk Motor skor tablosunun 2,5 Üst/KG kalibrasyonu ve skor çarpanları. |
| [`quantfoot.models.gap_ratings`](../src/quantfoot/models/gap_ratings.py) | Edward Wheatcroft (2020) Generalised Attacking Performance (GAP) Ratings. |
| [`quantfoot.models.gas_poisson`](../src/quantfoot/models/gas_poisson.py) | Koopman & Lit (2015, 2019) Dual-Signal Score-Driven (GAS) Poisson State-Space Goal Model. |
| [`quantfoot.models.glicko2`](../src/quantfoot/models/glicko2.py) | Adaptive Glicko-2 rating system for association football with off-season RD inflation. |
| [`quantfoot.models.gol_modeli`](../src/quantfoot/models/gol_modeli.py) | Fiyatı olmayan maçın gol beklentisi: doğrusal Poisson tabanı + LightGBM düzeltmesi. |
| [`quantfoot.models.guven_kademesi`](../src/quantfoot/models/guven_kademesi.py) | Ölçülen isabete göre güven kademesini belirler. |
| [`quantfoot.models.kalman`](../src/quantfoot/models/kalman.py) | Laplace-Extended Kalman Filter State-Space Poisson Goal/xG/SOT Model. |
| [`quantfoot.models.gol_uzmani`](../src/quantfoot/models/gol_uzmani.py) | Üst, KG ve ortak olay için gölge model. |
| [`quantfoot.models.kapanis_motoru`](../src/quantfoot/models/kapanis_motoru.py) | Kapanış Motoru: closing-anchored market engine with calibrated derived markets and honest pick selection. |
| [`quantfoot.models.kapanis_site`](../src/quantfoot/models/kapanis_site.py) | Panel (site) tahmini için Kapanış Motoru + Yarı Motoru köprüsü. |
| [`quantfoot.models.llm_baglam`](../src/quantfoot/models/llm_baglam.py) | Araştırma bulgularını ve risk işaretlerini işler. |
| [`quantfoot.models.market_ratings`](../src/quantfoot/models/market_ratings.py) | Market-implied team ratings: a Dixon-Coles model fitted to the goal rates past sharp prices implied. |
| [`quantfoot.models.ordinal`](../src/quantfoot/models/ordinal.py) | Proportional-odds Ordered Logistic Regression for ordinal football outcomes (H < D < A). |
| [`quantfoot.models.ortak_matris`](../src/quantfoot/models/ortak_matris.py) | Gol ve sonuç pazarlarını ortak skor dağılımından hesaplar. |
| [`quantfoot.models.ozellik_gbm`](../src/quantfoot/models/ozellik_gbm.py) | Özellik tablosunda kronolojik LightGBM tahminleri üretir. |
| [`quantfoot.models.pi_ratings`](../src/quantfoot/models/pi_ratings.py) | Football Pi-Ratings (Constantinou & Fenton 2013, Journal of Quantitative Analysis in Sports). |
| [`quantfoot.models.probability_fusion`](../src/quantfoot/models/probability_fusion.py) | Multi-model Logarithmic Opinion Pool, out-of-sample calibration, proper scoring & uncertainty. |
| [`quantfoot.models.pyramid`](../src/quantfoot/models/pyramid.py) | Cross-division football pyramid constants and promotion/relegation regression helpers. |
| [`quantfoot.models.ratings`](../src/quantfoot/models/ratings.py) | Strictly causal match-by-match Elo, Pi-Ratings (Constantinou & Fenton), and rolling stats. |
| [`quantfoot.models.season_market_form`](../src/quantfoot/models/season_market_form.py) | Pre-match 1X2 challenger. State is scoped to one league and one season. |
| [`quantfoot.models.sklearn_compat`](../src/quantfoot/models/sklearn_compat.py) | Version-neutral constructors for scikit-learn estimators whose arguments are being renamed. |
| [`quantfoot.models.stacking`](../src/quantfoot/models/stacking.py) | Taban modellerin tahminlerini birleştirip kalibre eder. |
| [`quantfoot.models.weibull_copula`](../src/quantfoot/models/weibull_copula.py) | Boshnakov, Kharrat & McHale (2017) Bivariate Weibull Count + Frank Copula Model. |
| [`quantfoot.models.xg_dixon_coles`](../src/quantfoot/models/xg_dixon_coles.py) | Hybrid Goals + xG Time-Decayed Dixon-Coles model with empirical Bayes shrinkage. |
| [`quantfoot.models.yari_motoru`](../src/quantfoot/models/yari_motoru.py) | Yarı Motoru: İY/MS, iki yarıda KG, 5.5 / 6.5 Üst, İY skoru ve 2. yarı skoru tek ortak dağılımdan. |

## quantfoot.strategy

| Modül | Görevi |
| --- | --- |
| [`quantfoot.strategy.bahis_miktari`](../src/quantfoot/strategy/bahis_miktari.py) | Değer listesi için bahis miktarı kuralı: çeyrek Kelly, sıkı tavanlar, aşağı yuvarlama. |
| [`quantfoot.strategy.clv_filter`](../src/quantfoot/strategy/clv_filter.py) | Causal Closing Line Value (CLV) Preservation Filter for soft-book alpha selection. |
| [`quantfoot.strategy.kelly`](../src/quantfoot/strategy/kelly.py) | Fractional Kelly criterion, correlated portfolio optimization, and MacLean-Thorp-Ziemba risk metrics. |
| [`quantfoot.strategy.value`](../src/quantfoot/strategy/value.py) | Value bet identification across sharp-reference and multi-market fundamental modes. |

## quantfoot.uygulama

| Modül | Görevi |
| --- | --- |
| [`quantfoot.uygulama.karne`](../src/quantfoot/uygulama/karne.py) | Karne ekranının verisini ileri kayıttan hazırlar. |
| [`quantfoot.uygulama.kopru`](../src/quantfoot/uygulama/kopru.py) | Masaüstü arayüzünden Python işlemlerini çağırır. |
| [`quantfoot.uygulama.ligler`](../src/quantfoot/uygulama/ligler.py) | Fiyat kaynağının lig kimliğini okunur lig adına çevirir. |
| [`quantfoot.uygulama.logolar`](../src/quantfoot/uygulama/logolar.py) | Takım ve lig logolarını yükler ve önbelleğe alır. |
| [`quantfoot.uygulama.motor`](../src/quantfoot/uygulama/motor.py) | Arayüzden mevcut tahmin motorlarını çalıştırır. |
| [`quantfoot.uygulama.otomatik`](../src/quantfoot/uygulama/otomatik.py) | Veri güncellemesini ve analizlerin önceden hazırlanmasını yönetir. |
| [`quantfoot.uygulama.pencere`](../src/quantfoot/uygulama/pencere.py) | Masaüstü penceresini açar ve konumunu saklar. |
| [`quantfoot.uygulama.yapay_zeka`](../src/quantfoot/uygulama/yapay_zeka.py) | Maç haberlerini NVIDIA'daki modele okutup kaynaklı bilgilere ayırır. |
| [`quantfoot.uygulama.yollar`](../src/quantfoot/uygulama/yollar.py) | Yerel uygulama klasörlerini ve ayarlarını yönetir. |
