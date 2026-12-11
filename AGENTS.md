# Futbol Dehası (QuantFoot Pro)

Büro/bahisçi ve kupon kurallarından tamamen bağımsız, saf olasılık odaklı futbol karşılaşması tahmin motoru.

Temel mimari:
- Hibrit Gol + xG zaman sönümlemeli Dixon-Coles (`src/quantfoot/models/xg_dixon_coles.py`)
- Karlis-Ntzoufras çapraz şişirmeli Bivariate Poisson (`src/quantfoot/models/bivariate_poisson.py`)
- Constantinou-Fenton Ev/Deplasman Pi-Ratings (`src/quantfoot/models/pi_ratings.py`)
- Şut geometrisi xG + ilk 11/eksik-yorgunluk katmanı (`src/quantfoot/data/shot_xg_lineup.py`)
- Power devig + Logaritmik Görüş Havuzu füzyonu, Sıcaklık/Beta kalibrasyonu ve entropi güven profili (`src/quantfoot/models/probability_fusion.py`)
- Kronolojik walk-forward kıyaslama (`src/quantfoot/evaluation/walk_forward.py`), canlı global fikstürler (`src/quantfoot/data/live_fixtures.py`) ve 100+ lig Open-Matchday adaptörü (`src/quantfoot/data/open_matchday.py`)

Ayrıntılı belgeler: [docs/REHBER.md](docs/REHBER.md) · [docs/MIMARI_VE_MODELLER.md](docs/MIMARI_VE_MODELLER.md).

Bu dosya araçtan bağımsızdır: Claude, Codex, Gemini, Cursor, Copilot ya da elle çalışan bir kişi aynı adımları izler
(`CLAUDE.md` ve `GEMINI.md` yalnızca buraya yönlendirir). Bir adım aracında yoksa atla ve raporda "eksik" yaz.

## "Bugün oynanacak tüm maçları araştır" (ve benzeri istekler)

"Bugünün maçlarını en detaylı şekilde araştır", "yarının maçlarını tara", "günün bültenini çıkar" gibi bir istek
gelince sırayla şunu yap. Tarih belirtilmişse her komuta `--tarih YYYY-MM-DD` ekle (TSİ günü).

0. Kurulum (bir kez): `pip install -c requirements-lock.txt -e .`
1. `python scripts/gunun_maclari.py --plan` → çekilmesi gereken Transfermarkt sakat/cezalı sayfaları (dosya adı + URL).
   Liste boşsa 3. adıma geç.
2. Bu sayfaları aracının kendi sayfa çekme özelliğiyle çek (ör. Firecrawl bağlayıcısı: `firecrawl_scrape`,
   `formats: ["rawHtml"]`, `proxy: "auto"`, `maxAge: 21600000`) ve bir geçici klasöre `<dosya adı>.json` (ham HTML ise
   `.html`) olarak kaydet. Aracın sayfayı alamıyorsa atla; engeli aşmaya çalışma.
3. `python scripts/gunun_maclari.py --html-dir <klasör>` → tek komut, her şeyi sırayla çalıştırır:
   fiyatların güncellenmesi (`git pull`; fiyatları GitHub Actions çeker), günün maç listesi, sakatların içe aktarılması
   ve her maça bağlanması (Transfermarkt + Premier Lig için ücretsiz FPL), Kapanış Motoru (tam maç pazarları),
   Yarı Motoru (İY, İY/MS), Nesine değer listesi ve maç başına tercih, oran kayması, korner/kart (Model tahmini),
   kadro haberleri. Bir adım düşerse diğerleri sürer. Rapor: `tahminler/gunluk/<tarih>/rapor.md` (+ `rapor.json`).
   2. adım yapılamadıysa `--html-dir` olmadan çalıştır: `FIRECRAWL_API_KEY` varsa sakatlar o an Firecrawl API'sinden
   çekilir; anahtar ya da kredi yoksa rapor uyarır ve repodaki son sakat dosyaları kullanılır.
   İçe aktarmadan sonra `--plan` eksik oyuncusu olan kulüplerin kadro sayfalarını da listeler (oyuncu önemi:
   GK1/golcü/CORE); onları aynı klasöre çekip 3. adımı tekrarla.
4. Raporun "Eksik kalanlar" bölümünü kapat:
   - "Sakat/cezalı verisi bulunamayan takımlar" için web'de güncel takım haberlerini ara; her sakat/cezalıyı kaynak ve
     zamanla yaz, bulunamayanı "bilinmiyor" bırak, asla uydurma.
   - Nesine bülteni okunamadıysa (Türkiye dışından kapalı olabilir) ve aracın
     `https://bulten.nesine.com/api/bulten/getprebultenfull` JSON'unu alabiliyorsa bir dosyaya kaydet ve 3. adımı
     `--bulten <dosya>` ile tekrarla. Alınamıyorsa tercih verme; maçları yalnız olasılıklarla göster.
5. Kullanıcıya sade Türkçe özet ver: önce eksik kalanlar (bir satır), sonra değerli seçimler, sonra maç maç kısa
   özet (aşağıdaki "Maç tahmini ve tercih yanıtları" kuralları geçerli). Raporun tamamını kopyalama.
6. `data/sakatlar` değiştiyse commit et (rapor `tahminler/` altında, git'e girmez).

Ek seçenekler: `--tam-dosya N` (API_FOOTBALL_KEY varsa ilk N maç için hava, hakem, form, karşılaşma geçmişi içeren tam
maç dosyası), `--en-fazla N`, `--atla <adım ...>`, `--oran-tazele SAAT` (fiyatları yerelde çek; Türkiye'den kaynaklar
kapalı olabilir). Kısayol: `make gunun-maclari ARGS="--html-dir /tmp/sakat"`.

## Tek maç incelemesi istendiğinde: tüm sakat ve cezalılar

Kullanıcı tek maç incelemesi/tahmini istediğinde analizden ÖNCE sakat ve cezalı listesi tazelenir (GitHub'daki
otomatik `sakatlar` işi 11 Aralık'tan beri kapalı, yalnız elle çalıştırılır; bu adım ona güvenmez):

1. `python scripts/sakat_cek.py --plan` → bugün gereken Transfermarkt sayfaları (dosya adı + URL). Son 8 saatte çekilmiş ligler listede yoktur.
2. Her URL'yi yukarıdaki 2. adımdaki gibi çek ve bir geçici klasöre `<dosya adı>.json` olarak kaydet.
3. `python scripts/sakat_cek.py --html-dir <klasör>` → `data/sakatlar/<lig>.json`. Ardından `--plan`'ı tekrar çalıştır: kadro sayfaları (oyuncu önemi: GK1/golcü/CORE) lig dosyalarından sonra belirlenir; onları da çekip aynı komutla içe aktar.
4. Bu ligler dışındaki takımlar (ör. Avrupa kupalarında başka liglerden rakipler) için web'de güncel takım haberlerini ara; her sakat/cezalıyı kaynak ve zamanla yaz, bulunamayanı "bilinmiyor" bırak, asla uydurma.
5. Analizde her maç için iki takımın eksiklerini (önemiyle) göster; `data/sakatlar` değişikliklerini commit et.

## Maç tahmini ve tercih yanıtları

Bu kurallar, depoya göre verilen tüm futbol analizi ve tercih yanıtlarının varsayılanıdır. Motorun saf olasılık hesabını değil, seçeneklerin filtrelenmesini ve sunulmasını düzenler.

- Her zaman sade, anlaşılır Türkçe kullan. Her tercih için maçı, pazarı, seçimi, gerçek bülten oranını ve kontrol zamanını, model olasılığını ve varsa piyasa desteğini ayrı göster.
- Önerilen her seçimin yayımlanmış ondalık oranı **en az 1,30** olmalı; bu eşik her tek seçenek için geçerlidir, kuponun toplam oranı için değil. Oran bulunamazsa veya doğrulanamazsa önerme; modelin adil oranını bülten oranı yerine kullanma.
- **Çifte Şans (1X, X2, 12)** hiçbir yarı veya tam maçta önerilmez. Takvim taramasında veri eksikliği, başlayan/ertelenen maçlar ve gerçekten modellenen maçlar ayrı gösterilir.
- Kombine, kart, korner ve benzeri pazarlarda aynı seçim ve çizgi için doğrulanabilen çoklu büro verisi yoksa açıkça **Model tahmini** yaz. Bu etiketli olasılıklar piyasa onaylı tercih değildir.
- **Resmî kasa onayı** yalnızca Ana Motor'un mevcut değer şartlarını ve piyasa doğrulamasını karşılayan, güncel fiyatı teyit edilmiş seçeneklerde verilir. Salt yüksek model olasılığı veya 1,30 eşiğinin aşılması yeterli değildir. Koşulu geçen yoksa **Pas** de. Hiçbir tahmini garanti olarak sunma.
- Kombine seçimin olasılığını, bağımlı olayları ayrı olasılıkları çarparak değil, doğrulanmış ortak dağılımdan hesapla. Yetersiz girdi veya olmayan pazar için sayı uydurma.

### Varsayılan tercih pazarları

| Grup | Pazarlar |
| --- | --- |
| Taraf | Maç Sonucu (MS), İlk Yarı (İY) ve İkinci Yarı (2Y): her birinde 1, X, 2. |
| Maç golü | 2,5 Alt/Üst; 3,5 Üst; 4,5 Üst. |
| Yarı golü | İY 1,5 Alt/Üst ve 2Y 1,5 Alt/Üst. |
| Karşılıklı gol ve takım golü | KG Var/Yok; ev sahibi 1,5 gol üstü; deplasman 1,5 gol üstü. |
| Kart ve korner | Toplam kart Alt/Üst ve takım kartı; toplam korner Alt/Üst ve takım korneri. Takım ve çizgi açık yazılır. |
| MS + maç golü | MS 1, X veya 2 + 1,5 Üst; MS 1, X veya 2 + 2,5 / 3,5 / 4,5 Alt veya Üst. |
| Maç golü + KG | Maç toplam gol Üst + KG Var/Yok veya maç toplam gol Alt + KG Var/Yok. Gol çizgisi açık yazılır. |

Açıkça sorulan başka bir pazar ayrıca analiz edilebilir (ör. İY/MS 1/2 veya 2/1); bu, asgari oranı, Çifte Şans yasağını veya kasa onayı şartlarını kaldırmaz.
