# Sistem haritası (19 Aralık 2026)

Bu belge sistemin uçtan uca nasıl çalıştığını kısaca anlatır: veri nereden gelir, hangi motor hangi pazarı hesaplar,
rapor neyi gösterir, GitHub Actions ne zaman ne yapar. Ayrıntı için: [REHBER.md](REHBER.md),
[MIMARI_VE_MODELLER.md](MIMARI_VE_MODELLER.md), script listesi için `scripts/README.md`.

[Kaynak dosyalarının dizini](KOD_HARITASI.md) · [Araştırma arşivi](research/README.md)

## 1. Veri çekimi

| Kaynak | Ne getirir | Nereye yazar | Kim çalıştırır |
| --- | --- | --- | --- |
| `scripts/fetch_global_odds.py` | Keskin piyasa fiyatları (borsa, Pinnacle benzeri bürolar) | `data/global_odds/latest/` | `global-odds` iş akışı |
| `scripts/elo_yerel_guncelle.py` | Yerel kulüp Elo'su, ESPN sonuçlarıyla her gün ilerletilir (Club Elo GitHub sunucularından gelen bağlantıyı kabul etmediği için Club Elo okuması kaldırıldı) | `data/clubelo_fallback.json` | `global-odds` iş akışı |
| football-data.co.uk (`scripts/arsiv_guncelle.py`) | Sonuçlar, açılış/kapanış oranları (Pinnacle Ekim 2025'e kadar), gerçek xG | `data/matches.csv`, `data/xg/fd_xg_maclar.csv.gz` | `arsiv-guncelle` iş akışı |
| Geniş arşiv (`scripts/arsiv_*.py`) | 380 bin+ ayrık maç (2020 ve sonrası) | `data/arsiv/` | Elle |
| Open-Matchday CSV'leri | 100+ lig fikstür, sonuç ve 20 büro oranı | Bellek (anlık indirilir) | `open_matchday_tahmin.py` |
| ESPN | Canlı fikstürler ve sonuçlar | `data/ileri_kayit/` (sonuç) | `ileri-kayit`, `ilk11-guncelle`, canlı modüller |
| ESPN maç özeti (`scripts/espn_istatistik.py`) | `matches.csv` dışındakiler dahil ESPN'deki tüm erkek liglerinin skor, ilk yarı, şut, isabetli şut, korner, kart, faul (2025-07'den) | `data/arsiv/espn_istatistik.csv.gz` | `arsiv-guncelle` (son 7 gün) |

## 2. Motorlar ve beslediği pazarlar

| Motor | Dosya | Girdi | Pazarlar | Nerede kullanılır |
| --- | --- | --- | --- | --- |
| **İlk Motor** | `src/quantfoot/models/gol_modeli.py` (`data/engine_archive.py` üstünden) | Takımların 2023+ maçları, lig içi Elo, geçmiş maç fiyatları | Tam maç ve yarı pazarları (yarılar Yarı Motoru'nun tablosuyla) | Fiyatı olmayan bülten maçı: `gunun_maclari.py`, uygulama, `ileri_kayit.py`; ölçüm `reports/research/ilk_motor_gol.md` |
| **Birleşik motor** (Pro) | `src/quantfoot/predictor.py` (`predict_match`) | Takım gücü modelleri (xG Dixon-Coles, Bivariate Poisson, GAS, Pi, piyasa-türevli reyting, Elo) + varsa keskin fiyat, füzyon ve kalibrasyon | Tüm aileler: MS, gol Alt/Üst, KG, takım golü, İY, İY/MS (Yarı Motoru, birleşik motorun skor tablosuyla), skor, korner/kart beklentisi | `mac_tahmin.py`, canlı maç modülleri, Open-Matchday'de fiyatı olmayan maçlar (bu maçlarda skor tablosu `models/fiyatsiz_tablo.py` ile 2,5 Üst/KG kalibrasyonu ve skor çarpanlarından geçer; ölçüm `reports/research/fiyatsiz_tablo.md`), `quantfoot` CLI |
| **Kapanış Motoru** | `src/quantfoot/models/kapanis_motoru.py` | Yalnızca fiyat: 1X2 + 2.5 Alt/Üst | Tam maç pazarlarının hepsi (fiyata oturtulmuş skor tablosundan) | `kapanis_tahmin.py`, `gunun_maclari.py`, `ileri_kayit.py`; Open-Matchday'de 1X2 **ve** 2.5 fiyatı olan maçlar (`models/kapanis_site.py`) |
| **Yarı Motoru** | `src/quantfoot/models/yari_motoru.py` | Kapanış Motoru'nun skor tablosu | İY/MS, İY skoru, 2. yarı skoru, iki yarıda KG, 5.5 Üst | `yari_tahmin.py`, `gunun_maclari.py`, `ileri_kayit.py`; panel, İlk Motor, birleşik motor, omni pazar ağacı ve değer taramasında da İY, İY/MS ve yarı KG’nin tek kaynağı |

Kural: aynı maç için tek motor kullanılır. Keskin 1X2 fiyatı varsa Kapanış + Yarı Motoru (2.5 fiyatı yoksa gol
pazarları "güven düşük"), yoksa İlk Motor. `predictor.py` günlük yolda çalışmaz; yalnız elle girilen maç,
Open-Matchday ve `quantfoot` komutunda kullanılır. Rapor her maçta hangi motorun kullanıldığını yazar.

## 3. Katmanlar (`src/quantfoot/markets/`, `strategy/`, `evaluation/`)

- **Pazar katmanları:** marj arındırma (`devig.py`), uç gol dağılımı (`tail_goals.py`), korner/kart (`corners_cards.py`,
  `korner_kart_piyasa.py`), tüm pazar ağacı (`omni_markets.py`).
- **Strateji:** `strategy/` (değer, Kelly, CLV süzgeci, bahis miktarı). Eski kupon katmanı (`coupons/`) Aralık 2026'da kaldırıldı.
- **Ölçüm:** `evaluation/` (walk-forward, ileri kayıt, haftalık karne, lig karnesi, hata analizi, Nesine kapanış kaydı).

Ek katmanlar (hepsi main'de): gol uçları ayarı (birleşik motorun içinde), Nesine–Pinnacle değer listesi (`markets/nesine_deger.py`),
oran kayması (`markets/oran_kaymasi.py`), piyasa bilgili korner/kart (`markets/korner_kart_piyasa.py`), eksik oyuncu etkisi
(`markets/kadro_haber.py`, ilk 11 güncellemesi kullanır), ilk 11 güncellemesi (`markets/ilk11_guncelleme.py`, bölüm 8) ve değer listesindeki bahis
miktarı kuralı (`strategy/bahis_miktari.py`: çeyrek Kelly; seçim ve maç başına kasanın %2'si, gün başına %10, %0,25'lik
adımlara aşağı yuvarlama; yalnız defter ve ölçüm için hesaplanır, çıktılarda miktar önerisi gösterilmez). Bunları günün
maçları komutu ve ayrı scriptler kullanır.

## 4. Site / panel

Eski web paneli ve statik sayfa 11 Aralık'ta kaldırıldı. [Güncel panel](../reports/ileri_kayit/PANEL.md) ileri kayıt verilerini gösterir.

Masaüstü uygulaması (`src/quantfoot/uygulama/`, `scripts/uygulama_baslat.pyw`) yalnız bu bilgisayarda çalışır:
pywebview penceresi, HTTP sunucusu yok. Günün listesi `gunun_maclari` mac_listesi + kapanis adımlarıyla; maç
analizi fiyat varsa Kapanış + Yarı Motoru, yoksa İlk Motor ve otomatik araştırma. Motoru değiştirmez, depo
verisini yerinde okur; önbellek, geçmiş ve logolar `%LOCALAPPDATA%\FutbolDehasi` altında, depoya girmez.
Fiyatsız maçın İlk Motor yolu (`models/gol_modeli.py`): zaman ağırlıklı hücum/savunma ve lig içi Elo ile doğrusal
taban, üstüne takımların geçmiş maç fiyatlarını da kullanan LightGBM düzeltmesi (yoksa yalnız taban). İkisi
`scripts/ilk_motor_gol.py --fit` ile 2020'den bu yana öğrenilir (`data/calibration/ilk_motor_gol.json`,
`ilk_motor_duzeltme.txt`; ölçüm `reports/research/ilk_motor_gol.md`), canlı girdiler 2023+ arşivdendir. Eski ClubElo çarpanı ölçümde zarar verdiği için kaldırıldı.
Kadın futbolu kuralı listede ve yazılan maçta uygulanır (`tests/test_uygulama.py`).
Kendiliğinden çalışır (`otomatik.py`): açılışta, 15 dakikada bir (ayarlanabilir) ve uykudan uyanınca yalnız
`git fetch` + ileri sarma (yerel değişiklik varsa çekmez, push etmez); yeni commit gelirse listeyi yeniden hesaplar.
Önümüzdeki 24 saatin maç analizlerini (araştırmasıyla) düşük öncelikle, yakın maçtan başlayarak önceden hazırlar (ilk 11 gelince yeniler, geçmişe yazmaz,
kadın maçı girmez), logoları 6 eşzamanlı indirir. "Bilgisayar açılınca başlat" isteğe bağlıdır (varsayılan kapalı).
Araştırmanın boş kalan başlıklarını `data/takim_arastirmasi.py` doldurur: form, iç/dış, devrelere göre goller, son
karşılaşmalar, golcüler ve kaleci, muhtemel eksikler, puan durumu, hedef ve seri. Son arşiv maçı 30 günden eski takım
güncel sayılmaz, boş bırakılır. Bu bilgiler olasılıkları değiştirmez (`tests/test_takim_arastirmasi.py`).
Günün bütün maçlarının haberlerini `yapay_zeka.py` NVIDIA'daki bir modele okutur (`NVIDIA_API_KEY` ortam değişkeni; yoksa
kapalı): sakat/cezalı, muhtemel 11, hoca, hedef. Yalnız alıntısı haberde birebir geçen bilgi, kaynağı ve tarihiyle eklenir.
Olasılıkları değiştirmez; ölçülmek üzere `yapay_zeka/kayit.jsonl`'e yazılır (`tests/test_uygulama_yapay_zeka.py`).
Bilgisayar kapalıyken aynı araştırmayı saatte bir `haber-arastir` işi (`scripts/haber_arastir.py`, `NVIDIA_API_KEY` secret'ı)
yapar ve `data/haber/<gün>.jsonl`'e ekler; uygulama güncellenince bunları kullanır, aynı maçı yeniden araştırmaz.
Karne ekranı (`karne.py`) ileri kaydı okur: seçilen günün (varsayılan dün) pazar pazar doğru, yanlış ve modelin
beklediği doğru sayısı, yanılan güvenli tahminler, tüm dönem ve olasılık dilimleri. Sayım `evaluation/ileri_kayit.py`
fonksiyonlarındandır, günlük raporla aynıdır (`tests/test_uygulama_karne.py`). Lig adları `ligler.py` tablosundan.
Hata ayrıntısı `%LOCALAPPDATA%\FutbolDehasi\gunluk.txt`'ye yazılır (`tests/test_uygulama_otomatik.py`).

## 5. Günün tüm maçları (tek komut + web araştırması)

`python scripts/gunun_maclari.py` (ayrıntı: `docs/GUNLUK_ARASTIRMA.md`). Herhangi bir yapay zekâ aracı ya da kişi çalıştırabilir.
İş bölümü: script sayısal kısmı yapar, komutu çalıştıran yapay zekâ her maçı kendi web araştırmasıyla inceler.
Script sırayla: `git pull` → `references.json`'dan günün başlamamış maçları (aynı maçın farklı kaynakları birleştirilir)
→ Premier Lig için FPL sakat/cezalı listesi → Kapanış Motoru → Yarı Motoru → Nesine değer listesi ve maç başına
tercih (beklenen değer filtresi; sabit alt oran yok; çifte şans ve tek/çift dahil) → oran kayması (Bet365 fiyatı olan maçlar) → korner/kart (Model tahmini) →
`arastirma.json`'daki araştırma → isteğe bağlı tam maç dosyası. Her adım bağımsızdır; düşen adım raporun
"Eksik kalanlar" bölümüne yazılır. Çıktı `tahminler/gunluk/<tarih>/` altında `rapor.md`, `rapor.json` ve
`arastirma.json` (git'e girmez). İlk çalıştırmada `arastirma.json` uygun maçlar için araştırma başlıklarıyla (form, ligdeki durum,
lig ve oyuncu istatistikleri, sakat/cezalı, muhtemel kadro, aralarındaki maçlar, xG, hakem, motivasyon, fikstür...)
ve 20 pazar ailesiyle yazılır; keskin fiyatı olmayan açık bülten maçları da yalnız araştırma için yer alır.
Yapay zekâ araştırmadan önce `oto_arastirma` adımı ücretsiz kaynaklardan boş başlıkları doldurur: yerel arşivden form, iç/dış, lig durumu ve aralarındaki maçlar; FPL'den Premier Lig sakatları; ESPN'den hakem ve stat; ESPN maç özetinden açıklanan ilk 11 (yalnız iki kadro da yayımlanınca) ve son 7 günün takım etiketli haberleri. `matches.csv`'de olmayan liglerde (Şampiyonlar Ligi, Suudi, Güney Amerika, Afrika, kupalar...) korner/kart/faul ve lig istatistiği başlıkları ESPN maç özeti arşivinden, yalnız maç gününden önceki maçlarla doldurulur. Lig biliniyorsa takım maçın ülkesinde ya da kıtasında aranır; başka yerin takımı bağlanmaz, başlık boş kalır. Lig hiç bilinmiyorsa yalnız benzeyen ad, rakibi aynı yerden bulunmadıkça kabul edilmez. Lig istatistiği yalnız maçın kendi yarışmasındandır. Arşivdeki son maçı 30 günden eski olan takımın form, iç/dış, fikstür, şut ve korner/kart bilgisi yazılmaz; aralarındaki maçlar tam tarihle kalır. Araştırmacının yazdığı `bulunamadı` korunur, yeniden doldurulmaz. Kaynak yanıt vermezse başlık sessizce boş kalır, hata üretmez. Yapay zekâ kalan başlıkları doldurup komutu tekrar çalıştırınca rapor doğrulanabilen bulguları birleştirir. Ek kaynak (FBref, Sofascore, Transfermarkt, Firecrawl vb.) gerekirse kullanılabilir; sitenin kullanım koşullarına ve hız sınırına uyulur.

## 6. GitHub Actions

| İş akışı | Ne zaman | Ne yapar |
| --- | --- | --- |
| `ci-tests` | Her PR ve main'e her push | `ruff` + tüm Python testleri |
| `global-odds` | 05:00, 08:00, 13:00, 17:00 TSİ tam; gün içinde yaklaşık 2 saatte bir hafif | Fiyatları çeker, tam çalışmada yerel Elo'yu ESPN sonuçlarıyla ilerletir, değişikliği commit eder |
| `oran-tazele` | Sürekli: tek çalıştırma ~5,5 sa döner, sonunda kendini yeniden başlatır; zincir koparsa 6 sa'te bir cron | Başlamasına 8 saatten az kalan maçların Smarkets + Matchbook fiyatını yarım saatte bir yeniler, saatte bir `ileri-kayit`'i başlatır (GitHub cron'u güvenilmez: 11 Ara'da 15 global-odds cron'undan 3'ü çalıştı). Herkese açık repoda ücretsiz, oran API'lerinde kota yok |
| `ileri-kayit` | Saatte bir: oran-tazele döngüsü fiyat yeniledikten sonra başlatır; :47 cron'u yedek | İleriye dönük tahmin defteri: maç öncesi tahmin, fiyat ve Nesine seçimlerini yazıp hemen gönderir; sonra skorları (ESPN, Nesine, football-data, LiveScore) ve özeti ekler (bölüm 8) |
| `ilk11-guncelle` | oran-tazele döngüsü bakılacak maç varken başlatır; 15 dk'lık cron yedek | ESPN ilk 11'inden eksik düzenli oyuncuları bulur, `kadro.jsonl`'e yazar (bölüm 8) |
| `haber-arastir` | oran-tazele döngüsü saatte bir başlatır; saatlik cron yedek | Önümüzdeki 24 saatin maç haberlerini NVIDIA modeline okutur, `data/haber/` dosyalarına ekler (`scripts/haber_arastir.py`) |
| `xg-guncelle` | Günlük 07:37 UTC (cron_yedek 26 sa'te bir dener) | Understat xG'sini dener, pazartesi arşivi yeniler |
| `arsiv-guncelle` | Günlük 06:17 ve 22:41 UTC (cron_yedek 26 sa'te bir dener) | Oynanan maçları `data/matches.csv`'ye, ESPN maç özetlerini `data/arsiv/espn_istatistik.csv.gz`'ye ekler |
| `haftalik-karne` | Pazartesi 02:41 UTC (cron_yedek yedek) | `reports/ileri_kayit/HAFTALIK.md` haftalık karne, 2026/27 sezon karnesi, motor kör testi (`reports/research/motor_kor_test/`), ilk 11 zamanlaması |
| `gol-uzmani` | Her ayın 2'si 04:17 UTC | Gol uzmanı gölge modelini yeniden öğrenir (canlı seçimi değiştirmez) |
| `dal-temizligi` | Yalnız elle | Eski dalları listeler; "sil" işaretliyse PR'ı birleşmiş dalları siler |

Bu tablo dışında zamanlanmış iş yoktur (`tests/test_is_takvimi.py` denetler). 19 Aralık sadeleştirmesinde kaldırılanlar (bölüm 7): `nesine-uyari`,
`poly-para-akisi`, `arastirma-kapsam`, `faz6-golge`, `v5-veri-akisi`, `kadro-gecmisi`, `deep-data-real-smoke`,
`deep-data-recent-expansion`, `nesine-2020-coverage`.

## 7. Kod sağlığı notları

- 11 Aralık temizliğinde hiçbir yerden çağrılmayan dört modül silindi: `evaluation/matchday_triplet.py`,
  `markets/match_simulator.py`, `markets/goal_tail_fit.py`, `markets/form_priors.py` (kapalı ve ölçümde kazanç
  göstermeyen form öncülü; `settings.RECENT_FORM_ENABLED` de kaldırıldı).
- Aynı gün ikinci temizlikte, çağıran scriptleri 8 Aralık'ta silinmiş dört modül testleriyle birlikte kaldırıldı:
  `strategy/accumulator_policy.py`, `evaluation/prospective_scores.py`, `evaluation/research_binding.py`,
  `evaluation/coupon_postmortem.py`. Gerekirse git geçmişinden geri alınabilir.
- 11 Aralık dördüncü denetimde, hiçbir iş akışından, testten ya da canlı betikten çağrılmayan 32 ölçüm/deney betiği ve
  43 modül silindi: kupon katmanı (`coupons/`), canlı maç modülleri (`live_scan`, `inplay`, `inplay_engine`), eski CLV
  döngüsü (`daily_clv_loop`, `clv_ledger`), Club Elo izleme, API-Football ve FotMob okuyucuları ve benzerleri.
  ESPN maç eşleştirme `data/espn_eslestir.py`'ye taşındı. Gerekirse git geçmişinden geri alınabilir.
- `dal-temizligi` iş akışı (yalnız elle): PR'ı birleşmiş ya da main'de olmayan commit'i bulunmayan dalları önce listeler,
  "sil" işaretlenirse siler. Birleşmemiş iş taşıyan dallara dokunmaz.
- 19 Aralık sadeleştirmesi (ölçüm: motor piyasa kadar iyi, piyasadan iyi değil): bahis odaklı ve tek seferlik dokuz
  iş akışı ve yalnız onların kullandığı kod kaldırıldı. Nesine gecikme uyarısı (`nesine_uyari.py` betiği; modülü
  günün maçları kullandığı için kalır), Polymarket/Kalshi radarı (`poly_para_akisi`, `poly_kor`, `poly_motivasyon`,
  `kalshi_tarama`, `kalshi_client`, `motivasyon`), maç başına giriş denetimi (`arastirma_kapsam`), Faz 6 gölge kaydı
  (22 kayıt, 5 sonuç; İlk Motor'dan farkı sıfırdan ayrışmıyor; `docs/FAZ6_MOTOR.md`), v5 veri akışı (Club Elo
  GitHub'dan hep zaman aşımına düşüyordu, sakat/hakem çıktısını canlı yol okumuyordu; betikler elle çalıştırılabilir)
  ve tek seferlik kapsam/kadro geçmişi denetimleri (`espn_kadro_gecmisi`, `deep_data_audit`, `nesine_2020_coverage`).
  Ürettikleri veri ve raporlar `data/` ve `reports/` altında kalır; kod git geçmişinden geri alınabilir.
- 19 Aralık gürültü temizliği: saatlik "Günün en güvenilir 5 seçimi (Nesine)" listesi (`guvenli_kupon.py --gunluk`,
  `GUVENLI_5.md`) kaldırıldı, ölçüm raporu `reports/research/guvenli_kupon.md` kalır. Polymarket gölge kaydı
  (`polymarket_golge.jsonl`, 30 dakikada ~120 satır) durduruldu: motora katkısı ölçülmedi, tek okuyan ölçümde CLV eksi;
  geçmiş satırlar defterde. Hiçbir yerden çağrılmayan dört araştırma modülü (`archive_day_coverage`,
  `fixture_count_audit`, `psl_archive_research`, `psl_pro_settlement`) silindi. `references.json` maç başına tek satır
  yazılır (commit başına ~13 bin yerine değişen maç sayısı kadar satır); `panel.json` son üç günün en büyük oran
  hareketlerini taşır (3,6 MB yerine ~0,2 MB; ham oranlar `nesine.jsonl.gz` ve `nesine.jsonl` dosyalarında). Günün maçları raporunda "Tercih/Pas"
  dili kaldırıldı; olasılık ve Nesine kıyası öneri olmadan yazılır.

## 8. İleriye dönük kayıt (motorun gerçek başarısı)

Geçmiş test modeli kurarken görülen veriye dokunabilir; bu defter dokunamaz. Hatalı olduğu anlaşılan seçim silinmez:
`evaluation/ileri_kayit.py` içindeki `GECERSIZ_SECIMLER` listesine nedeniyle yazılır ve karnelere girmez. `scripts/ileri_kayit.py`
(`ileri-kayit` iş akışı, saatte bir) üç adım çalıştırır:

1. **kaydet:** `references.json`'da başlamasına 12 saatten az kalan ve kaydı olmayan her maç için o anki keskin fiyat
   (taze olanlar arasında Pinnacle, sonra Smarkets/Matchbook, en son football-data; marjı bozuk fiyat atlanır), Kapanış ve Yarı Motoru olasılıkları zaman damgası ve kod sürümüyle yazılır. 2.5 fiyatı
   olmayan maçta yalnız sonuç pazarları (bölüm 2 kuralı). Kayıtlı maçın fiyatı değiştikçe yeni fiyat satırı eklenir;
   başlamadan önceki son satır kapanış fiyatıdır. Nesine bülteni okunabilirse değer listesi, maç başına en güvenli tercih
   ve motorun değerli seçimi alınan oranla yazılır; okunamazsa nedeni `calisma.jsonl`'a düşer. Eşleşen maçın Nesine
   oranları (MS, 2,5, İY, İY/MS) motorun aynı andaki olasılığı, adil oranı ve EV'siyle, oran ya da taze
   keskin fiyatla motor olasılığı değiştikçe `nesine.jsonl`'a eklenir; İY ve İY/MS'te Yarı Motoru'nun ≥ %5 avantaj gördüğü seçimler `yari_deger` türüyle seçimlere
   girer. İY ve İY/MS pazarları resmî bülten kimliğiyle (7 ve 5) okunur; oranlar yalnız sağlamadır (İY/MS'in maç sonu
   toplamı Nesine MS'ini, İY de MS'yi ve varsa İY/MS'in ilk yarı toplamını tutmalı, tutmayan pazar yazılmaz). İY/MS
   kapalıyken İY yine okunur; kimlik satıra, bültendeki 3 ve 9 seçenekli
   pazarlar `calisma.jsonl`'a yazılır. Her çalışmada `reports/ileri_kayit/son_oranlar.json` baştan yazılır: 24 saat
   içinde başlayacak her maçın güncel açık oranları ve pazarların açık/kapalı durumu.
2. **sonuc:** başlamasının üstünden en az 90 dakika geçen maçlar bitmiş ESPN maçlarıyla ad + başlama saatiyle eşlenir; doğrulanmış 90 dakika
   skoru (ve doğrulanabildiyse ilk yarı) yazılır. İY, İY/MS ve `yari_deger` seçimleri yalnız ilk yarısı doğrulanan
   maçlarda sonuçlanır; `GENEL.md` kaç maçta ilk yarının doğrulandığını yazar.
   Uzatma ve penaltı hariç normal süre için ESPN yayımlarsa takım şut, isabetli şut ve pas sayıları da saklanır.
   Bunlar maç/ takım toplamıdır; devre veya oyuncu verisi sayılmaz ve mevcut motor tahminlerini değiştirmez.
   Son turda bitmiş ESPN maçına eşleşmeyenler, teyitsiz skorlar ve özet erişim hataları ayrı görünür.
3. **ozet:** `reports/ileri_kayit/GENEL.md` ve `haftalik/<yıl>-H<hafta>.md`: pazar bazında isabet, Brier, log-loss,
   kapanış piyasasıyla kıyas, kalibrasyon bantları, seçimlerde kapanışa göre CLV ve sabit 1 birimlik sanal kâr/zarar.
   300 maçtan azsa "örneklem küçük" uyarısı ve ±%95 aralıklar.

**Kör skor ve beraberlik kıyası:** `reports/ileri_kayit/KOR_PAZAR.md` mevcut Yarı Motoru ile aynı oranları
kullanan %45 sabit ilk devre referansını yalnız aynı maç önü kaydında iki tahmini de olan maçlarda karşılaştırır.
Referans öneri üretmez; eski deftere sonradan eklenmez. İY X, 2Y X ve X/X'te gerçekleşen sayının yanına beklenen
sayı ve olasılık hatası yazılır; MS X aynı 1X2 fiyatını kullandığı için ayrı motor isabeti değildir. Bir ESPN
sonucu farklı iç maç kimliklerinde görünürse en erken doğrulanabilir maç önü tahmini yalnız bir kez ölçülür.

Veri `data/ileri_kayit/<YYYY-AA>/*.jsonl` altında, yalnız eklenir; iş akışı silinen ya da değişen satır görürse commit
etmeden durur. Yerelde (Türkiye'den Nesine erişilebilir) `python scripts/ileri_kayit.py --adim kaydet` çalıştırıp
commit etmek o günün seçimlerini de deftere ekler.

**İlk 11 güncellemesi** (`scripts/ilk11_guncelle.py`, `ilk11-guncelle` işi, 15 dakikada bir): başlamasına 100 dakikadan
az kalan kayıtlı maçların ESPN ilk 11'i okunur, son 10 lig maçına göre eksik düzenli oyuncular bulunur. Fiyat ilk
11'den önce alınmışsa ölçülen eksik etkisi (kaleci, defans) uygulanıp Kapanış ve Yarı Motoru yeniden çalışır; sonra
alınmışsa tahmin değişmez. Satır `kadro.jsonl`'e maç başına bir kez eklenir, `GENEL.md` önce/sonra log-loss farkını
ölçer. GitHub gecikmesine karşı yerel yol ve ayrıntı: `docs/ILK11_GUNCELLEME.md`.

**Yerel oran kaydı** (`scripts/oran_kaydi.py`, kendi bilgisayarında): Nesine MS, 2,5, İY ve İY/MS oranlarını birkaç dakikada bir
okur, yalnız değişeni aynı defter biçiminde `tahminler/oran_kaydi/` altına yazar; `--git-push` ile kısa biçimini
`data/nesine_kayit/` altına GitHub'a da gönderir (haftalık karne kullanır). Kurulum: `docs/ORAN_KAYDI.md`.
Bilgisayardaki zamanlanmış görev Aralık 2026'dan beri kapalı; kayıt yalnız elle çalıştırılınca büyür.
Her turda `scripts/ev_toplama.py` de çalışır: Nesine'nin kendi sonuç akışından maç sonu ve ilk yarı skorları ile
kapanış teyidi (maçın bültende son görüldüğü an) `data/ev_toplama/` altına yazılıp aynı commit'le gönderilir. Bu görev kapalıyken
de sonuçlar eksik kalmaz: `scripts/ileri_kayit.py`, ESPN'de bulunmayan ve Nesine kodu olan maçın skorunu aynı akıştan
okur; akış okunamazsa `GENEL.md` günü yazar.

[14 Aralık 2026 sonuç denetimi ve araştırma dalları](SONUC_DENETIMI_2026_12_14.md)

### Kaldırılan ve reddedilen denemeler (23 Aralık 2026)

- **Meta model (`meta-v1`) kaldırıldı.** 22 pazarda motorla aynı olasılığı üretti (ör. 1,5 Alt/Üst log-loss 0,5730 / motor
  0,5728). Eski `meta_golge.jsonl` kayıtları defterde durur, yenisi yazılmaz.
- **Kaynak fiyatlarının ortalaması alınmadı.** Pinnacle + Betfair Borsası ortalaması: erken MS'de Pinnacle'dan iyi değil
  (2.896 maç, −0,0032 [−0,0062, 0,0001]), kapanışta borsadan farksız (4.814 maç, −0,0001 [−0,0010, 0,0009]).
- **Taze fiyat kanıtlı kazanç sağlar.** Pinnacle erken fiyattan kapanışa log-loss 0,0034 [0,0027, 0,0042] iyileşir (44.470
  maç). Defter tahmini başlamadan ortanca 10,6 saat önce donar; uygulama son fiyatı kullanır.

### Maç kimliği

Kaynaklar aynı takımı farklı yazar ("SS Monopoli" / "S.S. Monopoli 1966"). Tek kural `fixture_identity.same_fixture_names`:
başlama saati birebir aynıyken bir taraf kesin aynıysa ya da iki tarafın adı benzeyip 1X2 olasılıkları 0,03 içinde
tutuyorsa tek maçtır; 0,15'i aşan fiyat çelişkisi her zaman reddeder. Günlük liste (`group_references`), defter
(`nesine_identities`) ve LiveScore sonucu (`verified_results.match_by_name`) aynı kuralı kullanır.

Nesine bülteni de aynı kuralla bağlanır (`same_nesine_fixture`): iki ad da 0,80 benzemiyorsa (Nesine "B. Leverkusen",
"W. Bromwich" yazar) saat birebir aynı ve kural tutuyorsa maç bağlanır; bu yolla birden çok aday çıkarsa hiçbiri
bağlanmaz. 12-19 Aralık'ın 66 fiyat anında Nesine'ye bağlanan maç grubu 2.622'den 3.073'e çıktı (3.511 grubun %75'i →
%88'i); eski bağların hiçbiri değişmedi, yeni bağlanan 139 ad çifti tek tek okundu, yanlış görülmedi. Başka maça ait olduğu
bilinen 66.123 aynı saatli çiftte de yanlış kabul çıkmadı.

23 Aralık 2026 ölçümü: sağlayıcı adı bilinen 1.136 sonuçta 1.110 doğru, 0 yanlış; doğru maç havuzdan çıkarılınca da
0 yanlış. Defterdeki 32 mükerrer maç birleşti. Defterde ayrıca aynı dakikada bir takımı kesin aynı ve 1X2 olasılıkları
0,015 içinde tutan kayıtlar (öbür ad hiç benzemese de, "FC Masr" / "ZED FC") ve başlama saati değişip 48 saat içinde
yeniden kaydedilen maçlar tek sayılır: sonucu olan, yoksa son kaydedilen saat kalır. Adla bulunan sonuçlar defterde `eslesme: ad_benzerligi` taşır.
Bu örnek, adı zaten çözülebilmiş maçlardan oluştuğu için iyimserdi: ilk canlı turda bulunan 132 sonucun biri yanlıştı
("Farnham Town – Dagenham & Redbridge" yerine "Fakenham Town – Redbridge"). O satır `result_conflict` ile geçersiz
sayıldı ve hiçbir tarafı kesin olmayan eşleşmede ad eşiği 0,80'den 0,86'ya çıktı. Belirsiz maç sonuçsuz bırakılır.

## Nesine kayıtlarının saklanması

`ileri-kayit` işinin `python scripts/ileri_kayit.py --adim sikistir` adımı, TSİ ile kapanmış ayları ve 32 MiB'a ulaşan düz Nesine dosyalarını arşivler. Günlük kör pazar arşivi ayrı çalışır.

Her ay için önce `data/ileri_kayit/YYYY-AA/nesine.jsonl.gz`, ardından varsa yeni `nesine.jsonl` okunur. Yeni gözlemler düz dosyaya eklenir. Sıkıştırma eski gzip bölümlerini korur, geçici çıktıyı açıp tüm baytları karşılaştırır ve başarıdan sonra düz dosyayı kaldırır. Kesinti durumunda aynı komut yeniden çalıştırılabilir. Yayından önce `python scripts/defter_ekleme_denetimi.py` geçmiş satırların içeriğini ve sırasını denetler.

Analiz için `Ledger(kok).read("nesine")` kullanın. Yalnız düz dosyayı okuyan harici araçlar arşivlenmiş satırları göremez.

### Gol uzmanı v1 (gölge)

[Geçmiş sezon karşılaştırması](../reports/research/gol_uzmani.md) için `python scripts/gol_uzmani.py`
çalıştırılır. Komut yerel katsayıları ve raporu yeniler. Aylık deneme aynı çıktıları GitHub Actions
üzerinde incelemeye hazırlar. Yeni ağırlıklar otomatik olarak yayına alınmaz.

Kapanış olasılıkları dört ayrık sonuca ayrılır. Bunlar iki koşulun da sağlanmaması, yalnızca 2,5 Üst,
yalnızca KG Var (1-1) ve her ikisinin gerçekleşmesidir. Son 5 ve 15 lig maçıyla iç veya dış sahadaki son
10 maçtan hücum, savunma ve gol atamama bilgisi çıkarılır. Aynı ligde son 240 gün içinde iki ekip için
de en az beş maç gerekir. Kayıt günü ve bir önceki gün hesaba katılmaz.

İleri kayıtta güncel 1X2 ve alt/üst fiyatı bulunan uygun maçlar için üç olasılık ayrı saklanır.
Günlük sıralama raporu saat 12 ve 18'de her iki motorun kapsadığı aynı maçlarda ilk 1, 3, 5 ve 10'u
karşılaştırır. İlk beşteki birleşik pazar hatalarını skor türüne göre ayırır. Geçmiş testteki sezonluk
ilk %10 günlük seçimlerle eşdeğer değildir. Canlı listeler ve seçim eşikleri değişmez.
