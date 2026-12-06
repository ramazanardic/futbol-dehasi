# Yapay zekâ çalışma kuralı (futbol-dehası) — her yapay zekâ için tek ortak sözleşme (v4)

> **6 Aralık 2026 ortak kuralı:** [Tam maç kapsamı, bilgi doğruluğu ve 12 kuponluk çıktı](docs/MAC_KAPSAMI_VE_KUPON_PAKETI.md) tüm yapay zekâlar için bağlayıcıdır. Normal kupon: her tercihte kalibre P ≥ %60; 1,20 / 1,50 / 1,80 tekli oran eşiğidir. Düşük olasılıklı özel analizler ayrı tutulur; banko kuralları gevşetilmez.

> **ÖNCE [KURALLAR.md](KURALLAR.md):** Ramazan'ın kupon kuralları (P ≥ 0,70 · oran ≥ 1,20 · maç başına tek bacak ·
> 2–5 bacak, en çok 6 · bütün bahis aileleri değerlendirilir · banko yoksa dürüst ret · toplam oran tavanı yok (4 Ara) · kendi sonucunu yazma yasak).
> Bu belgeyle çelişirse KURALLAR.md geçerlidir. Adım adım kupon rehberi: [KUPON_REHBERI.md](KUPON_REHBERI.md). Hedef oranlı kupon: `python scripts/kupon_kur.py --hedef 10 --bacak 5` (sert P ≥ 0,60, tercih 0,65; banko 0,70; ulaşılamazsa kurulmaz). Tek komut: `python scripts/gunluk_kupon.py --tarih <gün>` (ihlalde çıkış 1, önerilmez). Çıktını paylaşmadan önce `python scripts/ai_cikti_dogrula.py --ai <klasörün> --tarih <gün>`. 4 Aralık 2026 (Ramazan kararı): **bahis ailesi bazında yasak yok** — fiyatı ve verisi doğrulanabilen tüm aileler (Ev/Dep Üst, KG Var/Yok, Çifte Şans, Alt/Üst, Korner, Kombine vb.) değerlendirilir; sayısal pazar eşikleri `data/calibration/pazar_politikasi.json` üzerinden uygulanır (ör. 3.5 Alt banko P ≥ 0,75; eski `kapali_ligler` ve `kaldirilan` alanları yalnızca 29 Kasım araştırma geçmişidir). Tekli liste: `python scripts/kupon_kur.py --tekli --min-oran 1.50 --adet 5`.

> **TÜM YAPAY ZEKÂLAR AYNI ORTAK SİSTEMDEN, AYNI ŞEKİLDE ÇALIŞIR (kullanıcı kuralı, 23 Kasım 2026):**
> Bağlanır bağlanmaz [docs/ORTAK_SISTEM.md](docs/ORTAK_SISTEM.md)'yi oku ve tahmin, araştırma, kupon, kasa koruma,
> denetim ile öz-geliştirme işlemlerinin **tamamını** yalnızca oradaki tek ortak hattan yürüt:
>
> 1. **Günlük tek ortak üretim hattı:** `QUANTFOOT_AI=<klasörün> python scripts/gunluk_kupon.py --tarih <YYYY-AA-GG>` (sarmalayıcı: `scripts/gunluk_tahmin.py` + sert kural kilidi; ihlalde çıkış 1). Aynı hat doğrudan: `python scripts/gunluk_tahmin.py --tarih <YYYY-AA-GG>`
>    (bülten + keskin referans → tahmin → derin araştırma + ekstrem gol taraması → araştırma notu (`--not-uret` / `--not-yaz`; boş kabuk araştırılmış sayılmaz) → banko kupon + 100 TL tek-bacak sigorta → kural & portföy denetimi → `ai_cikti_dogrula`).
> 2. **Kasa koruma 3 maçlık düşük-marjlı değer planı (v4):** `QUANTFOOT_AI=<klasörün> python scripts/kasa_koruma.py --tarih <YYYY-AA-GG> --kasa <TL>`
>    (`EV ≥ −%10`, `P ≥ %70`, v4 temiz, sıfır ortak maç, kupon başı maks %3 / günlük maks %10 risk; değer yoksa **PAS**).
> 3. **Kendi çok-günlük kalibrasyon öz-denetimi:** `QUANTFOOT_AI=<klasörün> python scripts/oz_gelistirme.py`
>    (yalnız kendi klasörünü okur, altın havuzları ve zehirli alt-pazar alarmlarını çıkarır).
> 4. **Ertesi gün ortak nesnel karne:** `python scripts/gun_degerlendirme.py --tarih <YYYY-AA-GG>`
>    (notu hiçbir yapay zekâ kendisi vermez).
>
> **Banko kupon kuralları tek yerde: [KURALLAR.md](KURALLAR.md)** (P, oran aralığı, bacak sayısı, bütün bahis aileleri değerlendirilir, dürüst ret, sigorta). Burada tekrarlanmaz; çelişki olursa KURALLAR.md geçerlidir.
> Her kuponda toplam oran, toplam tutma olasılığı, EV uyarısı ve portföy yoğunlaşması yazılır; `market_diagnosis` kalkanları kodda aktiftir.
> Kullanıcı açıkça isterse sistem kuponları `quantfoot.coupons.system_builder`, ekstrem gol taraması
> `scripts/ekstrem_gol_analiz.py` ortak modülleriyle üretilir. Kullanıcı onayı olmadan bahis oynanmaz, para
> yatırılmaz/çekilmez. Tüm 5 yapay zekâ aynı kod, aynı kalibrasyon ve aynı izinli veri kaynaklarına **eşit**
> erişir. 5 Aralık 2026 (Ramazan): FotMob proje genelinde kapalıdır; ağ isteği, önbellek verisi ve yeni araştırma/sonuç kanıtı için kullanılmaz. Arşivler silinmez. Bu dosyadaki klasör izolasyonu kuralları her şeyden önce gelir.

> **Her maçta Nesine’nin açtığı bütün futbol bahis ailelerini ve seçimlerini değerlendir.** Kupon önerisine,
> araştırma ve seçilen kupon modunun kurallarını geçen en uygun seçimler girer. [Ayrıntılar](docs/ORTAK_SISTEM.md#tüm-futbol-bahis-aileleri)

Bu depoda beş yapay zekâ çalışır ve tahminleri eşit koşullarda yarıştırılır. Kullanıcının kuralı (20–23 Kasım 2026):

1. **Her yapay zekâ yalnız kendi tahmin klasörüne yazar ve kendi klasöründen devam eder.**

   | Yapay zekâ | Kendi klasörü | `QUANTFOOT_AI` |
   |---|---|---|
   | Claude | `tahminler/claudetahmin/` | `claudetahmin` |
   | Gemini | `tahminler/geminitahmin/` | `geminitahmin` |
   | Antigravity | `tahminler/antigravitytahmin/` | `antigravitytahmin` |
   | ChatGPT | `tahminler/chatgbttahmin/` | `chatgbttahmin` |
   | Grok Bot | `tahminler/grokbottahmin/` | `grokbottahmin` |

2. **Başka bir yapay zekânın tahmin klasörünü açmak, okumak, listelemek, kopyalamak, değiştirmek veya silmek yasaktır.**
   Claude'un klasörünü Gemini, Gemini'ninkini ChatGPT, ChatGPT'ninkini Antigravity, Antigravity'ninkini Grok Bot … görmez;
   hiçbiri ötekinin tahminlerine bakarak tahmin yapmaz. Arama/listeleme komutlarında öteki klasörleri hariç tutun.
3. **Geri kalan her şey herkese açıktır ve herkes için aynıdır:** kod (`src/`, `scripts/`), testler (`tests/`), veriler
   (`data/`), araştırma, belgeler (`docs/`) ve ortak değerlendirme alanı (`degerlendirme/`). Hiçbir veri kaynağı veya
   kural tek bir yapay zekâya özel ayrıcalık tanıyamaz (`tests/test_common_ai_parity.py` CI'da zorunlu kılar).
4. **Ortak şema, kural kilidi ve klasör disiplini (5 AI için birebir aynı):**
   - `mac_tahminleri.csv` ve `kuponlar.csv` mutlaka ortak şemayla (`scripts/ai_tahmin.py` `MATCH_COLS` / `COUPON_COLS`)
     yazılır; her bacakta `olasilik` (0–1) bulunur.
   - **Kendi sonucunu yazma yasak:** `bacak_sonucu`, `kupon_sonucu`, `ana_sonuc`, `ms_skoru`, `iy_skoru`, `KAZANDI/KAYBETTİ`
     hücreleri yazılmaz; tek geçerli karne `scripts/gun_degerlendirme.py`'dir.
   - **Klasöre özel kod yığma yasak:** `tahminler/<AI>/` içine tek seferlik `.py` betikleri yazılmaz; herkesin
     yararlanacağı her yeni analiz veya denetim aracı ortak `scripts/` altına eklenir.
   - **Çıktı kilidi zorunlu:** paylaşmadan önce `python scripts/ai_cikti_dogrula.py --ai <klasörün> --tarih <gün>` ve
     ortak araştırma yazıldıysa `python scripts/ortak_arastirma_dogrula.py --tarih <gün> --ai <klasörün>` çıkış `0`
     vermelidir.
5. **GitHub ana ortak depodur.** Ortak kod, veri ve belgeler burada kullanılır ve tüm yapay zekâlar aynı `main` dalından
   (`git pull` → `pytest -q`) çalışır. Kullanıcının 21 Kasım 2026 talimatıyla ChatGPT, istek üzerine hazırladığı günlük
   `mac_tahminleri.csv` ve `kuponlar.csv` dosyalarını `tahminler/chatgbttahmin/<tarih>/` yoluna da yayımlar. Diğer yapay
   zekâlar için kendi klasör kuralları ve yayın izinleri geçerlidir. Tahminler `reports/` veya `docs/data/` alanına
   yazılmaz. Sistemi çalıştırmadan önce `QUANTFOOT_AI=<klasörünüz>` açıkça ayarlanır.
6. **Sistem yalnız kullanıcı sorduğunda çalışır**; kullanıcı hangi yapay zekâya sorduysa yalnız o yapay zekâ
   araştırır ve kendi klasörüne yazar. Sabah raporu, Windows kupon izleyicisi ve diğer zamanlanmış futbol işleri
   emekliye ayrılmıştır. Analiz, kupon kontrolü ve sonuç arşivi istek üzerine başlatılır. Tek veri istisnası:
   GitHub `global-odds` iş akışı her gün 05:00, 08:00, 13:00, 17:00 TSİ'de (ve istek üzerine) keskin fiyat
   anlığını yeniler; kupon veya analiz üretmez.
7. **Tek istisna — ertesi gün değerlendirmesi:** kullanıcı isteyince önceki günün tahminleri yalnız
   `scripts/gun_degerlendirme.py --tarih <gün>` ile, bitmiş maçlar üzerinden değerlendirilir ve sonuç ortak
   `degerlendirme/<gün>.md` dosyasına yazılır. Bu araç dışında öteki klasörlerin içeriği açılmaz.

Ortak maç araştırması (yalnız kaynaklı olgular, tahmin yok; kaynak uydurulmaz): [docs/ORTAK_ARASTIRMA.md](docs/ORTAK_ARASTIRMA.md).

Ayrıntılar ve ortak dosya biçimi: [tahminler/README.md](tahminler/README.md) · Tek ortak sistem: [docs/ORTAK_SISTEM.md](docs/ORTAK_SISTEM.md).
