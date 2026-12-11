# Nesine gecikme uyarısı ve lig karnesi

## Gecikme uyarısı (`scripts/nesine_uyari.py`, `.github/workflows/nesine-uyari.yml`)

Nesine oranları borsalara göre geç değişir. İş, 8 saat içinde başlayacak maçlar için 10 dakikada bir:

1. Nesine bültenini okur (MS 1/X/2 ve 2,5 Alt/Üst). Nesine'ye ulaşılamazsa, bilgisayardaki oran kaydının GitHub'a
   gönderdiği `data/nesine_kayit` son 20 dakika içinde güncellendiyse 12 saat içindeki maçları oradan alır
   (`nesine_kaynak: yerel kayıt`); kayıt yoksa ya da eskiyse tur eskisi gibi başarısız sayılır.
2. Smarkets ve Matchbook borsa fiyatlarını **o turda yeniden** çeker (ücretsiz, üyelik yok). 20 dakikadan eski
   keskin fiyatla asla uyarı vermez.
3. Nesine oranı, adil oranı en az **%4** geçiyorsa (EV = Nesine oranı × adil olasılık − 1 ≥ 0,04) ve maç eşleşen
   **her** taze borsada bu eşiği geçiyorsa uyarır. Başlamasına 5 dakikadan az kalan maç atlanır.
4. Miktar çeyrek Kelly'dir (`strategy/bahis_miktari.py`): seçim/maç kasanın en çok %2'si, gün toplamı %10.
   Gün içinde daha önce gönderilen uyarılar günlük tavandan düşülür.

Nesine bülteni ya da iki borsanın fiyatı okunamayan, bildirimi gönderilemeyen tur başarısız sayılır. Bir
çalıştırmada (yaklaşık 5 saat, 32 tur) 3 tur başarısız olursa iş GitHub'da kırmızı biter; döngü yine sonuna kadar sürer
ve kendini yeniden başlatır.

Aynı maç + aynı seçim için bir kez uyarır (`data/ileri_kayit/<YYYY-AA>/uyari.jsonl` defteri ve konu yorumundaki
gizli işaret). Uyarı satırları ileri kayıtta `uyari` türüyle sonuçlanır; kapanışa göre CLV'leri `GENEL.md` ve
`LIGLER.md`'de görünür.

### Eşik neden %4

`reports/research/nesine_deger.md` (football-data, 2023+ test): Nesine'ye en yakın kitap (Bet365) adil oranı
%2 geçtiğinde kapanışa göre CLV +%0,6 (±%2,3, sıfırdan ayrışmıyor), %4 geçtiğinde +%2,5. Piyasanın en yüksek
fiyatı için %2'de +%2,4 (±%0,35), %4'te +%3,6 (±%0,7). %4, gürültüyü eleyip kapanışı yenen eşik. EV %25'in
üstündeyse mesaj "yanlış eşleşme olabilir" notu ekler.

### Bildirim nasıl gelir

- Depoda **"Nesine gecikme uyarıları"** başlıklı bir konu (issue) açılır, her uyarı o konuya yorum olur ve depo
  sahibini `@` ile anar. GitHub mobil uygulamasında bildirimler açıksa telefona düşer.
- Depo herkese açık olduğu için konu da herkese açıktır.
- **Durdurmak için:** konuyu kapat (uyarılar deftere yazılmaya devam eder, yorum gönderilmez) ya da Actions'ta
  `nesine-uyari` işini devre dışı bırak.
- İş kendini yeniden başlatan döngüdür (her çalıştırma ~5 saat, sonunda kendini yeniden tetikler); cron yalnız
  yedek. Elle başlatmak: `gh workflow run nesine-uyari.yml`.

### İsteğe bağlı: Telegram

1. Telegram'da **@BotFather**'a `/newbot` yaz, botu oluştur, verdiği token'ı kopyala.
2. Kendi botuna bir mesaj gönder, sonra tarayıcıda `https://api.telegram.org/bot<TOKEN>/getUpdates` aç;
   `"chat":{"id": ...}` değeri senin chat kimliğindir.
3. GitHub'da depo → Settings → Secrets and variables → Actions → **New repository secret**:
   `TELEGRAM_BOT_TOKEN` ve `TELEGRAM_CHAT_ID`.

İki sır varsa uyarı GitHub konusuna ek olarak Telegram'a da gider. Yoksa yalnız GitHub.

## Lig karnesi (`src/quantfoot/evaluation/lig_karnesi.py`)

İleri kayıt özeti (`scripts/ileri_kayit.py --adim ozet`) her çalıştığında `reports/ileri_kayit/LIGLER.md` ve
`lig_karnesi.json` yazılır: lig başına seçim sayısı, kapanışa göre CLV (%95 aralığıyla), sonuçlanan, tutan, kâr,
ROI. Lig adı Nesine'nin lig adıdır.

**Dışlama kuralı:** bir ligde kapanış fiyatı olan en az **50** seçim varsa ve CLV'nin %95 aralığının üst sınırı
sıfırın altındaysa (lig kapanışa düzenli kaybediyor) o lig değer listesinden (`nesine_deger.py`, günlük rapor) ve
gecikme uyarılarından çıkar; `LIGLER.md`'nin başında "Dışlanan lig" satırı görünür. 50'nin altındaki ligler
dışlanmaz. Dışlanan ligin seçimleri ölçüm için kayda yazılmaya devam eder (`lig_disi: true`); CLV düzelirse lig
kendiliğinden listeye döner.
