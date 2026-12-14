# scripts/ kataloğu

Buradaki her dosya `PYTHONPATH=src python3 scripts/<ad>.py --help` ile çalışır. Dosyalar yerinde duruyor: testler, iş akışları ve
`src/` içindeki mesajlar bu yollara bağlı. Yeni bir script eklerken aşağıdaki gruplardan birine bir satır ekle;
`tests/test_scripts_katalog.py` listede olmayan script'i yakalar.

## 1. Günlük kullanım: tahmin ve rapor

- `gunun_maclari.py`: günün tüm maçları tek komutla; fiyat, Kapanış ve Yarı motorları, değer, oran kayması, korner/kart, kadro haberi + yapay zekânın doldurduğu web araştırması (`arastirma.json`) → `tahminler/gunluk/<tarih>/rapor.md` (AGENTS.md, `make gunun-maclari`). Bir adım düşerse rapor yine yazılır ama komut 1 koduyla çıkar.
- `mac_tahmin.py`: tek maç Pro tahmini (CLI).
- `kapanis_tahmin.py`: Kapanış Motoru ile tek maç; Pinnacle fiyatından tüm varsayılan pazarlar.
- `yari_tahmin.py`: Yarı Motoru; İY/MS, iki yarıda KG, 5.5 Üst, İY ve 2. yarı skoru (tek maç ya da bülten).
- `nesine_deger.py`: günlük değer listesi; Nesine oranı keskin piyasanın adil oranından yüksek mi; önerilen miktar (`--kasa` ile TL).
- `nesine_uyari.py`: anlık Nesine gecikme uyarısı; Nesine oranı taze borsa adil oranını %4 geçince GitHub konusuna (isteğe bağlı Telegram) bildirim → `data/ileri_kayit/*/uyari.jsonl` (`nesine-uyari` işi, 10 dakikada bir; `docs/NESINE_UYARI.md`). Nesine ya da borsa fiyatı okunamayan, bildirimi gitmeyen tur 1 döner; bir çalıştırmada 3 tur böyle olursa iş kırmızı biter.
- `nesine_geriye_doldur.py`: kayıt başlamadan önceki günlerin Nesine MS ve 2,5 oranı, açık iddaa arşivinin (`alibingul-dev/iddaa-scanner`) git geçmişinden → `data/ileri_kayit/*/nesine_geriye.jsonl` (`docs/ORAN_KAYDI.md`).
- `nesine_hareket_ozeti.py` günün maçlarında ilk, son, en düşük ve en yüksek Nesine oranları ile yön değişimlerini raporlar.
- `oran_kaydi.py`: yerel Nesine oran kaydı; birkaç dakikada bir, yalnız değişen oranlar → `tahminler/oran_kaydi/`, `--git-push` ile `data/nesine_kayit/` (`docs/ORAN_KAYDI.md`).
- `oran_kaydi_arkaplan.ps1`: oran kaydını Windows'ta pencere açmadan arka planda kurar / durdurur / kaldırır.
- `tam_analiz.py`: oran dışı tam maç dosyası (eksikler, yoğunluk, form, karşılaşma geçmişi, keskin piyasa).
- `open_matchday_tahmin.py`: Open-Matchday 100+ ligden birini eğitip fikstür tahmini veya backtest (`make open-matchday`).

## 2. GitHub Actions'ın çalıştırdıkları

- `fetch_global_odds.py`: keskin global fiyatlar → `data/global_odds/latest/` (`global-odds` işi).
- `elo_yerel_guncelle.py`: yerel kulüp Elo'sunu (`data/clubelo_fallback.json`) ESPN sonuçlarıyla günlük ilerletir (bir gün, ABD'deki son maçları bitince, ertesi gün 09:00 UTC'den sonra okunur); Tahminler bu yerel Elo'yu kullanır.
- `ilk11_guncelle.py`: kesin ilk 11 açıklanınca eksik düzenli oyuncular ve güncel tahmin → `data/ileri_kayit/*/kadro.jsonl` (`ilk11-guncelle` işi; bakılacak maç varken `oran-tazele` döngüsü 15 dakikada bir başlatır, `--bekleyen`; yerelde `--dongu 10 --git-pull`).
- `cron_yedek.py`: GitHub cron'u başlatmayan seyrek işlerin yedeği; `global-odds` 6 saattir tam çekim yapmadıysa (`references.json` `full_utc`; hafif çalıştırmalar sayılmaz), `xg-guncelle` 26 saattir çalışmadıysa, `haftalik-karne` pazartesi 02:30 UTC'den beri çalışmadıysa başlatır (`oran-tazele` döngüsünden saatte bir).
- `xg_guncelle.py`: ücretsiz maç xG'si (Understat; site kapalıyken worldfootballR arşivi) → `data/xg/understat_maclar.csv.gz` (`xg-guncelle` işi, günde bir; arşiv pazartesileri). Understat'tan hiçbir lig-sezon okunamazsa iş kırmızı biter.
- `ileri_kayit.py`: ileriye dönük tahmin defteri; maç öncesi tahmin ve fiyat, maç sonrası ESPN skoru, haftalık isabet/CLV/kâr özeti ve lig karnesi (kaybettiren lig değer listesinden çıkar) → `data/ileri_kayit/`, `reports/ileri_kayit/` (`ileri-kayit` işi, saatte bir).
- `hata_analizi.py`: tutmayan ve kapanışa kaybeden seçimlerin nedenleri; pazar, lig, oran bandı, fiyat yaşı, fiyat kaynağı ve EV bandına göre gruplar, ≥30 örnekte tekrarlayan kalıbı işaretler, kural değiştirmez, yalnız öneri yazar → `reports/ileri_kayit/HATALAR.md`, `hata_analizi.json` (`ileri-kayit` işi, saatte bir).
- `haftalik_karne.py`: geçen haftanın (pazartesi–pazar, TSİ) kısa, tablosuz karnesi: değerli seçimler, birim ve çeyrek Kelly kâr/getiri, CLV, motor dökümü, lig karnesi, Nesine uyarıları, başlangıçtan bugüne toplam → `reports/ileri_kayit/HAFTALIK.md` (`haftalik-karne` işi, pazartesi 05:41 TSİ).

## 3. Sonuç, getiri ve kalibrasyon takibi

- `sezon_oran_karnesi.py`: 2026/27 MS açılış oranları karnesi (`make season-odds-report`).

## 4. Model ölçümü ve araştırma (rapor üretir)

- `ml_count_forward_preflight.py` — Dondurulmuş korner/kart ağırlıklarını ve tam sayım dağılımlarını çevrimdışı doğrular; canlı kayıt başlatmaz.
- `ml_goal_event_coverage.py`: mevcut gol olaylarının skor, dakika ve kimlik eşleşmesini salt okunur denetler.
- `ml_count_component_reference.py`: mevcut korner/kart bileşenlerini eşleşen tarihsel örnekte ölçer; kör test değildir.
- `ml_count_history_ablation.py`: korner/kart geçmişinin ek katkısını aynı maçlarda ölçer (üretim dışı).
- `ml_footbayes_shadow.py`: sabit tarihli Bayesian ve GLM skor kıyası; üretim dışı.
- `ml_footbayes_fit.R`: footBayes MCMC deneyinin izole R çalıştırıcısı.
- `ml_count_ensemble_shadow.py`: korner/kart dağılımlarının geçmiş yıl ağırlıklarıyla ortak kıyası.
- `ml_goal_ensemble_shadow.py`: geçmiş sezon tahminlerinden ortak dağılım ağırlığı öğrenen araştırma deneyi.
- `ml_kumo_controls.py`: aynı örneklemde daha güçlü Kumo kontrol modelleri.
- `ml_kumo_shadow.py`: NVIDIA Kumo ilişkisel pilotu; her maç için ayrık geçmiş kayıtları.
- `ml_chronos2_shadow.py`: Chronos-2 maç sıralı geçmiş pilotu, basit hareketli ortalama ve EWMA kontrolleri.
- `ml_tabpfn_shadow.py`: TabPFN v2 küçük CPU pilotu, eşit bağlamlı kontroller ve lisans sınırı.
- `ml_tabicl_shadow.py`: TabICLv2 CPU pilotu, eşit bağlamlı lojistik ve CatBoost kontrolü.
- `ml_season_goal_reference.py`: 2026/27 ortak maçlarda fiyatlı yarı ve fiyat içermeyen adayları karşılaştırır; geçmişe dönük.
- `ml_xgblss_shadow.py`: XGBoostLSS Poisson, standart XGBoost ve GLM karşılaştırması; isteğe bağlı bağımlılıklar.
- `ml_distribution_shadow.py`: NGBoost ve Poisson regresyonun ortak skor dağılımı üzerinden araştırma denetimi.
- `advanced_ml_shadow.py`: izole kronolojik ML tanı testi (araştırma dalı, isteğe bağlı CatBoost).
- `advanced_ml_all_markets.py`: gol temelli MarketBook seçeneklerinin ortak dağılımla karşılaştırması; üretim dışı.
- `advanced_ml_count_markets.py`: tam maç korner/kart seçeneklerinin izole karşılaştırması; üretim dışı.

- `model_piyasa_karsilastirma.py`: modeller vs Pinnacle kapanışı, walk-forward (`reports/research/model_vs_piyasa.md`).
- `motor_denetimi.py`: tam motor arşivde Pinnacle fiyatıyla (`reports/research/motor_denetimi.md`).
- `kapanis_motoru_backtest.py`: Kapanış Motoru ileri-yürüyen ölçümü (`reports/research/kapanis_motoru.md`).
- `beraberlik_devre_testi.py` MS X kalibrasyonu ve devre skoruyla ikinci yarı tahminini önceki sezonlarla sınar. 2026/27 borsa testi için `--borsa-2627` kullanılır.
- `yari_motoru_backtest.py`: Yarı Motoru ölçümü ve canlı parametre dosyası (`reports/research/yari_motoru.md`).
- `nesine_deger_backtest.py`: Nesine–Pinnacle değer mantığının arşivde vekil ölçümü (`reports/research/nesine_deger.md`).
- `oran_kaymasi.py`: oran kayması modeli; ölçüm ve canlı model dosyaları (`reports/research/oran_kaymasi.md`).
- `korner_kart_olcum.py`: piyasa bilgili korner/kart modeli; ölçüm ve canlı model dosyaları.
- `backtest_karsilastir.py`: modellerin kronolojik walk-forward kıyası (`make backtest`).
- `backtest_htft.py`: İY/MS dokuz durum için çevrimdışı kıyas.
- `backtest_score_archive.py`: İY ve MS kesin skor kıyası.
- `skor_tahmin_olcum.py`: skor tahmini ve beraberlik ölçümü (2019-2022 öğren, 2023+ sına); 2.5 fiyatı yokken MS fiyatından gol katsayıları (`--fit`) → `reports/research/skor_tahmini.md`.
- `ilk11_piyasa_testi.py`: ilk 11 fiyata bilgi ekliyor mu.
- `ilk11_guncelleme_dogrulama.py`: ilk 11 güncellemesinin üretim koduyla geçmiş testi (etkiler 2022 öncesinde öğrenilir) → `reports/research/ilk11_guncelleme.md`.
- `xg_etki_olcum.py`: gerçek xG, şut tahminine göre ilk motoru iyileştiriyor mu (walk-forward) → `reports/research/xg_etki.md`.
- `evaluate_corner_card_models.py`: takım korner/kart reytingleri lig ortalamasını geçiyor mu.
- `pazar_kapsami_denetimi.py`: 20 bahis ailesi için `data/nesine_kayit` ve `MarketBook` sistem geneli pazar kapsamı denetimi (`docs/PAZAR_KAPSAMI_20_AILE.md`).

## 5. Kalibrasyon ve türetilmiş tablo üretenler (`data/` altına yazar)

- `fit_advanced_models.py`: 5 ileri algoritmanın kalibrasyon dosyaları.
- `form_turet.py`: 120 günlük takım formu taslağı.
- `gfi_turet.py`: GFI dışa aktarımından küçük tablolar.
- `gfi_yari_oranlari.py`: GFI arşivinden lig yarı oranları.
- `arsiv_yari_oranlari.py`: Orta Avrupa ligleri için yarı taban oranları.

## 6. Arşiv güncelleme ve onarım

- `arsiv_2020_tamamla.py`: 2020+ kadın turnuvası ve 3 yanlış satır temizliği, `0-0` ve tekil İY onarımı, CC BY 4.0 Football Charts, ODC-BY 1.0 `schochastics`, CC0 `martj42` ve ESPN scoreboard eklemeleri (`--dry-run` destekli).
- `arsiv_derin_tamamla.py`: MIT `xgabora` Elo doldurma (medyan fark kapılı), ODC-BY `schochastics` `goals_time`/`goals_time2` gol dakikası arşivi ve İY türetimi (≥%99 uyum kapılı), CC0 `openfootball` 2025/26–2026/27 taze sezon tamamlaması.
- `arsiv_guncelle.py`: `data/matches.csv`'yi football-data.co.uk ile günceller.
- `arsiv_kur.py`: geniş maç arşivini (`data/arsiv/`) kurar.
- `arsiv_ek_kaynak.py`: arşive ek kaynakları tekrarsız ekler.
- `arsiv_espn_tara.py`: ESPN scoreboard'dan geçmiş günler.
- `arsiv_espn_ligler.py`: ESPN lig kimliği tablosu.
- `espn_lig_tara.py`: ESPN lig scoreboard'undan biten maçlar.
- `espn_detay_tara.py`: ESPN maç özetinden İY skoru ve istatistikler.
- `arsiv_wiki_tara.py`: Wikipedia sezon sayfalarından sonuçlar.
- `takim_karantina.py`: eşleşmeyen takım adlarını kuyruğa yazar.

## 7. Arşiv denetimi ve özet

- `arsiv_kapsam_denetimi.py`: arşiv kapsam raporu (kaynağı değiştirmez).
- `arsiv_ozet.py`: ek arşiv özetini üretir veya doğrular.

## Gözden geçirilecekler

Şu script'ler ne testlerden, ne iş akışlarından çağrılıyor; veri yeniden kurulurken ya da elle ölçümde kullanılır
(11 Ara 2026): `arsiv_espn_ligler.py`, `arsiv_yari_oranlari.py`.
11 Ara üçüncü denetimde emekli kupon sistemine ve biten deneylere ait `ai_history_audit.py`,
`historical_coupon_summary.py`, `post_lineup_recheck.py`, `ortak_skor_deneyi.py`, `yuksek_oran_yeni_pazar.py`,
`form_etki_olcum.py` silindi (git geçmişinde duruyor).
- `motor_kor_test.py` — Aynı maçlarda geçmişe dönük ağırlık, hata ve yarı denetimi.
- `motor_kanit.py` — 2026/27 referans ve güven aralığı ölçümü. `python scripts/motor_kor_test.py --kanit` ile çalışır.
