# Kod haritası (Faz 1 denetimi, 2026-12-16)

Bu belge `src/quantfoot` modüllerini ve `scripts/` giriş noktalarını listeler. **Rol** sütunu, GitHub iş akışları,
Makefile, `server.js`, terminal ve paket komutlarından başlayan içe aktarma grafiğine göre hesaplanmıştır:

- **üretim**: zamanlanmış iş akışı ya da kullanıcı komutu bu modülü çalıştırır.
- **araştırma betiği**: yalnız `scripts/` altındaki ölçüm/yeniden üretim betikleri kullanır.
- **yalnız test/araştırma**: üretim yolunda yok; testler ve araştırma betikleri kullanır (Faz 3'te karar verilecek).

Polymarket/Kalshi modülleri ⓟ ile işaretlidir. Yeniden üretmek için: içe aktarma grafiği betiği (AST) ile
`git ls-files` üzerinden; ölü (hiç içe aktarılmayan) `src` modülü sayısı **0**.

## (kök) (5 modül)

| Modül | Satır | Rol | Açıklama |
|---|---:|---|---|
| `quantfoot.cli` | 1019 | üretim | Command-line interface for QuantFoot backtesting, matchup analysis, and portfolio Kelly. |
| `quantfoot.config` | 147 | üretim | Centralized, immutable default hyperparameters for the QuantFoot Pro 5-model engine. |
| `quantfoot.paths` | 176 | üretim | AI output paths. Every writer must resolve the area through this module. |
| `quantfoot.predictor` | 665 | üretim | Unified bookmaker-agnostic match forecasting pipeline (QuantFoot Pro Engine). |
| `quantfoot.settings` | 28 | üretim | Shared operational settings for QuantFoot daily / Nesine flows. |

## data (44 modül)

| Modül | Satır | Rol | Açıklama |
|---|---:|---|---|
| `quantfoot.data.ad_anahtari` | 37 | üretim | Takım/oyuncu adları için tek ortak ASCII katlama. |
| `quantfoot.data.api_budget` | 97 | üretim | Daily request budget for API-Football (free plan: 100 requests/day, shared by every script and every AI). |
| `quantfoot.data.archive_quality` | 75 | üretim | Non-destructive quality gate for match archives used as model inputs. |
| `quantfoot.data.archive_team_aliases` | 15 | yalnız test/araştırma | Exact provider renames that refer to the same club in the same division. |
| `quantfoot.data.arsiv` | 513 | üretim | Geniş maç arşivi: açık/izinli kaynaklardan ayrıştırıcılar, ortak şema, tekrar ayıklama. |
| `quantfoot.data.avrupa_eksik_hakem` | 225 | üretim | Avrupa geneli sakat/cezalı oyuncu ve hakem kart ortalaması toplayıcısı (0 TL). |
| `quantfoot.data.clubelo_understat` | 172 | üretim | Günlük ücretsiz ClubElo CSV ve Understat 5 büyük lig xG/xGA akışı. |
| `quantfoot.data.disabled_sources` | 70 | üretim | Source exclusions for current analysis; historical files are left intact. |
| `quantfoot.data.elo_context` | 897 | üretim | Live Cross-League ClubElo Bridge. |
| `quantfoot.data.engine_archive` | 579 | üretim | League-scoped history for independent daily estimates. |
| `quantfoot.data.espn_eslestir` | 84 | üretim | ESPN günlük maç listesi ve kayıtlı maçla eşleştirme (ileri kayıt sonuçları ve ilk 11 güncellemesi için). |
| `quantfoot.data.espn_goal_timeline` | 109 | üretim | Cross-check ESPN regulation half scores against observed goal events. |
| `quantfoot.data.espn_prior_features` | 118 | üretim | Verified regulation player facts and optional reconciled half shots from ESPN. |
| `quantfoot.data.fixture_identity` | 67 | üretim | Provider aliases and kickoff tolerance for fixture matching. |
| `quantfoot.data.fixture_scope` | 120 | üretim | Shared eligibility rule for football research, predictions and reporting. |
| `quantfoot.data.fixture_time` | 119 | üretim | Fixture clocks: source timezone is not the calendar used for user-facing days. |
| `quantfoot.data.free_absences` | 575 | üretim | Ücretsiz ve izinli kaynaklardan sakat/cezalı ve kadro bilgisi. |
| `quantfoot.data.iki_ayak` | 149 | üretim | Kupa / iki ayaklı eşleşme bağlamı (5 Ara, Ramazan onayı). |
| `quantfoot.data.kadro_kontrol` | 289 | üretim | Maç öncesi sakat/kadro kontrolü: veto ve uyarı notu. |
| `quantfoot.data.live_espn` | 554 | üretim | Live ESPN international + club fixture/odds fetcher and match history synchronizer. |
| `quantfoot.data.livescore_pairs` | 179 | üretim | Reviewed provider spellings. Both clubs and exact kickoff must match. |
| `quantfoot.data.loader` | 193 | üretim | Dataset fetching, caching, and hygiene for historical football matches and odds. |
| `quantfoot.data.match_dossier` | 908 | üretim | Tam maç dosyası (dossier): bir maçın oran dışındaki bütün bilgisini güvenilir kaynaklardan toplar. |
| `quantfoot.data.match_research` | 628 | üretim | Match research from ESPN's free keyless site API: form, rest, head-to-head, table, line-ups, absences. |
| `quantfoot.data.match_results` | 63 | üretim | Bookmaker-agnostic match result validation, score parsing, and timezone helpers. |
| `quantfoot.data.oddsmath` | 713 | üretim | Live OddsMath sharp bookmaker odds, verified O/U totals, and opening-to-live steam feed. |
| `quantfoot.data.open_matchday` | 1026 | üretim | Adapter for `oladeeayo/open-matchday` (100+ leagues daily CSVs: results, fixtures, odds, shots, corners, cards |
| `quantfoot.data.oto_arastirma` | 635 | üretim | Günün maçları için ücretsiz yerel arşiv ve açık kaynaklardan otomatik ön araştırma. |
| `quantfoot.data.polymarket` ⓟ | 862 | üretim | Polymarket futbol piyasaları çekici (Gamma API + CLOB emir defteri + Data API). |
| `quantfoot.data.protected_team_names` | 117 | üretim | Exact aliases for high-risk team-name collisions across model inputs. |
| `quantfoot.data.recent_form` | 302 | üretim | Son ~120 günün sonuç havuzu ve takım formu (küçük/özel Nesine ligleri dahil). |
| `quantfoot.data.rfef_fixture_evidence` | 124 | üretim | Audited Spanish men's U19 calendar links, kept separate from odds and scores. |
| `quantfoot.data.rfef_referees` | 47 | üretim | Reviewed RFEF appointments. Exact one-day evidence, never a selection input. |
| `quantfoot.data.sharp_sources` | 565 | üretim | Unified sharp odds aggregation: The Odds API v4, football-data fixtures, and freshness merging. |
| `quantfoot.data.shot_xg_lineup` | 370 | üretim | Shot-level geometric xG model, confirmed lineup/fatigue impact, and open-data adapters. |
| `quantfoot.data.soccerdata_bridge` | 1703 | üretim | Integration bridge for probberechts/soccerdata (https://github.com/probberechts/soccerdata). |
| `quantfoot.data.takim_karantina` | 64 | yalnız test/araştırma | Eşleşmeyen takım adları için hafif karantina kuyruğu. |
| `quantfoot.data.understat` | 90 | üretim | Understat gerçek xG — sayfadaki gömülü ``JSON.parse('...')`` bloklarını çözer (resmî API yok). |
| `quantfoot.data.verified_fixture_pairs` | 42 | üretim | Source-checked exceptions for exact provider pairs, never global aliases. |
| `quantfoot.data.verified_results` | 97 | üretim | Secondary FT evidence for fixtures absent from the ESPN scoreboard. |
| `quantfoot.data.weather` | 268 | üretim | Free, zero-key Open-Meteo match-time severe weather checker (heavy rain, high wind, snow). |
| `quantfoot.data.web_research` | 745 | üretim | Maç başına web-araştırma adımı: herkese açık kaynaklardan takım bilgisi toplar. |
| `quantfoot.data.xg_arsiv` | 525 | üretim | Ücretsiz maç xG arşivi: Understat (EPL, La Liga, Bundesliga, Serie A, Ligue 1, RFPL), 2014/15'ten bugüne. |
| `quantfoot.data.xg_proxy` | 90 | üretim | Causal box-score Expected Goals (xG) estimator trained strictly on past matches. |

## evaluation (27 modül)

| Modül | Satır | Rol | Açıklama |
|---|---:|---|---|
| `quantfoot.evaluation.archive_day_coverage` | 84 | yalnız test/araştırma | Read-only coverage diagnostic based on explicitly supplied daily source evidence. |
| `quantfoot.evaluation.backtest` | 726 | üretim | Strict zero-leakage walk-forward v4 backtester across Pyramid club leagues and Pinnacle 2026 feeds. |
| `quantfoot.evaluation.espn_score_cache` | 58 | üretim | Read legacy ESPN results safely, without changing regulation scores or receipts. |
| `quantfoot.evaluation.fixture_count_audit` | 150 | yalnız test/araştırma | Count explicitly reviewed duplicate fixtures without changing the ledger. |
| `quantfoot.evaluation.forecast_timing` | 44 | üretim | Classify reported publication timing without treating missing metadata as evidence. |
| `quantfoot.evaluation.haftalik_karne` | 423 | üretim | Haftalık karne: ileri kayıttan geçen haftanın (pazartesi–pazar, TSİ) kısa özeti. |
| `quantfoot.evaluation.hata_analizi` | 388 | üretim | Tutmayan seçimlerin hata analizi: her kaybın olası nedeni ve tekrarlayan hata kalıpları. |
| `quantfoot.evaluation.ileri_kayit` | 1250 | üretim | İleriye dönük tahmin defteri: motorun gerçek (maç öncesi kaydedilmiş) başarısı. |
| `quantfoot.evaluation.ileri_piyasa` | 190 | üretim | İleri defterdeki tek satırdan motor–Nesine kıyası; tahmin veya seçim üretmez. |
| `quantfoot.evaluation.kor_pazar` | 398 | üretim | Forward-only evaluation of goal-market selections from a frozen prematch forecast. |
| `quantfoot.evaluation.lig_karnesi` | 153 | üretim | Lig karnesi: ileriye dönük kayıttaki Nesine değer seçimlerinin lig lig ölçümü ve kaybettiren ligi dışlama kura |
| `quantfoot.evaluation.market_benchmark` | 101 | yalnız test/araştırma | Does the model add information to the market? Pooling-weight test and closing-line value. |
| `quantfoot.evaluation.meta_shadow` | 491 | üretim | Prospective, research-only calibration. Does not create or approve picks. |
| `quantfoot.evaluation.metrics` | 196 | üretim | Strictly proper scoring rules, calibration diagnostics, and betting risk-return metrics. |
| `quantfoot.evaluation.nesine_kayit` | 617 | üretim | Sık Nesine oran kaydının GitHub kopyası (``data/nesine_kayit``): yazma, okuma, kapanış oranı. |
| `quantfoot.evaluation.performans_paneli` | 186 | üretim | Shared-fixture forward comparison and first-to-last observed Nesine movements. |
| `quantfoot.evaluation.poly_kor` ⓟ | 165 | üretim | Prospective Polymarket comparison only; production selection never reads this ledger. |
| `quantfoot.evaluation.pro_expanded` | 164 | üretim | Separate prospective Pro ledger for explicitly verified calendar-year leagues. |
| `quantfoot.evaluation.pro_forward` | 223 | üretim | Freeze native Pro market probabilities using only earlier league results. |
| `quantfoot.evaluation.pro_xg_shadow` | 126 | üretim | Research-only, pre-match Pro 1X2 and goal markets with vs without historical xG. |
| `quantfoot.evaluation.psl_archive_research` | 182 | yalnız test/araştırma | Audit one PSL season snapshot offline. This module is not an engine input. |
| `quantfoot.evaluation.psl_pro_settlement` | 138 | yalnız test/araştırma | Score one frozen PSL research comparison without fetching or writing any data. |
| `quantfoot.evaluation.reporting` | 168 | üretim | Publication-grade analytics plots for model validation, calibration, and equity curves. |
| `quantfoot.evaluation.settlement` | 675 | üretim | Result fetching and bet settlement shared by the daily pipeline and the bet ledger. |
| `quantfoot.evaluation.walk_forward` | 326 | üretim | Chronological Walk-Forward Backtester & Out-of-Sample Calibration Learner. |
| `quantfoot.evaluation.yuksek_oran_backtest` | 368 | yalnız test/araştırma | Yüksek oranlı pazarlar için sızıntısız ileri-yürüyen (walk-forward) geriye dönük test. |
| `quantfoot.evaluation.zaman_kapisi` | 72 | üretim | Zaman kapısı: eğitim ve tahmin girdilerinde geleceğe bakma (look-ahead) sızıntısını otomatik durdurur. |

## markets (26 modül)

| Modül | Satır | Rol | Açıklama |
|---|---:|---|---|
| `quantfoot.markets.bet_builder` | 228 | üretim | Same-game combinations (Bet Builder / Kombine) priced from one coherent model. |
| `quantfoot.markets.club_half_dna` | 184 | yalnız test/araştırma | Kulüp bazlı 1. yarı / 2. yarı temposu ve geri dönüş DNA katsayıları (Empirical Bayes). |
| `quantfoot.markets.corners_cards` | 322 | üretim | Corner and card markets with team ratings calibrated on `data/matches.csv`. |
| `quantfoot.markets.devig` | 184 | üretim | Bookmaker overround removal (devigging) solvers. |
| `quantfoot.markets.gfi_priors` | 315 | üretim | GLOBAL FOOTBALL INTELLIGENCE türetilmiş öncülleri (data/gfi/*.csv, scripts/gfi_turet.py). |
| `quantfoot.markets.goal_markets` | 310 | üretim | Every goal-based betting market priced exactly from one coherent joint distribution. |
| `quantfoot.markets.goal_timing` | 158 | üretim | Goal-timing markets (İlk gol, son gol, gol dakikası aralığı) from a non-homogeneous Poisson model. |
| `quantfoot.markets.halves_btts` | 197 | üretim | Correlated Gamma-Poisson half-split pricing for 1H BTTS, 2H BTTS, and Both-Halves BTTS. |
| `quantfoot.markets.ilk11_guncelleme` | 347 | üretim | Kesin ilk 11 açıklanınca Kapanış ve Yarı Motoru tahminlerini güncelleme. |
| `quantfoot.markets.kadro_haber` | 153 | üretim | Eksik oyuncunun fiyata etkisi: ilk 11 güncellemesinin kullandığı hesaplar. |
| `quantfoot.markets.kalshi_client` ⓟ | 231 | üretim | Kalshi ücretsiz açık REST API istemcisi ve Polymarket çapraz doğrulama. |
| `quantfoot.markets.korner_kart_piyasa` | 321 | üretim | Piyasa bilgili korner ve kart modeli. |
| `quantfoot.markets.league_halves` | 167 | üretim | League first-half goal share from data/lig_yari_oranlari.csv (scripts/gfi_yari_oranlari.py). |
| `quantfoot.markets.market_book` | 227 | üretim | One call that prices all 20 market families for a match. |
| `quantfoot.markets.nesine_deger` | 545 | üretim | Nesine oranlarını keskin piyasanın (Pinnacle / borsa) marjsız adil olasılığıyla karşılaştırır. |
| `quantfoot.markets.nesine_uyari` | 479 | üretim | Anlık Nesine gecikme uyarısı: Nesine oranı, taze borsa fiyatının adil oranını belirgin geçince bildirim. |
| `quantfoot.markets.omni_markets` | 467 | üretim | Omni-market probability engine covering all FT, 1H, 2H, HT/FT, Goal Band, BTTS, and Exact Score markets. |
| `quantfoot.markets.oran_kaymasi` | 202 | üretim | Erken oran → kapanış oranı kaymasını tahmin eder ve erken giriş sinyali verir. |
| `quantfoot.markets.player_markets` | 163 | üretim | Goalscorer and player-prop markets (golcü, asist, şut, isabetli şut, pas, kart). |
| `quantfoot.markets.poly_para_akisi` ⓟ | 748 | üretim | Nesine'den tamamen bağımsız Polymarket + Kalshi Maç Pazarları Para Akışı Radarı (v2). |
| `quantfoot.markets.polymarket_alarm` ⓟ | 238 | yalnız test/araştırma | Bağımsız Polymarket Maç Önü + Canlı Para Akışı / Steam Alarm Motoru. |
| `quantfoot.markets.pricing` | 221 | üretim | Unified bivariate score-matrix pricing, Skellam goal-difference distribution, and AH settlement. |
| `quantfoot.markets.score_calibrator` | 175 | yalnız test/araştırma | Multinomial Skor Kalibrasyonu & Akıllı Çoklu-Skor Örtme (Score Dutching). |
| `quantfoot.markets.selection_policy` | 52 | üretim | Common selection thresholds; these never alter a motor's probabilities. |
| `quantfoot.markets.tail_goals` | 676 | üretim | Overdispersed bivariate tail-goal pricing for high-total (5.5+ / 6+ goals) research. |
| `quantfoot.markets.yuksek_oran_modeli` | 481 | üretim | Yüksek oranlı pazarlar için yarı-bazlı skor modeli (analiz katmanı, banko kupona GİRMEZ). |

## models (23 modül)

| Modül | Satır | Rol | Açıklama |
|---|---:|---|---|
| `quantfoot.models.balanced_residual` | 234 | yalnız test/araştırma | Dengeli / yüksek oranlı 1X2 maçları için piyasa-artık (Market-Residual) LightGBM modeli. |
| `quantfoot.models.bivariate_poisson` | 414 | üretim | Bivariate Poisson & Diagonal-Inflated Football Goal Model (Karlis & Ntzoufras 2003). |
| `quantfoot.models.consensus_engine` | 287 | üretim | Source-weighted price diagnostics, causal log-pool and model-risk diagnostics. |
| `quantfoot.models.dixon_coles` | 272 | üretim | Vectorized Time-Decayed Dixon-Coles (1997) model with optional xG-blended likelihood. |
| `quantfoot.models.dynamic_gas_poisson` | 196 | üretim | Pure-Python Score-Driven Dynamic GAS-Poisson Football Model (Koopman & Lit 2019). |
| `quantfoot.models.ensemble` | 393 | üretim | Probability calibration (Temperature & Dirichlet ODIR) and v4 Pyramid Super-Ensemble. |
| `quantfoot.models.gap_ratings` | 79 | üretim | Edward Wheatcroft (2020) Generalised Attacking Performance (GAP) Ratings. |
| `quantfoot.models.gas_poisson` | 160 | üretim | Koopman & Lit (2015, 2019) Dual-Signal Score-Driven (GAS) Poisson State-Space Goal Model. |
| `quantfoot.models.glicko2` | 137 | üretim | Adaptive Glicko-2 rating system for association football with off-season RD inflation. |
| `quantfoot.models.kalman` | 281 | üretim | Laplace-Extended Kalman Filter State-Space Poisson Goal/xG/SOT Model. |
| `quantfoot.models.kapanis_motoru` | 296 | üretim | Kapanış Motoru: closing-anchored market engine with calibrated derived markets and honest pick selection. |
| `quantfoot.models.kapanis_site` | 106 | üretim | Panel (site) tahmini için Kapanış Motoru + Yarı Motoru köprüsü. |
| `quantfoot.models.market_ratings` | 177 | üretim | Market-implied team ratings: a Dixon-Coles model fitted to the goal rates past sharp prices implied. |
| `quantfoot.models.ordinal` | 65 | üretim | Proportional-odds Ordered Logistic Regression for ordinal football outcomes (H < D < A). |
| `quantfoot.models.pi_ratings` | 163 | üretim | Football Pi-Ratings (Constantinou & Fenton 2013, Journal of Quantitative Analysis in Sports). |
| `quantfoot.models.probability_fusion` | 421 | üretim | Multi-model Logarithmic Opinion Pool, out-of-sample calibration, proper scoring & uncertainty. |
| `quantfoot.models.pyramid` | 94 | üretim | Cross-division football pyramid constants and promotion/relegation regression helpers. |
| `quantfoot.models.ratings` | 270 | üretim | Strictly causal match-by-match Elo, Pi-Ratings (Constantinou & Fenton), and rolling stats. |
| `quantfoot.models.season_market_form` | 45 | üretim | Pre-match 1X2 challenger. State is scoped to one league and one season. |
| `quantfoot.models.sklearn_compat` | 28 | üretim | Version-neutral constructors for scikit-learn estimators whose arguments are being renamed. |
| `quantfoot.models.weibull_copula` | 129 | üretim | Boshnakov, Kharrat & McHale (2017) Bivariate Weibull Count + Frank Copula Model. |
| `quantfoot.models.xg_dixon_coles` | 438 | üretim | Hybrid Goals + xG Time-Decayed Dixon-Coles model with empirical Bayes shrinkage. |
| `quantfoot.models.yari_motoru` | 403 | üretim | Yarı Motoru: İY/MS, iki yarıda KG, 5.5 / 6.5 Üst, İY skoru ve 2. yarı skoru tek ortak dağılımdan. |

## strategy (4 modül)

| Modül | Satır | Rol | Açıklama |
|---|---:|---|---|
| `quantfoot.strategy.bahis_miktari` | 97 | üretim | Değer listesi için bahis miktarı kuralı: çeyrek Kelly, sıkı tavanlar, aşağı yuvarlama. |
| `quantfoot.strategy.clv_filter` | 55 | üretim | Causal Closing Line Value (CLV) Preservation Filter for soft-book alpha selection. |
| `quantfoot.strategy.kelly` | 295 | üretim | Fractional Kelly criterion, correlated portfolio optimization, and MacLean-Thorp-Ziemba risk metrics. |
| `quantfoot.strategy.value` | 353 | üretim | Value bet identification across sharp-reference and multi-market fundamental modes. |

## Giriş betikleri (iş akışı / komut)

`quantfoot.cli`, `scripts.arastirma_kapsam`, `scripts.avrupa_eksik_hakem`, `scripts.backtest_karsilastir`, `scripts.cron_yedek`, `scripts.deep_data_audit`, `scripts.elo_yerel_guncelle`, `scripts.fetch_global_odds`, `scripts.gunluk_elo_xg`, `scripts.gunun_maclari`, `scripts.haftalik_karne`, `scripts.hata_analizi`, `scripts.ileri_kayit`, `scripts.ilk11_guncelle`, `scripts.kalshi_tarama`, `scripts.mac_tahmin`, `scripts.motor_kor_test`, `scripts.nesine_2020_coverage`, `scripts.nesine_hareket_ozeti`, `scripts.nesine_uyari`, `scripts.open_matchday_tahmin`, `scripts.poly_kor`, `scripts.poly_para_akisi`, `scripts.reconcile_ledger`, `scripts.repo_denetimi`, `scripts.sezon_oran_karnesi`, `scripts.xg_guncelle`

## Giriş dışı betikler

Belgelerde ve raporlarda yeniden üretim komutu olarak anılan araştırma betikleridir; hiçbiri
üretim tahminini değiştirmez:

`scripts.arsiv_2020_tamamla`, `scripts.arsiv_2526_2627_tamamla`, `scripts.arsiv_derin_tamamla`, `scripts.arsiv_ek_kaynak`, `scripts.arsiv_espn_ligler`, `scripts.arsiv_guncelle`, `scripts.arsiv_kapsam_denetimi`, `scripts.arsiv_kur`, `scripts.arsiv_ozet`, `scripts.arsiv_wiki_tara`, `scripts.arsiv_yari_oranlari`, `scripts.backtest_htft`, `scripts.backtest_score_archive`, `scripts.espn_detay_tara`, `scripts.espn_devre_teyit`, `scripts.espn_lig_tara`, `scripts.evaluate_corner_card_models`, `scripts.fit_advanced_models`, `scripts.form_turet`, `scripts.gfi_turet`, `scripts.gfi_yari_oranlari`, `scripts.ilk11_guncelleme_dogrulama`, `scripts.ilk11_piyasa_testi`, `scripts.kapanis_motoru_backtest`, `scripts.kapanis_tahmin`, `scripts.model_piyasa_karsilastirma`, `scripts.motor_denetimi`, `scripts.nesine_deger`, `scripts.nesine_deger_backtest`, `scripts.nesine_geriye_doldur`, `scripts.oran_kaydi`, `scripts.oran_kaymasi`, `scripts.pazar_kapsami_denetimi`, `scripts.polymarket_alarm`, `scripts.polymarket_takip`, `scripts.skor_tahmin_olcum`, `scripts.takim_karantina`, `scripts.tam_analiz`, `scripts.xg_etki_olcum`, `scripts.yari_tahmin`

Toplam `src` satırı: 38996.
