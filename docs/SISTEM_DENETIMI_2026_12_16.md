# Futbol Dehası · uçtan uca denetim, tur 1

Denetim tabanı: `7e707007a1be5299b52d80f0e1fee143914d24d7`. Neon, daha eski bir salt okunur kopyadaki dosyaları ve Actions durumlarını inceleyip aday bulgular çıkardı. Uygulanan değişiklikler bu güncel tabanda ayrı negatif testlerle doğrulandı. Bu rapor her modülün satır satır incelendiği veya bir motorun piyasayı geçtiği iddiası değildir.

## Doğrulanan ve düzeltilenler

| Katman | Hata | Düzeltme |
|---|---|---|
| Nesine / seçim | Doğrudan CLI, ortak 2 saat kuralına rağmen 12 saate kadar piyasa fiyatını kabul edebiliyordu. | Ortak tavan 2 saat; çağıran yalnızca daha sıkı bir tavan seçebilir. Maç başlama anında ve sonrasında yeni değer satırı üretilmez. |
| İleri kayıt | Bülten kıyas damgası sabit zamanlı tekrarda bile sistem saatini okuyordu. | Üretimde enjekte edilen saat, tekrarda değerlendirme saati kullanılır. Aynı bültenin geçmişte ne gösterdiği ileriye kaymaz. |
| Kapanış / CLV | 2,5 gol için uygulanan iki saatlik fiyat yaş sınırı MS fiyatı için uygulanmıyordu. | Aynı tazelik kontrolü iki pazara uygulanır; her pazar kendi gözlem damgasını korur. |
| Radarda hareket | Çok eski, damgasız veya sonraki bir gözlem dahi anlık karşılaştırma olabiliyordu. | Gerçekten önceki ve en fazla 90 dakika eski fiyatla kıyaslanır; mesajda geçen süre görünür. Eski kıyas yoksa yeni gözlem yine saklanır. |
| Understat | HTTP 200 ile dönen boş/geçersiz bitmiş maç dizisi başarı sayılabiliyordu. | Biten doğrulanmış maç yoksa kaynak başarılı sayılmaz. İlgili sayfa boşsa normal veri uç noktası denenir. Arşiv, güncel veri diye sunulmaz. |

Tekrar ölçüm: 7.391 uygun zaman sıralı MS fiyat satırının 514'ü kayıt anında iki saatten eskiydi. Önceki mantık 760 maç için MS kapanış referansı veriyordu; yeni kuralla 746 kaldı. Bu **14 daha az kapanış referansı** demektir, 14 tahminin silinmesi veya daha iyi isabet anlamına gelmez.

## Kapsam ve sonraki doğrulamalar

| Alan | Bu turda bakılan | Açık kalan |
|---|---|---|
| Veri ve kaynak tazeliği | Keskin fiyat, bülten, xG başarı koşulu ve arşiv ayrımı | Daha fazla lig için güvenilir bağımsız kaynak; kesintide tazelik ölçümü |
| Fikstür kimliği ve sonuç | Sıralı takım, Nesine kodu, başlama saati; canonical kayıtlar ve çelişen sonuç filtreleri | Aday eşleşme ile ölçüme kabulün farklı toleranslarını ayrı raporlamak; eşikleri gevşetmemek |
| Geçmiş veri ve özellikler | Gün öncesi arşiv ve sağlayıcı kaynak izleri | Geniş maç/lig örneğinde her özelliğin yayın anını yeniden oynatan veri testi |
| Olasılıklar ve kalibrasyon | Kapanış/Yarı motoru ve Power marj arındırma karşılaştırması | Kalibrasyon katsayılarının eğitim bitişini dondurarak dönem dışı doğrulama |
| Model kararı | Ortak 1,25 tabanı ve tazelik tavanı korundu | İlk/Kapanış/Nesine üçlüsünde daha geniş eşlenik ileri örnek; isabet tek başına yeterli değil |
| Polymarket, Kalshi ve Telegram | Kesin pazar tarafı/zamanı ve yalnız maç önü CLV korumaları; anlık hareket penceresi | Kaynak hatası ile uygun pazar yok durumunu ayrı göstermek, kısmi Telegram teslimlerini görünür kılmak |
| İleri kayıt ve değerlendirme | Tekrar saati, 1X2/2,5 tazeliği; üçlü kıyas akışı | Üçlü piyasa kıyasında kapsama ve gün bazlı belirsizlik; eski raporları otomatik yeniden üretmek |
| Actions, CI ve test | 16 iş akışının envanteri; önceki CI'da proje kapsamı %73,4; Kapanış %98,7, Yarı %94,7, Radar %79,2 | İş akışı kotası ve hata görünürlüğü; birim testi olmayan kaynak/teslim dallarını sırayla tamamlamak |

Marj düzeltmesi sondajı: 308 güncel referans ve 7.391 ileri kayıt fiyat üçlüsünde iki Power uygulaması `1e-8` toleransta eşitti. Uç sentetik bir vektörde fark bulundu; gerçek örnekte etkisi gösterilmediği için bu turda çözücüler değiştirilmedi. Kadın maç kapsamı, onay politikası, Telegram zamanlaması ve PC'deki işler değiştirilmedi.

## Tur 2 · ortak saat ve dönem dışı ölçüm

- İleri piyasa kıyası artık saklanan model ve bülten başlama saatleri birbirini tutmadığında satırı doğrulanmış saymaz. Kıyas anı, satırın yazılma anından sonra da olamaz. 13:27 TSİ depo kesitinde ayrı kaynak saati çelişen ve daha önce taze sayılmış satır bulunmadı; fakat kronoloji kontrolü ortak sonuç kümelerini MS'de 389'dan 349'a, 2,5 golde 348'den 322'ye indirdi. Bu isabet artışı/azalışı değil, daha sıkı örneklem tanımıdır. Kimlik bağlama toleransları değiştirilmedi.
- Kapanış MS ve 2,5 gol fiyatlarını kendi kayıt saatleriyle saklar. Tek bir kapanış nesnesinde durmaları aynı gözlem oldukları anlamına gelmez.
- Yarı Motoru ve skor geçmiş testleri, gol tablolarını varsayılan olarak 2019–2025 verisinden öğrenilmiş canlı KG katsayısıyla kuruyordu. Artık bu katsayı iki geçmiş testte kapalı; sezon başına geçmişten öğrenilen Yarı parametreleri ve 2019–2022'den öğrenilen türetilmiş gol fiyatı korunuyor. Yarı Motoru'nun canlı parametre üretimi ile canlı tahmin değişmedi. Araştırma raporları yeni ayarla tekrar üretildi.
- Geçerli oranlara uygulanan yöntem değişmedi. Tekil Power marj düzeltmesindeki sayısal olmayan, sonlu olmayan veya 1 ve altı ondalık oranlar reddediliyor.

### Geçmiş raporların tekrarı

- Örneklem değişmedi: skor ölçümü 18.381, Yarı Motoru 41.995 maç. İki JSON raporu da canlı KG katsayısının kullanılmadığını açıkça kaydediyor.
- Fiyatlı skor tablosunun log-loss değeri 2,8687 → 2,8688. Yarı Motoru, İY/MS ölçümünde bağımsız referansa karşı 1,88256 ve 1,88438 log-loss verdi (düşük daha iyi). Bu fark geçmiş örnekleme aittir; canlı performans veya kârlılık kanıtı değildir.

## Tur 3 · radar ve bildirim görünürlüğü

- Polymarket kaynak istek hatası, geçersiz cevap ve başarıyla gelen boş veri artık aynı sonuç değil. Bir sayfa okunamadığında tarama eksik veriyi tam saymaz, önceki kaydı korur ve Actions hata gösterir. Başarılı taramada uygun pazar çıkmazsa önceki kayıt yine korunur, koşu hata sayılmaz.
- Telegram'da HTTP başarısı tek başına kabul sayılmaz. Radar, API'nin kabul ettiği parça sayısını toplamla birlikte yazar ve eksik kabulü Actions uyarısına dönüştürür. Bu, telefona teslim veya okunma garantisi değildir. Tekrar gönderim, alarm eşikleri, karar mantığı ve zamanlama değişmedi.
- Kalshi kaynak durumunun ayrıca izlenmesi açık; bu tur Polymarket kaynağını kapsıyor.

## Tur 4 · ileri fiyat kıyası ve Kalshi taraması

- Ayrıntılı motor raporu artık bağımsız bir sonuç/kapanış döngüsü yerine ortak ileri kayıt kurallarını kullanır. Maçtan sonra yazılmış veya maç başlama saati sonuçla çelişen seçim ölçüme girmez. 2,5 gol yalnız kendi fiyat damgasıyla kıyaslanır. Gerçek İY/MS kapanış fiyatı toplanmadığı için bu pazarda CLV hesaplanmaz. 13:49 TSİ depo kesitinde sonuçlanan altı seçim değişmedi; ölçülebilir CLV sayısı dörtten ikiye indi.
- Kalshi taraması önceki tek sayfalık ek çağrı yerine aynı sayfalı akışı kullanır; yalnız kaynaktan gelen açık maç başlama alanı taşınır, işlem kapanışından saat üretilmez. Gerekli sayfaları hatasız okuyamayan uç nokta varsa diğeri baştan denenir. İkisi de başarısızsa Kalshi “kaynak hatası” olarak kaydedilir; Polymarket bağımsız devam eder. Tarama sayfa sınırı veya kesin kontrat eşleştirme şartı değişmedi. Bunlar çevrimdışı testle doğrulandı; yeni canlı kapsama iddiası değildir.

## Tur 5 · form arşivinde çift sayım ve skor çelişkisi

- Birden çok kaynak koduyla tanımlı liglerde aynı gün ve aynı sıradaki ev/deplasman takımları bir kez sayılır. Aynı kimlikte skorlar çelişiyorsa iki sürüm de form hesabından ayrılır; ham dosyalar korunur.
- Otomatik araştırma arşivi tekilleştirirken ligi de anahtara alır. Skorlar aynıysa önceki kaynak sırası korunur; farklıysa son dosya sessizce kazanmaz. Farklı lig kayıtları birbirinin üzerine yazılmaz.
- 16 Aralık depo kesitinde Endonezya 1. Lig'in 19 mükerrer satırı (1.135 → 1.116) ile Zambiya'da tek maç için iki çelişkili skor saptandı (Nkana–Green Buffaloes, 30 Ağustos 2025). Zambiya A ve B aynı kaynak eşlemesini kullandığından bu iki ayrı maç değildir. Otomatik araştırma ana arşivinde satır sayısı bu kesitte değişmedi (74.548). Farklı takım yazımlarını tahminle birleştirmedik ve damgasız eski skorların açıklanma saati varsayılmadı.

## Tur 6 · tarih damgası olmayan arşiv ve kör test

- Yalnız takvim günü olan arşiv satırları artık rapor günü ile karar anının UTC gününden erken olanı esas alır. Örneğin 15 Aralık 22:00 UTC'de TSİ 16 Aralık olsa bile 15 Aralık tarihli, yayımlanma saati bilinmeyen skor otomatik geçmiş sayılmaz. Kaynak gözlem zamanı kanıtlı arşiv satırları kendi `observed_utc` denetimini korur. Otomatik araştırmadaki gün bazlı xG arşivi de aynı sınırı kullanır. Bu ek kontrol, damgasız sonuçların tam açıklanma anını ispatlamaz.
- Kör test, aynı lig/tarih/sıralı takım için aynı skor ve oran satırını bir kez kullanır. Çelişki varsa ilk satır sessizce kazanmaz, maç test girdisinden ayrılır. Gün içindeki tahminler yine o günün skorları form geçmişine girmeden hesaplanır.
- İki hata sentetik olumsuz testte yeniden üretildi. Depo kesitinde ölçüm girdisi sayısı değişmedi: seçili zaman tekrarı 140.176 arşiv satırı, kör test 37.834 maç. Yeni doğruluk iddiası yoktur.

## Tur 7 · ölçülmüş xG ile şut vekilini ayırma

- Otomatik araştırma, depodaki Understat CSV'sinin gerçek sütunlarını daha önce tanımıyordu. Şimdi lig kodu ve arşivle doğrulanmış ev/deplasman kimliği olan satırlar kullanılıyor; başka lig, sona ermemiş karar günü, eski veriler, sayısal olmayan ve sonsuz değerler eleniyor. Son 120 gün içinde en az üç bağlı maç yoksa güncel xG varmış gibi raporlanmıyor; şut vekili kullanılırsa açıkça ayrı adlandırılıyor.
- Depo kesiti: biçimi okunabilen, bağlı ve geçerli 22.698 benzersiz tarih/takım satırı, son tarih 15 Eylül 2025. 16 Aralık 2026 karar gününden önceki 120 günde kabul edilen satır yok. Bu onarım veriyi güncellemez; canlı Understat erişimi ve güncel kapsam ayrı sorundur.

## Tur 8 · onaylı kadro ve oyuncu kanıtı

- Bir kaynağın “ilk 11 açıklandı” bayrağı, şüpheli kaleci veya kilit oyuncu için tek başına izin değildir. Birleştirmede tam ve tutarlı oyuncu listesi korunur. Mevcut şüphe yalnız oyuncunun tam adı kabul edilen listede bulunuyorsa kapanır; eksik, çelişkili veya yalnız bayrak içeren kadro, mevcut vetoyu kaldırmaz.
- Bu değişiklik yeni bir sakatlık uydurmaz, kesin eksik bayraklarını temizlemez ve piyasa fiyatı/eşiği değiştirmez. Açıklanan kadroda yer almayan kaleci, gerçekten yer alan kaleci, çelişkili listeler ve yalnız onay bayrağıyla çevrimdışı regresyon testi yapıldı.

## Tur 9 · sakatlık kaydının yarışma ve maç kimliği

- FPL yalnız açıkça İngiltere Premier Lig olarak kayıtlı fikstürlere bağlanır. Başka yarışmadaki aynı adlı bir takıma FPL sakatlığı veya kaleci vetosu aktarılmaz.
- API-Football sakatlığı, ad benzerliğiyle takımın gün içindeki tüm kayıtlarından alınmaz. Bağımsız fikstür listesinden sıralı ev/deplasman ve tam başlama saati eşleşir; sakatlık satırında ayrıca aynı sağlayıcı maç ve takım kimlikleri aranır. Belirsiz fikstür, eksik kimlik, farklı takım veya farklı maç sonucu “bilinmiyor” bırakılır.
- Aynı adla farklı lig, farklı sağlayıcı maç/takım kimliği ve birden fazla fikstür adayı çevrimdışı test edildi. Yeni sakatlık bilgisi üretilmedi ve veri kaynağının canlı kapsamı ölçülmüş sayılmaz.

### Tur 10 — İlk Motor: ölçülmüş xG eşleştirmesi ve kaynak etiketi

- İlk Motor'da Understat arşivi, football-data HxG/AxG ve şuttan hesaplanan tahmin ayrı etiketlenir. Şut tahmini ölçülmüş xG olarak gösterilmez.
- Ölçülmüş değer yalnız aynı lig, gün, ev/deplasman sırası ve maç sonu skoru doğrulandığında bağlanır. Çelişkili skor veya xG değeri ilk yazan kazanır mantığıyla seçilmez; aynı değerlerin tekrarı tek kanıttır. ±1 gün otomatik kabulü İlk Motor yolundan kaldırıldı.
- `data/matches.csv` içinde 2024-07-01 ve sonrası sabit altı lig bölümündeki 4.800 kayıt üzerinde eski arşiv bağı 2.795, yeni doğrulama 2.789: 2.132 Understat ve 657 football-data. Bu arşiv kapsamı ölçümüdür, tahmin başarısı veya bugün yeni xG bulunduğu anlamına gelmez.

### Tur 11 — Takım özetlerinde xG ve eksik istatistik

- Takım özetindeki `xg_by_source` her kaynak için ayrı ortalama ve gözlenen maç sayısını verir. Gol−xG farkı, sezonun tüm golleriyle değil aynı xG örneklemindeki gollerle hesaplanır. `proxy_xg_pg` yalnızca şuttan hesaplanan vekildir; gözlem yoksa boş kalır.
- Korner ve kart tahminlerinin lig varsayımından takım verisine geçiş ağırlığı artık tüm maç sayısını değil, ilgili istatistiğe sahip maç sayısını kullanır. Toplam kart için aynı maçta sarı ve kırmızı gözlenmelidir. Boş kırmızı sıfır sayılmaz; kaynağın açıkça bildirdiği sıfır geçerlidir. Veri yoksa önceki lig varsayımı korunur.

### Tur 12 — Yarı Motoru geçmiş ölçümünde devre verisi

- İY eğitim ve test kümesine yalnız eksiksiz, sonlu, negatif olmayan tam sayı skorlar girer; İY, MS takım gollerini aşamaz. Gerçek 0–0 korunur; skor ölçümündeki geçici `fillna(0)` kaldırıldı ve devre örneklem büyüklüğü raporlanır.
- Tek tarafı eksik 2,5 MS kotasyonu çift taraflı fiyat değildir. Yarı backtest'i uygun kotasyon kalmadığında boş tablo verir; olmayan devre örneklemi için başarı oranı yazılmaz.
- Tarihsel Yarı ölçümünün fiyat girdileri MS 1X2 ve MS 2,5 pazarlarıdır; bu fiyatlar ayrı İY/MS kotasyonu ya da bahis getirisi kanıtı değildir. Bu tur canlı seçim kurallarını değiştirmez.

### Tur 13 — ESPN devre kanıtı ve kör pazar sonuçları

- Yeni ESPN sonuçları devre kanıt etiketini deftere taşır. Gollü maçta eski veya belirsiz ESPN 0–0 devresi, bütün 90 dakika gollerini doğrulayan akış kanıtı yoksa bilinmiyor sayılır; teyitli maç sonu skoru ayrı kalır. Bildirilmiş 0–0 devre ve doğrulanmış 90 dakika 0–0 uyumludur; boş devre otomatik doldurulmaz.
- Kör pazar ölçümü de ortak sonuç doğrulamasını kullanır. Çelişkili skor, iptal veya tamamlanmamış sonuç, yanlış başlama saati ya da farklı maç kimliklerine bağlanan aynı ESPN/LiveScore olayı ilk satıra göre puanlanmaz. Ham defter değiştirilmedi.

Sabit ana dal örneğinde 655 ham sonuçtan 49 gollü maçın kanıt etiketi olmayan ESPN 0–0 devresi maskelendi. Bu 49 maçın tamamının 90 dakika skoru korunuyor. Bu bir yanlış-skor iddiası değil, eksik kanıt tespitidir.

### Tur 14 — Önceki ESPN devrelerinin tekrar doğrulanması

- `espn_devre_teyit.py` varsayılan olarak yalnız denetim yapar. Kaynağın açık olay kimliği, kesin başlama saati, sıralı takım adları, maçın tamamlandığı aşama ve 90 dakika skoru aynı olmalıdır. Devre ancak bütün golleri uzlaştıran kanıtla kabul edilir.
- Yazma açıkça seçilirse ham satır korunur, devre doğrulaması ayrı gözlem saatiyle eklenir. Mevcut doğrulanmış devre ve çelişkili kayıt üzerine yazılmaz; ikinci çalışma aynı kaydı yeniden eklemez.

### Tur 15 — Aynı maçlarda devre ölçümü

- Kör testte iki motoru karşılaştıran tam skor tablosu artık iki tarafta da aynı maçta, aynı devrede, geçerli ilk üç skoru arar. İki ayrı maç kümesinin aynı sayıda kayda sahip olması ortak örneklem sayılmaz.
- 49 devre teyidi sonrası aynı dondurulmuş tahminlerde 536 maçın 494'ü yerine 536'sının devresi ölçülebildi; bu kör test kümesinde 42 ek doğrulanmış devre var. Sabit referansla eşleşen İY X örneklemi 234 → 252, gerçekleşen 70 → 88. MS X ortak örneklemi 252, gerçekleşen 66; ikisi de değişmedi.
- Tek başına Yarı Motoru İY tam skor ilk tercihi 110/448 → 143/490. Bu değişiklik yeni doğrulanmış sonuçların kapsama girmesidir, model iyileşmesi veya bahis getirisi değildir. İki modelin girdi olarak kullandığı fiyatlardan türetilen sabit referans, gerçek devre kotasyonu değildir.

### Tur 16 — Meta eğitiminde devre kanıtının zamanı

- Devreye bağlı pazarlar için öğrenme örneği ancak devre kanıtı karar anından önce biliniyorsa kullanılır. Sonradan doğrulanan devre, maç sonu skorunun eski kayıt saatine geri taşınmaz. Eksik/geçersiz devre kanıt saati eğitim için yeterli değildir.
- Maç sonu kaydının ilk doğrulanmış saati çelişkisiz kopyalardan korunur. Pro/Kapanış 1X2 harmanı ve Meta'nın tam maç pazarları devre doğrulamasının saatini beklemez. Geçmiş kör skor tablosu ise bugün doğrulanabilen sonuçlarla eski, sabit tahminleri puanlamaya devam eder.

### Tur 17 — Nesine pazar ve kayıt saati kanıtı

- Aynı pazar kimliğinin askıdaki satırı, başka bir açık satır yüzünden oynanabilir fiyat olarak çıkamaz. Açık kopyalar çelişiyorsa pazar atlanır. Bilinen ikinci yarı/çifte şans kimlikleri ilk yarı olarak tahmin edilmez.
- Yeni karşılaştırma satırları pazar durumunu taşır. Piyasa raporu, Meta ve ileri motor kıyası kapalı/eski veya eksik vektörleri kullanmaz; motorun türetilmiş adil oranı Nesine oranı yerine konmaz.
- Kıyas saati kayıt saatinden sonra olamaz. Sabit defterde zaman damgası bulunan 2.420 kaydın 311'i bu sırayı ihlal ediyordu. Ham kayıtlar düzeltilmiş ya da yeniden tarihlenmiş gibi gösterilmez. Canlı avantaj/eşik kuralları değişmedi.

### Tur 18 — Yerel Nesine yedeği eski kapalı pazarı canlandırmaz

- Canlı bülten okunamazsa yedek, geçmiş kapanış nesnesinden eski grupları birleştirmez; aynı maç için en son tek tam satırı okur. Son turdan yeni, gelecek tarihli veya aynı anda çelişkili satır kullanılmaz.
- Yeni durum dosyası, son başarılı turdaki değişmemiş oranları yeniden yazmadan maç kimliği, başlama ve grup vektörünü eşleştiren kanıt özeti taşır. Eski durum dosyası bu kanıtı vermiyorsa yalnız kendi gözlem saati güncel satır kabul edilir.
- Depodaki 12:07 UTC sabit durum dosyasıyla eski yedek 81, yeni korumalı yedek 18 maç döndürdü. Kalan maçlarda önceki satırdan taşınan dört 2,5 seçim oranı artık yer almıyor. Bu yalnız erişim hatası anındaki arşiv davranışıdır; canlı bülten kapsamı veya başarı ölçümü değildir.

### Tur 19 — Haftalık karnede Nesine kapanış gözlemi

- Kaydedilen seçimle bülten gözlemi aynı Nesine koduna (kod yoksa defter kimliğine) ve tam başlama saatine ait olmalı. Saatlik satırda gerçek bülten gözlemi ve sağlayıcının maç saati yoksa satır ölçülmez. Gözlem seçimden sonra, başlangıçtan kesinlikle önce olmalı.
- Sık ve saatlik kayıt arasında en yeni gözlem kullanılır. Bu görüntüde bulunmayan bir pazar eski kayıttan taşınmaz; aynı anda çelişen fiyatlar reddedilir. Son 20 dakikadan daha eski oran, kapanış göstergesi yerine son gözlem olarak ayrılır. Son 20 dakikadaki oran da son görülen fiyattır, kesin kapanış fiyatı değildir.
- `c3957d1` arşivinde dört tekil değerli seçimin üçünde önceki karne Nesine kapanışı hesaplıyordu. Yeni kuralda üçü de ölçüm dışında; keskin referans CLV kapsamı (1 seçim) ve seçim sayısı değişmedi. Geçen tam haftada Nesine örneklemi 2 → 0. Bu bir ölçüm düzeltmesidir, model başarısında değişim değildir.

### Tur 20 — ESPN sonucunun maç saati ve gözlem zamanı

- İleri defter sonucu için ESPN adayları tahmindeki tam başlama saatiyle süzülür. Genel takım eşleştiricisinin 20 dakikalık toleransı burada kullanılmaz. ESPN özetinde farklı bir maç saati veya olay kimliği varsa sonuç reddedilir. Yeni ESPN satırı sağlayıcı saatini ayrıca kaydeder; okuyucu bu açık kanıt tahmin saatine ters düşüyorsa sonucu ölçmez.
- ESPN sonucu çekim turunun başlangıç saatine değil, yanıtın alındığı saate yazılır. Böylece o arada üretilen bir tahmin, sonucu önceden bilmiş sayılarak eğitilemez. Tekrar kullanılan yanıtın gözlem saati ileri alınmaz.
- Sabit `9663b6a` arşivinde 273 kanonik ESPN sonucu önceki şemadaydı (ayrı sağlayıcı saati yok); geriye dönük olarak teyit edilmiş sayılmadı ve ham kayıtlar değiştirilmedi. Aynı defterde 645 mevcut tahmin–sonuç eşleşmesi değişmedi. Yeni kural dört regresyonla, kırmızıdan yeşile, doğrulandı.

### Tur 21 — Nesine seçim ve uyarılarının ileri ölçüm kanıtı

- Günlük seçim satırı Nesine bülteni, kullanılan model/referans ve varsa gol referansının gerçek maç saatini taşır. Bülten gözlem saati kanıt varsa eklenir. Alanlardan biri defterin başlama saatiyle çelişirse veya girdi seçim saatinden sonraysa seçim yazılmaz. Geçmişte kanıtı olmayan satırlara geriye dönük zaman eklenmedi.
- Uyarının başarı defterine bağlanması için tekil tahmin ve tam maç saati gerekir. Uyarı satırında kullanılan referansların gözlem ve başlama saatleri saklanır; kanıt çelişirse uyarı kaydı kalır, başarı hesabına bağlanmaz. Bildirim tetikleri, eşikler ve gönderim yolları değişmedi.
- Ölçüm reddedilen satırı tekilleştirmeden önce atar; böylece ilk çelişkili kayıt daha sonra geçerli kaydı engellemez. `d2ea7f4` sabit arşivinde 680 ölçüme uygun günlük seçim (581 sonuçlanmış) ve 1 henüz sonuçlanmamış bağlı uyarı değişmedi. Dört negatif regresyonda eski davranış üretildi ve düzeltildi.

### Tur 22 — Global kapanış kaydı ve Nesine fiyat hareketi

- Global kapanış arşivi, MS ve 2,5 oranlarının gerçek sağlayıcı maç saatini ayrı saklar. Saat uyuşmayan kaynak, diğer pazarın geçerli fiyatını düşürmez. Aynı pazarda aynı gözlem anında iki farklı vektör varsa son yazılan seçilmez. Ham arşiv ve canlı tahmin kuralları değişmez.
- Nesine hareket paneli, mevcutsa bültenin gerçek gözlem saatini kullanır, daha sonra yazılan saati yeni fiyat gözlemi saymaz. Maç saati çelişen, açık olmadığı belirtilen ve aynı uç gözlemde çelişen fiyatları hareket hesabına almaz. Zaman kanıtı olmayan eski kayıtların saati yeniden yazılmaz.
- Sabit `6b13343` arşivi: 7.459 keskin fiyat satırı, MS 747 ve 2,5 630 kapanış kapsamı; 8.395 Nesine hareketi. Kapsam sayıları değişmedi. Dört sentetik regresyonda yanlış saat, eşzamanlı çelişki ve kayıt/gözlem saati farkı sınandı.
- Aynı yardımcıyı kullanan isteğe bağlı keskin oran kaydı ve ilk 11 raporu da beklenen fikstür saatini geçirir. Kullanıcının bilgisayarındaki görevler veya zamanlama değiştirilmedi.

### Tur 23 — İlk 11 ile fiyatın aynı maça ve ana ait olması

- ESPN pano ve maç özeti, tahmindeki tam başlama saatine uymalı. Özet başka bir olay kimliği döndürürse gözlem alınmaz. Özet maçın başladığını söylüyorsa eski pano “maç önü” diye üstün tutulmaz. Ham ilan edilmiş kadro ve etkisi hesaplanan tahmin ayrı kalır.
- İlk 11 güncellemesi, MS ile 2,5 fiyatını doğru sağlayıcı saatiyle ayrı seçer. Kadro için kabul edilen zaman sınırından sonra görülen herhangi bir girdiyle (MS erken, 2,5 geç olsa bile) ikinci kez kadro etkisi uygulanmaz. Aynı anda çelişen vektörler seçilmez; Nesine fiyatı keskin referans olarak alınmaz.
- Başarı raporunda gözlemin kayıt saatinden sonra olması, ESPN maç saati çelişkisi ve geç 2,5 girdisi elenir. Eski arşive yeni kanıt yazılmadı: sabit `ec89258` üzerinde 235 ham satır, 205 ölçüme uygun kayıt ve 6 uygulanmış güncelleme aynı kaldı. Bu sayıların eşitliği model geliştirmesi kanıtı değildir.

### Tur 24 — İlk 11 geçmişinde tekil ve doğrulanmış maçlar

- Aynı ESPN olay kimliği 10 maçlık pencereye bir kez girer. Saat, takım sırası veya bitiş durumu çelişen kopyalar dışarıda kalır. İptal, devam, yalnız genel `completed` etiketi veya gözlemden 90 dakika bile önce başlamamış maç, geçmiş kadro örneği değildir. Son koşul olası çakışmayı eler, kesin bitiş saati üretmez.
- Maç özeti doğru olay kimliğini, fikstür saatini, tamamlanmış durumu ve beklenen sıralı takım kimliklerini doğrulamalı. Geçmiş önbellekte bunlar yoksa yeniden kaynak okunur; eski dosya tek başına kanıt sayılmaz. Girdi kesiti güncel ilk 11'in gözlem anından geriye bakar.
- Tek ESPN maçının beş tekrarından eski kod 5, yeni kod 1 örnek çıkarıyor; böylece en az 5 farklı geçmiş maç koşulu sağlanmıyor. Bu ağsız karşı örnektir; canlı veri kapsamı veya başarı artışı iddiası değildir.

### Tur 25 — Pro ve Kapanış için aynı karar penceresi

- Ortak 1X2 raporu aynı maç saatini, iki kaydın da başlama saatinden en az 60 dakika önce yazılmasını ve kayıtlar arasında en fazla 5 dakika olmasını şart koşar. Bir tahmin girdisi kendi kayıt saatinden sonraysa çift elenir. Öğrenen karışımlar yalnız o çiftin karar anından önce öğrenilmiş sonuçları kullanır. Genel rapor ve panel aynı hesaplamayı paylaşır; bu kısıtlar canlı motorları veya seçim eşiklerini değiştirmez.
- Sabit `089db2c` arşivinde önce 168 ortak maçta Pro 90, Kapanış 91 doğru (log-loss 0,9793 / 0,9527). Eşit pencereye giren 66 maçta Pro 40, Kapanış 35 doğru (0,9119 / 0,9233); aynı 66 maçta öğrenen lineer 37, Log-Pool 35 doğru. Bu farklı bir örneklem, model iyileştirmesi veya genel üstünlük kanıtı değildir.
- Arşivdeki standart Pro tahmini yalnız 1X2 içerir. Başka pazarlar için aynı kararı iki motordan dondurulmuş olarak kaydetmeden bu tablonun sonuçları genellenmez.

### Tur 26 — Gol pazarlarını eşit koşullarda ileriye dönük ölçme

- Yeni standart Pro tahminlerinin maç önü satırına kendi skor modelindeki 1,5 / 2,5 / 3,5 / 4,5 gol, karşılıklı gol ve ev/deplasman 1,5 takım golü olasılıkları eklenir. Kapanış'ın mevcut tahmininde bulunan 4,5 de ileri deftere alınır. Gerçek oran uydurulmaz; eski defterdeki maçlar bugünden yeniden tahmin edilmez.
- Panel, her pazar için ortak doğrulanmış sonucu ve iki maç önü tahmini aynı karar penceresinde ölçer (başlamaya en az 60 dk, kayıt farkı en çok 5 dk). Alt/Yok, Üst/Var'ın tümleyenidir; aynı maç iki kez sayılmaz. 1X2 ve Yarı ayrı kalır; canlı seçim kuralları değişmez.
- Ağsız gerçek motor denemesinde tek yeni maç satırına yedi pazar da yazıldı. Sabit `70fcbec` arşivinde 171 eski Pro satırı var, hiçbiri yeni gol olasılıklarını taşımıyor; yedi pazarın da geçmiş ileri kıyas örneklemi 0. Sonraki normal koşularda oluşan kayıtlar sonuçlandıkça sayı artabilir; canlı kazanç iddiası değildir.

### Tur 27 — Aynı turda araştırma amaçlı ortak kayıt

- Sabit `58a7436` defteri: 170 ortak maçtan 67'si aynı karar penceresinde; 102'sinde kayıtlar 5 dakikadan uzak, biri maçtan önceki 60 dakikalık son bölümde. Sonuçlanmış 168 ortak maçta dağılım 66 / 101 / 1. Kontrol anında yayımlanmış son normal ileri defter turu 12:42 UTC, gol alanı olan yeni Pro satırı yoktu.
- Standart Pro'nun yeni bir maç kaydı oluşturduğu turda aynı maçın güncel, sağlayıcı başlangıç saati doğrulanmış keskin oranı deftere girdiyse, yalnız ölçüm için bir Kapanış tahmini hesaplanıp aynı Pro satırına eklenir. Eski ilk tahmin, seçimler ve ham fiyatlar değiştirilmez. Geç, eski veya başka saatin fiyatı kullanılmaz. 2,5 kaynağı doğrulanamazsa eşzamanlı kopya yalnız 1X2 taşır.
- Panel, ilk Kapanış kaydıyla eşleşenleri, eşzamanlı araştırma eşleşmelerini, pencere dışını ve Pro kaydı olmayanları ayrı sayar. Doğrulama ağsız; GitHub iş akışı elle çalıştırılmadı.

### Tur 28 — Değişmeyen oran ile eski gözlemin ayrılması

- Fiyat defteri oran vektörü aynı kalsa bile kaynağın yeni gözlem zamanını kaydeder. Aynı gözlemin sonraki turda tekrar okunması yeni satır üretmez. Bu ayrım sentetik bir tekrar testiyle sabitlendi; seçim kurallarında değişiklik yok.
- Sabit `f9229db` defterinde aynı maç ve kaynak serisinde ardışık 1X2 vektörü değişmeden gözlem zamanının ilerlediği 1.280 kayıt var. Bu, yeni gözlemin fiyat değişmediği için kaybolmadığını gösterir; yeni Pro/Kapanış eşleşmesi veya isabet kanıtı değildir.

### Tur 29 — Pro tahmini çıkmadığında nedeni sayma

- Normal ileri koşu `calisma.jsonl` satırına araştırma amaçlı `pro_kapsam` ekler. Gelecek tekil maçları daha önce Pro kaydı var, lig kodu yok, sezon dosyası yok, lig geçmişi yetersiz, takım eşleşmedi, motor tahmin döndürmedi, maç başlamadan kayıt tamamlanmadı ve yeni kayıt olarak ayırır. Tek geçmiş takım maçı ve eşzamanlı Kapanış, yalnız yeni kayıtların alt sayılarıdır. Önceki `pro` sayısı ve tahmin politikası korunur.
- Sabit `d600352` defterinin 13:25 UTC salt okunur denetiminde 36 gelecek maçtan 35'inde standart Pro lig kodu yoktu; birinde Pro zaten kayıtlıydı. 35 maçın 24'ünde bülten lig adı defterde vardı, 11'inde o da yoktu. Lig adı olması, o lig için eğitim verisi veya doğru eşleşme kanıtı değildir. Bu, tüm Nesine bülteni veya yeni normal koşu sayısı değildir.

### Tur 30 — Standart Pro kapsama açığı ile gerçek arşiv boşluğunu ayırma

- Aynı 35 maçta, karar anından önce yayımlanmış 13:11 UTC referans kesitinde tam başlama saati ve sıralı iki takım kesin eşleştiğinde desteklenen standart Pro lig kodu yok; genişletilmiş Pro'nun doğruladığı Arjantin/MLS referansı da yok. Sayısal sağlayıcı yarışma kimliği, standart sezon kodu değildir. Standart Pro'ya sessizce bir lig kodu eklenmedi.
- Mevcut İlk Motor arşiv çözümleyicisi: 5 maçta yarışma ve her iki takımın yeterli geçmişi bulundu; 9 maçta takım kimliği çözülemedi; 6 maçta en az bir takım için dört geçmiş maç bulunmadı; 4 maç (iki Portekiz, iki Hollanda kupası) bu çözümleyicide yarışma arşiviyle bağlanmadı; 11 maçta tahmin satırı bülten lig adı taşımıyordu. Son iki grup için bütün kaynaklarda veri yok sonucu çıkarılamaz.
- İlk Motor'un kaynakla doğrulanmış beş eşleşmesi, standart Pro'nun aynı veriyi kullandığı ya da tahmin ürettiği anlamına gelmez. Sonraki araştırma, bu beş maçın veri yolunu ayrı tutmalı; kupa maçlarına takımlarından yola çıkarak farklı bir lig atanmamalı.

### Tur 31 — Standart Pro lig kodunu maç kimliğine bağlama

- İleri kayıt yeni maçlarda standart Pro'ya ayrı `pro_lig` kanıtı verir. Aynı tam başlama saati ve sıralı iki takım kimliğine uymayan kaynak, grup içinde kalsa bile kod veremez. İki kabul edilebilir kod çelişirse sonuç boş kalır. Kupa, play-off ve benzeri ayrı yarışma etiketi, lig arşivine işaret etse de standart Pro eğitim kodu sayılmaz.
- Eski `lig` alanı, İlk Motor'un arşiv kuralları, Kapanış/Yarı girişleri ve seçimler değişmez. Yeni Pro kaydı eski defterdeki açık kupa etiketini normal lig olarak kullanmaz; eski satırlar yeniden yazılmaz.
- İskoçya Lig Kupası bağlamından SC0 gelmesi, on dakika farklı başlama saatinden T1 gelmesi ve aynı maç için E0/T1 çatışması ağsız testlerle sınandı. Sınırlı eski arşiv kontrolünde 762 tekil maç önü satırında aynı anda lig kodu ve işaretlenen ayrı yarışma etiketi bulunmadı; canlı bir yanlış tahmin belgelenmiş değildir.

### Tur 32 — Standart Pro eğitiminde tek maç, tek skor

- Sezon dosyası içinde tarih ve tam sıralı takım çiftine göre tekrarlar tekilleştirilir. Aynı maçın geçmiş skorları çelişirse maç eğitimden çıkarılır; eksi skor ve karar günü/gelecek tarih kabul edilmez. Eşleşme için takım adı benzerliği kullanılmaz. Ham arşiv ve önceki tahminler değiştirilmez.
- Skor uzlaşıyorsa, yalnız birlikte gözlenen, sonlu ve negatif olmayan bir xG çifti taşınır. Farklı geçerli değerler çelişiyorsa xG kaldırılır, skor korunur. İki ayrı eksik kayıttan yeni xG çifti kurulmaz.
- Sabit `ab7d4cc` örneğinde 22 sezon dosyasının 3.280 geçmiş eğitim maçı bu denetim öncesi ve sonrasında birebir aynı. Bu dosyalarda skor çelişkisi veya tekrar bulunmadı; etkiler sentetik olumsuz testlerde doğrulandı. İlk normal ileri kayıt 13:42:35 UTC: 39 gelecek maç, 38 standart lig kodu eksik, 1 önceki Pro kaydı, sıfır yeni Pro/eşzamanlı Kapanış ve 39 fiyat satırı.

### Tur 33 — Güney Afrika Premier Lig araştırma uygunluğu

- [Resmî Betway Premiership fikstürü](https://www.psl.co.za/tournament/betway-premiership/) Polokwane City–Golden Arrows maçını 16 Aralık saat 18:00 Güney Afrika yerel saatiyle listeliyor. 16:00 UTC, defterdeki tam başlama saatiyle aynı. Maç henüz başlamadan yayımlanmış sabit `57d9d16` arşiv nesnesinden yalnız `espn/rsa.1` ve 1 Ağustos sonrasındaki bitmiş lig maçları alındı; 86 kayıt, iki takım için 11'er maç ve en yeni takım maçları 5 Aralık. Eski alternatif kaynak mevcut sezon için kayıt vermiyor.
- İki takımın [Polokwane City](https://psl.co.za/club/Polokwane_City?league=betway-premiership) ve [Golden Arrows](https://psl.co.za/club/Golden_Arrows?league=betway-premiership) resmî sayfalarındaki altışar yakın skorun 12'si de arşivle aynı. Sabit 86 skorla çevrimdışı Pro çalıştı, bir geçerli 1X2 olasılık vektörü üretti; tahmin defterine, alarm veya seçimlere hiçbir şey yazılmadı.
- [PSL puan tablosunda](https://www.psl.co.za/tournament/betway-premiership/) toplam oynanan maç 93 (takım maç toplamı / 2); arşivde 86, fark 7. [Resmî sonuç sayfasında](https://psl.co.za/matchcentre?type=results) arşivin 9 Aralık kesiminden sonra 15 Aralık'a ait beş bitmiş maç doğrulandı. Kalan iki fark tekil sonuçla açıklanmadan tamamlanmış veri iddiası yok; ertelenen maçlar eklenmez. Pilot etkinleştirilmedi, ileri ölçüm veya başarı sonucu üretilmedi.

### Tur 34 — Güney Afrika skor açığının tamamını uzlaştırma

- Resmî PSL sonuç sayfasındaki 93 bitmiş lig maçı, tarih, sıralı takım ve maç sonu skoruyla sabit 86 satıra karşı tek tek kıyaslandı. Sayı tutturmak için sonuç tahmin edilmedi. İki kaynaktaki doğrulanmış takım gösterimlerinden yalnız FC yazım farkı normalleştirildi; 86 ortak skor aynı, çelişki yok, 7 eksik tekil sonuç var.
- Önceki turdaki beş 15 Aralık sonucuna ek olarak açık kalan iki sonuç 28 Kasım'dan: [Kruger United–Mamelodi Sundowns 1–5](https://psl.co.za/matchcentre/detail/2674063-kruger-united-vs-mamelodi-sundowns) ve [Chippa United–Kaizer Chiefs 1–0](https://psl.co.za/matchcentre/detail/2674061-chippa-united-vs-kaizer-chiefs). Yedi resmî olay bağlantısı ve gerçek denetim saati [araştırma kaydında](../reports/research/psl-archive-reconciliation-2026-12-16.json). Bu saat eski Pro kararına geri taşınamaz.
- Bu kayıt yalnız araştırma sonucu; veri toplama işi, seçimler, tahmin defteri ve Pro kapsamı değişmedi.

### Tur 35 — PSL ek skorları için gözlem zamanı kapısı

- Ağsız ve yalnız araştırma amaçlı `python -m quantfoot.evaluation.psl_archive_research RAPOR SABIT_ARSIV --as-of UTC` sayım yapar; hiçbir defter yazmaz, motor veya workflow tarafından çağrılmaz. Sezon/kaynak kapsamı, sabit Git blob kimliği, arşiv yayın saati, resmî olay bağlantısı, FT durumu ve tekil maç kimliği doğrulanır. Çelişkili skor, aynı olayın başka maça bağlanması ve arşivde zaten olan bir maçın eksik diye sunulması reddedilir.
- Gerçek sabit örnekte 13:42:35 UTC karar kesitinde 86 kayıt uygun, 7 ek gözlem daha sonra görüldüğü için dışarıda. 14:04:30 UTC gözlem saniyesinin kendisinde de ekler kabul edilmez; sonraki saniyede araştırma sayısı 93. Bu koşul yalnız zaman ve arşiv uygunluğudur, tahmin performansı veya pilot onayı değildir.

### Tur 36 — Skor arşivinin yayın boşluğu ve kaynak hata koruması

- Hedeflenen iki günü [28 Kasım ESPN lig uç noktası](https://site.api.espn.com/apis/site/v2/sports/soccer/rsa.1/scoreboard?dates=20261128&limit=200) ve [15 Aralık ESPN lig uç noktası](https://site.api.espn.com/apis/site/v2/sports/soccer/rsa.1/scoreboard?dates=20261215&limit=200) üzerinden salt okunur denetledik. İki gün de başarılı; PSL'deki yedi skorun 7'si bugün ESPN'de aynı. Bağımsız olay kimlikleri ve gerçek ikinci gözlem saatleri araştırma raporuna eklendi. Bu, ESPN'in daha erken bir tarihte ne döndürdüğünü ispatlamaz.
- Yürürlükteki GitHub tanımlarında `maclar.csv.gz` dosyasını yazan planlı iş bulunmadı. Oran işi fiyatları, ileri kayıt işi kendi ayrı defterini yazar; `arsiv_guncelle.py` adlı manuel tamamlayıcı farklı bir dosya (`matches.csv`) yazar ve ESPN eşleme listesinde `rsa.1` yok. İki adımlı geniş arşiv tarama/birleştirme betikleri mevcut fakat normal oran işine bağlı değil. 15 Aralık arşiv blobu değişmemiş; 28 Kasım'daki iki eksik için ilk toplama gününün ham yanıtı yok, o günkü tekil neden bilinmiyor.
- Manuel ESPN lig tarayıcısı artık açık bitiş aşaması olmayan sonucu FT diye yazmaz. Geçersiz/ulaşılamayan sayfa, başarılı boş gün sayılmaz; başarısız gün veya çelişkili olay kimliği varsa önceki dosya korunur. Arşiv birleştiricisinde uzatma/penaltı sonucu 90 dakika skoru olmaz. Zamanlama, canlı kapsam ve sıkıştırılmış skor arşivi değiştirilmedi.

### Tur 37 — PSL ve ESPN skor kapsamını ayrı sayma

- [Araştırma çıktısı](../reports/research/psl-espn-coverage-2026-12-16.json) Güney Afrika Premier Lig'de açıkça seçilmiş yedi sonuç gününü karşılaştırır: 28 Kasım ve 4, 5, 6, 8, 9, 15 Aralık. PSL ve ESPN listelerindeki 15 maçın tümü tarih, sıralı takımlar ve 90 dakika skoruyla örtüştü. Tek kaynakta kalan maç, skor çelişkisi veya erişilemeyen gün yoktu. Bu, ESPN'in tüm sezon kapsamı değildir.
- Tam sezonu tek ESPN tarih aralığında istemek 400 döndürdü, “0 maç” sayılmadı. Sınırlı günlük sorguların gözlem saatleri ve kaynakları raporda. Salt okunur karşılaştırıcı “erişilemedi” ile “başarılı ama boş” günleri, tek kaynaktaki maçı, skor çelişkisini, geçersiz FT girdisini ve bir olay kimliğinin iki fikstüre bağlanmasını ayrı sayar. Bu kod hiçbir otomatik iş akışına veya tahmin motoruna eklenmedi.
