# Derin veri kaynakları — 14 Aralık 2026

Durum: kaynak ve şema araştırması; üretim entegrasyonu yok. AGENTS.md kapsam kuralı geçerli:
yalnız doğrulanmış erkek futbolu, ücretsiz/izinli kaynaklar, erişim engelini aşma yok.

| Kaynak | Lisans / sınır | Karar |
| --- | --- | --- |
| [11footy](https://github.com/fm-devlab/11footy-dataset) | CC BY-NC 4.0, kaynak adı 11footy | Yerel ticari olmayan araştırma; ham veri repoya eklenmez |
| [Availability Data](https://github.com/withqwerty/availability-data) | Transfermarkt kökenli; araştırma amaçlı açıklama, yeniden dağıtım hakkı belirsiz | Lisans ve veri zamanı doğrulanana dek entegrasyon yok |
| [Wyscout / Pappalardo](https://figshare.com/collections/Soccer_match_event_dataset/4415000) | CC BY 4.0; atıf gerekli | Tarihsel olay araştırması; kapsam ve veri kalitesi ayrı denetlenecek |
| [Fjelstul English Football](https://github.com/jfjelstul/englishfootball) | CC BY-SA 4.0; atıf ve paylaşım koşulları | Ayrı tarihsel arşiv adayı; mevcut 655 bin+ maçla eşleştirilmeli |
| [Global Sports Archive](https://en.globalsportsarchive.com/) | Otomatik toplama / yeniden kullanım izni doğrulanmadı | Otomatik çekim kapalı |
| [TFF](https://www.tff.org/Default.aspx?pageID=328) | Resmi kaynak; otomatik kullanım hakları ayrıca kontrol edilmeli | Açık sayfalar üzerinden araştırma |

## İlk teknik adım

11footy kaynak deposunun VDF 1 schema.sql dosyası incelendi. Kullanıcı tarafından
izinli olarak yerelde indirilmiş, açılmış SQLite dosyası üzerinde:
```bash
python scripts/deep_data_audit.py /path/to/league.db --verified-men-code <verified-code>
```
Kod, her lig için iki takıma ait gözlenen geçerli xG, devre skoru, bildirilen
11 başlangıç oyuncusu ve şut istatistiği kapsamını sayar. Lig kodları kaynak
dokümanlarından erkek futbolu olarak bağımsız doğrulanmalı; hiçbir varsayılan
kod yoktur. Çıktı ham maç/oyuncu kayıtları içermez. Eksik, sıfır ve doğrulanmış
değerler birbirine karıştırılmaz. Katmanlar toplanmaz. Kapsam tamlığı, doğruluk
ve kaynaklar arası eşleşme henüz ölçülmemiştir.

İndirmeden önce lisansı, yayın sürümünü ve SHA256SUMS imzasını kontrol et.
Split dosyalar ile all dosyasını birlikte sayma. Gerçek dosya üzerinde
denetim ve örnek eşleştirme yapılmadan üretim kullanımına izin verme.
Maçtan sonra toplanan kadro, istatistik, düzeltme ve sakatlık kayıtlarını
maç önü bilgisi gibi kullanma. Yayın zamanı kanıtı olmayan özellikleri dışarıda bırak.

## Sonraki geçitler

1. İzinli örnek dosyaları yerel alanda doğrula; kapsamı lig/sezon bazında raporla.
2. Takım/yarışma kimlikleri, UTC zaman, 90 dakika skoru ve kaynak satırı eşleştirmesi;
   tekil ve çelişkili eşleşmeleri karantinaya al, arşive otomatik yazma.
3. Aynı maç ve aynı tahmin kesiminde mevcut modele karşı kronolojik ablation:
   log-loss, Brier, RPS, kalibrasyon, devre ve uç gol olayları için örneklem.
4. İleriye dönük shadow değerlendirme; mevcut modelleri ve kayıtları değiştirme.
5. Ölçülen katkı ve lisans uygunluğu kanıtlanırsa ayrı PR ile entegrasyon.

Bu PR veri indirme, canlı veri tamamlama, tahmin, oran veya motor değişikliği yapmaz.

## Gerçek veri denetimi — Premier League

[Actions gerçek veri testi #1](https://github.com/ramazanardic/futbol-dehasi/actions/runs/49244312795) başarılı.
Kaynak: 11footy, 2026-11-10 sürümü, sıkıştırılmış dosyanın SHA-256 özeti doğrulandı.
Veri aralığı: 2001-08-18–2026-11-08; 9.600 oynanmış PL karşılaşması.

| Alan | Maç sayısı | Kapsam |
| --- | ---: | ---: |
| İki devre skoru alanı mevcut (ilk yarı, ev/deplasman) | 9600 | %100 |
| İki takım için şut istatistiği raporlanmış | 9600 | %100 |
| İki takım için 11 başlangıç oyuncusu raporlanmış | 9370 | %97,6 |
| İki takımın gözlenen şutlarında geçerli xG | 1123 | %11,7 |

Bunlar alan varlığı ölçüleridir; olayların eksiksizliği veya bağımsız kaynakla doğruluk değildir.
Arşiv tarihi güncel maçları kapsamıyor. xG sağlayıcısının kendi modelidir; diğer sağlayıcıların xG'siyle özdeş sayılmaz.
Ham veri runner geçici dizininde silindi; depoya alınmadı. Kaynak imzası ayrıca doğrulanmadı; yayın API'sindeki sabit SHA-256 ile dosya bütünlüğü sınandı.
Sonraki test aynı sürümü, ayrı SHA-256 özetleri ve açık erkek lig kodlarıyla PL, LL, BL, SA, L1 için paralel çalıştırır.
Diğer lig sonuçları henüz bilinmiyor. Mevcut arşivle örtüşme ve performans katkısı ölçülmedi.

## Dört lig kapsamı — Actions #3

[Gerçek veri testi](https://github.com/ramazanardic/futbol-dehasi/actions/runs/49244567521).

| Lig | Oynanmış | İY iki skor | İki takım ilk 11 | İki takım şut | Gözlenen şut xG |
| --- | ---: | ---: | ---: | ---: | ---: |
| PL | 9600 | 9600 | 9370 | 9600 | 1123 |
| LL | 9619 | 9619 | 8421 | 8248 | 1176 |
| SA | 9389 | 9388 | 8227 | 8075 | 1202 |
| L1 | 9202 | 9201 | 8749 | 7754 | 1118 |
| Toplam | 37810 | 37808 | 34767 | 33677 | 4619 |

Bundesliga SHA-256 değeri iş akışında eksik iki karakter nedeniyle biçim denetiminden geçmedi;
resmi yayın API'sinden tam 64 karakterlik değer tekrar alındı. Sonuç henüz yok. Bütünlük denetimi atlanmadı.
Bu toplamlar arşivde yeni maç veya doğrulanmış istatistik doğruluğu anlamına gelmez.


## Beş lig arşiv karşılaştırması — Actions #10

[Gerçek veri testi](https://github.com/ramazanardic/futbol-dehasi/actions/runs/49245343238) başarılı.
VDF normal süre skoru yalnız uzatma oynanmışsa ayrı alanlarda tutulabildiğinden yerel ligler için
belgelenmiş final skoruna kontrollü dönüş eklendi; eksik tek skor, uzatma veya seri penaltı göstergesinde bu dönüş yapılmaz.

| Lig | Oynanmış | Kesin anahtar + MS uyumlu | İY eksik aday | Eşleşmeyen | MS çelişki | İY çelişki |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| PL | 9600 | 3653 | 138 | 5608 | 339 | 138 |
| LL | 9619 | 4828 | 2537 | 4779 | 12 | 0 |
| SA | 9389 | 7125 | 1312 | 2263 | 1 | 0 |
| L1 | 9202 | 6330 | 2112 | 2867 | 5 | 0 |
| BL | 7738 | 5030 | 3424 | 2708 | 0 | 3 |
| Toplam | 45548 | 26966 | 9523 | 18225 | 357 | 141 |

İY eksik ve İY çelişki, MS uyumlu grubun alt kümeleridir. Geçersiz kaynak satırı: 0.
Bundesliga kapsamı: 7738 İY, 7518 kadro, 7432 şut, 1017 gözlenen xG; beş lig toplamı
45546 İY, 42285 kadro, 41109 şut, 5636 gözlenen xG.
9.523 İY kaydı yalnız adaydır; tarih/kimlik ve bağımsız skor doğrulaması, lisans ve eğitim kesim tarihi kontrolü gerekir.
Premier League'deki 339 MS ve 138 İY çelişkisi özellikle araştırılmalı; hangi kaynağın yanlış olduğu henüz belirlenmedi.
Eşleşmeyen 18.225 satır yeni maç değildir. İkinci tanı aşaması, ad yazımı ve ±1 gün farkıyla aynı skoru taşıyan
tekil ve çoklu adayları sayar, kesin eşleşme grubuna eklemez. Bu aşamanın gerçek veri sonucu bekleniyor.


## Kaynaklar arası skor karşılaştırması

[Actions #13](https://github.com/ramazanardic/futbol-dehasi/actions/runs/49245746745): 5933 tekil normalizasyon adayı, 12292 eşleşmesiz.
[Actions #15](https://github.com/ramazanardic/futbol-dehasi/actions/runs/49246446547): 357 MS çelişkisinin tamamı geniş arşivde,
178 iç arşiv çelişkisi, 179 kaynak skoru hiçbir arşiv alternatifiyle uyuşmuyor. 9523 geçerli İY eksik adayı.
[Actions #18](https://github.com/ramazanardic/futbol-dehasi/actions/runs/49246752394): Fjelstul İngiltere referansı,
339 PL çelişkisinin tamamında 11footy skorunu destekledi. Ortak kaynak kökeni ihtimali nedeniyle kesin bağımsız doğrulama değildir.

İY doğrulaması için [Pappalardo et al. 2019, Wyscout, CC BY 4.0](https://doi.org/10.1038/s41597-019-0247-7),
2017/18 sezonu beş erkek üst ligi (1826 maçlık yayımlanmış kapsam) kullanılıyor. Kaynak dosyaları
[koenvo aynası](https://github.com/koenvo/wyscout-soccer-match-event-dataset/tree/ebc4c54c1093c420a81ce442c69e4186fab33bb4/raw_data)
üzerinden sabit commit ve blob özetleriyle sınanır. Takım adı ve yerel tarih tekil eşleşmelidir, skor kimlik anahtarı değildir.
İY ve MS uyumu ayrı sayılır. Gerçek test sonucu henüz yok; 2017/18 dışı adayları doğrulamaz.

[Football-Data kullanım koşulları](https://www.football-data.co.uk/data.php) (14 Aralık 2026):
ücretsiz veri özel bireysel kullanım için, otomatik bot/scraper/AI kullanan ticari veya veri eğitim ürünleri için değil.
Yeni otomatik indirme eklenmedi. Mevcut kaynak kullanımları ayrı lisans denetimi gerektirir.


## Wyscout karşılaştırması — Actions #22

[Gerçek veri testi](https://github.com/ramazanardic/futbol-dehasi/actions/runs/49247297748) başarılı.

| Lig | Tekil kimlik eşleşmesi | MS uyumu | İY+MS uyumu | İY uyuşmazlığı | Eksik İY adayı iki skor uyumu |
| --- | ---: | ---: | ---: | ---: | ---: |
| PL | 380 | 380 | 379 | 1 | 6 |
| LL | 182 | 182 | 182 | 0 | 2 |
| SA | 342 | 342 | 342 | 0 | 47 |
| BL | 90 | 90 | 90 | 0 | 7 |
| L1 | 156 | 156 | 155 | 1 | 6 |
| Toplam | 1150 | 1150 | 1148 | 2 | 68 |

Yayınlanmış 1826 maçlık 2017/18 kapsamının 676 maçı bu kesin ad/tarih eşleşmesinde bulunamadı.
İY uyumu 1148/1150 (%99,83); bu oran seçilen ve eşleşen örneklemdir, bütün 45.548 maça genellenemez.
9.523 İY eksik adayının 68'i Wyscout ile uyumlu, kalan 9455 aday için bu karşılaştırma doğrulama sağlamadı.
Yeni tanı aşaması yalnız 2017/18 içindeki kesin eşleşmeyenlerde normalize ad adayları üretir; skoru kimlik için kullanmaz.
Ayrıca eksik İY adaylarını başlangıç sezonuna göre sayar. Sonuçlar bekleniyor. Arşiv yazımı veya motor değişikliği yok.


## Sezon açıkları ve dördüncü kaynak — Actions #25

[Gerçek veri testi](https://github.com/ramazanardic/futbol-dehasi/actions/runs/49247621784) başarılı.
9.523 eksik İY adayı: 2001/02–2009/10 5215, 2010/11–2019/20 3046, 2020/21–2026/27 1262.
2012/13 ve öncesi toplam 6617 (%69,5). En büyük sezon açıkları 2006/07 830, 2003/04 772,
2004/05 691, 2005/06 642, 2008/09 620, 2009/10 600.
Wyscout ek tanı: 154 normalize isimli iki skor uyumlu aday (SA 38, L1 116), bunların 25'i
eksik İY adaylarına ait (SA 13, L1 12). Kesin eşleşme veya bağımsız doğrulama sayılmaz.

[Football Charts açık sonuç arşivi](https://huggingface.co/datasets/Damir81/football-charts-results-goal-timing):
CC BY 4.0, 76991 maç, 92 lig, 2023–2026. Damir Devetak / Football Charts, DOI 10.5281/zenodo.22295583.
Sabit HF commit 58fb2c95c88635843e68639cad13d20d6f4b315d. İş akışı indirilen dosyanın SHA-256 değerini
raporlar; bağımsız beklenen özet henüz elde edilmedi. Sadece erkek üst lig kodları premier, spain1,
germany1, italy1, france1 ve ülke/sezon filtresi uygulanır. UTC başlangıç zamanı yerel tarihe çevrilir,
İY skoru doğrudan ht_result alanından okunur (gol dakikalarından tahmin edilmez). Ücretli API kullanılmaz.
Eski dönem açığını kapatmaz, gerçek test henüz sonuçlanmadı. engsoccerdata ve diğer eski arşivlerde
Football-Data dahil ortak kaynaklar mevcut; hak ve bağımsızlık belirsizliğinde yeni bağlantı eklenmedi.


## Football Charts ve yarı frekansı pilotu — Actions #29

[Gerçek veri testi](https://github.com/ramazanardic/futbol-dehasi/actions/runs/49248069602) başarılı.
2279 maçta iki skor uyumu, bir maçta İY eksik, 0 skor çelişkisi. Eksik İY adaylarıyla uyum:
LL 92, BL 32, toplam 124. Wyscout'un ayrı sezonundaki 68 ile toplam 192 aday; 9331 henüz iki kaynakla desteklenmiyor.
Beş runner aynı SHA-256 değerini raporladı: 08d1a0863d703550fe6e7fb1ef9faed4ea3cea95c664012373b1a1e1f159be10.
Bu gözlenen özettir; yayıncının bağımsız beklenen özetine karşı doğrulama değildir.

İlk gölge ölçüm: kesin anahtar ve MS uyumu, mevcut tekil geçerli İY etiketleri ile başlangıç kolu,
sadece iki kaynakla desteklenen eksik İY adaylarıyla genişletilmiş kol. Her test sezonunda her iki kol
yalnız önceki sezonları öğrenir, aynı mevcut test etiketleri üzerinde Brier ve log-loss hesaplar.
İY/2Y 0.5 ve 1.5 üst, İY/2Y KG, iki yarıda KG. Basit lig frekansı pilotudur, Yarı Motoru veya
maç bazlı fiyatlı tahmin ölçümü değildir. Geriye dönük kaynak erişim zamanı bilinmiyor; sonuç üretime alınmaz.
Gerçek pilot sonucu bekleniyor. 11footy ticari olmayan araştırma sınırı devam ediyor.


## Lig frekansı pilot sonucu ve gerçek motor A/B tasarımı

[Actions #32](https://github.com/ramazanardic/futbol-dehasi/actions/runs/49248549293):
4608 test maçı, 192 kaynak destekli aday. Log-loss düşen pazarlar: LL 7/7, L1 6/7, SA 4/7,
PL 3/7, BL 1/7 (21/35). Değişiklikler küçük ve çoklu karşılaştırma/güven aralığı değerlendirmesi yok;
bu basit lig frekansında gözlenen bulgu üretime geçişi desteklemez.

Yeni araştırma testi `--motor-shadow`: asıl `quantfoot.models.yari_motoru.fit_params` ve
`scripts/yari_motoru_backtest.py` fiyat ızgaralarını kullanır. Her runner kendi erkek üst liginde
ana matches.csv geçmişini baz alır; iki kolda test maçları, mevcut maç önü fiyat ızgaraları ve
skor çarpanı eğitimi aynıdır. Yalnız iki kaynakla desteklenen eksik İY adayları, geçmiş sezonlarda
etiket olarak eklenebilir. Birincil arşivde ±1 gün aynı MS skoru (takım adı farklı olsa bile) veya
normalize takım çifti varsa aday veto edilir; kaynak kimliği tekil olmalı, adaylar çakışmamalı.
Bu kasıtlı tutucu kural gerçek yeni maçları da dışlayabilir. Testte yalnız mevcut etiketler kullanılır.
İY/MS, iki yarı skor dağılımı, iki yarıda KG, her yarı KG ve 0.5/1.5 Üst, 4.5/5.5/6.5 MS Üst:
Brier ve log-loss. Çok sınıflı Brier kare hatalarının sınıflar boyunca toplamıdır.
Küresel canlı motor parametrelerine birebir denk değildir (lig bazlı yeniden eğitim).
Geçmişteki veri erişilebilirliği bilinmiyor; ticari kullanım ve ROI sonucu yok, üretim yazımı yok.
Yeni gerçek motor testi henüz doğrulanmadı. Football Charts için önceki beş runner'ın gözlediği
SHA-256 sonraki indirmelerde sabitlendi; bu bağımsız yayıncı özet doğrulaması sayılmaz.


## Gerçek motor araştırma sonucu — Actions #36

[Gerçek motor testi](https://github.com/ramazanardic/futbol-dehasi/actions/runs/49249495349)
ve [CI #675](https://github.com/ramazanardic/futbol-dehasi/actions/runs/49249495414) başarılı.

| Lig | Test maçı | Aday | Kabul |
|---|---:|---:|---:|
| PL | 2164 | 6 | 0 |
| LL | 2138 | 94 | 0 |
| SA | 2194 | 47 | 0 |
| BL | 1624 | 39 | 0 |
| L1 | 1895 | 6 | 0 |
| Toplam | 10015 | 192 | 0 |

192 adayın tamamı olası birincil arşiv çakışması veto kuralına takıldı. İki kolun 13 pazarında
fark sıfırdır; yeni veri etkisi ölçülmüş değildir. Yeni tanı birincil arşivde repo takım eşleştirme
anahtarını kullanarak tekil kimlik + İY/MS uyumunu, İY eksikliği/çelişkisini, MS çelişkisini,
çoklu kimlik adayını ve yalnız skor adayını ayrı sayar. Bu tanı veto kuralını gevşetmez.
Genişletilmiş arşivdeki çelişkiler kaynak, yarışma ve sezon bazında raporlanır; bir maç
birden çok kaynak grubunda sayılabilir. Sonuçlar bekleniyor; arşiv veya canlı parametre yazımı yok.
Temmuz başlangıçlı tarih kohortları kullanılır; pandemi sezonları resmî sezon sınırlarıyla farklılık gösterebilir.


## Köken tanısı — Actions #38

[Beş lig sonucu](https://github.com/ramazanardic/futbol-dehasi/actions/runs/49250173399):
357 MS uyuşmazlığının tamamı ESPN kökenli (PL 2013/14:337, 2002/03:2; LL:12, L1:5, SA:1).
141 İY uyuşmazlığı OpenFootball kökenli (PL 2003/04:62, 2004/05:61, 2005/06:15; BL 2025/26:3).
192 adayın 79'u birincil arşivde repo takım anahtarı ve her iki skorla uyumlu; 113'ü sadece tarih ±1
ve MS skoru adayı. Bu 113 kayıt yeni maç sayılmaz; kimlik belirsiz. Veto korunuyor.

`src/quantfoot/data/arsiv.py:dedupe` skor dahil anahtarla çalıştığı için aynı kimlikte farklı
skorları otomatik tekilleştirmiyor. Mevcut davranışın değiştirilmesi ayrı geniş kapsam testi gerektirir.
ESPN 2013/14 için salt okunur karantina simülasyonu eklendi: kohort kapsamı, kaynak uyumu,
Fjelstul desteği, kalan diğer kesin anahtarlı kayıtların skor uyumu veya boşluğu raporlanır.
Kohort silinmedi; kesin kaynaktan doğrulanmış düzeltme yazılmadı. Yeni simülasyon sonucu bekleniyor.


## Yeni öncelik: 1 Ocak 2020 ve sonrası

Kullanıcının belirlediği öncelik: 2020-01-01 dahil günümüze kadar erkek futbolunda veri kapsamını
lig, yıl ve alan bazında ölçmek; 2020 öncesi arşiv araştırması ikincil. Eski eğitim verisi silinmez.
Beş üst lig ilk örnek; Türkiye, diğer erkek ligleri ve uluslararası yarışmalar hedef kapsamıdır,
henüz denetlendikleri anlamına gelmez.

`coverage_since_2020` takvim yılı bazında kaynakta gözlenen maç sayısını, takım şut/isabetli
şut/korner/faul/ofsayt/kart, diziliş, dakika ve 22 ilk 11 oyuncusuna ait istatistik kapsamını
raporlar. Alan veya tablo yokluğu ve gözlenmeyen değerler ayrı gösterilir. Korner/faul için report
katmanı kullanılır; feed sıfır stub'ları veri sayılmaz. xG gözlenen şut verisi tam şut kapsamı değildir.
Resmi fikstür evreni, tüm oyuncular/değişiklikler, sakatlık, ceza, oran, npxG/xGOT ve zaman damgalı
maç önü veri kapsamı ayrı inceleme gerektirir. 2020+ sonuçları henüz doğrulanmadı.


## 2020+ ilk beş lig sonucu — Actions #45

[Gerçek veri denetimi #45](https://github.com/ramazanardic/futbol-dehasi/actions/runs/49251115079)
ve [CI #695](https://github.com/ramazanardic/futbol-dehasi/actions/runs/49251115077) başarılı.
Kaynakta gözlenen 12071 oynanmış maç (PL 2561, LL 2599, SA 2602, BL 2069, L1 2240).
Takvim yılı 2020:1570, 2021:1988, 2022:1690, 2023:1920, 2024:1717, 2025:1736, 2026:1450.
2026 yalnız 8 Kasım'a kadardır; tüm maçların varlığı veya doğruluğu kanıtlanmadı.
İY skor, şut, isabetli şut ve kart alanı 12071; korner/faul 12070, diziliş 12065,
22 ilk 11 oyuncusunun dakikası 12049, oyuncu asist/şut/isabetli şut/faul/sarı kart 12040,
iki takımda gözlenen xG 11991, 22 oyuncu kilit pas 11805, ofsayt 11675.
Bunlar araştırma kaynağı kapsamı, Futbol Dehası ana veri tabanı kapsamı değildir.

Yeni çalışma: pas, isabetli pas, orta, uzun top, müdahale, top kesme, uzaklaştırma,
kurtarış ve topa sahip olma alanlarının gözlenme denetimi; ayrıca 9 ayrı erkek ligi/kupası
(Championship, Ligue 2, 2. Bundesliga, Serie B, Segunda, UCL, UEL, UECL, UEFA Super Cup).
`deep-data-recent-expansion` yalnız sabit yayın parçası ve yayıncı SHA-256 doğrulaması ile
2020 sonrası kapsama bakar; tekil yarışma kodu ve metadata kontrolü başarısızsa durur.
Kupa maçlarında rapor katmanı olmayan korner/faul değerleri bu konservatif ölçümde eksik
görünebilir. Yeni kapsam testleri henüz doğrulanmadı. Türkiye ligi bu kaynakta bulunmuyor.
Sakatlık/ceza geçmişi, zaman damgalı kadro ve oran geçmişi, gerçek fikstür evreni ile
ana arşiv karşılaştırması ayrı çalışma gerektirir. CC BY-NC 4.0 araştırma kısıtı devam ediyor.


## Nesine merkezli 2020+ kapsam envanteri

Mevcut Nesine kayıtları 12–14 Aralık 2026 tarihli üç JSONL/GZ dosyasıdır; geçmiş 2020–2026
bültenlerinin tam kataloğu değildir. `scripts/nesine_2020_coverage.py` gözlenen lig etiketlerini
ve mevcut NESINE_TO_CODES etiketlerini birleştirir; kadın futbolu işaretli kayıtları atar,
maç öncesi tekrarlı gözlemleri kod ve başlama zamanı ile tekilleştirir. Lig eşleştirmeleri
açık aday tablosudur; eşleşmeyenler bilinmeyen olarak bırakılır. 2020-01-01 sonrasında ana
matches.csv ve geniş arşivdeki geçerli şekilli skor, İY, şut, korner, kart, 1X2 ve Pinnacle
kayıtlarını takvim yılı bazında ayrı sayar. Kaynaklar toplanıp tekil maç sayısı yapılmaz.
Fikstür evreni, tarihsel Nesine oran kapsamı, oyuncu ve xG eksikleri için ek çalışma gerekir.
Yeni iş akışı `nesine-2020-coverage` yerel mevcut verilerle salt okunur çalışır; henüz sonucu doğrulanmadı.


### İlk Nesine envanteri — Actions #2

[Envanter sonucu](https://github.com/ramazanardic/futbol-dehasi/actions/runs/49259277535) başarılı.
İlk normalizasyonla 160 gözlenen, 99 yapılandırılmış, birleşimde 207 lig etiketi; 27 gözlenen
etiket için yerel aday satırları, 133 için henüz eşleme yok. 8525 satır ayrıştırma hatası sayıldı;
nedenleri ayrıca incelenmeli, bunlar tekil maç sayısı değildir.
İlk normalizasyon virgülden sonraki grup bilgisini atıyordu. Yeni sürüm grup/aşamayı korur,
haftalık bahis etiketlerini maç envanterinden çıkarır, yerel yarışma kataloğuna dayalı 54 yeni
açık eşleme adayı ekler. Adaylar resmi kimlik veya tam sezon kapsamı doğrulaması değildir;
özellikle playoff adayları ana lig verisine işaret eder, ayrı playoff kapsamı kanıtlamaz.
Yeni sayımlar henüz doğrulanmadı. Üretim veya veri arşivi değişmedi.


### Nesine kısa kayıtları ve alt lig kaynakları

Envanter #8: 10.264 gözlem, 8.541 eksik kimlik, 1.630 kabul, 91 kapsam dışı, 2 haftalık bahis;
JSON veya zaman biçimi hatası yok. `nesine_kayit.py` kayıt formatı açıklamasına göre bunlar çoğunlukla
oran değişikliği satırlarıdır. Yeni okuyucu yalnız önceki aynı kod + aynı başlama değeri metadatasını
taşır; yeni başlama zamanı veya gelecekteki satırdan kimlik ödünç almaz. Sonuç yeniden ölçülmeli.

Alt lig kaynak araştırması (14 Aralık 2026):
- [Football Charts alt lig kataloğu](https://www.football-charts.com/lower-leagues): 47 alt lig,
  25 ülke; ücretsiz API anahtarı mevcut ve önceki sezonla sınırlı, eski sezon ve ayrıntılı
  istatistikler ücretli. [CC BY 4.0 açık CSV](https://huggingface.co/datasets/Damir81/football-charts-results-goal-timing)
  için yayımlanmış 33 erkek alt lig kodu ve ülke eşleştirmesiyle ayrı yıl/90 dakika/İY denetimi eklendi.
  Sabit snapshot 2023–2026; 2020–2022 veya tüm alt liglerin tam kapsamı iddia edilmez.
- [TFF 2. Lig arşivi](https://www.tff.org/default.aspx?pageID=371),
  [3. Lig 2020/21 örneği](https://www.tff.org/Default.aspx?grupID=1890&hafta=33&pageID=1532):
  resmi referans, [kullanım şartları](https://www.tff.org/Default.aspx?pageID=179) nedeniyle toplu
  aktarım yok.
- [J.League resmi 2020 J2 kayıt örneği](https://data.j-league.or.jp/SFMS01/search?competition_frame_ids=2&competition_ids=478&competition_years=2020):
  resmi referans; toplu yeniden dağıtım izni doğrulanmadı.
- [schochastics/football-data](https://github.com/schochastics/football-data): ODC-BY, 207 üst lig,
  2023 sonuna kadar; 1.237.935 tüm tarihli kayıt. Kaynak zinciri, erkek kapsamı ve kimlik doğrulaması
  gerekli; bu aşamada indirme/aktarım yok.
- UEFA eleme kodlarının düzeltmesi ve yeni testler henüz tekrar doğrulanmadı.


### Gerçek alt lig verisi ve Nesine delta düzeltmesi — Actions #14

[Envanter #14](https://github.com/ramazanardic/futbol-dehasi/actions/runs/49261181856) başarılı.
10.264 gözlemden 9.768 kabul, 456 kapsam dışı, 4 haftalık bahis, 36 eksik kimlik; JSON/zaman
hatası yok. Önceki 1.630 kabul sayısına göre 8.138 ek gözlem kullanılabilir. Lig etiketi sayısı
166, birleşim 215, yerel aday satırı bulunmayan 89. Bu rakamlar tüm tarihsel Nesine kapsamı değildir.

Football Charts sabit açık CSV: 33 koddan 31'i veri içeriyor; toplam 31.694 kaynak içi tutarlı
maç kimliği, 31.674 geçerli İY, bir çelişkili kimlik. Belçika2 ve Slovakya2 kodlarında veri yok.
2023–2026, Japonya2/Kore2 yalnız 2023–2025. Türkiye2 ikinci kademe, Nesine 2. Lig ile
karıştırılmamalı. Sayılar farklı sağlayıcılara göre yeni benzersiz maç değildir.
13 alt lig kodunda doğrulanmış katalog anahtarlarıyla ana ve geniş arşiv karşılaştırması eklendi:
kesin kimlik+skor, İY boşluğu/çelişki, normalize kimlik adayı, aday yok ayrı sayılır.
Skor kimlik eşleştirme kriteri değildir. Aday yokluğu yeni maç kanıtı değildir. Veri aktarımı
ve canlı motor değişikliği yok. Yeni karşılaştırma testi henüz doğrulanmadı.


### Türkiye alt ligleri — 2020+ trligelo kaynak incelemesi

Kaynak: [mregodd/trligelo](https://github.com/mregodd/trligelo/tree/fca3613bd78a831b8cb29547816d6a5057dc87da/data/matches),
sabit commit `fca3613bd78a831b8cb29547816d6a5057dc87da`. Kaynak belgeleri:
[veri koşulları](https://trligelo.com/en/sources/), [şema ve lisans](https://github.com/mregodd/trligelo/blob/fca3613bd78a831b8cb29547816d6a5057dc87da/data/README.md).
TFF kökenli yurt içi maç verileri kaynak gösterilerek ticari olmayan amaçla kullanılır;
kodun MIT lisansı veriye uygulanmaz. Ham veri bu repoya aktarılmadı.

Sekiz CSV doğrudan okunup 2020-01-01–2026-12-14 tarih aralığı, status=played,
sayısal negatif olmayan 90 dakika skorları ve dolu maç/kulüp kimlikleriyle filtrelendi.
Kaynak içi maç kimliği tekrarı 0; durum/skor/kimlik nedeniyle 248 satır dışarıda.
2026/27 henüz bitmedi. Bağımsız fikstür bütünlüğü ya da yerel arşive göre yenilik kanıtı değildir.

| Kod | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 | 2026 | Toplam |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| SL | 303 | 460 | 333 | 340 | 363 | 342 | 287 | 2428 |
| 1L | 299 | 341 | 346 | 301 | 328 | 405 | 373 | 2393 |
| 2L | 516 | 758 | 717 | 687 | 661 | 626 | 578 | 4543 |
| 3L | 789 | 1063 | 934 | 840 | 926 | 979 | 921 | 6452 |
| TK | 158 | 131 | 149 | 148 | 163 | 186 | 154 | 1089 |
| SK | 0 | 1 | 2 | 0 | 1 | 0 | 3 | 7 |

Toplam 16.912, 2L+3L 10.995. 2L Beyaz (büyük/küçük harf birleşik) 2208,
Kırmızı 2253, playoff 82; 3L grup 01:1784, 02:1788, 03:1778, 04:959, playoff:143.
Kaynak maç kimliği, yerel tarih, grup, 90 dakika ve normal/uzatma/penaltı ayrımı içerir;
İY/oyuncu istatistikleri yok. TFF kullanım şartları ve yerel kimlik karşılaştırması olmadan
üretime aktarılmaz. Ek kaynak olarak ODC-BY schochastics 207 üst lig 2023 sonuna kadar;
köken ve erkek kapsamı teyidi gerekli. FootyStats Türkiye alt ligleri ve J3 için geçmiş
kataloglar gösteriyor, fakat yeniden kullanım izni doğrulanmadığından veri çekilmedi.

Alt lig karşılaştırması #17, requests paketi eksikliği nedeniyle başarısız; commit
4582298 kilitli bağımlılık kurulumunu ekledi. Yeni sonuç doğrulanana kadar yeni maç sayısı bilinmiyor.


### Gerçek alt lig arşiv karşılaştırması — Actions #19 ve #24

[Envanter #19](https://github.com/ramazanardic/futbol-dehasi/actions/runs/49262268255) ve
[genişletilmiş 11footy #24](https://github.com/ramazanardic/futbol-dehasi/actions/runs/49262268215)
başarılı. 13 Football Charts alt lig kodu, 14213 kaynak içi tutarlı kimlik:
3329 kesin kimlik ve aynı FT, 3201 aynı FT+HT, 127 eksik arşiv İY adayı, 4 FT çelişkisi,
2128 tekil normalize kimlik adayı, 24 belirsiz, 8728 mevcut eşleme kapsamında kimlik adayı yok.
Son sayı yeni maç sayısı değildir. Türkiye2 eşlemesinin tüm 1070 satırı eşleşmedi; katalog
anahtarı ve takım kimliği kapsamı eksik olabilir. Eksik İY adaylarının 102'si Hollanda 2. lig.
Yeni değişiklik yalnız kesin kimlik/FT ve eksik HT adaylarını atıflı satır düzeyinde inceleme
çıktısına ekler; üretim dosyalarına yazmaz. Bu değişikliğin testi henüz doğrulanmadı.

11footy 9 ek parça: Championship 737, Serie B 500, Ligue 2 414, BL2 405, Segunda 608,
CL 973+CLQ 596, EL 1129+ELQ 503, ECL 783+ECLQ 1602, USC 7.
Toplam 8257 gözlenen 2020+ maç, 8234 İY alanı mevcut. İkinci liglerin kapsamı özellikle kısmi;
CC BY-NC 4.0 araştırma sınırı devam eder, ana arşive aktarım yok.

2020–2022 kaynak adayları: J.League resmi veri sitesi; k-addtimes/jleague_open_data yalnız
güncel programı belgeler, geçmiş kapsamı yok; taisuke-16/sports_analysis 2020–2022 CSV'leri
J.League kökenli, yeniden dağıtım izni henüz doğrulanmadı. FootyStats J2/J3 ve İngiltere
National North/South geçmiş katalogları mevcut; izinli ücretsiz tam dosya kapsamı teyitsiz.
Bet-Done geniş 2015–2025 sonuç/oran kataloğu gösterir, yeniden kullanım izni doğrulanmadı.
Yeni otomatik erişim veya veri aktarımı yapılmadı.


### İlk yarı skorları — somut inceleme dosyası

[Envanter #22](https://github.com/ramazanardic/futbol-dehasi/actions/runs/49262722353)
inventory işi başarılı. `football_charts_missing_half_review.csv` araştırma çıktısı:
127 benzersiz (kaynak lig/tarih/ev/deplasman) kimliği; İY skoru FT skorunu aşan aday yok.
Avusturya2 3, İngiltere League One 2, Almanya Regionalliga Nord 1, Hollanda2 102,
İtalya Serie C A 3, National League 15, Polonya2 1.
Kaynak: Damir Devetak / Football Charts (football-charts.com),
[football-charts-results-goal-timing](https://huggingface.co/datasets/Damir81/football-charts-results-goal-timing),
CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/), sabit kaynak commit
58fb2c95c88635843e68639cad13d20d6f4b315d; SHA-256
08d1a0863d703550fe6e7fb1ef9faed4ea3cea95c664012373b1a1e1f159be10.
Türetilen dosyada takım adları normalize edilmiş ve adaylar filtrelenmiştir.
Bu dosya bağımsız skor doğrulaması veya üretim verisi değildir; kaynak ve yerel arşiv
FT uyumu, HT boşluğu koşullarıyla oluşturulmuştur. Ana arşivdeki satırlar değiştirilmedi.


### Küresel eşleşmeyen incelemesi ve StatsBomb 2020+ referans indeksi

[Envanter #49274832392](https://github.com/ramazanardic/futbol-dehasi/actions/runs/49274832392)
içindeki `football-charts-unmatched-review` çıktısında önceki 8.728 `no_identity_candidate` satırı
tüm yerel arşiv yarışma kodları üzerinde skorsuz kimlik anahtarıyla ayrıştırıldı:
6.377 `pair_not_found_by_normalizer`, 1.230 `pair_seen_other_dates`, 894 `global_pair_within_one_day`
(ağırlıkla `portugal2` 425, `turkey2` 304, `swiss2` 152), 224 `undated_pair_candidate`
ve 3 `global_pair_within_seven_days`. Bu sinyaller yalnızca tanısal kimlik/kod adayıdır;
doğrulanmış eşleşme veya yeni maç kanıtı değildir.

`reports/research/statsbomb_2020_match_index.json` yalnızca araştırma amaçlı referans indeksidir
([Hudl / StatsBomb Open Data](https://github.com/hudl/open-data), ticari olmayan kullanım koşulları);
12 yarışma-sezonda toplam 518 erkek maç kimliği ve 300 adet 360 metadata referansı içerir
(2023/24 1. Bundesliga 34, AFCON 2023 52, Copa America 2024 32, FIFA Dünya Kupası 2022 64,
ISL 2021/22 115, La Liga 2019/20 20 ve 2020/21 35, Ligue 1 2021/22 26 ve 2022/23 32,
MLS 2023 6, UEFA Euro 2020 51 ve 2024 51). Ham olay verisi repoya eklenmemiştir.


### CC0 İngiltere National League 2020–2023 karşılaştırması

`reports/research/openfootball_nationalleague_2020_2023.csv` (1.644 benzersiz sabit CC0-1.0
fikstür, 1.524 geçerli İY skoru) yerel arşivle karşılaştırıldı
([Envanter #49274832392](https://github.com/ramazanardic/futbol-dehasi/actions/runs/49274832392)):
kesin dize eşleşmesinde 641 FT uyumlu, 598 İY+MS uyumlu, 0 eksik arşiv İY adayı,
708 normalize adayı ve 295 kimliksiz kaldı; normalize aynı gün eşlemesinde ise
1.253 iki skor uyumlu, 96 kaynak İY eksik, 295 aynı gün eşleşmesiz, 0 eksik arşiv İY
ve 0 çelişki bulundu.


### Türkiye 2. Lig ve 3. Lig karşılaştırması (`trligelo` sabit `fca3613b`)

[Türkiye alt ligleri #49274832347](https://github.com/ramazanardic/futbol-dehasi/actions/runs/49274832347)
karşılaştırmasında 10.995 sabit `trligelo` (2L+3L) erkek fikstürü tüm arşiv yarışma kodlarıyla
karşılaştırıldı: salt normalizer ile 10.922 `pair_not_found_by_normalizer`,
58 `pair_seen_other_dates`, 15 `undated_pair_candidate`; çakışma vetolu tarihsel TFF
kulüp eşad sözlüğüyle 10.902 `id_pair_not_found_by_aliases`, 72 `id_pair_seen_other_dates`,
21 `undated_id_pair_candidate` (3 belirsiz eşad anahtarı, 180 belirsiz arşiv satırı).
Bu sonuçlar yerel arşivlerde TFF 2L/3L kapsamının fiilen bulunmadığını doğrular; TFF ve
`trligelo` ticari olmayan araştırma kısıtı nedeniyle ham veri aktarılmamıştır.


### Hollanda 2. Lig eşad doğrulaması ve kalan 86 eksik İY adayının ayrışımı

`reports/research/dutch_second_tier_half_corroboration.json`, 102 `holland2` eksik İY
adayının 41'ini CC0 `openfootball/europe` ile iki skor düzeyinde doğruladı (`both_scores_agree` 41,
`source_half_missing` 3, `no_identity` 58). Salt okunur onarım önerisi kontrolü
(`Prepare verified Dutch halftime repair proposals`), 41 adayın tamamının (`ambiguous_or_missing_archive_identity`: 41)
yerel arşivde `AZ Alkmaar J` / `SBV Excelsior` eşadlı ve İY dolu ikinci satıra sahip olduğunu ortaya koydu.
`scripts/nesine_2020_coverage.py` içine yalnızca bu doğrulanmış Hollanda eşadları
(`az alkmaar j -> jong az`, `sbv excelsior -> excelsior`) kıdemli-rezerv ayrımı korunarak eklendiğinde,
aday listesi 127'den 86'ya indi.

Yerel salt okunur `review_remaining_half_gaps` denetimi kalan 86 adayı şu şekilde ayırdı:
- `same_day_mapped_ft_conflict`: 3 (`national` — 2025-11-05 York City 2-1/4-0,
  2025-11-08 Eastleigh 2-2/2-4 ve 2025-11-15 York City 3-0/4-2; `openfootball` ile `espn`/Football Charts
  aynı gün farklı MS skoru bildirdiği için karantinada kalmalıdır).
- `single_blank_archive_row_zero_zero`: 12 (`holland2` 4, `austria2` 3, `italy3a` 3,
  `germany-north` 1, `poland2` 1; `FT=0-0` olup arşivde İY alanı boş bırakılmış).
- `single_blank_archive_row_nonzero_ft`: 71 (`holland2` 57, `national` 12, `eng1` 2;
  çoğunlukla OpenFootball 2025-26 `nl2` ve 2026 National League verisi olmadığından tek dış kaynaklıdır,
  bağımsız ikinci doğrulama olmadan arşive yazılmamıştır).


### CC0 İtalya Serie C 2024/25 karşılaştırması ve 2020+ `0-0` boş İY envanteri

`reports/research/openfootball_serie_c_2024_25.csv` (925 sabit CC0-1.0 satır; `Serie C A` 329,
`Serie C B` 330, `Serie C C` 266) üzerinde `review_staged_serie_c` çalıştırıldığında
tüm satırlar yerel `data/arsiv/maclar.csv.gz` ile eşleşti: 830 `both_scores_agree`
(`Serie C A` 300, `Serie C B` 294, `Serie C C` 236), 95 `zero_zero_both_blank_ht`
(`Serie C A` 29, `Serie C B` 36, `Serie C C` 30; `FT=0-0` maçlarda kaynak ve arşivde İY boş)
ve 0 çelişki / eksik / belirsiz satır.

`zero_zero_blank_half_inventory` (`2020-01-01` ve sonrası, kadın futbolu ve `durum != FT` dışlı):
tamamlanmış `FT=0-0` erkek arşiv satırlarının 4.567'sinde geçerli `0-0` İY skoru kayıtlı,
18.245'inde ise İY alanları boştur (`openfootball` 7.183 boş / 315 dolu, `espn` 5.975 boş,
`wikipedia` 2.984 boş, `matches.csv` 1.968 boş / 4.252 dolu, `openligadb` 73 boş,
`footballcsv` 49 boş, `martj42` 13 boş; kaynaklar arası tekilleştirme yapılmamıştır).
Bu PR salt okunur araştırma kapsamında kalır; üretim arşivine otomatik `0-0` doldurma veya
tek kaynaklı onarım uygulanmamıştır. Olası onarım ve silme işlemleri ayrı bir üretim PR'ında
geçit koşullarıyla değerlendirilecektir.
