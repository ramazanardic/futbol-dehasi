# Seçim sıralaması ve doğrulama

## Kullanım
- Hedef kupon: `python scripts/kupon_kur.py --hedef 10 --en-fazla-bacak 5`.
  Banko ve açıkça seçilen risk modu ayrı kalır. Modelin son denetimde kullandığı bacak
  olasılıklarıyla birleşik P eniyilenir; bu, maçların bağımsız olduğu varsayımıdır.
  Mevcut bacak eşikleri, MBS, tekrar, portföy, pazar ve banko oran kısıtları korunur.
  Hedefin üzerinde otomatik %5 tampon yok; istenirse açıkça eklenebilir.
  Süre sınırı ve uygun çözüm yokluğu farklıdır; doğrulanamayan optimum yayımlanmaz.
- 1,40 **üstü** on tekli: `python scripts/kupon_kur.py --tekli --min-oran 1.40 --kesin-ust --adet 10`.
  Sadece ev/deplasman galibiyeti isteniyorsa `--ms12` ekle. Alt sınır dahil istenirse
  `--kesin-ust` kullanma. Bir maç en çok bir kez; N bir üst sınırdır. Model P
  sıralaması ile başa baş P ve model EV ayrı gösterilir.
- Özel pazar: günün `nesine_global.json` dosyası hazırsa
  `python scripts/yuksek_oran_pazarlar.py tara --tarih YYYY-AA-GG --top 10`.
  İY/MS'nin dokuz yönü ayrı, ilk yarı ve tam maç skoru ayrı; ayrıca 6+ gol ve iki
  yarıda da KG. Açık ve doğrulanmış Nesine oranı olmayanlar izleme listesidir.
  Sonuç normal kupon havuzuna girmez. `--arsiv` ağ çağırmadan yalnız izleme çıktısı
  üretir; `--bulten DOSYA` ve `--json` ile yeniden üretilebilir.
- Canlı öneride geçerli referans zaman damgası zorunlu. Başlamış maç, kapanmış pazar,
  gelecekten görünen veya doğrulanamayan referans önerilmez. Son Nesine doğrulaması
  başarısız olursa arşiv oranı ile öneri üretilmez.

## Ölçüm
Geriye dönük test yalnız karar anından eski maç verisini ve o anda uygulanabilir fiyatı
kullanmalıdır. GFI lig ortalaması ilgili haftadan eski değilse genel sabit öncüle dönülür.
Eski feature cache yeniden kullanılmaz. Test varsayılan olarak üretim parametresini değiştirmez:
`python scripts/yuksek_oran_pazarlar.py backtest --rapor-dizini /tmp/quantfoot-holdout`.

- Karşılaştırma: aynı maç ve saat, aynı pazar ve veri kapsaması. Basit lig ortalaması ve
  marjı çıkarılmış piyasa P'si karşılaştırma tabanıdır. Olasılık kalitesi için
  log-loss, Brier, örnek sayısı ve kalibrasyon; önerilerde bunlara ek olarak oran, seçim
  sayısı ve getirinin güven aralığı. Farklı pazarlar veya günler tek başarı yüzdesinde birleştirilmez.
- Kapanış hareketiyle sonradan kurulan gruplar **tanısaldır**; giriş anında kullanılabilir ROI değildir.
  Farklı bürolardan en yüksek arşiv fiyatları güncel Nesine fiyatı sayılamaz.
  Kesin skor, İY/MS ve diğer nadir pazarlar için doğrulanmış tarihli teklif olmadan ROI hesaplanmaz.
- Kağıt denemesi: aday, karar zamanı, maç kimliği, pazar çizgisi, model sürümü, alınabilir
  oran ve alınma zamanı maçtan önce dondurulur. Sonuç ve iptal/iade ayrı kaynaktan eklenir.
  Gerçek bahis ekstresi, kağıt denemesi ve geçmiş simülasyon üç ayrı rapor olmalıdır.
- Kaybedenleri eksik dönem, nakit akışı toplamına girmez; eksik kayıt ayrıca gösterilir.

Yöntem kaynakları: [Dixon–Coles futbol skor modeli](https://doi.org/10.1111/1467-9876.00065),
[Gneiting–Raftery olasılık tahminlerinin puanlanması](https://doi.org/10.1198/016214506000001437),
[Tashman ileri tarihli tahmin doğrulaması](https://www.sciencedirect.com/science/article/pii/S0169207000000650).
