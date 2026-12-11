# Yarı Motoru ve yarı/gol pazarları denetimi (11 Aralık 2026)

Soru: İY/MS'nin 9 hücresi, İY skoru, 2. yarı skoru, iki yarıda KG ve 6+ gol (5.5 / 6.5 Üst) tahminlerinde nerede
hata var, düzeltilebilir mi? Bugünkü (11 Ara) gerçek seçimler neden kaybetti?

Kod: `src/quantfoot/models/yari_motoru.py` (değişmedi, yalnız 6.5 çizgisi eklendi). Ölçüm: sızıntısız
ileri-yürüyen; her sezon yalnız önceki maçlarla kurulan skor çarpanı, İY|MS tablosu ve İY/MS çarpanıyla.
Fark log-loss, 1000 bootstrap %95 aralık; eksi daha iyi.

## Test kümeleri

| Küme | Maç | Fiyat |
|---|---|---|
| 2020/21–2025/26 | 42.163 | Pinnacle kapanış (yoksa açılış) 1X2 + 2.5 |
| 2026/27 (28 Kas'a kadar) | 4.209 | piyasa ortalaması 1X2 + 2.5 (veride Pinnacle yok); 1.529 maçta 2.5 fiyatı yok |

## Temel sonuç (değişmeyen motor)

| Pazar | 2020–25 | 2026/27 |
|---|---|---|
| İY/MS (9) | 1.87818 | 1.88085 |
| İY skoru | 1.89285 | 1.93774 |
| 2Y skoru | 2.04482 | 2.10863 |
| İki yarıda KG | 0.19820 | 0.23178 |
| 5.5 Üst | 0.20339 | 0.26445 |
| 6.5 Üst | 0.09434 | 0.14693 |

2026/27'deki yüksek değerler çoğunlukla fiyat kalitesinden: Pinnacle yerine piyasa ortalaması ve 2.5 fiyatı
olmayan maçlar. Aynı motor 2020–25'te Pinnacle ile çok daha iyi.

## Denenip alınmayanlar (16 sürüm)

Hiçbiri iki kümede birden anlamlı iyileştirmedi; motor parametreleri değiştirilmedi.

| Sürüm | Sonuç |
|---|---|
| İY\|MS büzülmesi kappa 5 / 50 (şimdiki 20) | fark yok |
| Dönem payı için son 2 / 5 sezon (şimdiki 3) | anlamlı değil |
| Lige özel İY/MS çarpanı, 300 sözde-maç | İY/MS **kötü** +0.00119 [+0.00078, +0.00158] |
| Lige özel İY/MS çarpanı, 1000 sözde-maç | İY/MS kötü +0.00039 |
| Ek olay çarpanları (iki yarı KG, 2Y 0-0, İY 0-0) | çarpanlar ≈1; yalnız üçü birlikte 2Y skoru 2026'da −0.00010 [−0.00016, −0.00004] ama İY skoru 2020–25'te biraz kötü |
| Skor çarpanlarını kapanış tablolarından kurmak | fark yok |
| Skor çarpanlarını yalnız son 4 sezondan kurmak | fark yok |
| Skor çarpanı hiç yok | kötü (İY/MS 2020–25 +0.00019, 5.5 Üst +0.00032); şimdiki tasarım doğru |
| 2.5 fiyatı olmayan maçta toplam gol belirsizliği karışımı (σ 0,18 / 0,30 / 0,45) | anlamlı kazanç yok; σ 0,30 ve 0,45'te 2Y skoru kötü |

## Kalibrasyon bulguları (tahmin % / gerçek %)

- **İY|MS tablosu iyi oturuyor.** Kalan hata MS skor tablosundan, yani fiyatın taşıdığı bilginin sınırında.
- **2.5 fiyatı olmayan maçlar (2026/27, 1.529 maç):** 5.5 Üst 7,25 / 8,31, iki yarıda KG 6,01 / 7,06; ikisi de az
  tahmin. 2023–2025'te aynı grupta iki yarıda KG yine az (2024: 4,97 / 5,42), 5.5 Üst doğru. Belirsizlik karışımı
  bunu anlamlı düzeltmedi (yukarıda).
- **2Y 0-0 yaklaşık 1 puan fazla:** 2023 21,5 / 20,4; 2025 22,0 / 20,9; 2026 19,7 / 18,1. Olay çarpanı bunu
  düzeltmeye yetecek kadar tutarlı değil.
- **2026/27 gol seviyesi:** maç başı 2,932 gerçek, 2,908 beklenen; İY gol payı 0,435 (son sezonlar ~0,445).
- **6.5 Üst:** 2020–25 2,17 / 2,04 (dilimler iyi oturuyor). 2026/27 3,11 / 3,64; üst iki dilim az
  (3,50 / 5,23 ve 6,42 / 7,48). Çarpansız tablo 2026'da biraz daha iyi (0,14666 / 0,14693), 2020–25'te kötü
  (0,09451 / 0,09434); tek sezon, karar için az.
- **Lig sapmaları 2026 (5.5 Üst):** ARG 3,3 / 0,8; NOR 10,8 / 16,4; I1 6,7 / 11,7; E0 7,9 / 4,5. Örnekler küçük,
  lig çarpanı denemesi kötüleştirdi.

## Bugünkü (11 Ara) gerçek seçimler

İleri kayıtta 78 seçim (72 en güvenli, 3 değer, 3 motor değeri); bu ölçümde 3'ü sonuçlanmıştı, 2'si tuttu.
Sonuç az ama fiyat tarafındaki hata şimdiden net:

- **En güvenli tercihlerin hepsi keskin fiyata göre EV eksi** (%−13 ile %−20; örn. Nesine 1,59, adil 1,90).
  Kapanışa göre CLV %−18,5 (n=72). Bu seçimler değer değil, "en olası ≥1,30"; raporda zaten "değerli seçim yok,
  Pas" diye yazıyor. Oynanırsa Nesine marjı kadar kaybettirir. Haftalık karnede Kapanış Motoru satırı bunları
  değerli seçimlerle birlikte sayıyor; motor başarısını bulanıklaştırıyor (karne bu PR'ın kapsamı dışında).
- **Fiyat 2 saatten eski:** fiyat 07:02'de, seçim 16:53'te; CLV %−17,7 (n=50). PR #188 ileri kayda 2 saat kuralını
  getirdi; bundan sonraki seçimler taze fiyatla.
- **Keskin fiyat çoğu maçta borsa (Matchbook):** CLV %−18,0 (n=54).
- Kaybeden: Magdeburg – Nürnberg 2.5 Üst @1,30; nedenleri EV eksi, kapanış aleyhte, eski fiyat, borsa fiyatı.

Bu dökümü artık `scripts/hata_analizi.py` her saat yeniden üretiyor (`reports/ileri_kayit/HATALAR.md`).

## Bu PR'da yapılanlar

1. **Sürekli hata analizi.** Tutmayan seçimler neden etiketleriyle (EV eksi, kapanış aleyhte, eski fiyat, borsa
   fiyatı, uzun oran, varyans) sınıflanır; pazar, tür, lig, oran bandı, fiyat yaşı, keskin kaynak ve EV bandına
   göre gruplanır. ≥30 sonuçlanmış seçimde tutan sayısı beklenenden anlamlı az (z ≤ −1,96) ya da kapanış CLV'si
   %95 güvenle eksi olan grup "kalıp" olarak işaretlenir ve öneri yazılır. Hiçbir kural otomatik değişmez.
   `ileri-kayit` işi saatte bir çalıştırır; haftalık karneyle çakışmaz (karne haftalık kâr, bu kayıp nedenleri).
2. **6.5 Üst** Yarı Motoru çıktısına eklendi (6+ gol için 5.5 Üst zaten vardı).
3. **İleri kayıt yarı pazarlarını ölçecek.** 5.5 / 6.5 Üst, İY skoru ve 2Y skoru (0-0'dan 3-3'e 16 hücre + Diğer)
   artık tahmin defterine yazılıyor ve sonuçlanıyor; Nesine fiyatı geldikçe gerçek pazarda log-loss ve CLV ölçülebilecek.

## Yapılamayanlar

- **Bugünün sonuçları burada çekilemedi:** bu ortam ESPN'e ve football-data.co.uk'a bağlanamıyor (403). Sonuçlar
  saatlik ileri-kayit işiyle main'e geliyor; ölçüm anında yalnız 3 seçim sonuçlanmıştı.
- **İY/MS ve skor pazarı oran arşivi yok:** geçmiş sezonlarda bu pazarların bahis oranı olmadığı için ROI ve CLV
  sınanamadı; yalnız olasılık doğruluğu (log-loss, kalibrasyon) ölçüldü.
- **2026/27'de Pinnacle fiyatı yok:** sezon ölçümü piyasa ortalamasıyla; Pinnacle'lı sezonlardan daha gürültülü.
- **Araştırma bayrağı ileri kayıtta yok:** hata analizi seçimleri web araştırmasının sonucuna göre ayıramıyor.
- **Lig adı eski kayıtlarda boş:** 11 Ara 19:15Z öncesi seçimlerde Nesine lig adı yazılmıyordu; hata analizinde
  bunlar "bilinmiyor" ligine düşüyor.
