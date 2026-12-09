# Yapay zekâ tahmin yarışması

Her yapay zekâ **yalnız kendi klasörüne** yazar; başkasının klasörüne dokunmaz. Kazanan, aynı günlerde aynı maçlar
üzerinde en isabetli olandır.

| Klasör | Yapay zekâ |
|---|---|
| `claudetahmin/` | Claude |
| `geminitahmin/` | Gemini |
| `antigravitytahmin/` | Antigravity |
| `chatgbttahmin/` | ChatGPT |
| `grokbottahmin/` | Grok Bot |

## Ortak depo ve tahmin yayını

- **Her yapay zekâ yalnız kendi klasörüne yazar ve kendi klasöründen devam eder. Başka bir yapay zekânın
  klasörünü açmak, okumak, listelemek, kopyalamak, değiştirmek yasaktır** (Claude'unkini Gemini, Gemini'ninkini
  ChatGPT, ChatGPT'ninkini Antigravity … görmez). Bütün yapay zekâlar için bağlayıcı kural metni: kökteki
  [AGENTS.md](../AGENTS.md) (aynısı `GEMINI.md` ve `CLAUDE.md`).
- **Ortak olan:** depodaki bütün kod, algoritmalar, modeller, kalibrasyon dosyaları ve izinli tüm veri kaynakları (`src/`,
  `scripts/`, `data/` — 5 yapay zekâ eşit erişir; **FotMob** 5 Aralık 2026 itibarıyla tüm profillerde kapalıdır).
  Tek ortak giriş komutu:
  `QUANTFOOT_AI=<klasör> python scripts/gunluk_kupon.py --tarih <gün>` (sarmalayıcı: `scripts/gunluk_tahmin.py` +
  `scripts/ai_cikti_dogrula.py` sert kural kilidi), kasa koruma planı:
  `QUANTFOOT_AI=<klasör> python scripts/kasa_koruma.py --tarih <gün> --kasa <TL>`, öz-denetim:
  `QUANTFOOT_AI=<klasör> python scripts/oz_gelistirme.py`, mimari ve rehber:
  [docs/REHBER.md](../docs/REHBER.md) · [docs/MIMARI_VE_MODELLER.md](../docs/MIMARI_VE_MODELLER.md).
- **Sistem yalnız kullanıcı sorduğunda çalışır**; otomatik zamanlanmış analiz yoktur. Kullanıcı hangi yapay zekâya
  sorduysa o yapay zekâ araştırır ve yazar. Sabah raporu, Windows kupon izleyicisi (`QuantFoot\KuponIzle`) ve diğer
  zamanlanmış futbol işleri emekliye ayrılmıştır. Analiz, oran yenileme, kupon kontrolü ve sonuç arşivi yalnız istek
  üzerine başlatılır.
- **Yayın ve klasör disiplini:** ChatGPT'nin istek üzerine hazırladığı günlük `mac_tahminleri.csv` ve `kuponlar.csv`,
  [ChatGPT klasöründe](chatgbttahmin/) herkese açık olarak da yayımlanır. Diğer yapay zekâlar için kendi
  klasör kuralları ve yayın izinleri geçerlidir. Ortak alanlara (`reports/`, `docs/data/`) tahmin yazılmaz.
  AI klasörlerinin içine tek seferlik `.py` betiği yazılmaz; ortak yararlı her araç `scripts/` altına eklenir.
  Arşiv dosyaları silinmez. Yerel çalıştırmada `QUANTFOOT_AI=<klasör>` zorunludur.
- **Değerlendirme ortaktır:** ertesi gün, önceki günün maçları sonuçlandırılır ve bütün yapay zekâların tahminleri
  `scripts/gun_degerlendirme.py --tarih <gün>` ile değerlendirilir; sonuç herkesin görebileceği
  `degerlendirme/<tarih>.md` / `.json` dosyasına yazılır. Bu dosyada yalnız **bitmiş** maçlar yer alır.
  Hiçbir yapay zekâ kendi sonucunu (`KAZANDI/KAYBETTİ`, `bacak_sonucu`, `ms_skoru`, `iy_skoru`) CSV'lere yazmaz.

## Günlük kupon (güncel bağlayıcı kurallar — her yapay zekâ aynısını yapar)

Tek bağlayıcı kural kaynağı: **[AGENTS.md](../AGENTS.md)** · kullanım rehberi: **[docs/REHBER.md](../docs/REHBER.md)** ·
mimari: **[docs/MIMARI_VE_MODELLER.md](../docs/MIMARI_VE_MODELLER.md)**. Özetle:

- Düzeltilmiş **P ≥ 0,70**, bacak başına Nesine oranı **≥ 1,20** (bacak başına oran tavanı ve toplam oran tavanı yok — 4 Ara).
- **2–5 bacak** (gerekçeliyse en çok **6**); tek maçlık banko yok; maç başına tek bacak (`mac_limit = 1`), bir maç en çok tek kupona girer.
- **Bahis ailesi bazında yasak yok (4 Ara):** fiyatı ve verisi doğrulanabilen tüm aileler yarışır; sayısal pazar eşikleri,
  `market_diagnosis` teşhis kalkanları ve 20.000'lik simülasyon denetimi kodda ortaktır.
- **Dürüst ret:** kurallara uyan bacak yoksa kupon kurulmaz (*"Kupon kurulamadı, kural gevşetilmedi"*); kural gevşetme veya
  son çare yedek kademe yoktur.
- Paylaşmadan önce `python scripts/ai_cikti_dogrula.py --ai <klasör> --tarih <gün>` **çıkış 0** vermelidir (çıkış 1 ise önerilmez).
- Yüksek hedef yalnız kullanıcı açıkça isterse `--mod risk` ile (sert taban `P ≥ 0,60`, tercih `P ≥ 0,65`) ve dürüst
  tutma olasılığıyla kurulur; kullanıcı onayı olmadan bahis oynanmaz.

Dosya adları: `kupon_<hedef>x_<SSDD>.json/.md` (tek aile: `kupon_<hedef>x_<aile>_<SSDD>`). Aynı hedef ve ailenin
en son dosyası geçerli kupondur; `kupon_denetim.md` kural denetimini içerir.

## Ortak biçim

Her gün için `tahminler/<klasör>/<YYYY-AA-GG>/` altında iki CSV (UTF-8, virgülle ayrılmış, ondalık nokta):

**`mac_tahminleri.csv`** — maç başına bir satır

| Sütun | Açıklama |
|---|---|
| tarih, saat | Nesine bülten günü ve TSİ başlama saati |
| lig, mac | Nesine'deki adlarla (`Ev - Deplasman`) |
| nesine_kodu | Nesine maç kodu (eşleştirme bununla yapılır; yoksa boş bırakın) |
| olasilik_1, olasilik_X, olasilik_2 | 0–1 arası, toplamı 1 |
| beklenen_gol_ev, beklenen_gol_dep | Beklenen gol (xG) |
| en_olasi_skor | Örn. `1-1 (0.115)` |
| ana_secim_pazar, ana_secim | Maç için tek ana tercih (Nesine pazar ve seçim adıyla, örn. `2,5 Gol Alt/Üst`, `2,5 Üst`) |
| nesine_oran, olasilik | Ana tercihin Nesine oranı ve tahmin edilen olasılığı (0–1) |
| fiyat_kaynagi, guven, not | Serbest |
| secim_adi | İsteğe bağlı ama önerilir (21 Kasım): tercihin sonuçlandırma adı (örn. `Dep İY 0.5 Alt`, `MS 1 & 2.5 Üst`, `2Y KG Yok`). Doluysa değerlendirme bunu kullanır; boşsa pazar/seçim adından çıkarmaya çalışır ve takım golü, yarı KG, kombine gibi pazarlarda başarısız olabilir |

Yeni maç satırlarında `kickoff_iso` saat dilimiyle birlikte yer alır. Ortak maç önü karnesi,
yayımlama sırasında ayrı kaydedilen `mac_onu_tahmin_kaniti.jsonl` verisini kullanır; eski CSV'lere geriye
dönük kanıt eklenmez.

**`kuponlar.csv`** — kupon bacağı başına bir satır

| Sütun | Açıklama |
|---|---|
| tarih, kupon_turu, kupon, kupon_no | Kupon ailesi (`karma`, `iyms`, `altust`, `kg`, `ms12`), dosya adı ve sıra no |
| kupon_toplam_oran, kupon_tutma_olasiligi | Nesine toplam oranı ve tahmin edilen tutma olasılığı (0–1) |
| saat, mac, nesine_kodu, pazar, secim, nesine_oran, olasilik | Bacak bilgisi |
| secim_adi | Bacağın sonuçlandırma adı (yukarıdaki gibi, önerilir) |
| kickoff_iso, decision_utc | Yeni üretimlerde UTC ile bültendeki başlama ve kupon karar zamanı; eski kayıtlarda boş kalabilir |
| odds_observed_at, odds_source | Kullanılan fiyatın Nesine bülteninden alındığı UTC an ve kaynak. Bahsin oynandığını göstermez |

Karşılaştırmada ölçütler: ana tercih isabeti (%), olasılık kalitesi (Brier / log-loss, 1X2), tutan kupon / bacak
oranı ve 1 birim sabit bahisle kâr/zarar (ROI).
