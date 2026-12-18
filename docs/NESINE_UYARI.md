# Nesine gecikme taraması ve lig karnesi

## Gecikme taraması (`scripts/nesine_uyari.py`, `.github/workflows/nesine-uyari.yml`)

Nesine oranları borsalara göre geç değişir. İş, 8 saat içinde başlayacak maçlar için 10 dakikada bir:

1. Nesine bültenini okur (MS 1/X/2 ve 2,5 Alt/Üst). Nesine'ye ulaşılamazsa, bilgisayardaki oran kaydının GitHub'a
   gönderdiği `data/nesine_kayit` son 20 dakika içinde güncellendiyse 12 saat içindeki maçları oradan alır
   (`nesine_kaynak: yerel kayıt`); kayıt yoksa ya da eskiyse tur eskisi gibi başarısız sayılır.
2. Smarkets ve Matchbook borsa fiyatlarını **o turda yeniden** çeker (ücretsiz, üyelik yok). 20 dakikadan eski
   keskin fiyatla asla uyarı vermez.
3. Nesine oranı, adil oranı en az **%4** geçiyorsa (EV = Nesine oranı × adil olasılık − 1 ≥ 0,04) ve maç eşleşen
   **her** taze borsada bu eşiği geçiyorsa deftere yazar. Başlamasına 5 dakikadan az kalan maç atlanır.
4. Uyarı metni miktar önermez (Aralık 2026'dan beri). Defterdeki `miktar_pay` alanı (çeyrek Kelly,
   `strategy/bahis_miktari.py`) geriye uyumluluk ve ölçüm için hesaplanmaya devam eder; kullanıcıya gösterilmez.

Nesine bülteni ya da iki borsanın fiyatı okunamayan tur başarısız sayılır. Bir
çalıştırmada (yaklaşık 5 saat, 32 tur) 3 tur başarısız olursa iş GitHub'da kırmızı biter; döngü yine sonuna kadar sürer
ve kendini yeniden başlatır.

Aynı maç + aynı seçim için bir kez kaydeder (`data/ileri_kayit/<YYYY-AA>/uyari.jsonl` defterindeki anahtar). Uyarı satırları ileri kayıtta `uyari` türüyle sonuçlanır; kapanışa göre CLV'leri `GENEL.md` ve
`LIGLER.md`'de görünür.

### Eşik neden %4

`reports/research/nesine_deger.md` (football-data, 2023+ test): Nesine'ye en yakın kitap (Bet365) adil oranı
%2 geçtiğinde kapanışa göre CLV +%0,6 (±%2,3, sıfırdan ayrışmıyor), %4 geçtiğinde +%2,5. Piyasanın en yüksek
fiyatı için %2'de +%2,4 (±%0,35), %4'te +%3,6 (±%0,7). %4, gürültüyü eleyip kapanışı yenen eşik. EV %25'in
üstündeyse kayıt metni "yanlış eşleşme olabilir" notu ekler.

### Bildirim yok

- Tarama hiçbir yere mesaj ya da bildirim göndermez (Telegram, GitHub konusu, telefon yok). Bulunan adaylar yalnız
  iş akışı günlüğüne ve `uyari.jsonl` defterine yazılır; ölçüm `GENEL.md` ve `LIGLER.md`'de görünür.
- **Durdurmak için:** Actions'ta `nesine-uyari` işini devre dışı bırak.
- İş kendini yeniden başlatan döngüdür (her çalıştırma ~5 saat, sonunda kendini yeniden tetikler); cron yalnız
  yedek. Elle başlatmak: `gh workflow run nesine-uyari.yml`.

## Lig karnesi (`src/quantfoot/evaluation/lig_karnesi.py`)

İleri kayıt özeti (`scripts/ileri_kayit.py --adim ozet`) her çalıştığında `reports/ileri_kayit/LIGLER.md` ve
`lig_karnesi.json` yazılır: lig başına seçim sayısı, kapanışa göre CLV (%95 aralığıyla), sonuçlanan, tutan, kâr,
ROI. Lig adı Nesine'nin lig adıdır.

**Dışlama kuralı:** bir ligde kapanış fiyatı olan en az **50** seçim varsa ve CLV'nin %95 aralığının üst sınırı
sıfırın altındaysa (lig kapanışa düzenli kaybediyor) o lig değer listesinden (`nesine_deger.py`, günlük rapor) ve
gecikme uyarılarından çıkar; `LIGLER.md`'nin başında "Dışlanan lig" satırı görünür. 50'nin altındaki ligler
dışlanmaz. Dışlanan ligin seçimleri ölçüm için kayda yazılmaya devam eder (`lig_disi: true`); CLV düzelirse lig
kendiliğinden listeye döner.
