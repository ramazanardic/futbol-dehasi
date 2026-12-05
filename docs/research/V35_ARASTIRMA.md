# QuantFoot v35: Maç önü araştırma pilotu

Bu pilot yalnız araştırma ve ölçüm içindir. Canlı motor, yayın/kupon
politikası ve beş AI'ın özel çalışma klasörleri değişmez. Ortak kural:
[Ortak maç önü araştırma protokolü](../ORTAK_SISTEM.md#v35-arastirma).

## Kaydı maçtan önce dondur

Depo kökünden çalıştırın. Büyük harfli dosya adları ve revizyon birer
yer tutucudur; her pencere için yeni bir çıktı yolu kullanın.

```text
python scripts/mac_onu_uc_karsilastirma.py v35-kaydet --pencere t24 --analiz ANALIZ_T24.json --fikstur FIKSTUR_T24.json --arsiv ARSIV.csv --revizyon GIT_SHA40 --kayit KAYIT_T24.json --gol-piyasa GOL_FIYATLARI_T24.json
python scripts/mac_onu_uc_karsilastirma.py v35-kaydet --pencere t60 --analiz ANALIZ_T60.json --fikstur FIKSTUR_T60.json --arsiv ARSIV.csv --revizyon GIT_SHA40 --kayit KAYIT_T60.json
```

- `t24` başlangıçtan 24 saat; `t60` 60 dakika öncesinin kesimidir.
  Her kayıt, kesimin 15 dakika öncesinden kesim anına kadar alınır.
  Geç kaldıysanız o pencere eksik kalır; başka zamanın kadrosu, oranı
  veya kapanış fiyatı geriye yazılmaz. T60 adı, resmî ilk 11'in varlığını
  kanıtlamaz. Mevcut kayıt dosyasının üzerine yazılmaz.
- `--analiz` mevcut analiz JSON nesnesidir: `matches` listesi ve saat
  dilimli `generated_at` (veya `start`). Girdi, kayıt anından
  sonraya ya da kabul edilen tazelik aralığının öncesine ait olamaz.
- `--fikstur` bağımsız doğrulanmış fikstür nesnelerinin listesidir:
  `code`, `home`, `away` ve saat dilimli `kickoff_iso` analizdeki
  maçla eşleşmeli; `status` değeri `scheduled` olmalı; `observed_at`
  gerçek gözlem anını saat dilimiyle, `url` gerçek kaynak bağlantısını
  göstermeli. Bir bağlantıyı yazmak kanıt toplamak değildir; gerçek
  kaynak kaydı saklanır. Kimlik, durum veya güncel gözlem doğrulanmadıysa
  satırı doldurmayın.
- `--arsiv` mevcut maç arşivi şemasındaki CSV'dir; yalnız tahmin
  zamanında kullanılabilir geçmiş kullanılır. `--revizyon` kaydı
  üreten kodun 40 onaltılık karakterli Git revizyonudur.
- `--gol-piyasa` isteğe bağlı
  [doğrudan gol fiyatı listesi](GOL_PAZARLARI_UCLU_PILOT.md)
  olup 2,5 için sıra [üst, alt], KG için [var, yok] şeklindedir.
  Ham fiyatlar eksikse 1X2'den türetilerek doldurulmaz.

## Kollar ve veri yok kapısı

Oransız kontrol **mevcut tarihsel gol tabanıdır**. Saf piyasa, doğrudan
ham fiyatların marjdan arındırılmış karşılığıdır. Deneysel birleşim
sabit **%25 oransız / %75 piyasa** ağırlığı kullanır; yalnız üç çekirdek
pazarın doğrudan fiyatları birlikte tek bir skor dağılımıyla uyumlu
olduğunda oluşur. Bu ağırlıklar kalibre edilmiş veya üstünlüğü
gösterilmiş değildir. Mevcut motor ayrı kıyastır; piyasayı tekrarlaması
bağımsız başarı değildir. Kaynak ve kalite etiketleri karşılaştırmayı
denetlemek içindir; eksik kol başka bir yüzdeyle doldurulmaz.

```text
python scripts/mac_onu_uc_karsilastirma.py v35-kapi --pazar ft_corners
```

Pilotun çekirdeği `ft_1x2`, `ft_ou_2_5` ve `ft_btts` ile
sınırlıdır. Devre, korner, kart ve oyuncu gibi desteklenmeyen yan
pazarlarda `p: null`, `status: "veri yok"` ve gerekçe döner;
sıfır olasılık veya mevcut üretime yeni yasak anlamına gelmez.

## Sonucu sonradan ölç

```text
python scripts/mac_onu_uc_karsilastirma.py v35-olc --kayit KAYIT_T24.json KAYIT_T60.json --sonuc SONUCLAR.json
python scripts/mac_onu_uc_karsilastirma.py v35-olc --kayit KAYIT_T24.json KAYIT_T60.json --nesine
```

`--sonuc` doğrulanabilir maç sonuçları JSON listesidir; `--nesine`
alternatif sonuç sorgusudur, ikisi birlikte kullanılmaz. Yalnız
doğrulanmış normal süre bitişiyle, aynı maç/pazar/pencere çiftlerinde
Brier ve log loss karşılaştırılır. Eşleşen örnek sayısını ve eksik
pencereleri ölçülerden ayrı okuyun.

Ek 1X2 araştırması geçmiş arşivde **Elo/Dixon–Coles ve yakın dönem
formunun** katkısını ayrı karşılaştırır. İsteğe bağlı zaman damgalı xG ve hücumcu ikame deneyleri aşağıdadır.
Bu verilere sahip olunmadığında ilgili katman karneye boş girer; yerine tahmini veri konmaz. Hiçbir deney otomatik
olarak canlı motora terfi etmez.

## İsteğe bağlı saha içi girdiler

- `--xg XG.json`: Her geçmiş maç için `competition`, `date` (YYYY-AA-GG), `home`, `away`,
  `source`, `source_match_id`, saat dilimli `available_at` ve `observed_at` ile
  `home_npxg` / `away_npxg`. Yalnız aynı ligdeki doğrulanmış geçmiş maçlarla ve kesimden
  önceki gözlemlerle eşleşen veriler kabul edilir. xG kullanan model, aynı eğitim
  örnekleminde xG kullanmayan bir kontrolle karşılaştırılır.
- `--kadro XI.json`: Fikstürdeki aynı `code/home/away/kickoff_iso`,
  `status: "official"`, resmî kaynak `url`, saat dilimli `published_at` ve `observed_at`.
  Varsa `home_replacement` veya `away_replacement`: 11 benzersiz `starter_ids`,
  `expected_minutes`, `absent` ve `replacement` oyuncu kanıtı. Oyuncu kanıtında
  `id`, aynı hücum `role` (forward/winger/attacking_midfield), `minutes`,
  `npxg_per90` ve saat dilimli `available_at`. Gerçek oynanan dakika kullanılmaz.
  T60 kesiminden sonra açıklanan, ilk 11'de olmayan veya rol/dakika kanıtı eksik
  ikameler geçmez. Bu, ölçülmemiş bir duyarlılık deneyi; birleşik kola ve mevcut
  motora dokunmaz. Kaleci ve savunma ikamesine bu sürümde sayı verilmez.

## Tarihsel pilot

```text
python scripts/mac_onu_uc_karsilastirma.py v35-arsiv --arsiv data/arsiv/maclar.csv.gz --lig "ARŞİVDEKİ TAM LİG ADI" --baslangic 2026-09-01 --bitis 2026-11-30
```

Yalnız tarih sıralı skor arşivini kullanır; gerçek maç önü zamanı, kadro ve
piyasa kaydı yerine geçmez. Gerçek ileriye dönük güç ölçümü ayrı pencerelerle yapılır.
