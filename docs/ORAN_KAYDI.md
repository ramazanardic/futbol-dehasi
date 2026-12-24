# Yerel Nesine oran kaydı (kendi bilgisayarında)

> **Not (Aralık 2026):** Bilgisayardaki "Nesine oran kaydi" zamanlanmış görevi kapatıldı; `data/nesine_kayit/`
> artık büyümüyor. Script ve `scripts/ev_toplama.py` duruyor, gerekirse aşağıdaki komutlarla elle çalıştırılabilir.
> Maç sonuçları bu göreve bağlı değil: ESPN'de bulunmayan maçın sonucunu saatlik `ileri-kayit` işi Nesine'nin sonuç
> akışından kendisi okur.

`scripts/oran_kaydi.py`, Nesine bülteninin MS, 2,5 Alt/Üst, İY ve İY/MS oranlarını birkaç dakikada bir okur ve yalnız
**değişen** oranları yazar. GitHub işleri saatte bir çalışır ve gecikebilir; Nesine oranı gün içinde değişir. Bu
kayıt hangi saatte hangi oranın alınabildiğini gösterir (CLV ve "erken mi geç mi oynamalı" sorusu için).

## Kayıt nereye, hangi biçimde

- Klasör: `tahminler/oran_kaydi/<YYYY-AA>/fiyatlar.jsonl` (git'e girmez, yalnız bilgisayarında kalır).
- Biçim `data/ileri_kayit` defteriyle aynı: `id, kayit_utc, fetched_utc, kaynak, kickoff_utc, x12, ou25`
  (+ `nesine_kod, home, away, lig, oranlar, eslesme`, Nesine satırlarında `iy`, `iyms`). `x12` = [MS 1, MS X, MS 2],
  `ou25` = [2,5 Üst, 2,5 Alt], `iy` = [İY 1, İY X, İY 2], `iyms` = 1/1, 1/0, 1/2, 0/1, 0/0, 0/2, 2/1, 2/0, 2/2
  (0 = beraberlik).
- Maç ileri kayıt defterinde varsa aynı `id` kullanılır (`eslesme: ileri_kayit`), böylece Nesine oranı ile keskin
  fiyat ve maç sonucu birleştirilebilir. Bunun için `--git-pull` ile depoyu güncel tut.
- `--keskin` ile depodaki `references.json`'un (GitHub işi tazeler) eşleşen fiyatları da değiştikçe yazılır.

## Kurulum (bir kez)

1. Python 3.12 ve Git kurulu olsun (Windows: python.org ve git-scm.com; kurarken "Add Python to PATH" işaretli).
2. Depoyu indir ve paketleri kur:

   ```bash
   git clone https://github.com/ramazanardic/futbol-dehasi.git
   cd futbol-dehasi
   pip install -c requirements-lock.txt -e .
   ```

3. Dene: `python scripts/oran_kaydi.py` → "Nesine N maç, değişen N satır yazıldı" görmelisin.

## GitHub'a gönderme (`--git-push`)

`--git-push` ile her tur değişen Nesine oranları ayrıca depodaki `data/nesine_kayit/` klasörüne yazılır, yalnız bu
klasör ile `data/ev_toplama/` commit edilir ve `main`'e gönderilir. Haftalık karne Nesine kapanışını buradan ölçer; ileri kayıt
Nesine'ye ulaşamazsa son 20 dakikadaki kaydı kullanır. Bilgisayardaki başka değişiklikler commit'e girmez;
elle yapılmış, gönderilmemiş başka bir commit varsa hiçbir şey gönderilmez ve günlüğe yazılır.

- Biçim: gün başına bir dosya, `data/nesine_kayit/<YYYY-AA>/<YYYY-AA-GG>.jsonl` (gün TSİ). Satır kısa:
  `t` (kayıt anı), `kod` (Nesine kodu), `id`, `ko` (başlama), `x12`, `ou25`, `iy`, `iyms`; maç adı ve lig günde bir
  kez yazılır. Yalnız oranı değişen maç yazılır.
- **Ham kayıt kapsamı — tüm pazarlar:** `data/nesine_kayit/` bültende maçın açık olan bütün pazarlarını (maç skoru, İY skoru, KG var/yok ve yarı KG'leri,
  toplam gol aralığı, 1,5 / 3,5 / 4,5 Alt/Üst, yarı Alt/Üst, korner, kart, handikap, çifte şans...) satırın `p`
  alanına ham yazılır: anahtar Nesine pazar kimliği (çizgili pazarda `kimlik|çizgi`, ör. `216|9.5` = 9,5 korner),
  değer sonuç sırasıyla oranlar. Yalnız değişen pazarlar yazılır, kapanan pazar `null` olur. Adlar
  `src/quantfoot/data/nesine_pazarlar.json`'dan (Nesine sitesinin kendi pazar tanım tablosu) okunur:
  `nesine_kayit.adlandir(p)` → `{"Toplam Gol Aralığı: 0-1 Gol": 3.1, "Maç Skoru: 2-1": 9.5, ...}`. Hangi pazarların
  geldiği Nesine bültenine bağlıdır; bültende olmayan pazar kaydedilemez. Yalnız ana pazarların ham kaydı için `--ana-pazar`.
- **Tabloda olmayan pazarlar:** oyuncu pazarları (gol atacak oyuncu gibi, sonuç adları maça göre değişir) ve
  tabloya sonradan giren pazarlar `CCAll.min.js`'te yok. Bunların adını bültenin kendisi taşır (pazar adı `MN`,
  sonuç adı `ON`); kayıt bunları satırın `ad` alanına yazar (maç bir gün dosyasında ilk geçtiğinde tamamı, sonra
  yalnız değişen) ve öğrendiği pazar adlarını `data/nesine_kayit/pazar_adlari.json`'a ekler.
  `nesine_kayit.adlandir(p, ad)` bunları kullanır; adı hiçbir yerden bulunamayan pazar `"Pazar <kimlik>: <N>"`
  olarak kalır ve `durum.json`'daki `adsiz_pazarlar` listesinde, kayıt günlüğünde görünür. Yeni bir pazar çıkınca
  ayrıca bir şey yapmak gerekmez.
- Biten gün `.jsonl.gz` olarak sıkıştırılır; `durum.json` son turun saatini ve 12 saat içindeki maçları tutar.
- Boyut (sentetik ölçüm, gerçek veriyle ilk gün kontrol edilmeli): tüm pazarlarla 600 maç, maç başına 39 pazar ve
  günde 6 yeniden fiyatlamada o günün dosyası ~2,8 MB, sıkıştırılmış gün ~0,8 MB; yılda tahminen 300–600 MB.
  Yalnız ana pazarlarla (`--ana-pazar`) yılda 40–150 MB. Bugünün dosya boyutu `durum.json`'da (`bugun_kb`).
  Depo 1 GB'a yaklaşırsa tüm pazar ayrıntısı ayrı bir dala taşınmalı.
- Commit mesajı `data(nesine-kayit): ... [skip ci]`; testler bu gönderimlerde çalışmaz (`ci-tests` bu klasörü
  yok sayar).
- Gönderim çakışırsa (GitHub işleri aynı anda commit attıysa) `pull --rebase` ile en yeni `main`'in üstüne alınır ve
  3 kez denenir. Başarısız olursa günlüğe yazılır, döngü durmaz; bir sonraki tur birikmiş değişiklikleri gönderir.
- Bilgisayardaki klasör `main` dalında olmalı; başka daldaysa gönderilmez ("gönderilmedi" yazar).
- Git kimliği tanımlı değilse commit `oran-kaydi` adıyla atılır.

### GitHub girişi (Windows, bir kez)

Git for Windows, Git Credential Manager ile gelir. İlk gönderimde tarayıcıda GitHub girişi ister; sonra hatırlar.
Arka plan görevi pencere açamadığı için ilk gönderimi önde yap (arka plan betiği bunu kendisi yapar):

```bash
python scripts/oran_kaydi.py --git-pull --git-push --keskin
```

Çıktıda `git: gönderildi` görmelisin. Arka planda giriş istenirse beklemez (`GIT_TERMINAL_PROMPT=0`), günlüğe hata
yazar; o zaman yukarıdaki komutu bir kez önde çalıştır.

## Çalıştırma

### Arka planda, pencere açmadan (Windows, önerilen)

Depo klasöründe PowerShell'de tek komut:

```powershell
powershell -ExecutionPolicy Bypass -File scripts\oran_kaydi_arkaplan.ps1
```

Bu komut önce bir turu önde çalıştırır (GitHub girişi gerekirse o an ister), sonra oturum açılınca gizli başlayan
"Nesine oran kaydi" zamanlanmış görevini kurar ya da günceller ve başlatır. Görev `pythonw` ile çalışır, pencere
açmaz; 10 dakikada bir tur atar, kapanmadan önce 5 dakikada bir yeniden başlar, tek kopya çalışır.

- Günlük: `tahminler\oran_kaydi.log` (`Get-Content tahminler\oran_kaydi.log -Tail 20`).
- Kod güncellemesi kendiliğinden yüklenir: döngü her turda `git pull` yapar; `scripts/oran_kaydi.py` ya da `src/quantfoot` değiştiyse kilidi bırakıp aynı argümanlarla yeni bir kopya başlatır ve eski kopya çıkar (günlükte "Kod güncellendi; yeni kodla yeniden başlıyor."). Elle yeniden başlatmak gerekirse: `powershell -ExecutionPolicy Bypass -File scripts\oran_kaydi_arkaplan.ps1 -Yeniden` (görev yoksa kurar; eski süreç durdurulamazsa "DURDURULAMADI" yazar).
- Çökme: görevin ikinci tetiği (bekçi) her 10 dakikada bir betiği başlatmayı dener. Döngü çalışıyorsa yeni kopya kilidi alamayıp sessizce çıkar; döngü çökmüş ya da kapanmışsa o kopya devralır. (Kendini yenileyen döngü ayrı süreç olduğundan Görev Zamanlayıcı onu "çalışıyor" görmez; bekçi bu yüzden var.)
- Durdur: `... oran_kaydi_arkaplan.ps1 -Durdur` (görev kalır ama kapatılır, yoksa bekçi yeniden başlatır; `-Yeniden` görevi açıp başlatır).
- Tamamen kaldır: `... oran_kaydi_arkaplan.ps1 -Kaldir` (ya da `Unregister-ScheduledTask -TaskName "Nesine oran kaydi"`).
- GitHub'a göndermeden kurmak: `-GitHubsuz`.

### Pencerede

Pencereyi açık bırakmak da olur (10 dakikada bir; Ctrl+C ile durur):

```bash
python scripts/oran_kaydi.py --dongu 10 --git-pull --git-push --keskin
```

İlk 11 güncellemesini de bilgisayarda çalıştırmak istersen ikinci bir pencerede:

```bash
python scripts/ilk11_guncelle.py --dongu 10 --git-pull
```

macOS / Linux için `crontab -e` satırı (10 dakikada bir, tek tur; günlük klasörünü önce oluşturur):

```
*/10 * * * * cd ~/futbol-dehasi && mkdir -p tahminler && python3 scripts/oran_kaydi.py --git-pull --git-push --keskin >> tahminler/oran_kaydi.log 2>&1
```

### Kapanış oranı

Normal aralık 10 dakika. Bir maçın başlamasına 10 dakikadan az kalmışsa, başlamadan 3 dakika önce (`--kapanis-dk`)
fazladan bir tur atılır; böylece kapanış oranı en fazla birkaç dakika eskidir. Her tur bültenin tamamını tek istekle
okur; ek turlarla birlikte saatte en çok 6–10 istek olur.

## Ek veriler: Nesine sonuçları ve kapanış teyidi (`data/ev_toplama/`)

`--git-push` açıkken her turun sonunda `scripts/ev_toplama.py` ayrı süreç olarak çalışır; yazdıkları Nesine oran
kaydıyla aynı commit'te GitHub'a gider. Ayrı süreç olduğu için bu betiğe sonradan eklenen işler bir sonraki
`git pull`'dan sonra kendiliğinden çalışır; döngüyü yeniden başlatmak gerekmez. (Kendini yenileme özelliği gelmeden önce başlamış bir
döngü için bir kez `oran_kaydi_arkaplan.ps1 -Yeniden` gerekir.) Bilgisayarda kalan durum: `tahminler/ev_toplama/durum.json`. Son turun özeti (sayılar, okunamayan günler, çökme) `data/ev_toplama/son_tur.json` dosyasıyla GitHub'a gider.

Değerlendirme bu sonuçları kullanır: `scripts/ileri_kayit.py` sonuç adımı ESPN'in bulamadığı tahminleri Nesine koduyla eşleyip `kaynak: Nesine` satırı yazar. Şartlar: aynı kod için çelişen skor yok, maçın TSİ günü tutuyor, skor başlama saatinden sonra okunmuş. Sonuç bilindi anı, skorun bilgisayarda ilk okunduğu andır. 17 Aralık ölçümü: zaten değerlendirilmiş 512 maçın 511'inde Nesine skoru aynı; bekleyen 79 maçın 37'si değerlendirmeye girdi.

- **Nesine sonuçları** (`data/ev_toplama/nesine_sonuc/<YYYY-AA>/<gün>.jsonl`): Nesine canlı skor sayfasının herkese
  açık sonuç akışından (`ls.nesine.com/api/v2/LiveScore/GetUnliveMatches`) biten, ertelenen ya da iptal edilen
  futbol maçları, Nesine maç koduyla (`kod`, oran kaydındaki `kod` ile aynı). `ms` 90 dakika, `iy` ilk yarı skoru,
  `st` Nesine durumu, `es` ham skor listesi, `ham` akıştaki diğer alanlar. Yalnız yeni ya da değişen maç yazılır.
  Akış ~14 gün geriye döner; ilk tur son 14 günü bir kez doldurur, sonra 30 dakikada bir bugün ve dün, 6 saatte bir
  2–3 gün öncesi sorulur (her istek arası 2 saniye).
- **Kapanış teyidi** (`data/ev_toplama/kapanis_teyit/<YYYY-AA>/<gün>.jsonl`): oran kaydı yalnız değişeni yazdığı
  için maçın başlamadan önceki son satırı saatler öncesine ait olabilir. Maç başlayınca bir satır yazılır:
  `son_gorulme` maçın bültende görüldüğü son tur, `dk` başlamaya kaç dakika kala. O andaki oran, oran kaydında
  `son_gorulme`'den önceki son satırdır; böylece kapanış oranının gerçekten kapanışta geçerli olduğu kanıtlanır.
- Kadın futbolu hiçbir dosyaya yazılmaz. Bugünden 4 gün eski gün dosyaları `.jsonl.gz` olur. Tahmini boyut:
  sonuçlar günde birkaç yüz KB düz, sıkıştırılmış gün ~50–100 KB.

## Sınırlar

- **Model/değer analizi kapsamı** ham kayıt kapsamından ayrıdır: MS, 2,5 Alt/Üst, İY ve İY/MS okunur (`markets/nesine_deger.parse_prebulten`). İY ve İY/MS, Nesine pazar
  kimliği yerine oranların MS ile tutarlılığından tanınır; diğer pazarların kimliği depoda doğrulanmadığı için
  eklenmedi (yanlış kimlik sessizce yanlış oran yazar).
- Başlamasına 7 günden (168 saat) fazla kalan maç yazılmaz (`--ufuk`); bülten zaten genelde bir haftalıktır.
- Bilgisayar kapalıyken kayıt olmaz; GitHub'daki `ileri-kayit` işi saatlik Nesine seçimlerini yine de yazar.

## Geriye dönük oranlar (4–10 Aralık 2026)

Nesine kaydı 11 Aralık 2026'da başladı; Nesine ve iddaa.com geçmiş günlerin oranını göstermiyor. Önceki günler için
tek bulunan kaynak, iddaa'nın resmî bülten servisini günde 1-3 kez kaydeden açık GitHub deposu
`alibingul-dev/iddaa-scanner` (lisans dosyası yok). Servisin `wodd` oranı 11 Aralık'ta bizim Nesine kaydımızla
birebir aynı çıktı, bu yüzden o kullanılıyor.

- Dosya: `data/ileri_kayit/2026-12/nesine_geriye.jsonl` (`x12` = [MS 1, X, 2], `ou25` = [2,5 Üst, 2,5 Alt]).
- Her satır bir anlık görüntü; `son: true` maç başlamadan görülen son oran, `dk_once` başlamaya kaç dakika kaldığı.
  Kapanış oranı değildir (son görüntü çoğu maçta 4-8 saat önce).
- İY ve İY/MS yok. Arşivin yakalamadığı maç dosyada da yok; uydurma oran yazılmaz.
- Yeniden üretmek için: `git clone https://github.com/alibingul-dev/iddaa-scanner /tmp/iddaa-scanner` sonra
  `python scripts/nesine_geriye_doldur.py --kaynak-depo /tmp/iddaa-scanner --baslangic 2026-12-04 --bitis 2026-12-10`.

## Aynı karşılaşma birden fazla kaynaktan gelirse

İleri kayıt, benzer takım adlarının yanında başlama saatini de kontrol eder (en fazla 30 dakika).
Aynı saatteki kaynak satırları tek bir Nesine koduyla doğrulanırsa ayrı tahmin açılmaz. Bir maç için
birbirinden ayırt edilemeyen iki bülten adayı varsa otomatik oran bağlantısı kurulmaz. Eski defterde aynı kodla
ve en fazla 5 dakika farkla açılan çift kayıtlar özetlerde ilk tahmine indirgenir; ham satırlar silinmez.
Bir saat değişikliği bu kuralla eski maçın üzerine yazılmaz. Canlı bülten okunamazsa ileri kayıt, son turu
en fazla 20 dakika önce olan yerel arşivi kullanabilir. Eksik ana pazarlar tahmin defterine uydurularak eklenmez.

### Global borsa yenilemesinin sağlığı

`oran-tazele` düzenli hafif çekimi yapar; `global-odds` tam çekimi ve cron yedeğini sürdürür.
GitHub gönderiminde çakışma olursa borsalar yeniden sorgulanmaz: aynı kaynak ve fikstürde
en yeni kullanılabilir fiyat korunur, fiyatın zamanı değiştirilmez. Hiç kullanılabilir taze
fiyat yoksa önceki dosya korunur; tek seferlik çekim başarısız olur, döngü uyarı yazıp
denemeye devam eder. Hiç başarılı fiyat turu olmayan döngü başarısız işaretlenir ve
sonraki döngüyü yine sıraya koyar. Bu davranış Windows'taki Nesine kayıt işini değiştirmez.
