# KURALLAR — Ramazan'ın kupon kuralları (bağlayıcı, tek kaynak)

> Kural onarımı: 28 Kasım 2026 (`grokbot/kural-onarim-2026-11-28`). Bu dosya **her yapay zekâ için** (Claude, Gemini,
> Antigravity, ChatGPT, Grok Bot) bağlayıcıdır ve [AGENTS.md](AGENTS.md) / [docs/ORTAK_SISTEM.md](docs/ORTAK_SISTEM.md)
> ile çelişirse **bu dosya geçerlidir**. Kurallar `tests/test_ramazan_kurallari.py` ve `tests/test_ai_cikti_dogrula.py`
> ile kilitlidir: bu testleri kıran ya da gevşeten değişiklik birleştirilmez.

## Neden

22–28 Kasım denetimi (`tahminler/grokbottahmin/2026-11-28/surum_denetimi/rapor.md`):

- Kural dışı bacaklar %48 tuttu (250 bacak); kurala uyan bacaklar %68 (o tarihteki kurallar: P ≥ 0,70, oran ≥ 1,20, maç başına tek bacak, 2–5 bacak).
- 15+ oranlı 25 kuponun **25'i de** yattı.
- "Asla hayır deme" yedeği, 0,65 kademesi ve birleşik motor, kuralları sessizce gevşetiyordu.
- Gemini'nin kendi yazdığı sonuçlar 112 tercihin 17'sinde Nesine sonucuyla çelişti.

## Banko kupon (varsayılan ve zorunlu mod)

| # | Kural | Değer | Kodda |
|---|---|---|---|
| 1 | Bacak olasılığı | Düzeltilmiş **P ≥ 0,70** (0,65 kademesi yok) | `coupon_rules.MIN_CALIBRATED_P`, `kasa_koruma --min-p 0.70` |
| 2 | Bacak oranı | Nesine **en az 1,20** (3 Aralık, Ramazan onayı: bacak başına tavan kaldırıldı) | `settings.MIN_LEG_ODDS` |
| 3 | Maç | **Maç başına tek bacak**; bir maç en çok tek kupona girer (`mac_limit = 1`) | `build_rules_coupon`, `audit_coupons` |
| 4 | Bacak sayısı | **2–5 bacak**; gerekçeliyse açıkça **en çok 6**; tek maçlık banko kupon yok | `DEFAULT_MIN_LEGS=2`, `DEFAULT_MAX_LEGS=5`, `HARD_MAX_LEGS=6` |
| 5 | Toplam oran | Banko kupon toplam oranı **< 20**; varsayılan olarak 20+ oranlı ("loto") kupon üretilmez | `settings.BANKO_MAX_TOTAL_ODDS` |
| 6 | Yasak bacaklar | Beraberlik (MS 0/X, İY 0/X, 2Y 0 …) · **maç geneli KG / BTTS** (Var ve Yok), **2Y KG Var**, İY KG · **ilk gol** · **takım golü** (Ev/Dep gol, Ev/Dep Alt — Üst çizgileri 6c ile açık —, "iki yarıda gol atar/atamaz", `DEĞİL(Ev İki Yarıda Gol)`) · **İY/MS** · İY/2Y · **skor** · **çifte şans** (`DEĞİL(MS 0)` = 12, `DEĞİL(MS 1)`, `DEĞİL(MS 2)` dahil) · handikap · tek/çift |
| 6a | İzinli istisnalar (28 Kas ince ayar) | **2Y KG Yok** (2. Yarı KG Yok) — P ≥ 0,70 ve oran ≥ 1,20 ile. 28 Kasım denetiminde 13'te 10. **Takımın yarı kazanma pazarları** ("Ev/Dep En Az Bir (Herhangi Bir) Yarıyı Kazanır/Kazanamaz", "Her İki Yarıyı Kazanır") — takım golü sayılmaz. Kombine bacakta her parça ayrı denetlenir ("MS 1 & 2Y KG Yok" izinli, "MS 1 & KG Var" yasak). | `coupon_rules.hard_banned_reason`, `BANNED_FAMILIES`, `is_draw_leg` |
| 6c | İzinli ekleme (29 Kas, Ramazan onayı t285) | **Takım golü Üst çizgileri: Ev 0.5/1.5/2.5 Üst, Dep 0.5/1.5/2.5 Üst** banko ve hedef kuponlarda açık: her modda **P ≥ 0,70**, banko oranı ≥ 1,20, `data/calibration/pazar_politikasi.json` eşiği ve kapalı ligleri (Ev 1.5 Üst: G1; Dep 1.5 Üst: F1, G1, SC0). Ev/Dep 2.5 Üst ölçümde örnek az → mevcut kural (P ≥ 0,70). Takım golü **Alt**, "Gol Atar/Atamaz", "iki yarıda gol", İY takım golü ve kombine parça olarak takım golü **yasak kalır**; KG Yok yasak, KG Var yalnız banko dışı (6d). | `coupon_rules.team_over_allowed`, `TEAM_OVER_MIN_P`, `pazar_politikasi.policy_reason` |
| 6d | Banko dışı ekleme (29 Kas, Ramazan onayı t287u) | Maç geneli **KG Var** yalnız **hedef oranlı kupon ve tekli listede** P ≥ 0,60 ile açık (2025-07+ doğrulama P ≥ 0,60: 1469 maç, %61,8, −1,6 puan). **Banko'da yasak kalır** (P ≥ 0,70: 50 maç, %58, −14,2). KG Yok, "MS x & KG Var" gibi kombine parça, 2Y/İY KG Var yasak kalır. | `coupon_rules.mode_banned_reason`, `NONBANKO_ALLOWED` |
| 6b | İzinli ekleme (28 Kas, t179u) | **Toplam korner Alt/Üst** ("Korner 10.5 Alt" gibi) normal banko ailesidir: P ≥ 0,70, oran ≥ 1,20, maç başına tek bacak kuralları aynen geçerli. Yalnız ileri-yürüyen ölçümde P ≥ 0,70 diliminde gerçekleşmesi tahminden en çok 5 puan düşük olan çizgi/yön çiftleri girer (`data/calibration/korner_kalibrasyon.json` → `gecerli`; ölçüm `scripts/korner_olcum.py`). İlk yarı korneri ve kart yasak/beyaz liste dışı kalır. Nesine o korner seçimini sunmuyorsa ya da takım arşivle eşleşmiyorsa bacak çıkmaz. Kapatmak: `QF_KORNER_BANKO=0` ya da dosyada `etkin=false`. **29 Kas: Alt çizgileri banko'dan çıktı (§16).** | `coupon_rules._korner_banko_ok`, `markets/korner_banko.py`, `settings.KORNER_BANKO_ENABLED` |
| 7 | Rehabilitasyon | Kalibrasyon ya da "rehabilite" işareti yasak bir bacağı **açamaz** | `leg_decision` |
| 8 | Dürüst ret | Kurallara uyan banko kupon yoksa sonuç **boş** ve açık mesaj verilir: "kupon kurulamadı, kural gevşetilmedi". Yedek kademe, model türevi zorlaması ya da kuralsız "son çare" kupon **yok**. | `nesine_kupon.HONEST_NO_COUPON`, `kupon_kur.py` |
| 9 | Şeffaflık | Her kuponda bacaklar, toplam oran ve **toplam tutma olasılığı** (düzeltilmiş P'lerin çarpımı) yazılır | `honest_line`, `audit_markdown` |
| 10 | Yazı-tura yığılması (29 Kas post-mortem) | Aynı pazar ve aynı kickoff penceresinde (60 dk) **iki P < 0,50 bacak yok** | `coupon_rules.stacked_coinflip_reason` |
| 11 | Aynı maç çelişkisi | Aynı maçtan birlikte tutması imkânsız bacaklar (ör. MS 1 ile ÇŞ X2) **yok** | `coupon_rules.contradiction_reason`, `drop_conflicts` |
| 12 | Korner mesafesi ve adet | Toplam korner çizgisi model beklentisinden **en az 1,5** uzak; bir kuponda **en çok 2** korner bacağı | `coupon_rules.corner_distance_reason`, `MAX_CORNER_LEGS` |
| 13 | Maç × kupon | Banko'da **bir maç en çok tek kupona** girer (`BANKO_MAX_COUPONS_PER_MATCH = 1`) | `settings.BANKO_MAX_COUPONS_PER_MATCH`, `nesine_kupon --mac-limit` |
| 14 | Zayıf referans | Asya ve alt liglerde (HK, Endonezya, Tayvan, Kore, J2/J3 vb.) zayıf/ince referanslı bacak **banko değildir**; işaret: "zayıf ref, banko değil" | `coupon_rules.weak_ref_banko_reason` |
| 15 | Kaldırılan pazarlar (29 Kas, t277u) | **Çifte şans** (ÇŞ 1X/12/X2, İY ÇŞ, `DEĞİL(MS x)`), **0.5 Alt** ve **1.5 Alt** — maç toplamı, İY/2Y, Ev/Dep takım golü ve kombine parça ("MS 1 & 1.5 Alt") dahil — **hiçbir modda yok**: ana seçim, banko, hedef oranlı kupon, risk, tekli liste. `ai_cikti_dogrula` bunları görürse çıkış 1. | `pazar_politikasi.user_removed_reason`, `coupon_rules.hard_banned_reason` |
| 16 | Pazar politikası (29 Kas) | Son 2 sezon ileri-yürüyen ölçüm (`scripts/pazar_politikasi_olcum.py` → `data/calibration/pazar_politikasi.json`): her seçim için banko ve hedef-oran P eşiği ve kapalı ligler. Politika **yalnız sıkılaştırır**, yasak açamaz; ölçülmeyen seçimde mevcut kural. **3.5 Alt:** banko P ≥ 0,75, hedef P ≥ 0,70, yalnız arşivde ölçülen liglerde banko, P1/SP2/SC0'da kapalı. **Korner Alt (10.5–13.5):** banko'da yok (28–29 Kas canlı 27/57); 12.5/13.5 Alt yalnız hedef kuponda P ≥ 0,80. | `pazar_politikasi.policy_reason`, `nesine_kupon.candidates` |

**Fiyat tazeliği ve canlı oran (29 Kas, araç düzeltmesi — kural gevşetmez):** keskin referans fiyatı **3 saatten** eski
maç kupona girmez (`settings.MAX_PRICE_AGE_H`). Bu sınır yalnız kullanıcı açıkça isterse `--max-fiyat-yasi SAAT` (en çok 24)
ile genişler; o zaman çıktının başında "BAYAT REFERANS İZNİ" uyarısı ve her bacağın referans yaşı yazılır. Kupon oranı
**canlı Nesine oranıdır** (iki bülten okumasının düşüğü); sabah analizindeki oran yalnız iz olarak tutulur. Canlıda
olmayan seçim (kapanmış pazar, askıdaki sonuç, değişen handikap çizgisi) kupona girmez ve sayısı raporlanır.
Kodda: `nesine_kupon.candidates(max_price_age_h=)`, `apply_live_odds`, `live_odds_note`, `reference_age_line`.

Varsayılan olarak bacaklar doğrudan Nesine fiyatlıdır. Model türevi bacaklar yalnız `--model-bacak` ile, açık istek
üzerine eklenir; tek istisna 6b'deki doğrulanmış toplam korner Alt/Üst modelidir. Risk modu (`--mod risk`) yalnız kullanıcı açıkça isterse çalışır; o durumda tutma ihtimali dürüstçe yazılır.

Yüksek pozitif beklenen değer referans uyuşmazlığına işaret edebilir. Bankoda bu durumda
aynı seçim için kaynağı ve gözlem zamanı doğrulanmış doğrudan keskin referans aranır.

## Hedef oranlı kupon (optimizer; banko değil)

Kullanıcı "10 oran, 5 bacak" / "en fazla 5 bacak" gibi bir **hedef toplam oran + bacak sayısı** istediğinde
(`scripts/kupon_kur.py --hedef 10 --bacak 5` veya `--en-fazla-bacak 5`; `--mod risk` banko ile ulaşılamayan hedefte):

| # | Kural | Değer | Kodda |
|---|---|---|---|
| T1 | Sert bacak tabanı | Kalibre **P ≥ 0,60** (altına inilmez) | `TARGET_ODDS_HARD_MIN_P` |
| T2 | Tercih eşiği | Önce **P ≥ 0,65** ile kur; olmazsa sert tabana in | `TARGET_ODDS_PREFER_MIN_P` |
| T3 | Ulaşılamazsa | Kupon **yazılmaz**; daha düşük hedef veya daha geniş zaman penceresi öner | `plan_target_coupon` |
| T4 | Amaç | Hedefe (toplam oran ≥ hedef) **tam** (veya en fazla N) bacakla ulaşan kombinasyonlar arasında **birleşik tutma olasılığı (Π kalibre P) en yüksek** olan | `best_coupon` (Σ log P) |
| T5 | Aileler | Her maçta izinli **bütün** fiyatlı aileler yarışır (MS, yarı, Alt/Üst, toplam korner, 2Y KG Yok, …). Varsayılan Alt/Üst yok. Yasak aileler (KURALLAR banko §6) girmez | `keep_all`, `family_diversity` |
| T6 | Diğer kısıtlar | Maç başına tek bacak, yazı-tura yığılması yok, çelişen bacak yok, zayıf ref işaretli, banko değilse de KURALLAR yasakları geçerli | `would_violate` |
| T6a | KG Var (29 Kas, t287u) | Hedef oranlı kuponda ve tekli listede KG Var P ≥ 0,60 ile izinli (6d); diğer yasaklar `mode_banned_reason` ile havuzda uygulanır | `nesine_kupon.candidates` |

| T7 | Tekli liste | `kupon_kur.py --tekli --min-oran X --adet N`: maç başına oranı ≥ X olan izinli bütün pazar/kombinasyonlar arasından en yüksek kalibre P'li tek seçim (P ≥ 0,60), P'ye göre ilk N; yasaklar ve pazar politikası aynen | `scripts/tekli_liste.py` |

Kombinasyon P'si ("MS 1 & 1.5 Üst") ortak skor dağılımından hesaplanır, bileşenlerin çarpımı değildir ve hiçbir bileşenden yüksek olamaz.

29 Kas sabah: Ev İY 0.5 Alt (~%55) ve Iwaki Ev 1.5 Alt (~%53) yattı — bu yüzden %60 sert taban kondu.
**Banko kuponun P ≥ 0,70 kuralı değişmez.** Bankoda "0,65'e in" hâlâ kabul edilmez.

## Çıktı ve sonuç kuralları (her yapay zekâ, Gemini dahil)

1. **Ortak şema:** `mac_tahminleri.csv` ve `kuponlar.csv`, `scripts/ai_tahmin.py` sütunlarıyla yazılır (`MATCH_COLS`,
   `COUPON_COLS`). Kendi uydurduğun sütun düzeni yasak.
2. **Kendi sonucunu yazma yasak:** tahmin ve kupon dosyalarına `bacak_sonucu`, `kupon_sonucu`, `ana_sonuc`,
   `ms_skoru`, `iy_skoru` gibi sonuç/skor sütunları ya da KAZANDI/KAYBETTİ/TUTTU/YATTI hücreleri yazılmaz.
   Sonuçlar yalnız ortak hattan gelir: `scripts/sonuc_defteri.py` ve `scripts/gun_degerlendirme.py`. Kaynak
   önceliği Nesine → FotMob → web. Bilinmeyen sonuç **"belirsiz"** kalır; skor asla uydurulmaz.
3. **Doğrulama zorunlu:** her gün çıktıyı paylaşmadan önce şunu çalıştır:
   `python scripts/ai_cikti_dogrula.py --ai <klasörün> --tarih <YYYY-AA-GG>`
   Çıkış kodu 1 ise o çıktı kullanıcıya **önerilmez**.
4. **Klasör izolasyonu:** her yapay zekâ yalnız `tahminler/<kendi>tahmin/` klasörüne yazar. Başkasının çıktısını
   silmez ya da üzerine yazmaz. Arşiv silmek yasak; toplu silme yapan commit geri alınır.

## Para ve onay

- Kullanıcı (Ramazan) açıkça onaylamadan bahis oynanmaz.
- Para yatırılmaz ya da çekilmez, kupon bozdurulmaz.
- Oynanmadan önce oranlar yeniden kontrol edilir.
- API-Football günde en çok 60 istek.

## Değişiklik süreci

Bu kurallar yalnız Ramazan'ın açık talimatıyla değişir. Değişiklik şu üç yerde **birlikte** yapılır, yoksa
testler kırılır:

- bu dosya;
- `tests/test_ramazan_kurallari.py`;
- ilgili sabitler.

"Kuponu her koşulda kur", "kural gevşet", banko için "0,65'e in" gibi değişiklikler **kabul edilmez**. Banko P eşiği 0,70'in altına inmez. Hedef oranlı kuponun ayrı tabanı (P ≥ 0,60, tercih 0,65) 29 Kasım 2026'da Ramazan tarafından onaylanmıştır.
