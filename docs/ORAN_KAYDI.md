# Yerel Nesine oran kaydı (kendi bilgisayarında)

`scripts/oran_kaydi.py`, Nesine bülteninin MS ve 2,5 Alt/Üst oranlarını birkaç dakikada bir okur ve yalnız
**değişen** oranları yazar. GitHub işleri saatte bir çalışır ve gecikebilir; Nesine oranı gün içinde değişir. Bu
kayıt hangi saatte hangi oranın alınabildiğini gösterir (CLV ve "erken mi geç mi oynamalı" sorusu için).

## Kayıt nereye, hangi biçimde

- Klasör: `tahminler/oran_kaydi/<YYYY-AA>/fiyatlar.jsonl` (git'e girmez, yalnız bilgisayarında kalır).
- Biçim `data/ileri_kayit` defteriyle aynı: `id, kayit_utc, fetched_utc, kaynak, kickoff_utc, x12, ou25`
  (+ `nesine_kod, home, away, lig, oranlar, eslesme`). `x12` = [MS 1, MS X, MS 2], `ou25` = [2,5 Üst, 2,5 Alt].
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

## Çalıştırma

Bilgisayar açıkken pencereyi açık bırakmak en basit yol (10 dakikada bir; Ctrl+C ile durur):

```bash
python scripts/oran_kaydi.py --dongu 10 --git-pull --keskin
```

İlk 11 güncellemesini de bilgisayarda çalıştırmak istersen ikinci bir pencerede:

```bash
python scripts/ilk11_guncelle.py --dongu 10 --git-pull
```

İstersen Windows açılışta kendisi başlatsın (Görev Zamanlayıcı, tek komut; yolu kendi klasörünle değiştir):

```bat
schtasks /Create /SC ONLOGON /TN "Nesine oran kaydi" /TR "cmd /c cd /d C:\futbol-dehasi && python scripts\oran_kaydi.py --dongu 10 --git-pull --keskin >> tahminler\oran_kaydi.log 2>&1"
```

macOS / Linux için `crontab -e` satırı (10 dakikada bir, tek tur):

```
*/10 * * * * cd ~/futbol-dehasi && python3 scripts/oran_kaydi.py --git-pull --keskin >> tahminler/oran_kaydi.log 2>&1
```

## Sınırlar

- Yalnız MS ve 2,5 Alt/Üst okunur (bülten ayrıştırıcısı `markets/nesine_deger.parse_prebulten`).
- Başlamasına 48 saatten fazla kalan maç yazılmaz (`--ufuk`).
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
