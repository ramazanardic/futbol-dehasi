# data/arsiv — genişletilmiş maç arşivi (açık/izinli kaynaklar)

`data/matches.csv` (Elo/form özellikli) ve `data/international_results.csv` (milli maçlar) **olduğu gibi kalır**.

**Veri başlangıcı 2020-01-01'dir** (sistem şartnamesi Faz 2): bu klasör dahil izlenen maç dosyalarında 2020 öncesi tarihli
satır, başlangıç yılı 2020'den önce olan tarihsiz sezon satırı, takımı belli olmayan maç, şemadan (`quantfoot.data.sema`:
skor/İY/sonuç/şut/oran tutarlılığı) geçmeyen kayıt ve mükerrer maç tutulmaz. Kural
`quantfoot.data.veri_kesimi`'ndedir; `scripts/veri_kesimi.py --kontrol` ve `tests/test_veri_kesimi.py` denetler. Silinen
satırlar git geçmişindedir: kaynak commit ve sayımlar `data/veri_kesimi.json`'da.
Bu klasör onlara **ek** bir arşivdir: aynı maç (±1 gün, normalize takım adı, aynı skor) o iki dosyada varsa buraya **alınmaz**
(`ozet.json → tekrar_ayiklanan.dis_tekrar`). Model eğitimi bu dosyaları henüz kullanmaz; yalnız veri/araştırma amaçlıdır.

| Dosya | İçerik |
|---|---|
| `maclar.csv.gz` | tekrarsız maç satırları: `tarih,sezon,yarisma,tur,ev,dep,hg,ag,iy_ev,iy_dep,durum,ham_skor,kaynak` |
| `yarismalar.csv` | yarışma kataloğu (tür, ilk/son sezon, maç ve takım sayısı) |
| `takimlar.csv.gz` | takım kataloğu (normalize anahtar, yarışma sayısı, ilk/son tarih, maç) |
| `oyuncular.csv.gz` | oyuncu×yarışma×sezon özeti: gol, penaltı golü, kendi kalesine, sarı/kırmızı, maç, ilk 11 |
| `oyuncu_kunye.csv.gz` | oyuncu künyesi (doğum, boy, mevki; openfootball/players) |
| `gol_dakikalari.csv.gz` | 2020+ kulüp gol/asist/dakika olayları (`schochastics`, ODC-BY 1.0) |
| `espn_ligler.csv` | ESPN lig kimliği → ad/slug (ESPN core API) |
| `ozet.json` | sayımlar (maç, yarışma, takım, yıl, kaynak/tür dağılımı) |

Kurallar
* `tur`: `lig`, `kupa`, `kita_kulup`, `milli`, `hazirlik` (kulüp hazırlık).
* `hg/ag` **90 dakika** skorudur. Uzatma/penaltıya giden maçta kaynak yalnız son skoru veriyorsa `hg/ag` boş, `ham_skor` dolu, `durum` = `AET`/`PEN`.
* `iy_*` yoksa boş. İY, final skorunu aşıyorsa (kaynak hatası) atılır.
* `tarih` boş olabilir: Wikipedia sonuç matrisleri ve bazı eski turnuva dosyaları tarih vermez (yalnız `sezon`). Bu satırlar tarihli satırlarla (sezon+takım+skor) tekrar kontrolünden geçer.
* Kadın ligleri/turnuvaları alınmadı (ESPN `women/.w./nwsl/ncaa` süzgeci). Sezon adı yıl taşımayan ESPN yarışmalarında `sezon` = maç yılı.
* Kaynak önceliği (tekrarda kazanan): football-data > openfootball > footballcsv > jfjelstul/worldcup > martj42 > Wikipedia > ESPN.

## Maç önü araştırma kayıtları

- [14 Aralık 2026 kaynaklı araştırma ve kapsam denetimi](../../reports/daily/2026-12-14/README.md). Kısa, bağlantılı araştırma notları ayrı tutulur; üçüncü taraf veri setleri bu arşiv tablolarına aktarılmaz.

## Özetin güncelliği

- Özetin diskteki tablolarla aynı olduğunu, hiçbir dosyaya yazmadan `python scripts/arsiv_ozet.py --kontrol` ile kontrol et. Uyuşmazlık varsa alanları gösterir ve hata koduyla çıkar. CI'da da denetlenir.
- Yalnız özeti yeniden üretmek için `python scripts/arsiv_ozet.py --yaz` kullan. Ek kaynak birleştirme ve ilk arşiv oluşturma işlemleri özeti otomatik yeniler.
- `kaynak_ham_satir` ve `tekrar_ayiklanan` ilk derleme sırasında kayda alınan sayılardır; güncel tablo sayımı değildir. Güncel toplam ve kaynak dağılımı `mac` ve `kaynaga_gore_mac` alanlarından okunur. Yıl aralığı tarihli maçlarda tarihten, tarihsiz maçlarda sezon etiketinden gelir; maç tarihi tahmin edilmez. Yarışma ve takım sayıları maç tablosundandır; ayrı katalog dosyaları bu özet komutuyla değiştirilmez.

- 2020 ve sonrasında başlayan sezonlara ait kaynaklı maç tarihleri, aktarım kararları ve açık kalan kayıtlar: [tarih denetimi](denetim/2020-sonrasi/README.md).

## Kaynaklar ve lisans
| Kaynak | Ne alındı | Lisans / şart |
|---|---|---|
| openfootball (github.com/openfootball/*) | Avrupa/dünya ligleri, kupalar, Şampiyonlar Ligi, Libertadores, Euro, Copa América, Dünya Kupası, oyuncu künyeleri | CC0 / kamu malı |
| footballcsv (github.com/footballcsv/*) | İngiltere, Almanya, İspanya, Avusturya, MLS, Şampiyonlar Kupası geçmişi | CC0 |
| martj42/international_results | milli maç sonuçları, gol atanlar (oyuncu toplamları) | CC0 |
| football-data.co.uk | 1993/94–1999/00 arşiv CSV'leri (mevcut repo 2000+ ile birleşir) | ücretsiz araştırma verisi, robots.txt izinli; yalnız sonuç/İY satırları (bahis oranı alınmadı) |
| ESPN herkese açık scoreboard (site.api.espn.com) | 2003-01 → bugün, ~220 lig/kupa/kıta/milli turnuva; yalnız sonuç satırı (tarih, takımlar, skor, durum) | herkese açık API, kimlik doğrulamasız; ham JSON saklanmadı, yalnız olgusal sonuç |
| jfjelstul/worldcup | Dünya Kupası maçları ve oyuncu (gol/kart/maç) toplamları | **CC BY-SA 4.0** — atıf: Joshua C. Fjelstul, Ph.D., “The Fjelstul World Cup Database”, © 2023; türev veri de aynı lisansla paylaşılır |
| Wikipedia sezon sayfaları (`/wiki/` HTML, robots izinli, ~3 istek/sn) | ~63 ligin sonuç matrisi ve gol krallığı (1995–2025) | **CC BY-SA 4.0** — atıf: Wikipedia katkıcıları; `kaynak=wikipedia` satırları aynı lisansla |
| Football Charts (`Damir81/football-charts-results-goal-timing`, sabit commit `58fb2c95`, `fc/*`) | 88 erkek ligi (2023–2026) tarihli 90 dk ve İY skorları (`kaynak=football_charts`) | **CC BY 4.0** — atıf: Damir Devetak / Football Charts (football-charts.com), DOI `10.5281/zenodo.22295583` |
| schochastics/football-data (`games.parquet`, `goals_time/`, `goals_time2/`, sabit commit `6ba5e7e8`, `odc/*`) | 2020–2025 arası küresel üst lig/turnuva 90 dk skorları ve 2020+ kulüp golcü/asist/dakika olayları (`kaynak=schochastics`) | **ODC-BY 1.0** — atıf: David Schoch, `schochastics/football-data` (Open Data Commons Attribution License) |
| xgabora/Club-Football-Match-Data (`EloRatings.csv`, sabit commit `25882a58`) | 2020–2026 maç öncesi Club Elo tamamlaması (`matches.csv` `HomeElo`/`AwayElo`) | **MIT** — `xgabora/Club-Football-Match-Data-2000-2025` |

Not: CC BY-SA kaynaklar (jfjelstul, Wikipedia) yalnız `kaynak` sütunuyla işaretli satırlardadır; bu satırları yeniden dağıtırken atıf ve aynı lisans gerekir.

## Alınmayanlar
* **footballsquads / cache.footballsquads** — lisansı belirsiz: alınmadı. Takım kadro verisi eksik.
* Sofascore, FotMob, FBref/Opta, WhoScored, Understat, FootyStats, Flashscore, Transfermarkt — koruma, ücret ya da kullanım şartı nedeniyle girilmedi. Bu yüzden kulüp ligleri için **maç bazlı oyuncu istatistiği (şut, pas, dakika, xG)** yok.
* API-Football geçmiş verisi: ücretsiz plan (60/gün) arşiv için yetersiz, kullanılmadı.
* Oyuncu düzeyi yalnız: Dünya Kupası (maç/gol/kart), milli maç gol atanlar, Wikipedia gol krallığı (ilk 10), openfootball künyeleri.
* Vaastav FPL arşivi (lisans NOASSERTION) alınmadı.
* Wikipedia: 70 hedef ligin 67'sinden sonuç matrisi alındı; ABD (MLS), Avustralya (A-League), Fas (Botola) sayfalarında ayrıştırılabilir 'Home \ Away' matrisi yok (grup/oynatma formatı). Latin Amerika ligleri (Apertura/Clausura) ve Afrika ligleri yalnız kısmen (2–18 sezon). Matris yalnız skor verir (tarih, İY yok).
* Wikipedia matrisi satırları başka kaynaktaki aynı maçla takım adı farkı yüzünden çakışabilir; tarihsiz oldukları için en iyi çaba (sezon+takım+skor) ayıklaması yapılır, kalıntı yinelenme olasıdır.
* Maç tarihi/saati olmayan eski turnuvalar ve Wikipedia matrisleri `tarih` boş kalır.

## matches.csv ESPN doldurma rutini (29 Kas 2026)

`data/matches.csv` football-data.co.uk gecikince (hafta sonu lag) ESPN skorlarıyla tamamlanır:

```
python scripts/arsiv_guncelle.py                 # indirilmiş sezon CSV + mevcut ESPN arşivi
python scripts/arsiv_guncelle.py --espn-gun 14   # son 14 gün site.api.espn.com/soccer/all (günde 1 istek) + doldur
python scripts/arsiv_guncelle.py --dry-run       # say, matches.csv yazma
```

Yalnız football-data 38 liginden ESPN slug'ı olanlar doldurulur (`ESPN_FILL`). Takım adı eşleşmezse satır **yazılmaz** (uydurma yok). Oran / İY / şut boş kalır, `Source=espn`. Aynı maç sonra football-data'da çıkarsa ESPN satırı silinip oranlı satır yazılır. ESPN'de olmayan arşiv ligleri (İrlanda, İsviçre, Finlandiya, Polonya, Romanya, İskoçya 3–4. lig) bu ruble doldurulamaz.

Günlük tazeleme önbelleği `data/arsiv/espn_son_gunler.jsonl.gz` git'e girmez.

## Asya alt ligleri (HK / IDN / KOR / TPE / J2) — modele eklenmedi

KURALLAR.md zaten bu ligleri zayıf referans ("zayıf ref, banko değil") sayar. Modele (`data/matches.csv`, 38 lig) **eklenmedi**; walk-forward ölçülmedi çünkü temiz, tarihli, otomatik ve yeniden dağıtılabilir bir kaynak yok:

| Lig | Bakılan kaynak | Neden eklenmedi |
|---|---|---|
| J2 (Japonya 2.) | ESPN `espn_ligler.csv` (220 lig) yalnız `jpn.1` (J1, zaten `JAP`) | J2 listede yok; football-data new-leagues yalnız J1 (`JPN`→`JAP`) |
| K League (KOR) | Wikipedia `wiki/guney_kore` arşivde 629 maç | **Tarihsiz** matris (walk-forward / tarih eşlemesi yapılamaz). ESPN'de `kor.1` yok |
| Hong Kong (HK) | ESPN `hon.1` Honduras'tır, HK değildir. FootyStats giriş ister. MatchDaySync "11 Ekim yedeği, güncel bağlı değil" | Temiz ücretsiz otomatik kaynak yok |
| Endonezya (IDN) | ESPN kodu `idn.1`. `ind.1` Hindistan ligidir. | [Ek arşiv](eksik_ligler_son_2_sezon.csv.gz) 8 Ağustos 2025 ile 23 Mayıs 2026 arasındaki 306 lig maçını içerir. İlk Motor bu dosyayı okur. Eski indirme betiği kaldırıldı. Bu dosya 2026/27 verisi sağlamaz. |
| Tayvan (TPE) | ESPN 220 ligde yok; FootyStats giriş ister | Temiz ücretsiz otomatik kaynak yok |

TheSportsDB ve benzeri kısmi CSV'ler doğrulanmamış / eksik kalite; FBref / Sofascore / Transfermarkt zaten yasak.

**Toplama tavanı (Ramazan, 29 Kas 2026):** bu ligler için veri toplanacaksa **yalnız son 2 sezon** alınır (takvim ligi: 2025 ve 2026; sezonluk lig: 2025/26 ve 2026/27; daha eski yasak). Toplama, `matches.csv` 38 lig eğitim setine otomatik ekleme demek değildir. Modele alınma ancak temiz tarihli kaynak **ve** walk-forward (log-loss, banko dilimi) sonrası olur.

Kaynak tarihli, lisanslı ve tekrar üretilebilir olursa önce walk-forward ölçülür, sonra karar verilir.

## Yeniden kurma
Ham veri repoya girmez. Ham klasör düzeni `scripts/arsiv_kur.py` başlığında. Adımlar:
```
python scripts/arsiv_espn_ligler.py                       # espn_ligler.csv
python scripts/arsiv_espn_tara.py --bas 2003-01-01 --bit <bugün> --cikti <ham>/espn
python scripts/arsiv_wiki_tara.py --bas 1995 --bit 2025 --cikti <ham>/wiki
python scripts/arsiv_kur.py --ham <ham> --cikti data/arsiv
```
Tek dosya sınırı 50 MB; en büyük dosya `maclar.csv.gz` (~8–10 MB).

## Ek kaynaklar (28 Kas 2026, `scripts/arsiv_ek_kaynak.py`)
Yalnız ekleme (eski satırlar bayt bayt aynı); matches.csv'de olan maçlar `arsiv_kur` kuralıyla ayıklanır.
| Kaynak | Ne alındı | Lisans / şart |
|---|---|---|
| ESPN lig scoreboard (`scripts/espn_lig_tara.py`, `/soccer/<slug>/scoreboard`) | por.1, rus.1 2026/27 (yalnız skor) | herkese açık API; yalnız olgusal sonuç |
| OpenLigaDB (`api.openligadb.de/getmatchdata/bl3/<yıl>`) | 3. Liga 2023/24–2026/27, **yalnız tam skor** (İY'de 0:0 yer tutucuları olduğu için İY alınmadı) | ODbL — "Daten: OpenLigaDB" |
| Wikipedia (`/wiki/` HTML) | 2023/24–2026/27: 3. Liga, Avusturya 2. Lig, Çekya, İsviçre Challenge, Sırbistan, Slovakya, Slovenya, TFF 1. Lig (tarihsiz) | CC BY-SA 4.0 |

### Kapsamı sayısal olarak kontrol et

`python scripts/arsiv_kapsam_denetimi.py --baslangic 2020-01-01` ham satır, tarihsiz kayıt,
çelişkili 90 dakika skoru ve doğrulanabilir ilk yarı kapsamını ayrı raporlar. Dosyaları değiştirmez.
Eksik ilk yarı skoru 0-0 sayılmaz; 90 dakika modeliyle ilk yarı modelinin örneklem büyüklüğü farklıdır.

## 2020+ ve 2025/26–2026/27 tamamlama ekleri (`arsiv_2020_tamamla.py`, `arsiv_derin_tamamla.py`, `arsiv_2526_2627_tamamla.py`)

| Dosya | İçerik | Kaynak & Lisans / Atıf |
|---|---|---|
| `data/xg/fd_xg_maclar.csv.gz` | 2026/27 18 Avrupa ligi gerçek `HxG/AxG` değerleri (Understat yedek katmanı) | football-data.co.uk (`www.football-data.co.uk`) |
| `data/arsiv/keskin_borsa_2527.csv.gz` | 2025/26–2026/27 Betfair Exchange açılış/kapanış keskin borsa oranları (`BFE*`, `BFEC*`) ve hakem | football-data.co.uk (`www.football-data.co.uk`) |
| `data/arsiv/gol_dakikalari.csv.gz` | 2020–2026 kulüp gol dakikaları, golcü, asist ve yarı bayrağı | ODC-BY 1.0 `schochastics/football-data`; ODbL OpenLigaDB (`Daten: OpenLigaDB`); ESPN `/summary` (olgusal olaylar) |
| `data/arsiv/oyuncu_mac_2527.csv.gz` | 2025/26–2026/27 oyuncu maç istatistikleri (gol, asist, şut, faul, kart, kurtarış) | ESPN `/summary` herkese açık uç nokta (olgusal istatistik) |
| `data/arsiv/kadro/oyuncu_mac_<sezon>.csv.gz`, `dizilim.csv.gz`, `ozet.json` | 2019/20–2025/26, 31 erkek ligi, 67.975 maç: maç kadrosu (ilk 11 / yedek, mevki, giriş-çıkış), oyuncu gol, asist, şut, isabetli şut, faul, kart, kurtarış; takım dizilişi. `espn_kadro_gecmisi.py` ve `kadro-gecmisi` iş akışı (Aralık 2026 sadeleştirmesinde kaldırıldı; kod git geçmişinde) | ESPN `/scoreboard` + `/summary` herkese açık uç noktaları (kimlik doğrulamasız, olgusal istatistik; ham JSON saklanmadı). xG içermez. |
| `data/matches.csv` & `data/arsiv/maclar.csv.gz` | 2020+ temizlik/İY/Form/Elo/istatistik ekleri (kadın futbolu kesin dışlanır) | CC BY 4.0 Football Charts, ODC-BY `schochastics`, CC0 `martj42` & `openfootball`, MIT `xgabora` (`EloRatings.csv`), OpenLigaDB, ESPN |

## Kadro geçmişi ve xG boşluğu (17 Ara 2026)

* `data/arsiv/kadro/` ESPN maç özetlerinden çekildi; kadın maçları `quantfoot.data.fixture_scope` ile elendi.
* ESPN kutu istatistiğinde xG yok. 2019/20–Eylül 2025 xG `data/xg/understat_maclar.csv.gz` (6 lig), 2026/27 `data/xg/fd_xg_maclar.csv.gz`. 2025/26'nın kalanı için izinli ücretsiz xG kaynağı bulunamadı.
* FBref, Sofascore, Transfermarkt ve Understat'a bu ortamdan erişim durduruldu; ayna, önbellek ya da arşiv yoluyla da alınmadı.
* Ölçüm: `scripts/kadro_gecmisi_testi.py` → `reports/research/kadro_gecmisi.md`.
