# scripts/ kataloğu

Buradaki her dosya `PYTHONPATH=src python3 scripts/<ad>.py --help` ile çalışır. Dosyalar yerinde duruyor: testler, iş akışları ve
`src/` içindeki mesajlar bu yollara bağlı. Yeni bir script eklerken aşağıdaki gruplardan birine bir satır ekle;
`tests/test_scripts_katalog.py` listede olmayan script'i yakalar.

## 1. Günlük kullanım: tahmin ve panel

- `gunun_maclari.py`: günün tüm maçları tek komutla; fiyat, Kapanış ve Yarı motorları, değer, oran kayması, korner/kart, kadro haberi + yapay zekânın doldurduğu web araştırması (`arastirma.json`) → `tahminler/gunluk/<tarih>/rapor.md` (AGENTS.md, `make gunun-maclari`). Bir adım düşerse rapor yine yazılır ama komut 1 koduyla çıkar.
- `mac_tahmin.py`: tek maç Pro tahmini (CLI).
- `kapanis_tahmin.py`: Kapanış Motoru ile tek maç; Pinnacle fiyatından tüm varsayılan pazarlar.
- `yari_tahmin.py`: Yarı Motoru; İY/MS, iki yarıda KG, 5.5 Üst, İY ve 2. yarı skoru (tek maç ya da bülten).
- `nesine_deger.py`: günlük değer listesi; Nesine oranı keskin piyasanın adil oranından yüksek mi; önerilen miktar (`--kasa` ile TL).
- `nesine_uyari.py`: anlık Nesine gecikme uyarısı; Nesine oranı taze borsa adil oranını %4 geçince GitHub konusuna (isteğe bağlı Telegram) bildirim → `data/ileri_kayit/*/uyari.jsonl` (`nesine-uyari` işi, 10 dakikada bir; `docs/NESINE_UYARI.md`). Nesine ya da borsa fiyatı okunamayan, bildirimi gitmeyen tur 1 döner; bir çalıştırmada 3 tur böyle olursa iş kırmızı biter.
- `nesine_geriye_doldur.py`: kayıt başlamadan önceki günlerin Nesine MS ve 2,5 oranı, açık iddaa arşivinin (`alibingul-dev/iddaa-scanner`) git geçmişinden → `data/ileri_kayit/*/nesine_geriye.jsonl` (`docs/ORAN_KAYDI.md`).
- `oran_kaydi.py`: yerel Nesine oran kaydı; birkaç dakikada bir, yalnız değişen oranlar → `tahminler/oran_kaydi/`, `--git-push` ile `data/nesine_kayit/` (`docs/ORAN_KAYDI.md`).
- `oran_kaydi_arkaplan.ps1`: oran kaydını Windows'ta pencere açmadan arka planda kurar / durdurur / kaldırır.
- `tam_analiz.py`: oran dışı tam maç dosyası (eksikler, yoğunluk, form, karşılaşma geçmişi, keskin piyasa).
- `open_matchday_tahmin.py`: Open-Matchday 100+ ligden birini eğitip fikstür tahmini veya backtest (`make open-matchday`).
- `tahmin_zaman_damgasi.py`: tahmin makbuzu hazırlar/doğrular (ağ kullanmaz).
- `post_lineup_recheck.py`: ilk 11 açıklandıktan sonra kupon kontrolü (seçimleri değiştirmez).

## 2. GitHub Actions'ın çalıştırdıkları

- `fetch_global_odds.py`: keskin global fiyatlar → `data/global_odds/latest/` (`global-odds` işi).
- `elo_gorus.py`: Club Elo görüşü ve `--cek` ile günlük Elo çekimi.
- `elo_yerel_guncelle.py`: yerel kulüp Elo'sunu (`data/clubelo_fallback.json`) ESPN sonuçlarıyla günlük ilerletir (bir gün, ABD'deki son maçları bitince, ertesi gün 09:00 UTC'den sonra okunur); Club Elo GitHub'dan erişilemediği için tahminler bunu kullanır.
- `clubelo_izle.py`: Club Elo anlığının varlığı ve tazeliği.
- `ilk11_guncelle.py`: kesin ilk 11 açıklanınca eksik düzenli oyuncular ve güncel tahmin → `data/ileri_kayit/*/kadro.jsonl` (`ilk11-guncelle` işi; bakılacak maç varken `oran-tazele` döngüsü 15 dakikada bir başlatır, `--bekleyen`; yerelde `--dongu 10 --git-pull`).
- `cron_yedek.py`: GitHub cron'u başlatmayan seyrek işlerin yedeği; `global-odds` 6 saattir tam çekim yapmadıysa (`references.json` `full_utc`; hafif çalıştırmalar sayılmaz), `xg-guncelle` 26 saattir çalışmadıysa, `haftalik-karne` pazartesi 02:30 UTC'den beri çalışmadıysa başlatır (`oran-tazele` döngüsünden saatte bir).
- `xg_guncelle.py`: ücretsiz maç xG'si (Understat; site kapalıyken worldfootballR arşivi) → `data/xg/understat_maclar.csv.gz` (`xg-guncelle` işi, günde bir; arşiv pazartesileri). Understat'tan hiçbir lig-sezon okunamazsa iş kırmızı biter.
- `ileri_kayit.py`: ileriye dönük tahmin defteri; maç öncesi tahmin ve fiyat, maç sonrası ESPN skoru, haftalık isabet/CLV/kâr özeti ve lig karnesi (kaybettiren lig değer listesinden çıkar) → `data/ileri_kayit/`, `reports/ileri_kayit/` (`ileri-kayit` işi, saatte bir).
- `haftalik_karne.py`: geçen haftanın (pazartesi–pazar, TSİ) kısa, tablosuz karnesi: değerli seçimler, birim ve çeyrek Kelly kâr/getiri, CLV, motor dökümü, lig karnesi, Nesine uyarıları, başlangıçtan bugüne toplam → `reports/ileri_kayit/HAFTALIK.md` (`haftalik-karne` işi, pazartesi 05:41 TSİ).

## 3. Sonuç, getiri ve kalibrasyon takibi

- `gunluk_kalibrasyon_dongusu.py`: günlük kalibrasyon ve CLV döngüsü (`make daily-clv`).
- `ledger_report.py`: oynanan bahisleri sonuçla kapatır, kalibrasyon ve kâr ölçer.
- `getiri_raporu.py`: hangi bahis türü Nesine'de gerçekten kazandırıyor.
- `clv_analiz.py`: CLV, marj arındırma kıyası ve Brier ayrıştırması.
- `ai_history_audit.py`: bütün yapay zekâların geçmiş tahmin ve kuponlarını bağımsız sonuçlar.
- `historical_coupon_summary.py`: arşivlenmiş kuponları ve işlemleri ayrı ayrı toplar.
- `oz_gelistirme.py`: aktif yapay zekânın bitmiş günleri için öz-geliştirme raporu.
- `banko_bant_kontrol.py`: P ≥ 0,70 banko bandı hâlâ tutuyor mu.
- `sezon_oran_karnesi.py`: 2026/27 MS açılış oranları karnesi (`make season-odds-report`).
- `kabul_kapisi.py`: yeni bir pazar/model değişikliği için kabul kapısı.

## 4. Model ölçümü ve araştırma (rapor üretir)

- `model_piyasa_karsilastirma.py`: modeller vs Pinnacle kapanışı, walk-forward (`reports/research/model_vs_piyasa.md`).
- `motor_denetimi.py`: tam motor arşivde Pinnacle fiyatıyla (`reports/research/motor_denetimi.md`).
- `kapanis_motoru_backtest.py`: Kapanış Motoru ileri-yürüyen ölçümü (`reports/research/kapanis_motoru.md`).
- `yari_motoru_backtest.py`: Yarı Motoru ölçümü ve canlı parametre dosyası (`reports/research/yari_motoru.md`).
- `nesine_deger_backtest.py`: Nesine–Pinnacle değer mantığının arşivde vekil ölçümü (`reports/research/nesine_deger.md`).
- `oran_kaymasi.py`: oran kayması modeli; ölçüm ve canlı model dosyaları (`reports/research/oran_kaymasi.md`).
- `korner_kart_olcum.py`: piyasa bilgili korner/kart modeli; ölçüm ve canlı model dosyaları.
- `alt_lig_gecmis_katki.py`: Alt ve ek liglerde football-data sonuç arşivinden Elo/form fiyata katkı yapıyor mu (yapmıyor, `reports/research/alt_lig_gecmis.md`).
- `alt_lig_olcum.py`: Pinnacle alt liglerde daha mı zayıf, lig kademesine göre ölçüm.
- `backtest_karsilastir.py`: modellerin kronolojik walk-forward kıyası (`make backtest`).
- `backtest_htft.py`: İY/MS dokuz durum için çevrimdışı kıyas.
- `backtest_score_archive.py`: İY ve MS kesin skor kıyası.
- `skor_tahmin_olcum.py`: skor tahmini ve beraberlik ölçümü (2019-2022 öğren, 2023+ sına); 2.5 fiyatı yokken MS fiyatından gol katsayıları (`--fit`) → `reports/research/skor_tahmini.md`.
- `archive_calendar_backtest.py`: arşiv takvim onarımı öncesi/sonrası 1X2.
- `ilk11_piyasa_testi.py`: ilk 11 fiyata bilgi ekliyor mu.
- `ilk11_guncelleme_dogrulama.py`: ilk 11 güncellemesinin üretim koduyla geçmiş testi (etkiler 2022 öncesinde öğrenilir) → `reports/research/ilk11_guncelleme.md`.
- `kadro_onem_olcum.py`: eksik oyuncunun önemi (süre + piyasa değeri, transfermarkt-datasets) fiyata bir şey katıyor mu → `reports/research/kadro_onem.md`.
- `xg_etki_olcum.py`: gerçek xG, şut tahminine göre ilk motoru iyileştiriyor mu (walk-forward) → `reports/research/xg_etki.md`.
- `form_etki_olcum.py`: sezon içi form pazar olasılığına bilgi katıyor mu.
- `pazar_politikasi_olcum.py`: her pazar için son 2 sezon isabet ve kalibrasyon.
- `pinnacle_kalibrasyon_olcumu.py`: üretim kalibrasyonu Pinnacle fiyatlı girdilerde doğru mu.
- `yari_kg_walkforward.py`: 2Y KG ve iki yarıda KG walk-forward.
- `iki_yari_kg_arastirma.py`: "İki yarıda KG Var" araştırması.
- `iyms_2ykg_arastirma.py`: İY/MS ve 2Y KG Var araştırması.
- `ortak_skor_deneyi.py`: tekrarlanabilir İY/MS skor deneyi.
- `yuksek_oran_yeni_pazar.py`: yüksek oran katmanı için aday pazarlar.
- `evaluate_corner_card_models.py`: takım korner/kart reytingleri lig ortalamasını geçiyor mu.

## 5. Kalibrasyon ve türetilmiş tablo üretenler (`data/` altına yazar)

- `pazar_kalibrasyonu.py`: 2.5/3.5 Üst, KG Var, zayıf favori kalibrasyonu.
- `bahis_aileleri_kalibrasyon.py`: Nesine pazar aileleri kalibrasyonu.
- `karisim_kalibrasyonu.py`: model ↔ piyasa karışım ağırlığı.
- `korner_olcum.py`: toplam korner Alt/Üst kalibrasyonu.
- `fit_advanced_models.py`: 5 ileri algoritmanın kalibrasyon dosyaları.
- `form_turet.py`: 120 günlük takım formu taslağı.
- `gfi_turet.py`: GFI dışa aktarımından küçük tablolar.
- `gfi_yari_oranlari.py`: GFI arşivinden lig yarı oranları.
- `arsiv_yari_oranlari.py`: Orta Avrupa ligleri için yarı taban oranları.

## 6. Arşiv güncelleme ve onarım

- `arsiv_guncelle.py`: `data/matches.csv`'yi football-data.co.uk ile günceller.
- `arsiv_kur.py`: geniş maç arşivini (`data/arsiv/`) kurar.
- `arsiv_ek_kaynak.py`: arşive ek kaynakları tekrarsız ekler.
- `arsiv_espn_tara.py`: ESPN scoreboard'dan geçmiş günler.
- `arsiv_espn_ligler.py`: ESPN lig kimliği tablosu.
- `espn_lig_tara.py`: ESPN lig scoreboard'undan biten maçlar.
- `espn_detay_tara.py`: ESPN maç özetinden İY skoru ve istatistikler.
- `arsiv_wiki_tara.py`: Wikipedia sezon sayfalarından sonuçlar.
- `arsiv_eksik_ligler.py`: HK/IDN/KOR/TPE/J2 son 2 sezon taraması.
- `arsiv_delik_doldur.py`: `matches.csv` sezon deliklerini kapatır.
- `mac_detay_doldur.py`: boş İY skoru ve istatistik hücrelerini doldurur.
- `pinnacle_doldur.py`: Pinnacle açılış/kapanış sütunları.
- `xg_doldur.py`: gerçek xG'yi yavaşça biriktirir.
- `global_arsiv_tarih_onar.py`: gün/ay ters yazılmış tarihleri onarır.
- `mls_arsiv_tarih_onar.py`: MLS tarihlerini uzlaştırır.
- `takim_karantina.py`: eşleşmeyen takım adlarını kuyruğa yazar.

## 7. Arşiv denetimi ve özet

- `arsiv_kapsam_denetimi.py`: arşiv kapsam raporu (kaynağı değiştirmez).
- `arsiv_ozet.py`: ek arşiv özetini üretir veya doğrular.
- `lig_yil_envanter.py`: lig/yıl boşluk envanteri.
- `ortak_arastirma_dogrula.py`: ortak araştırma alanı ve kaynak alıntı denetimi.

## Gözden geçirilecekler

Şu script'ler ne testlerden, ne iş akışlarından, ne de başka bir dosyadan çağrılıyor (11 Ara 2026). Elle kullanmıyorsan
emekliye ayırmaya adaylar: `arsiv_eksik_ligler.py`, `arsiv_espn_ligler.py`, `arsiv_yari_oranlari.py`, `clv_analiz.py`,
`form_etki_olcum.py`, `historical_coupon_summary.py`, `ortak_skor_deneyi.py`, `post_lineup_recheck.py`,
`yuksek_oran_yeni_pazar.py`.
