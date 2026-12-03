# Kupon rehberi — tüm yapay zekâlar için tek yol

Bu belge **araçtan bağımsızdır**: Gemini, Google Antigravity, Claude, ChatGPT, Grok Bot ve başka bir ajan aynı adımları izler. Bağlayıcı kural kaynağı **[KURALLAR.md](KURALLAR.md)**'dir; burası onun uygulama rehberidir. Çelişki olursa KURALLAR.md geçerlidir.

**Tek komut** (oran yenileme, kadro kontrolü, araştırma notu, kupon, kural kilidi):

```bash
export QUANTFOOT_AI=<klasörün>    # geminitahmin | antigravitytahmin | claudetahmin | chatgbttahmin | grokbottahmin
python scripts/gunluk_kupon.py --tarih YYYY-AA-GG
```

| Çıkış | Anlamı | Ne yaparsın |
|---|---|---|
| **0** | Temiz kupon *veya* dürüst "kupon yok" (kural gevşetilmedi) | Kullanıcıya aşağıdaki çıktı formatıyla bildir |
| **1** | Kural ihlali (sert başarısızlık) | **Önerme, oynama, kuralları gevşetme** |
| **2** | Klasör veya beklenen dosya yok | Hattı eksik adım olmadan yeniden çalıştır |

`--kuru` yalnız komutları yazdırır, çalıştırmaz. Ayrıntılı ortak hat: [docs/ORTAK_SISTEM.md](docs/ORTAK_SISTEM.md). Sözleşme: [AGENTS.md](AGENTS.md).

---

## 0. Başlamadan önce (her ajan, her gün)

1. Kendi klasörünü bil. Başka bir yapay zekânın `tahminler/*tahmin/` klasörünü **açma**, arama, silme, üzerine yazma.
2. Kullanıcı açıkça onaylamadan **bahis oynama**, para yatırma/çekme, kupon bozdurma. Öneri ≠ bahis.
3. Tahmin ve kupon dosyalarına **kendi sonucunu yazma** (KAZANDI/KAYBETTİ, skor sütunları yok). Bilinmeyen sonuç "belirsiz"dir; uydurma.
4. API-Football günde en çok **60 istek** (yalnız maç öncesi). Testlerde ağı ve canlı kotayı kullanma.
5. "Kuponu her koşulda kur", "P'yi 0,65'e indir", "kuralı gevşet" **kabul edilmez**.

---

## 1. Günlük akış (adım adım)

`gunluk_kupon.py` aşağıdaki hattı `scripts/gunluk_tahmin.py` ile çalıştırır, sonda doğrulayıcıyı **tekrar** koşar ve ihlalde çıkış 1 verir.

### 1. Oranları tazele (`bulten`)

```bash
python scripts/nesine_global.py --date YYYY-AA-GG
```

- Keskin referans: Smarkets / Matchbook → Betfair (`BFE*`) / OddsMath. 2026/27 anlığında Pinnacle `PSH`/`PH` **yok**; `PPH` Paddy Power'dır, Pinnacle değildir.
- Global odds iş akışı her gün **05:00, 08:00, 13:00, 17:00 TSİ** (Europe/Istanbul) ve istek üzerine yenilenir.
- Referans **3 saatten** eskiyse analiz olur, kupon/bahis **kullanmaz** (`betting_ok` false).
- **Referans eskiyse önce tazele** (sessizce eski fiyat kullanma):
  1. `git pull --ff-only origin main` — global-odds iş akışının son çekimini al (05:00/08:00/13:00/17:00 TSİ; ör. 29 Kas'ta 08:17 TSİ verisi vardı ama sabah 05:42 dosyası yeniden üretilmemişti).
  2. Gerekirse elle hafif çekim: `gh workflow run global-odds.yml -f light=6` (yalnız önümüzdeki 6 saatin maçları, ~birkaç dk), bitince yine `git pull`.
  3. `python scripts/nesine_global.py --date YYYY-AA-GG` — günün dosyasını yeni referansla yeniden üret.
- Acil durumda kullanıcı **açıkça** isterse: `kupon_kur.py ... --max-fiyat-yasi 8` (veya `nesine_kupon.py --max-fiyat-yasi 8`, en çok 24). Varsayılan 3 saat değişmez; çıktı "BAYAT REFERANS İZNİ" uyarısı, referans yaşı özeti (en genç/en yaşlı) ve her bacakta "Ref. yaşı" sütunu yazar. Kullanıcıya bunu mutlaka söyle.
- Kupon oranları **canlı Nesine bülteninden** alınır (iki okumanın düşüğü; canlı oran sabahtan yüksek de olsa düşük de olsa esas). Canlıda olmayan seçimler (kapanmış pazar `MS=0`, oranı 1,00'e çekilmiş/askıdaki sonuç, değişmiş handikap çizgisi, bültenden kalkan maç) kupondan düşer; çıktıda "Canlı Nesine bülteni: … seçim eşleşti … düşürüldü" satırı yazar. Bülten okunamazsa büyük uyarı çıkar.
- Nesine oranından adil fiyat türetilmez.

### 2. Tahmin ve derin araştırma (`tahmin`, `derin`)

Ortak şema: `tahminler/<AI>/<gün>/mac_tahminleri.csv`. Başlamış maç satırı dondurulur. Derin adım ana tercihi takım geçmişiyle sınar; ekstrem gol taraması banko kupona **girmez**.

### 3. Oyuncu / kadro kontrolü (otomatik)

Maç öncesi sakatlık (API-Football, günde 1 istek) ve yakındaki adaylarda ilk 11, günlük ≤60 istek bütçesiyle **varsayılan açıktır**. `kadro_karar` bağlı tarafın 1. kalecisi yoksa bacağı **veto** eder, diğer ciddi eksikler **uyarı**dır. **Olasılık, oran ve eşik değişmez.** Veri yoksa bacak elenmez. Kapatmak: `QF_FREE_ABSENCES=0` / `QF_WEB_AF=0`.

### 4. Araştırma notu (`not`)

```bash
python scripts/mac_web_arastirma.py --tarih YYYY-AA-GG --not-uret
python scripts/mac_web_arastirma.py --tarih YYYY-AA-GG --not-oku --bos
# kalanlar (WebSearch ile bulduklarını yaz):
python scripts/mac_web_arastirma.py --tarih YYYY-AA-GG --not-yaz --mac KOD --json '{...}'
```

- `--not-uret` yalnız otomatik kabuk üretir. **Boş kabuk araştırılmış sayılmaz** (`bacak_kararlari` yok, yalnız otomatik dolduran).
- `--not-yaz` veto / uyarı / onay yazar. Not **P'yi yükseltmez**, eşiği gevşetmez; yalnız eleyebilir veya işaretler.
- Özet: `tahminler/<AI>/<gün>/arastirma_ozet.md`. Notu doldurduktan sonra kuponu yeniden kur:
  `python scripts/gunluk_kupon.py --tarih YYYY-AA-GG --yalniz kupon denetim dogrula`

### 5. Banko kupon (`kupon`)

```bash
python scripts/kupon_kur.py --hedef 2.5 --tarih YYYY-AA-GG --mod banko
```

Varsayılan hedef 2,5. Daha yüksek hedef kurulamıyorsa kuralları gevşetme; "kupon kurulamadı, kural gevşetilmedi" de. Risk modu veya model türevi bacak yalnız kullanıcı açıkça isterse.

Kullanıcı "10 oran, 5 bacak" (veya "en fazla 5 bacak") derse **hedef oranlı eniyileyici** kullanılır — banko kuralları gevşetilmez:

```bash
python scripts/kupon_kur.py --hedef 10 --bacak 5 --tarih YYYY-AA-GG --mod risk
python scripts/kupon_kur.py --hedef 10 --en-fazla-bacak 5 --tarih YYYY-AA-GG --mod risk
python scripts/nesine_kupon.py --hedef 10 --bacak 5 --tarih YYYY-AA-GG --mod risk
```

- Tam `--bacak N` veya `--en-fazla-bacak N`. Günün fiyatlı bütün izinli maçları taranır; hedefe ulaşan kombinasyonlar arasında **birleşik tutma olasılığı (kalibre P çarpımı) en yüksek** olan seçilir (knapsack / Σ log P).
- Banko modunda bacak tabanı **P ≥ 0,70** kalır.
- Banko dışı hedef oranlı kuponda sert taban **P ≥ 0,60**, tercih **P ≥ 0,65**. Önce 0,65 ile kurulur; olmazsa 0,60 denenir. Yine olmazsa kupon **yazılmaz**. Uyarı çıktının **önünde** durur; daha düşük hedef veya daha geniş zaman penceresi önerilir. 29 Kas sabah dersi: Ev İY 0.5 Alt (~%55) ve Iwaki Ev 1.5 Alt (~%53) yattı.
- Her maçta izinli **bütün** fiyatlı aileler yarışır (MS, takım golü değil yasaklar, yarı, korner, kart, İY/2Y, Alt/Üst, …). Varsayılan Alt/Üst yoktur. Raporda "pazar çeşitliliği" hangi ailelerin değerlendirildiği yazar.
- 4 / 5 / 6 bacak karşılaştırması ve her birinin toplam P'si rapora yazılır.
- Kodda eniyileyiciyi elle çağırırken: `plan_target_coupon(pools, hedef, min_bacak, max_bacak, exact=..., banko=..., best_fn=nesine_kupon.best_coupon)`. `best_fn` artık **anahtar sözcükle** (`max_legs=`, `min_legs=`) çağrılır; 29 Kas'ta konumsal sıra karışıp 20x hedef yanlışlıkla "ULAŞILAMADI" dönüyordu. Dönen kuponun bacak sayısı sınır dışındaysa `ValueError`.
- Not: risk modunun koruyucusu en çok **6 bacak** kabul eder (`kupon_modu` risk `max_legs=6`); 20x gibi hedefler ~1,3'lük bacaklarla 10+ bacak ister ve araçla kurulamaz — bu kural, hata değil. Kullanıcıya dürüst P ile daha düşük hedef öner.
- Maç başına tek bacak, çelişki yok, yazı-tura yığılması yok, yasak aileler dışarıda — KURALLAR.md olduğu gibi.

### 5b. Kaldırılan pazarlar, pazar politikası ve tekli liste (29 Kas)

- **Çifte şans, 0.5 Alt ve 1.5 Alt** (maç, İY/2Y, Ev/Dep, kombine parça dahil) hiçbir çıktıda yok; doğrulayıcı görürse çıkış 1.
- Pazar eşikleri ve kapalı ligler `data/calibration/pazar_politikasi.json` dosyasındadır (`scripts/pazar_politikasi_olcum.py`, son 2 sezon ileri-yürüyen). 3.5 Alt banko'da P ≥ 0,75 ve yalnız arşivde ölçülen liglerde; korner Alt çizgileri banko'da yok.
- Tekli liste (maç başına en yüksek P'li tek seçim):

```bash
python scripts/kupon_kur.py --tekli --min-oran 1.50 --adet 5 --tarih YYYY-AA-GG
```

- 29 Kas (Ramazan onayı): **Ev/Dep 0.5/1.5/2.5 Üst** kuponlara açık — her modda P ≥ 0,70, banko oranı ≥ 1,20, `pazar_politikasi.json` eşik/kapalı lig (Ev 1.5 Üst G1; Dep 1.5 Üst F1/G1/SC0). Takım golü Alt, Gol Atar/Atamaz, İY takım golü, kombine parça, KG Var/Yok ve diğer yasaklar aynen.

- 29 Kas (t287u): **KG Var** banko DIŞI (hedef oranlı kupon, tekli liste) P ≥ 0,60 ile açık; banko'da yasak. KG Yok, kombine parça olarak KG ve diğer yasaklar aynen.

### 6. Doğrulama (zorunlu, sert başarısızlık)

Hattın `denetim` ve `dogrula` adımları + `gunluk_kupon.py` son kilidi:

```bash
python scripts/ai_cikti_dogrula.py --ai $QUANTFOOT_AI --tarih YYYY-AA-GG
```

Çıkış 1 ise çıktı **önerilmez**. `gunluk_kupon.py` bu kilit başarısız olursa her zaman 1 döner. Kurala uyan kupon yoksa bu bir ihlal değildir (çıkış 0, dürüst ret).

---

## 2. Banko kuralları (KURALLAR.md özeti — gevşetilmez)

Ayrıntı ve yasak aile listesi için her zaman [KURALLAR.md](KURALLAR.md)'ye bak.

1. Düzeltilmiş **P ≥ 0,70** (0,65 kademesi yok).
2. Bacak başına Nesine oranı **en az 1,20**.
3. **Maç başına tek bacak**; bir maç en çok **tek kupona** girer.
4. **2–5 bacak** (gerekçeliyse en çok 6); tek maçlık banko yok.
5. Toplam oran **< 20**; 20+ ("loto") kupon yok.
6. **Yasak:** beraberlik; maç geneli KG/BTTS (Var ve Yok) ve 2Y KG Var, İY KG; ilk gol; takım golü (Ev/Dep gol, Alt-Üst, "iki yarıda gol atar/atamaz"); İY/MS; İY/2Y; skor; çifte şans; handikap; tek/çift. İY korneri ve kart bankoya girmez.
7. **İzinli istisnalar:** 2Y KG Yok (aynı P ve oran bandı). Takımın yarı kazanma pazarları takım golü sayılmaz. Toplam korner Alt/Üst banko ailesidir (kalibrasyonu geçen çizgi, çizgi modelden en az 1,5 uzak, kuponda en çok 2 korner bacağı). Kombine bacakta her parça ayrı denetlenir.
8. Kalibrasyon / "rehabilite" yasak bir bacağı **açamaz**.
9. Uyan kupon yoksa **dürüst ret**; yedek kademe veya son çare kupon yok.
10. Her kuponda bacaklar, toplam oran ve **toplam tutma olasılığı** (düzeltilmiş P çarpımı) yazılır.
11. Aynı pazar ve 60 dk kickoff penceresinde iki P < 0,50 bacak yok (yazı-tura yığılması).
12. Aynı maçtan çelişen bacaklar yok.
13. Asya ve alt liglerde (HK, IDN, TPE, KOR, J2/J3 …) zayıf referanslı bacak **banko değildir** ("zayıf ref, banko değil").

---

## 3. Yüksek oranlı pazarlar (bankoya girmez)

Kesin skor, İY skoru, İY/MS, 2Y KG Var ve benzeri **yalnız analiz**dir:

```bash
python scripts/yuksek_oran_pazarlar.py backtest
python scripts/yuksek_oran_pazarlar.py tahmin --lig E0 --ev A --dep B --oran 1 X 2
```

Bunları banko kupona **ekleme**. Kullanıcı açıkça sistem / ekstrem gol isterse ortak modüller (`system_builder`, `ekstrem_gol_analiz.py`) kullanılır; yine KURALLAR ve onay şartı durur.

---

## 4. Kullanıcıya çıktı formatı

Paylaşmadan önce doğrulayıcı çıkış 0 olmalı. Her kupon için şunları yaz (uydurma, skor, "kesin biter" yok):

- Maç, seçim, Nesine oranı, düzeltilmiş P, doğrudan/model, referans (ve yaşının 3 saat içinde olup olmadığı)
- Araştırma notu ve kadro kontrolü (veto zaten elenmiş olmalı; uyarı açık yazılır)
- **Toplam oran**, **toplam tutma olasılığı**, EV uyarısı, portföy yoğunlaşması
- "Bu bir öneridir; sen onaylamadan bahis oynanmaz."

Kupon kurulamadıysa: **"Kupon kurulamadı, kural gevşetilmedi."** ve kısa gerekçe (eşik, yasak aile, evrensel bacak yok, fiyat eski, …). Hedef oranlı eniyileyicide taban yüzünden hedefe ulaşılamazsa uyarı **çıktıdan önce** yazar; kupon dosyası oluşmaz. Boş kabuk notları "araştırıldı" diye sayma.

Dosyalar (yalnız kendi klasörün): `mac_tahminleri.csv`, `kuponlar.csv`, `kupon_denetim.md`, `arastirma_ozet.md`.

---

## 5. Sık düşülen hatalar

- Çıktıya KAZANDI/skor yazmak veya başka AI klasörünü okumak
- Boş araştırma kabuğunu "araştırıldı" saymak
- Eski global orandan kupon kurmak (> 3 saat)
- Yüksek oranlı / yasak aileyi "bu maç özel" diye bankoya almak
- Doğrulayıcıyı atlayıp paylaşmak
- API-Football kotasını testte veya canlı takipte yakmak
