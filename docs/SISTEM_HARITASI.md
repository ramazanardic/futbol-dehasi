# Sistem haritası (11 Aralık 2026)

Bu belge sistemin uçtan uca nasıl çalıştığını kısaca anlatır: veri nereden gelir, hangi motor hangi pazarı hesaplar,
panel neyi gösterir, GitHub Actions ne zaman ne yapar. Ayrıntı için: [REHBER.md](REHBER.md),
[MIMARI_VE_MODELLER.md](MIMARI_VE_MODELLER.md), script listesi için `scripts/README.md`.

## 1. Veri çekimi

| Kaynak | Ne getirir | Nereye yazar | Kim çalıştırır |
| --- | --- | --- | --- |
| `scripts/fetch_global_odds.py` | Keskin piyasa fiyatları (borsa, Pinnacle benzeri bürolar) | `data/global_odds/latest/` | `global-odds` iş akışı |
| `scripts/elo_yerel_guncelle.py` | Yerel kulüp Elo'su, ESPN sonuçlarıyla her gün ilerletilir (Club Elo GitHub sunucularından gelen bağlantıyı kabul etmiyor; `elo_gorus.py --cek` 8 sn'de vazgeçer) | `data/clubelo_fallback.json` | `global-odds` iş akışı |
| `scripts/sakat_cek.py` | Transfermarkt sakat/cezalı listeleri | `data/sakatlar/<lig>.json` | `sakatlar` iş akışı ve AGENTS.md adımları |
| football-data.co.uk (`scripts/arsiv_guncelle.py`) | Sonuçlar, açılış/kapanış oranları (Pinnacle dahil) | `data/matches.csv` | Elle |
| Geniş arşiv (`scripts/arsiv_*.py`) | 655 bin+ maç | `data/arsiv/` | Elle |
| Open-Matchday CSV'leri | 100+ lig fikstür, sonuç ve 20 büro oranı | Bellek (anlık indirilir) | Panel ve `open_matchday_tahmin.py` |
| ESPN | Canlı fikstürler ve sonuçlar | Bellek | Panel (`live-fixtures`) |

## 2. Motorlar ve beslediği pazarlar

| Motor | Dosya | Girdi | Pazarlar | Nerede kullanılır |
| --- | --- | --- | --- | --- |
| **İlk motor** (Pro Engine) | `src/quantfoot/predictor.py` (`predict_match`) | Takım gücü modelleri (xG Dixon-Coles, Bivariate Poisson, GAS, Pi, piyasa-türevli reyting, Elo) + varsa keskin fiyat, füzyon ve kalibrasyon | Tüm aileler: MS, gol Alt/Üst, KG, takım golü, İY, İY/MS (`markets/yuksek_oran_modeli.py`), skor, korner/kart beklentisi | `mac_tahmin.py`, panelde **Pro Tahmin** ekranı, ESPN canlı listesi, Open-Matchday'de fiyatı olmayan maçlar, `quantfoot` CLI |
| **Kapanış Motoru** | `src/quantfoot/models/kapanis_motoru.py` | Yalnızca fiyat: 1X2 + 2.5 Alt/Üst | Tam maç pazarlarının hepsi (fiyata oturtulmuş skor tablosundan) | `kapanis_tahmin.py`; panelde lig ekranında 1X2 **ve** 2.5 fiyatı olan maçlar (`models/kapanis_site.py`) |
| **Yarı Motoru** | `src/quantfoot/models/yari_motoru.py` | Kapanış Motoru'nun skor tablosu | İY/MS, İY skoru, 2. yarı skoru, iki yarıda KG, 5.5 Üst | `yari_tahmin.py`; panelde Kapanış Motoru'nun kullandığı maçlarda İY ve İY/MS |

Kural: aynı maç için panel tek motor gösterir. 1X2 ve 2.5 fiyatı varsa Kapanış + Yarı Motoru, yoksa ilk motor.
Panel her maçta hangi motorun kullanıldığını yazar.

## 3. Katmanlar (`src/quantfoot/markets/`, `strategy/`, `coupons/`)

- **Pazar katmanları:** marj arındırma (`devig.py`, `consensus.py`), uç gol dağılımı (`tail_goals.py`, `extreme_goals.py`),
  korner/kart (`corners_cards.py`, `korner_banko.py`), pazar kalibrasyonu ve güvenilirlik (`market_calibration.py`,
  `market_reliability.py`), tüm pazar ağacı (`omni_markets.py`).
- **Kupon ve strateji:** `strategy/` (değer, Kelly, banko koruması, kupon modu) ve `coupons/` (kupon kuralları, pazar politikası).
  Bunları scriptler kullanır; panel kullanmaz.
- **Ölçüm ve öğrenme:** `evaluation/` (walk-forward, CLV defteri, günlük kalibrasyon döngüsü, öz-denetim).
  Panelin **Kalibrasyon** düğmesi `daily_clv_loop.py`'yi çağırır.

Ek katmanlar (hepsi main'de): gol uçları ayarı (ilk motorun içinde), Nesine–Pinnacle değer listesi (`markets/nesine_deger.py`),
oran kayması (`markets/oran_kaymasi.py`), piyasa bilgili korner/kart (`markets/korner_kart_piyasa.py`), kadro haber izleyici
(`markets/kadro_haber.py`), ilk 11 güncellemesi (`markets/ilk11_guncelleme.py`, bölüm 8) ve değer listesindeki bahis
miktarı kuralı (`strategy/bahis_miktari.py`: çeyrek Kelly; seçim ve maç başına kasanın %2'si, gün başına %10, %0,25'lik
adımlara aşağı yuvarlama). Bunları günün maçları komutu ve ayrı scriptler kullanır, panel kullanmaz.

## 4. Site / panel

- `npm start` → `server.js` (Express, http://localhost:3000/terminal/). Her istek `scripts/api_bridge.py`'yi çağırır.
- `api_bridge.py` komutları: `predict` (Pro Tahmin, ilk motor), `live-fixtures` (ESPN, ilk motor),
  `open-matchday-leagues`, `open-matchday-forecast` (lig ekranı: Kapanış/Yarı ya da ilk motor),
  `open-matchday-backtest`, `calibration-loop`.
- Arayüz dosyaları `terminal/` altında. `docs/index.html` ve `docs/data/` ayrı, eski bir statik sayfa; repodaki kod
  onu güncellemiyor.

## 5. Günün tüm maçları (tek komut + web araştırması)

`python scripts/gunun_maclari.py` (ayrıntı: AGENTS.md). Herhangi bir yapay zekâ aracı ya da kişi çalıştırabilir.
İş bölümü: script sayısal kısmı yapar, komutu çalıştıran yapay zekâ her maçı kendi web araştırmasıyla inceler.
Script sırayla: `git pull` → `references.json`'dan günün başlamamış maçları (aynı maçın farklı kaynakları birleştirilir)
→ repodaki son sakat/cezalı kayıtları (ön bilgi) → Kapanış Motoru → Yarı Motoru → Nesine değer listesi ve maç başına
tercih (≥ 1,30, çifte şans yok) → oran kayması (Bet365 fiyatı olan maçlar) → korner/kart (Model tahmini) → kadro
haberleri → `arastirma.json`'daki araştırma → isteğe bağlı tam maç dosyası. Her adım bağımsızdır; düşen adım raporun
"Eksik kalanlar" bölümüne yazılır. Çıktı `tahminler/gunluk/<tarih>/` altında `rapor.md`, `rapor.json` ve
`arastirma.json` (git'e girmez). İlk çalıştırmada `arastirma.json` her maç için 15 boş başlıkla (form, ligdeki durum,
lig ve oyuncu istatistikleri, sakat/cezalı, muhtemel kadro, aralarındaki maçlar, xG, hakem, motivasyon, fikstür...)
yazılır; yapay zekâ doldurup komutu tekrar çalıştırınca rapor ikisini birleştirir. Bu akış Firecrawl kullanmaz.

## 6. GitHub Actions

| İş akışı | Ne zaman | Ne yapar |
| --- | --- | --- |
| `ci-tests` | Her PR ve main'e her push | `ruff` + tüm Python testleri + JS testleri |
| `global-odds` | 05:00, 08:00, 17:00 TSİ tam; gün içinde 2 saatte bir hafif | Fiyatları çeker, tam çalışmada yerel Elo'yu ESPN sonuçlarıyla ilerletir, değişikliği commit eder |
| `oran-tazele` | Sürekli: tek çalıştırma ~5,5 sa döner, sonunda kendini yeniden başlatır; zincir koparsa 3 sa'te bir cron | Başlamasına 8 saatten az kalan maçların Smarkets + Matchbook fiyatını yarım saatte bir yeniler, saatte bir `ileri-kayit`'i başlatır (GitHub cron'u güvenilmez: 11 Ara'da 15 global-odds cron'undan 3'ü çalıştı). Herkese açık repoda ücretsiz, oran API'lerinde kota yok |
| `sakatlar` | Yalnız elle (Actions sekmesi) | Firecrawl API ile sakat/cezalı listelerini tazeler, commit eder; kredi bitince (402) uyarı verip yeşil kalır. Günlük maç araştırması buna bağlı değil: sakatları yapay zekâ web'de araştırır |
| `ileri-kayit` | Saatte bir: oran-tazele döngüsü fiyat yeniledikten sonra başlatır; :47 cron'u yedek | İleriye dönük tahmin defteri: maç öncesi tahmin, fiyat ve Nesine seçimlerini, maç sonrası ESPN skorunu yazar, özeti üretir, commit eder (bölüm 8) |
| `dal-temizligi` | Yalnız elle | Eski dalları listeler; "sil" işaretliyse PR'ı birleşmiş dalları siler |

## 7. Kod sağlığı notları

- 11 Aralık temizliğinde hiçbir yerden çağrılmayan dört modül silindi: `evaluation/matchday_triplet.py`,
  `markets/match_simulator.py`, `markets/goal_tail_fit.py`, `markets/form_priors.py` (kapalı ve ölçümde kazanç
  göstermeyen form öncülü; `settings.RECENT_FORM_ENABLED` de kaldırıldı).
- Aynı gün ikinci temizlikte, çağıran scriptleri 8 Aralık'ta silinmiş dört modül testleriyle birlikte kaldırıldı:
  `strategy/accumulator_policy.py`, `evaluation/prospective_scores.py`, `evaluation/research_binding.py`,
  `evaluation/coupon_postmortem.py`. Gerekirse git geçmişinden geri alınabilir.
- Canlı maç modülleri (`data/live_scan.py`, `markets/inplay.py`, `markets/inplay_engine.py`) script'e bağlı değil ama
  kullanılıyor: 10 Aralık canlı tahminleri (`reports/daily/2026-12-10/`) bunlarla üretildi, 11 Aralık'ta uzatma
  dakikaları için güncellendi. Elle çağrılır.
- `docs/index.html` ve `docs/data/` eski statik sayfadır; GitHub Pages'te yayında olabileceği için duruyor.
- `dal-temizligi` iş akışı (yalnız elle): PR'ı birleşmiş ya da main'de olmayan commit'i bulunmayan dalları önce listeler,
  "sil" işaretlenirse siler. Birleşmemiş iş taşıyan dallara dokunmaz.

## 8. İleriye dönük kayıt (motorun gerçek başarısı)

Geçmiş test modeli kurarken görülen veriye dokunabilir; bu defter dokunamaz. `scripts/ileri_kayit.py`
(`ileri-kayit` iş akışı, saatte bir) üç adım çalıştırır:

1. **kaydet:** `references.json`'da başlamasına 12 saatten az kalan ve kaydı olmayan her maç için o anki keskin fiyat
   (Pinnacle önce, yoksa borsa), Kapanış ve Yarı Motoru olasılıkları zaman damgası ve kod sürümüyle yazılır. 2.5 fiyatı
   olmayan maçta yalnız sonuç pazarları (bölüm 2 kuralı). Kayıtlı maçın fiyatı değiştikçe yeni fiyat satırı eklenir;
   başlamadan önceki son satır kapanış fiyatıdır. Nesine bülteni okunabilirse değer listesi, maç başına en güvenli tercih
   ve motorun değerli seçimi alınan oranla yazılır; okunamazsa nedeni `calisma.jsonl`'a düşer. Eşleşen maçın Nesine
   oranları (MS, 2,5, İY, İY/MS) motorun aynı andaki olasılığı, adil oranı ve EV'siyle, oran değiştikçe
   `nesine.jsonl`'a eklenir; İY ve İY/MS'te Yarı Motoru'nun ≥ %3 avantaj gördüğü seçimler `yari_deger` türüyle seçimlere
   girer. İY ve İY/MS pazarları bülten kimliğiyle değil oranlarla tanınır (İY/MS'in maç sonu toplamı Nesine MS'ini,
   İY'nin olasılıkları İY/MS'in ilk yarı toplamını tutmalı); seçilen kimlik satıra, bültendeki 3 ve 9 seçenekli
   pazarlar `calisma.jsonl`'a yazılır. Her çalışmada `reports/ileri_kayit/son_oranlar.json` baştan yazılır: 24 saat
   içinde başlayacak her maçın güncel açık oranları ve pazarların açık/kapalı durumu.
2. **sonuc:** başlamasının üstünden 2,5 saat geçen maçlar ESPN'de ad + başlama saatiyle eşlenir; doğrulanmış 90 dakika
   skoru (ve doğrulanabildiyse ilk yarı) yazılır. İY, İY/MS ve `yari_deger` seçimleri yalnız ilk yarısı doğrulanan
   maçlarda sonuçlanır; `GENEL.md` kaç maçta ilk yarının doğrulandığını yazar.
3. **ozet:** `reports/ileri_kayit/GENEL.md` ve `haftalik/<yıl>-H<hafta>.md`: pazar bazında isabet, Brier, log-loss,
   kapanış piyasasıyla kıyas, kalibrasyon bantları, seçimlerde kapanışa göre CLV ve sabit 1 birimlik sanal kâr/zarar.
   300 maçtan azsa "örneklem küçük" uyarısı ve ±%95 aralıklar.

Veri `data/ileri_kayit/<YYYY-AA>/*.jsonl` altında, yalnız eklenir; iş akışı silinen ya da değişen satır görürse commit
etmeden durur. Yerelde (Türkiye'den Nesine erişilebilir) `python scripts/ileri_kayit.py --adim kaydet` çalıştırıp
commit etmek o günün seçimlerini de deftere ekler.

**İlk 11 güncellemesi** (`scripts/ilk11_guncelle.py`, `ilk11-guncelle` işi, 15 dakikada bir): başlamasına 100 dakikadan
az kalan kayıtlı maçların ESPN ilk 11'i okunur, son 10 lig maçına göre eksik düzenli oyuncular bulunur. Fiyat ilk
11'den önce alınmışsa ölçülen eksik etkisi (kaleci, defans) uygulanıp Kapanış ve Yarı Motoru yeniden çalışır; sonra
alınmışsa tahmin değişmez. Satır `kadro.jsonl`'e maç başına bir kez eklenir, `GENEL.md` önce/sonra log-loss farkını
ölçer. GitHub gecikmesine karşı yerel yol ve ayrıntı: `docs/ILK11_GUNCELLEME.md`.

**Yerel oran kaydı** (`scripts/oran_kaydi.py`, kendi bilgisayarında): Nesine MS ve 2,5 oranlarını birkaç dakikada bir
okur, yalnız değişeni aynı defter biçiminde `tahminler/oran_kaydi/` altına yazar. Kurulum: `docs/ORAN_KAYDI.md`.
