# scripts/ kataloğu

Komut satırı araçlarını çalıştırmadan önce aşağıdaki kullanım notlarını okuyun. Bazı dosyalar diğer betiklerin içe aktardığı yardımcı modüllerdir. Dosyalar yerinde duruyor: testler, iş akışları ve
`src/` içindeki mesajlar bu yollara bağlı. Yeni bir script eklerken aşağıdaki gruplardan birine bir satır ekle;
`tests/test_scripts_katalog.py` listede olmayan script'i yakalar.

## Depo bakımı

- `repo_denetimi.py` yerel bağlantıları, betik yollarını ve boş değerlendirmeleri denetler. Kullanım izi bulunmayan dosyaları inceleme için listeler. Hiçbir dosyayı silmez.

## 1. Günlük kullanım: tahmin ve rapor

- `gunun_maclari.py`: günün tüm maçları tek komutla; fiyat, Kapanış ve Yarı motorları, değer, oran kayması, korner/kart, kadro haberi + yapay zekânın doldurduğu web araştırması (`arastirma.json`) → `tahminler/gunluk/<tarih>/rapor.md` (AGENTS.md, `make gunun-maclari`). Bir adım düşerse rapor yine yazılır ama komut 1 koduyla çıkar.
- `gunluk_arastirma_kaydet.py`: araştırma bitince `tahminler/gunluk/<tarih>/` içindeki rapor ve araştırmayı `reports/daily/<tarih>/` altına kalıcı kopyalar, `kapsam.json` ile hangi başlığın kaç maçta bulunamadığını sayar (docs/GUNLUK_ARASTIRMA.md 6. adım). Kadın futbolu girdisi kaydedilmez.
- `arastirma_sirala.py`: araştırılmış maçlar için fiyata dayalı, yeniden üretilebilir üç sıralama.
- `mac_tahmin.py`: tek maç Pro tahmini (CLI).
- `kapanis_tahmin.py`: Kapanış Motoru ile tek maç; Pinnacle fiyatından tüm varsayılan pazarlar.
- `yari_tahmin.py`: Yarı Motoru; İY/MS, iki yarıda KG, 5.5 Üst, İY ve 2. yarı skoru (tek maç ya da bülten).
- `nesine_deger.py`: günlük değer listesi; Nesine oranı keskin piyasanın adil oranından yüksek mi; önerilen miktar (`--kasa` ile TL).
- `nesine_uyari.py`: anlık Nesine gecikme taraması; Nesine oranı taze borsa adil oranını %4 geçince yalnız deftere kayıt, hiçbir yere mesaj gönderilmez → `data/ileri_kayit/*/uyari.jsonl` (`nesine-uyari` işi, 10 dakikada bir; `docs/NESINE_UYARI.md`). Nesine ya da borsa fiyatı okunamayan tur 1 döner; bir çalıştırmada 3 tur böyle olursa iş kırmızı biter.
- `nesine_geriye_doldur.py`: kayıt başlamadan önceki günlerin Nesine MS ve 2,5 oranı, açık iddaa arşivinin (`alibingul-dev/iddaa-scanner`) git geçmişinden → `data/ileri_kayit/*/nesine_geriye.jsonl` (`docs/ORAN_KAYDI.md`).
- `nesine_hareket_ozeti.py` günün maçlarında ilk, son, en düşük ve en yüksek Nesine oranları ile yön değişimlerini raporlar.
- `oran_kaydi.py`: yerel Nesine oran kaydı; birkaç dakikada bir, yalnız değişen oranlar → `tahminler/oran_kaydi/`, `--git-push` ile `data/nesine_kayit/` (`docs/ORAN_KAYDI.md`).
- `reconcile_ledger.py`: Git push çakışmasında bekleyen Polymarket ve Nesine satırlarını silmeden yeniden uygular.
- `ev_toplama.py`: oran kaydının her turunda çalışan ek veri toplama (Nesine sonuçları, kapanış teyidi) → `data/ev_toplama/` (`docs/ORAN_KAYDI.md`).
- `oran_kaydi_arkaplan.ps1`: oran kaydını Windows'ta pencere açmadan arka planda kurar / durdurur / kaldırır.
- `tam_analiz.py`: oran dışı tam maç dosyası (eksikler, yoğunluk, form, karşılaşma geçmişi, keskin piyasa).
- `open_matchday_tahmin.py`: Open-Matchday 100+ ligden birini eğitip fikstür tahmini veya backtest (`make open-matchday`).

## 2. GitHub Actions'ın çalıştırdıkları

- `fetch_global_odds.py`: keskin global fiyatlar → `data/global_odds/latest/` (`global-odds` işi).
- `polymarket_takip.py`: maç önü Polymarket fiyatlarını listeler; `--steam` ve `--oi` ile fiyat hareketi ve açık pozisyonu sorgular. `--kaydet` isteğe bağlı gölge kayıt oluşturur; emir vermez.
- `poly_kor.py` — Polymarket fiyatı ve işlem akışının maç önü karşılaştırması; yalnız araştırma, canlı seçimleri değiştirmez.
- `poly_motivasyon.py`: Polymarket uzun vade piyasalarından (şampiyonluk, ilk 4, küme düşme, tur atlama) takım motivasyon skoru, `skor = max 4·p·(1−p)` → `data/poly_radar/motivasyon.json` (`poly-para-akisi` işinde 6 saatte bir; olasılığa karışmaz).
- `poly_tarihce_topla.py`: kapanmış Polymarket (ve Kalshi) futbol maçlarının başlamadan önceki fiyat geçmişini salt okunur toplar (Data API `/v2/prices-history`) → `data/arsiv/polymarket_mac_oncesi.jsonl.gz`, `data/arsiv/kalshi_mac_oncesi.jsonl.gz`.
- `poly_tarihce_degerlendir.py`: Polymarket ve Kalshi maç önü fiyatlarını Pinnacle ve Betfair borsası kapanışıyla sızıntısız karşılaştırır (karışım ağırlığı zaman ayrımlı) → `reports/research/polymarket_olcum.md`.
- `poly_para_akisi.py`: Polymarket fiyat/hacim izleme ve koşullu Kalshi karşılaştırması. Çift borsa etiketi yalnız aynı tekil pazar ve doğrulanabilir ortak başlama saatiyle verilir. CLV yalnız maç öncesi son 15 dakikada gözlenen fiyatı kullanır; eksik fiyat sonuç sayılmaz. `--kuru` dosya yazmaz; hiçbir yere mesaj göndermez, işlem emri yoktur.
- `kalshi_tarama.py`: Kalshi futbol fiyatı kaydı; hiçbir yere mesaj göndermez.
- `gunluk_elo_xg.py`: ClubElo güncellemesi ve isteğe bağlı Understat; `--understat-atla` ayrı xG işini tekrarlamaz.
- `avrupa_eksik_hakem.py`: ESPN üzerinden Avrupa kadro eksiği ve hakem kart kayıtlarını toplar.
- `elo_yerel_guncelle.py`: yerel kulüp Elo'sunu (`data/clubelo_fallback.json`) ESPN sonuçlarıyla günlük ilerletir (bir gün, ABD'deki son maçları bitince, ertesi gün 09:00 UTC'den sonra okunur); Tahminler bu yerel Elo'yu kullanır.
- `ilk11_guncelle.py`: kesin ilk 11 açıklanınca eksik düzenli oyuncular ve güncel tahmin → `data/ileri_kayit/*/kadro.jsonl` (`ilk11-guncelle` işi; bakılacak maç varken `oran-tazele` döngüsü 15 dakikada bir başlatır, `--bekleyen`; yerelde `--dongu 10 --git-pull`).
- `cron_yedek.py`: GitHub cron'u başlatmayan seyrek işlerin yedeği; `global-odds` 6 saattir tam çekim yapmadıysa (`references.json` `full_utc`; hafif çalıştırmalar sayılmaz), `xg-guncelle` 26 saattir çalışmadıysa, `haftalik-karne` pazartesi 02:30 UTC'den beri çalışmadıysa başlatır (`oran-tazele` döngüsünden saatte bir).
- `veri_kesimi.py`: 2020-01-01 öncesi maç/sezon satırlarını, takımı belli olmayan (boş/`nan`) maçları, şemadan (`quantfoot.data.sema`) geçmeyen bozuk kayıtları ve mükerrer maçları (çelişkiliyse grubun tamamını) izlenen veri dosyalarından siler; kalan satırların baytı değişmez. `--kontrol` yalnız sayar, `--yaz` siler, arşiv kataloglarını yeniler ve `data/veri_kesimi.json` özetini (geri yükleme için kaynak commit dahil) yazar.
- `xg_guncelle.py`: ücretsiz maç xG'si (Understat; site kapalıyken worldfootballR arşivi) → `data/xg/understat_maclar.csv.gz` (`xg-guncelle` işi, günde bir; arşiv pazartesileri). Understat'tan hiçbir lig-sezon okunamazsa iş kırmızı biter.
- `ileri_kayit.py`: ileriye dönük tahmin defteri; maç öncesi tahmin ve fiyat, maç sonrası ESPN skoru, haftalık isabet/CLV/kâr özeti ve lig karnesi (kaybettiren lig değer listesinden çıkar) → `data/ileri_kayit/`, `reports/ileri_kayit/` (`ileri-kayit` işi, saatte bir).
- `defter_ekleme_denetimi.py`: ileri kayıt defteri yalnız büyür denetimi; `.gz` dahil her akışı açıp eski içeriğin yeni içeriğin başı olduğunu doğrular, tek istisna kadın futbolu satırlarının çıkarılması (`ileri-kayit`, `ilk11-guncelle` işleri ve günlük `ci-tests`).
- `hata_analizi.py`: tutmayan ve kapanışa kaybeden seçimlerin nedenleri; pazar, lig, oran bandı, fiyat yaşı, fiyat kaynağı ve EV bandına göre gruplar, ≥30 örnekte tekrarlayan kalıbı işaretler, kural değiştirmez, yalnız öneri yazar → `reports/ileri_kayit/HATALAR.md`, `hata_analizi.json` (`ileri-kayit` işi, saatte bir).
- `haftalik_karne.py`: geçen haftanın (pazartesi–pazar, TSİ) kısa, tablosuz karnesi: değerli seçimler, birim ve çeyrek Kelly kâr/getiri, CLV, motor dökümü, lig karnesi, Nesine uyarıları, başlangıçtan bugüne toplam → `reports/ileri_kayit/HAFTALIK.md` (`haftalik-karne` işi, pazartesi 05:41 TSİ).

## 3. Sonuç, getiri ve kalibrasyon takibi

- `sezon_oran_karnesi.py`: 2026/27 MS açılış oranları karnesi (`make season-odds-report`).

## 4. Model ölçümü ve araştırma (rapor üretir)

- `model_piyasa_karsilastirma.py`: modeller vs Pinnacle kapanışı, walk-forward (`reports/research/model_vs_piyasa.md`).
- `motor_denetimi.py`: tam motor arşivde Pinnacle fiyatıyla (`reports/research/motor_denetimi.md`).
- `kapanis_motoru_backtest.py`: Kapanış Motoru ileri-yürüyen ölçümü (`reports/research/kapanis_motoru.md`).
- `ust_tek_taraf_olcum.py`: Panelin tek taraflı 2.5 Üst olasılığı; 1/en iyi oran ile önceki yıllardan öğrenilen kayma/ölçek karşılaştırması, gün kümeli bootstrap (`reports/research/ust_tek_taraf.md`).
- `beraberlik_devre_testi.py` MS X kalibrasyonu ve devre skoruyla ikinci yarı tahminini önceki sezonlarla sınar. 2026/27 borsa testi için `--borsa-2627` kullanılır.
- `yari_motoru_backtest.py`: Yarı Motoru ölçümü ve canlı parametre dosyası (`reports/research/yari_motoru.md`).
- `pazar_karnesi.py`: motorun tüm pazarlarda geçmiş isabeti; arşivde sızıntısız Yarı Motoru ölçümü (log-loss, Brier becerisi, AUC, kalibrasyon, sezon sapması, Bet365/en iyi oranla ROI) ve ileri kayıtta Nesine'ye karşı pazar karnesi (`reports/research/pazar_karnesi.md`). `--hizli` yalnız ileri kaydı ölçer; `--tahmin-kaydet` arşiv tahminlerini npz olarak yazar.
- `karne_kiyas.py`: iki `pazar_karnesi.py --tahmin-kaydet` çıktısını aynı maçlarda eşli kıyaslar (pazar ve grup başına log-loss farkı, gün kümeli standart hata); birleştirme kuralı: hiçbir pazar ~2 SE kötüleşmez, toplam kazanç anlamlı.
- `tahmin_teshis.py`: tahmin kalitesi teşhisi: pazar × olasılık bandı log-loss farkı (%95 aralık) arşivde Pinnacle kapanışına, ileri kayıtta Nesine marjsız olasılığına ve son keskin fiyata göre; sızıntısız Platt yeniden kalibrasyonu ve motor × Nesine karışımı denemeleri (`reports/research/tahmin_teshis.md`). `--arsiv` için `pazar_karnesi.py --tahmin-kaydet` çıktısı gerekir.
- `piyasa_verimsizligi.py`: 2020-07 sonrası 38 lig, lig/segment düzeyinde motor − keskin kapanış (Pinnacle `PSC*`, yoksa Betfair borsa `bfec*`) marjsız log-loss farkı (MS, 2.5), kaynak her satırda; keşif/doğrulama ayrımı, Holm ve BH; ClubElo bağımsız sinyali (`reports/research/piyasa_verimsizligi.md`). İsteğe bağlı `--tahmin` (`pazar_karnesi.py --tahmin-kaydet` çıktısı) motor olasılıklarını maç maç sınar.
- `ilk11_zamanlama_olcum.py`: ileri kayıtta ilk 11 açıklanınca canlı kuralın güncellemesi kapanış fiyatına yaklaştırıyor mu, yönü kapanış hareketiyle uyuşuyor mu, sonuca göre log-loss (`reports/ileri_kayit/ILK11_ZAMANLAMA.md`; `haftalik-karne` her pazartesi yeniler).
- `zamanlama_olcum.py`: ileri kayıtta motorun Nesine satırındaki keskin fiyatla mı, maç öncesi son keskin fiyatla mı çalıştığında Nesine pazarlarında log-loss'un nasıl değiştiği (`reports/research/zamanlama.md`, `tahmin_turlari.md`).
- `baglam_carpani_olcum.py`: arşivde sızıntısız deneme; favori dengesine göre skor çarpanları ve beklenen toplam gole göre İY payı. `karne_kiyas.py` için .npz yazar (sonuç olumsuz, `reports/research/tahmin_turlari.md`).
- `skor_oncul_olcum.py`: arşivde sızıntısız deneme; skor çarpanı öncülü ve geçmiş penceresi, iç içe (yalnız önceki test sezonlarıyla) seçim. `karne_kiyas.py` için .npz yazar (`reports/research/tahmin_turlari.md`).
- `yari_oncul_olcum.py`: arşivde sızıntısız deneme; Yarı Motoru İY | MS tablosunun büzülme ayarları (`kappa`, İY/MS çarpanı öncülü, lig İY payı öncülü), iç içe seçim. `karne_kiyas.py` için .npz yazar (sonuç olumsuz, `reports/research/tahmin_turlari.md`).
- `kuyruk_olcum.py`: 6+ gol / 5.5 Üst kuyruğunun teşhisi (bant kalibrasyonu, Wilson aralığı, lig başına gözlenen/beklenen) ve lig başına sızıntısız kuyruk çarpanı denemesi. `karne_kiyas.py` için .npz yazar (sonuç olumsuz, `reports/research/tahmin_turlari.md`).
- `kademe_karnesi.py`: motorun en emin olduğu ilk %40 / %20 / %10 / %5 / %1 maçta her pazarın gerçek isabeti (Wilson aralığı), Bet365 sıralamasıyla kıyas, Bet365 / en yüksek oranla getiri ve ileri kayıtta Nesine getirisi (`reports/research/kademe_karnesi.md`). `--esik-kaydet` beraberlik kademesi eşiklerini `data/calibration/beraberlik_kademesi.json`'a yazar; günlük rapor bu eşiklerle maçlara beraberlik kademesi etiketi koyar.
- `guvenli_kupon.py`: kupon için en güvenilir seçimler. Her maçtan motorun en emin olduğu tek seçim (Nesine'nin oynattığı oranla), günün ilk 1/3/5'inin arşivde ve ileri kayıtta tek tek isabeti, 5'li kuponun tamamen tutma oranı ve getirisi, tutmayan seçimlerin ileri yürüyen hata testi (`reports/research/guvenli_kupon.md`). `--gunluk` önümüzdeki 24 saatin listesini `reports/ileri_kayit/GUVENLI_5.md`'ye yazar (ileri-kayit iş akışı her saat).
- `global_secim_karnesi.py`: global fiyat kuralının (`quantfoot.markets.global_fiyat`) canlı karnesi; seçimleri `ileri_kayit.py` maç öncesi `global_secim.jsonl`a yazar, bu betik sonuçlarla birleştirip `reports/ileri_kayit/GLOBAL_SECIM.md` üretir. Sade özet: `docs/KURALLAR_VE_BULGULAR.md`.
- `global_fiyat_karnesi.py`: global en iyi oranla (Nesine dışarıda) hangi seçimlerin hem tuttuğunu hem kâr ettiğini ölçer; `reports/research/global_fiyat_karnesi.md`.
- `arsiv_hata_taramasi.py`: arşiv tahminlerinde yanlışların kaynağı (en olası sonuç isabeti / beklenen, Brier ayrışımı) ve sistematik sapma taraması (lig, sezon, olasılık, gol beklentisi, favori farkı, ay, fiyat kaynağı; gün kümeli z, Benjamini-Hochberg) → `reports/research/arsiv_hata_taramasi.md`.
- `esik_egrisi.py`: Nesine değer eşiği eğrisi; eşik ya da pazar kapsamı değişince günlük öneri sayısı, kapanış keskin fiyatına göre CLV ve ROI (maç kümeli hata payı, dönem ikiye bölünmüş). Öneri eşiğini değiştirmeden önce bununla ölç.
- `terfi_oncul_olcum.py`: terfi eden takım öncülünün 1X2 log kaybına etkisi (üst ligler, sezonun ilk 12 haftası, yalnız o sezonun maçlarıyla kurulan model); `config.py` öncülünün dayanağı.
- `kuyruk_rejim_olcumu.py`: lig kuyruk rejimlerini (`tail_goals`) arşiv skorlarında, ileriye dönük takım güçleriyle kulüp rejimine karşı ölçer; kulüp ligleri kontrol grubudur.
- `kulup_dc_pencere_olcumu.py`: kulüp Dixon-Coles'unda lig başına son 900 maçı daha uzun pencerelere ve 2020+ geçmişin tamamına karşı (xi taramasıyla) 2024+ ileriye dönük 1X2 log-loss ile ölçer.
- `elo_baslangic_2020.py`: yerel kulüp Elo'sunun 2020-01-01 başlangıç puanlarını veri kesiminden önceki arşivden (git geçmişi, geçici) hesaplar (`kur`), 2020+ arşivde 1500'den başlamaya karşı ölçer (`olc`) ve `data/clubelo_fallback.json`'ı bu puanlarla yeniden kurar (`yedek-kur`). Eski maç satırı depoya girmez.
- `milli_baslangic_2020.py`: milli maç GAS ve Kalman'ın 2020-01-01 başlangıç durumunu eski milli maç dosyasından (git geçmişi, geçici) hesaplar (`kur`) ve CLI topluluğunda 2024+ ileriye dönük 1X2 log-loss ile ölçer (`olc`).
- `milli_topluluk_agirligi_olcumu.py`: milli maç CLI topluluğunun bileşen ağırlıklarını (eski ağırlık, DC/Kalman karışımı, yalnız DC, aylık yeniden öğrenilen) 2024+ ileriye dönük 1X2, 2,5 Alt/Üst ve KG log-loss ile ölçer.
- `kulup_topluluk_agirligi_olcumu.py`: kulüp slate topluluğunun (Kalman, lig başına DC, Weibull-Frank) ağırlıklarını 2024+ ileriye dönük 1X2, 2,5 Alt/Üst ve KG log-loss ile bootstrap aralıkla ölçer.
- `milli_turnuva_agirligi_olcumu.py`: milli maç modellerinde eski elle turnuva ağırlıklarını eşit ağırlığa karşı 2022+ ileriye dönük 1X2 log-loss ile ölçer.
- `milli_dc_pencere_olcumu.py`: milli maç Dixon-Coles ve çift değişkenli Poisson için 900 günlük pencereyi 2020+ geçmişin tamamına karşı (xi taramasıyla) 2024+ ileriye dönük 1X2 log-loss ile ölçer.
- `fiyatsiz_tablo_kalibre.py`: fiyatı olmayan maçlarda üretim İlk Motor'unu ay ay yeniden oynatır, skor tablosu düzeltmesini (2,5 Üst ve KG logit kalibrasyonu + skor çarpanları) sezon sezon ileri yürüyerek 18 pazarda ölçer (`reports/research/fiyatsiz_tablo.md`); `--fit` canlı parametreyi `data/calibration/fiyatsiz_tablo.json`'a yazar.
- `iyms_motor_kiyasi.py`: Yarı Motoru ile eski İY/MS yollarının (İlk Motor IPF, omni pazar ağacı, yarı KG, Kapanış köprüsü) aynı maçlarda ileri yürüyen log-loss ve hücre kalibrasyon kıyası (`reports/research/iyms_tek_motor.md`).
- `yuksek_oran_kalibre.py`: (araştırma; İY/MS artık Yarı Motoru'ndan) eski İlk Motor İY/MS tohumunun parametre dosyasını (`data/calibration/yuksek_oran_kalibrasyon.json`) sızıntısız walk-forward ölçümle yeniden kurar; `--yayimla` yalnız testte piyasa türevini geçerse yazar → `reports/research/yuksek_oran_kalibre.md`.
- `nesine_deger_backtest.py`: Nesine–Pinnacle değer mantığının arşivde vekil ölçümü (`reports/research/nesine_deger.md`).
- `gec_fiyat_olcum.py`: geç kalan Nesine fiyatı; global piyasa oynadığı halde Nesine eski fiyattayken oynamanın CLV ve getirisi, ilk 11 sonrası Nesine tepkisi, Polymarket yön sinyali (`reports/research/gec_nesine.md`). Kayıtlar biriktikçe yeniden çalıştırılır.
- `oran_kaymasi.py`: oran kayması modeli; ölçüm ve canlı model dosyaları (`reports/research/oran_kaymasi.md`).
- `korner_kart_olcum.py`: piyasa bilgili korner/kart modeli; ölçüm ve canlı model dosyaları.
- `backtest_karsilastir.py`: modellerin kronolojik walk-forward kıyası (`make backtest`).
- `backtest_htft.py`: İY/MS dokuz durum için çevrimdışı kıyas.
- `backtest_score_archive.py`: İY ve MS kesin skor kıyası.
- `skor_tahmin_olcum.py`: skor tahmini ve beraberlik ölçümü (2019-2022 öğren, 2023+ sına); 2.5 fiyatı yokken MS fiyatından gol katsayıları (`--fit`) → `reports/research/skor_tahmini.md`.
- `ilk11_piyasa_testi.py`: ilk 11 fiyata bilgi ekliyor mu.
- `espn_kadro_gecmisi.py`: ESPN maç kadrosu ve oyuncu istatistiği geçmişi (31 lig, 2020+) → `data/arsiv/kadro/` (Actions: `kadro-gecmisi`).
- `kadro_gecmisi_testi.py`: kadro rotasyonu, oyuncu kalitesi ve xG formu Pinnacle açılış/kapanışına bilgi ekliyor mu → `reports/research/kadro_gecmisi.md`.
- `xg_formu_olcum.py`: canlı xG formu kaydırmasının (`quantfoot.markets.xg_formu`) ileri yürüyen ölçümü; `--fit` canlı katsayıyı verir → `reports/research/xg_formu.md`.
- `ilk11_guncelleme_dogrulama.py`: ilk 11 güncellemesinin üretim koduyla geçmiş testi (etkiler 2022 öncesinde öğrenilir) → `reports/research/ilk11_guncelleme.md`.
- `kiyas_acik_kaynak.py`: penaltyblog modelleri (Dixon-Coles, Poisson, Negatif Binom, Bivariate) ile depodaki modeller ve Pinnacle kapanışı aynı maçlarda, haftalık yeniden eğitimle (penaltyblog ayrı ortama kurulur; depoya bağımlılık eklenmez) → `reports/research/kiyas_acik_kaynak.md`.
- `konformal_olcum.py`: Pinnacle kapanışı üzerinde kayan pencereli konformal tahmin kümeleri (kapsama, küme boyu, tek sonuç isabeti; genel ve lig eşiği) → `reports/research/konformal_olcum.md`.
- `lig_kalibrasyon_olcum.py`: Pinnacle kapanışının lig bazlı sıcaklık/ev/beraberlik düzeltmesi, aylık yeniden kestirim; ham, genel, lig ve küçültülmüş lig kolları → `reports/research/lig_kalibrasyon_olcum.md`.
- `ozellik_uret.py`: Faz 5 zamana sadık özellik tablosu (6 katman, gün kapanışlı) → `reports/research/ozellik_cache/ozellikler.pkl` (depoya girmez) ve kapsama raporu `reports/research/ozellik_katmani.md`.
- `ozellik_ablasyon.py`: özellik katmanlarının walk-forward LightGBM ile örneklem dışı katkısı ve favori yanılgısı tablosu → `reports/research/ozellik_ablasyon.md`.
- `faz7_dogrulama.py`: Faz 6 motoru (DC + LightGBM + piyasa stacking, ortak matris pazarları, güven kademesi, korner NB) için walk-forward öncesi/sonrası doğrulama; log-loss, Brier, ECE, kademe isabeti, CLV, ROI, düşüş, lig kırılımı → `reports/research/faz7_dogrulama.md`.
- `faz6_golge.py`: Faz 6 fiyatsız maç motoru (DC + LightGBM stacking) canlı gölge kaydı. `--adim hazirla` günlük model paketini `.cache/faz6/` altına yazar (faz6-golge iş akışı, actions/cache); `kaydet` başlamamış ve pro kaydı olan maçları `faz6_golge.jsonl`ye ekler; `ozet` → `reports/ileri_kayit/FAZ6_GOLGE.md` (DC, DC+GBM, İlk Motor, Kapanış aynı maçlarda). Deney motorudur, seçim üretmez.
- `gbm_kiyas.py`: Faz 6 tablo modeli seçimi; LightGBM, XGBoost ve CatBoost aynı walk-forward düzeninde, tek başına ve DC ile stacking → `reports/research/gbm_kiyas.md` (XGBoost/CatBoost ayrıca kurulur, üretim bağımlılığı değildir).
- `hava_hakem_olcum.py`: hakem (football-data `Referee`) ve hava (Open-Meteo arşivi) bilgisinin kart, gol ve korner tahminine katkısı; sızıntısız sezon bazlı walk-forward → `reports/research/hava_hakem_olcum.md`.
- `hakem_kart_tablo.py`: hakem kart tablosu ve çarpan katsayısı; üretim kart modelinin beklentisi üzerine sızıntısız Poisson ölçümü, yalnız t ≤ −2 ise katsayı yayımlanır → `data/calibration/hakem_kart.json`, `reports/research/hakem_kart.md`.
- `xg_etki_olcum.py`: gerçek xG, şut tahminine göre ilk motoru iyileştiriyor mu (walk-forward) → `reports/research/xg_etki.md`.
- `evaluate_corner_card_models.py`: takım korner/kart reytingleri lig ortalamasını geçiyor mu.
- `pazar_kapsami_denetimi.py`: 20 bahis ailesi için `data/nesine_kayit` ve `MarketBook` sistem geneli pazar kapsamı denetimi (`docs/PAZAR_KAPSAMI_20_AILE.md`).
- `son_bes_katkisi.py`: son beş maçın ek tahmin gücünü yıllık ileri testle ölçer; üretim ağırlıklarını değiştirmez.

## 5. Kalibrasyon ve türetilmiş tablo üretenler (`data/` altına yazar)

- `form_turet.py`: 120 günlük takım formu taslağı.
- `gfi_turet.py`: GFI dışa aktarımından küçük tablolar.
- `gfi_yari_oranlari.py`: GFI arşivinden lig yarı oranları.
- `arsiv_yari_oranlari.py`: Orta Avrupa ligleri için yarı taban oranları.

## 6. Arşiv güncelleme ve onarım

- `arsiv_2020_tamamla.py`: 2020+ kadın turnuvası ve 3 yanlış satır temizliği, `0-0` ve tekil İY onarımı, CC BY 4.0 Football Charts, ODC-BY 1.0 `schochastics`, CC0 `martj42` ve ESPN scoreboard eklemeleri (`--dry-run` destekli).
- `arsiv_derin_tamamla.py`: MIT `xgabora` Elo doldurma (medyan fark kapılı), ODC-BY `schochastics` `goals_time`/`goals_time2` gol dakikası arşivi ve İY türetimi (≥%99 uyum kapılı), CC0 `openfootball` 2025/26–2026/27 taze sezon tamamlaması.
- `arsiv_2526_2627_tamamla.py`: 2025/26–2026/27 öncelikli tamamlama: `season_2526`/`season_2627`/`new_leagues` `HxG/AxG` (`data/xg/fd_xg_maclar.csv.gz`), Betfair Exchange keskin borsa oranları ve hakem (`data/arsiv/keskin_borsa_2527.csv.gz`), katı maç öncesi Form & Elo, OpenLigaDB `bl1/bl2/bl3` ve ESPN `/summary` (İY, şut/korner/kart, gol dakikaları ve `oyuncu_mac_2527.csv.gz`).
- `arsiv_guncelle.py`: `data/matches.csv`'yi football-data.co.uk ile günceller.
- `arsiv_kur.py`: geniş maç arşivini (`data/arsiv/`) kurar.
- `arsiv_ek_kaynak.py`: arşive ek kaynakları tekrarsız ekler.
- `arsiv_espn_tara.py`: ESPN scoreboard'dan geçmiş günler.
- `arsiv_espn_ligler.py`: ESPN lig kimliği tablosu.
- `espn_istatistik.py`: ESPN maç özeti arşivi (matches.csv dışındakiler dahil tüm erkek ligleri; skor, ilk yarı, şut, korner, kart, faul) → `data/arsiv/espn_istatistik.csv.gz`; `arsiv-guncelle` her gün son 7 günü ekler.
- `espn_lig_tara.py`: ESPN lig scoreboard'undan biten maçlar.
- `espn_detay_tara.py`: ESPN maç özetinden İY skoru ve istatistikler.
- `espn_devre_teyit.py`: Eski ESPN devre skorlarını tekrar doğrular. Varsayılan deneme hiçbir dosyaya yazmaz. `--yaz` yalnız doğrulanan devre kanıtını deftere ekler; ham maç sonu satırını değiştirmez.
- `arsiv_wiki_tara.py`: Wikipedia sezon sayfalarından sonuçlar.
- `takim_karantina.py`: eşleşmeyen takım adlarını kuyruğa yazar.

## 7. Arşiv denetimi ve özet

- `deep_data_audit.py`: yerel 11footy SQLite dosyasında doğrulanmış erkek liglerinin xG, şut, kadro ve devre skoru kapsamını salt okunur denetler (araştırma; üretim entegrasyonu yok).
- `arsiv_kapsam_denetimi.py`: arşiv kapsam raporu (kaynağı değiştirmez).
- `arsiv_ozet.py`: ek arşiv özetini üretir veya doğrular.
- `arsiv_iy_doldur.py`: arşivde boş ilk yarı skorlarını football-data'nın aynı maçından doldurur (`--kontrol` yalnız sayar).
- `arsiv_tekrar_temizle.py`: arşivdeki aynı maçın tekrarlarını ve çelişen skorlarını ayıklar (`--kontrol` yalnız sayar).

## Gözden geçirilecekler

Şu script'ler ne testlerden, ne iş akışlarından çağrılıyor; veri yeniden kurulurken ya da elle ölçümde kullanılır
(11 Ara 2026): `arsiv_espn_ligler.py`, `arsiv_yari_oranlari.py`.
11 Ara üçüncü denetimde emekli kupon sistemine ve biten deneylere ait `ai_history_audit.py`,
`historical_coupon_summary.py`, `post_lineup_recheck.py`, `ortak_skor_deneyi.py`, `yuksek_oran_yeni_pazar.py`,
`form_etki_olcum.py` silindi (git geçmişinde duruyor).
- `motor_kor_test.py` — Aynı maçlarda geçmişe dönük ağırlık, hata ve yarı denetimi.
- `motor_kanit.py` — 2026/27 referans ve güven aralığı ölçümü. `python scripts/motor_kor_test.py --kanit` ile çalışır.

- `nesine_2020_coverage.py`: salt okunur Nesine lig etiketi envanteri ve 2020+ yerel kaynak satırı kapsamı (eşleşme adayları, eksiksizlik iddiası yok).

## Araştırma kapsamı

- `arastirma_kapsam.py` — GitHub’daki taze Nesine arşivinden maç başına araştırma ve motor girdi kapsamını denetler.
- `arastirma_sirala.py` — araştırılmış maçlarda fiyat temelli, yeniden üretilebilir üç sıralama.
- `son_bes_katkisi.py` — son beş maçın ek tahmin gücünü yıllık ileri testle ölçer; üretim ağırlıklarını değiştirmez.
