# TimesFM 2.5 — deneysel gölge motor

Durum: **araştırma**, canlı motorun parçası değil. Ana dal, fiyat motoru, yarı motoru ve onay kuralları değişmez.

- Google checkpoint: `google/timesfm-2.5-200m-pytorch`, Apache 2.0. 3.0 ağırlıkları kullanılmaz.
- Her takım için yalnız maç tarihinden kesinlikle önceki, aynı ligdeki iç/deplasman atılan/yenen gol dizileri.
- Varsayılan son 64 saha-spesifik gözlem; dört dizinin her birinde en az 24. Eksik xG sıfır veya gol ile doldurulmaz.
- Modelin ortalama çıktısı iki hücum/savunma dizisi arasında eşit ağırlıkla birleştirilir; Poisson skor tablosu sadece deneysel hipotezdir.
- Yüzde 10–90 quantile'ları takım serisine aittir; maç sonucu güven aralığı değildir.
- İlk deney sadece gerçek gol verisidir. Adaptörde xG yolu var; gerçek/proxy xG ayrımı ve tarihsel kaynak doğrulaması yapılmadan xG benchmark'a alınmaz.
- Kadın futbolu mevcut kapsam filtresi ve doğrulanmış erkek lig kodlarıyla dışarıda tutulur.

## Tekrarlanabilir test

Ayrı Python 3.12 sanal ortamında:

```bash
pip install -c requirements-lock.txt -e . pytest ruff
pytest -q tests/test_timesfm_shadow.py
pip install 'timesfm[torch]==3.0.2'
python scripts/timesfm_shadow.py --league E0 \
  --history-start 2019-07-01 --eval-start 2026-08-01 --eval-end 2026-09-01 \
  --revision 1d952420fba87f3c6dee4f240de0f1a0fbc790e3 \
  --output reports/research/timesfm_e0_smoke.json
```

Paket sürümü ile checkpoint sürümü farklıdır: paket 3.0.2, ağırlık 2.5. Gerekirse bağımlılıkları ayrı çöz; ana kilit dosyasını değiştirme. Sonuçta paket sürümü, checkpoint SHA, dönem, örneklem ve kapsam kaydedilir. Sonuç verisi yoksa hata verir.

## Kıyas

Aynı maçlar ve aynı sonuçlar üzerinde beş aday: fiyat/Elo/kadro içermeyen dört temel motorun (DC/BP/GAS/Pi) aylık yeniden fit edilmiş İlk Motor bileşimi, TimesFM tek başına, aynı dizilerden basit ortalama, temel motor + %15 TimesFM, temel motor + %15 basit ortalama. GAS/Pi her günün sonuçları ancak o günün tahminleri tamamlandıktan sonra güncellenir; DC/BP aylık yeniden fit edilir. Bu ilk deney yine de mevcut canlı motorun birebir kopyası değildir. %15 sadece önceden belirlenen deney ağırlığıdır, üretim ağırlığı değildir.

Ölçüm: 1X2 log-loss/Brier/RPS; KG ve 1.5–5.5 üst olayları için log-loss/Brier. Kapsam ve gerçek olay sayıları ayrıca raporlanır. Haftalık blok bootstrap ile eşleştirilmiş kayıp farklarının %95 aralığı verilir; 10 haftadan azsa aralık yayınlanmaz. İlk yarı ve ikinci yarı, korner, kart, oyuncu, gerçek xG ve kadro verileri bu deneyde ölçülmez; puanları uydurulmaz.

## Üretime geçiş şartı

1. Küçük gerçek model testi başarılı olmalı.
2. Checkpoint yayımlandıktan sonraki geniş, birden fazla ligli dönemlerde, ayrı geliştirme ve dokunulmamış test seti kullan.
3. Aynı maçlarda güncel İlk Motorun gerçek OOS ağırlıkları ve çevrimiçi GAS/Pi, piyasa-türevli reyting ve gerektiğinde kapanış motoruna karşı kıyasla; basit ortalamayı da geçmesi gerekiyor.
4. Gün/hafta bloklu eşleştirilmiş bootstrap, kalibrasyon, nadir olay örneklem sayısı ve kapsamı raporla. Lig/pazar bazında öğrenilen ağırlıklar sadece geçmiş veriden gelmeli.
5. Ön eğitim veri kapsamı tamamen bilinmediğinden eski dönemlerde ön eğitim sızıntısı riski var. Checkpoint sonrası ileri kayıt en güçlü doğrulama.
6. Kazanç yoksa ağırlık sıfır kalır. Bu PR hiçbir üretim tahminine TimesFM ağırlığı vermez.

Resmî API: https://github.com/google-research/timesfm/blob/master/timesfm-forecasting/references/api_reference.md

## GitHub Actions

`timesfm-shadow-smoke` yalnız araştırma dalına push ile tetiklenir (ayrıca elle başlatılabilir). CPU ortamında gerçek checkpoint ile dört seri üzerinde ilk tahmin, ardından E0 Ağustos 2026 arşiv deneyi çalıştırılır. Paket listesi ve JSON sonuçları Actions artifact olarak saklanır. Bu kısa test üretime geçiş kanıtı değildir; iş akışı yeşil olmadan gerçek model çalışmış sayılmaz.


## Genişletilmiş deney (üretim dışı)

- 22 erkek liginde gol dizileri; E0, D1, SP1, I1, F1 için ayrıca Understat gerçek xG, şut proxy xG, ilk ve ikinci yarı gol dizileri. xG eşleşmesinde lig, takım, skor ve ±1 gün şartı; çelişkili eşleşmeler yok sayılır. Eksik veri doldurulmaz.
- Devre verisi tam maç skoru ile tutarlı olmalı. Eksik veya hatalı devre ayrı sayılır. İkinci yarı skoru FT−HT; maç öncesi tahmindir, canlı devre arası tahmini değildir. Yarı deneyinin referansı yarı skorlarına fit edilmiş dört temel modeldir, canlı Yarı Motoru değildir.
- Rakip gücü deneyinde dört temel modelin rakibe özel gol beklentisi, TimesFM/uzun dönem ortalaması oranıyla sınırlı (0,7–1,3) çarpılır. Aynı yöntem son beş maç ortalamasıyla da denenir. Bu, gerçek bir rakip-kovaryatlı TimesFM modeli değil, dışarıdan rakip bilgisi ekleyen kontrol deneyidir.
- Geliştirme: 2025-10-01–2026-08-01 (bitiş hariç). Ayrı değerlendirme: 2026-09-01–2026-12-14 (bitiş hariç). Ağustos pilotu hariç. Tarihler checkpoint eğitim kapsamının bilindiğini göstermez; geçmiş veri ön eğitim sızıntısı riski nedeniyle ileri kayıt şartı devam eder.
- Her lig/dönem/target için aynı örneklemde tüm adaylar, olay sayıları, haftalık paired bootstrap, arşiv kapsamı ve son tarih, arşiv SHA256, tahmin başına JSONL kayıtları. Eksik veya başarısız ligler gizlenmez. Farklı target'ların kapsamı farklı olabilir; doğrudan kıyas için ortak maçlar gerekir.
- Deney ağırlığı %15 sabit. Henüz lig/pazar ağırlığı öğrenilmiyor; geliştirme döneminden öğrenilip ayrı değerlendirmede sınanmalı. Hiçbir üretim motoru, oran veya seçim kuralı değiştirilmez.

İş akışı: `timesfm-shadow-wide`; sonuçlar Actions artifact'larında. Sonuç olmadan başarı iddiası yok.


## Football-Data xG kısa geçmiş tanısı (14 Aralık 2026)

Resmî sütun açıklaması: https://www.football-data.co.uk/notes.txt (HxG/AxG).
Kullanım koşulu: https://www.football-data.co.uk/data.php — kişisel araştırma; ticari veya otomatik veri eğitimi ürünü için izin varsayılmaz. Yeni indirme, model eğitimi veya kaynak satırlarını yeniden yayınlama yok; sadece mevcut anlık dosya ve özet ölçümler. xG hesaplayıcısının kökeni doğrulanmadı. Understat ile karıştırılmaz.

Sabit 8–12 ardışık maçlık tüm-saha (ev/deplasman birleşik) geçmiş; eksik ölçüm diziyi keser. Eski 24 saha-spesifik gözlem kuralının kapsadığı maçlar ayrıca sayılır. %15 karışım ve aynı xG dizisinin basit ortalaması, önceki gol-TimesFM ve temel motor aynı maçta karşılaştırılır. Güncel maçın xG'si giriş değildir. Maç kimliği/tarih/skor çakışmaları dışarıda kalır. Değerlendirme zaten görülmüş 2026 sonbahar dönemidir; kör test veya üretim onayı değildir. Tarih bilgisi yayın saatini garanti etmez.

Kapanış kıyası: Betfair ve Pinnacle ayrı kaynaklar. Betfair'de sabit %15 gol deneyinde maç sonucu ve çoğu gol çizgisinde iyileşme görülmedi; üretim ağırlığı 0. Yeni xG deneyi de bu kararı kendiliğinden değiştirmez.


## İleri kayıt protokolü v1 — 14 Aralık 2026

- Araştırma dalındaki `timesfm-forward` işi, çalıştırıldığı anda ana dalın yalnız gerekli veri dosyalarını ayrı bir checkout ile okur. Ana dala veya üretim defterine yazmaz.
- 22 doğrulanmış erkek lig kodu; yalnız gelecekteki 2–36 saat aralığındaki tekil fikstürler. Fikstür kaydı en fazla 24 saat eski olabilir. Geçmiş gol/xG girdileri kayıt gününden kesinlikle önceki günlerle sınırlıdır. Gol referansı dört temel modelin yeniden fit edilmesidir; tam üretim motoru değildir.
- Önceden sabit %15 karışım: gol TimesFM ve eşlenik basit ortalama; varsa ayrı Football-Data xG TimesFM ve aynı xG dizisinin basit ortalaması. Kaynak xG yayın saati bilinmiyor; snapshot'taki verilerle sınırlı, eğitim/indirme yok.
- Tahminler maç sonucu içermez. Checkpoint, kod ve veri commit SHA, girdi hash'leri, kayıt saati, maç başlama saati ve olasılıklar Actions artifact'ında saklanır. Daha önceki artifact'lar üzerine yazılmaz. Sonraki koşuda yalnız GitHub sunucu oluşturma zamanı maçtan en az iki saat önce olan, digest'i ve run kimliği doğrulanan kayıtlar kabul edilir. İlk geçerli kayıt esas alınır. Artifact silinebilir/süresi dolabilir; mutlak değişmezlik iddiası yoktur.
- Sonuçlar mevcut ileri kayıt defterinden, tam lig/takım/saat eşleşmesi ve doğrulanmış 90 dakika sonucu ile alınır. Uyuşmayan/belirsiz maçlar açık kalır. Aynı maç iki kez sayılmaz. Eksik artifact taraması üretim kararı için kullanılamaz.
- Önceden belirlenmiş ana ölçüt: xG kolunda 5.5 gol üstü log-loss. En az 500 sonuçlanmış maç, 50 pozitif olay, 10 hafta; hem temel motora hem basit xG kontrolüne karşı eşleştirilmiş haftalık %95 aralığının üst sınırı sıfırdan küçük olmalı. Bu yalnız ileri inceleme eşiğidir, otomatik üretim onayı değildir.
- İlk koşu branch push ile başlar. Araştırma dalına özel workflow için GitHub cron veya varsayılan dalda elle tetikleme yeteneği varsayılmaz. Sonraki koşular için `.github/workflows/timesfm-forward.yml` veya `research/timesfm-forward-trigger.txt` değişikliğiyle push gerekir; sürekli otomatik tetikleme henüz kurulmamıştır. Artifact saklama süresi 90 gün; süre dolmadan kayıtların korunması gerekir.


## 20 aile araştırması — 14 Aralık 2026

`timesfm-family-research` 22 erkek liginde 2026-09-01–2026-12-14 dönemi (bitiş hariç) temsilci pazarları ölçer. Ayrı `timesfm-family-forward` protokolü aynı dağılımları gelecek fikstürler için maç öncesi kaydeder. Önceki gol/xG protokolü değişmez.

- 18 aile: 16 skor/yarı temelli aile (Çifte Şans ve Tek/Çift yalnız araştırma, tercih yasağı değişmez), korner ve ham kart adedi. Golcü ve oyuncu özel aileleri doğrulanmış oyuncu geçmişi/kadro/sonuçlandırma olmadığından açıkça engelli.
- Gol ve yarı pazarları iki bağımsız yarı Poisson dağılımından ortak skor tablosuna türetilir; kombine olaylar ortak dağılımdan hesaplanır. Bu varsayım araştırma amaçlıdır; mevcut üretim motoru değildir.
- Saha bazlı hücum/savunma dizileri, son 24–64 ardışık geçerli gözlem; eksik veri diziyi keser. %15 TimesFM, %15 son beş maç ortalaması ve uzun dönem Poisson referansı aynı maçta kıyaslanır. Asya çizgilerinde kayıp/yarım kayıp/iade/yarım kazanç/kazanç ayrı sınıflardır; oran veya getiri hesabı yoktur.
- Gol Zamanı yalnız en çok gol olan yarı; dakika pazarları kapsam dışıdır. Kart verisi sarı+kırmızı ham adet, bahis sağlayıcısının kart puanı değildir. Korner/kart doğrulanmış 90 dakika sayılarıyla ölçülür.
- Her temsilci pazar için örneklem, sınıf sayıları, log-loss, Brier, isabet, haftalık blok güven aralıkları. Geriye dönük çoklu kıyaslar keşif amaçlıdır, istatistiksel üstünlük ya da üretim onayı değildir. 20 ailenin bütün MTID/seçenekleri kapsanmış sayılmaz.
- İleri kayıtlar ayrı artifact'larda; iki saatlik güvenlik aralığı, gerçek GitHub upload zamanı ve digest kontrolü, ilk kayıt, doğrulanmış skor/istatistik. Sürekli zamanlama henüz kurulmadı; artifact saklama süresi 90 gün.

## 2026-12-14 araştırma kararı (üretim dışı)

- 22 lig, 2.558 uygun maç, 1.944 tahminli maç; 18 ailede 174 temsilî pazar grubu. Sabit %15 TimesFM, iki basit referansı yalnız 17/174 grupta betimsel olarak geçti. Pazarlar bağımsız örnekler değildir.
- Wyscout CC BY 4.0 2017/18: beş erkek ligi, 1.822 skoru doğrulanmış maç; 71.628 oyuncu-alan değerlendirmesi. 60 lig-pazar kıyasının 15'inde TimesFM iki kontrolü geçti. İlk 11 tarihsel olarak biliniyor; bağımsız kör test veya güncel oyuncu performansı kanıtı değildir.
- Korner: mevcut LightGBM mimarisi yeniden eğitildi; 5.916 geliştirme ve 1.602 değerlendirme maçı, 14 pazar. Dört pazarın doğrudan TimesFM karması iki referansı betimsel olarak geçti; hiçbirinde iki kontrolü birden istatistiksel olarak geçtiği kanıtlanmadı. Ağırlık önerisi **0**, canlı model değişmez. Korner fiyatı ile kâr ölçülmedi.
- Çalıştırmalar: https://github.com/ramazanardic/futbol-dehasi/actions/runs/49253485071 ; https://github.com/ramazanardic/futbol-dehasi/actions/runs/49258893859 ; https://github.com/ramazanardic/futbol-dehasi/actions/runs/49259612640 .
- Kör kayıt v2: uygun 0, tahmin 0. V3, 24 saat tazelik ve 2 saat önceden sunucu kayıt şartını gevşetmeden mevcut kanonik ileri maç defterinden erkek lig kodu taşıyan maçları seçer. Eski fiyat satırı sadece aynı lig, kesin başlama zamanı ve iki takımın doğrulanabilir yazımını teyit etmek için kullanılır; fiyat model girdisi değildir. Arşiv takım adı eşlemesi belirsizse tahmin yapılmaz. Önceki protokollerle birleştirilmez.
- Açık engeller: güncel oyuncu geçmişi/kadro, gol olay dakikası, doğrulanmış korner ve kart fiyatı, sağlayıcıya özel kart puanı, yeterli ileri test örneklemi. Üretim onayı yok.
