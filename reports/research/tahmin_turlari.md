# Tahmin kalitesi turları (Aralık 2026)

Amaç yalnız olasılık kalitesi (log-loss, düşük iyi); kâr hedeflenmez. Önceki tur: `tahmin_teshis.md` (PR #357).

Canlıya alma kuralı: hedef pazarda log-loss farkının %95 aralığı sıfırın altında ve diğer ana pazarlarda (MS, 2.5, KG,
İY, İY/MS, skor grupları) anlamlı kötüleşme yok. Test sezonu/günü hiçbir uydurmaya girmez. Durma: üst üste iki turda
hiçbir aday geçmezse.

Ölçüm kurulumları:

* Arşiv: `pazar_karnesi.py` A bölümüyle aynı sızıntısız ileri-yürüyen kurulum (50.193 maç, 2020/21–2026/27). Denemeler
  `scripts/baglam_carpani_olcum.py` ile; temel tahmin `pazar_karnesi.py --tahmin-kaydet` çıktısıyla bire bir aynı
  (en büyük fark 0). Eşli kıyas `scripts/karne_kiyas.py` (fark × 100.000, gün kümeli SH, ±2 SH).
* İleri kayıt: Nesine'nin tüm seçeneklerini listelediği aileler, aile içinde normalleştirilmiş log-loss, maç kümeli
  %95 bootstrap.

## Tur 1

### Aday 1 — zamanlama (canlıya alındı)

Pazar karnesi C her maçın başlamadan önceki son Nesine satırındaki motor olasılığını kullanır. Bu satır yalnız Nesine
oranı değişince yazıldığından, motorun girdisi olan keskin fiyat 575 maçın 197'sinde maç öncesi son keskin fiyattan
eskiydi (fiyat yaşı maç başına göre: medyan 0,69 sa, %90'lık dilim 5,45 sa; son keskin fiyatta 0,54 ve 0,94 sa).
`scripts/zamanlama_olcum.py` iki tahmini de bugünkü kodla üretir, yalnız girdi fiyatının zamanı farklıdır
(`zamanlama.md`).

| Aile | n | geç − erken %95 |
|---|---:|---|
| MS | 553 | −0,0020 [−0,0041, −0,0003] (anlamlı iyi) |
| 2.5 Alt/Üst | 482 | −0,0004 [−0,0014, +0,0004] |
| KG | 160 | −0,0015 [−0,0050, +0,0006] |
| İY | 250 | +0,0001 [−0,0007, +0,0009] |
| İY/MS | 249 | −0,0008 [−0,0021, +0,0006] |
| Kesin skor | 49 | −0,0000 [−0,0001, +0,0000] |
| İY skoru | 48 | −0,0001 [−0,0004, +0,0000] |
| tüm aileler | 3750 | −0,0007 [−0,0018, +0,0001] |

Ana pazarlarda anlamlı kötüleşme yok. 31 aileden yalnız "Dep 0.5 Alt/Üst" (86 maç, yalnız 5'inde fiyat yenilenmiş)
+0,0024 [+0,0002, +0,0062]; bu kadar aile arasında tek sınırda sonuç şans düzeyinde.

Değişiklik (`scripts/ileri_kayit.py`, `kaydet`): taze keskin fiyatla hesaplanan motor olasılığı önceki Nesine
satırından farklıysa, Nesine oranı aynı kalsa da yeni `nesine.jsonl` satırı yazılır. Böylece maç öncesi son satır en
taze fiyatla hesaplanmış olur. Model değişmez; yalnız veri tazeliği.

### Aday 2 — favori dengesine göre skor çarpanları (reddedildi)

Skor hücresi çarpanları P(ev) − P(dep)'in üç dilimi için ayrı öğrenildi (sınırlar ve çarpanlar yalnız önceki
sezonlardan, aynı öncüller). Toplam +272 ± 185 (× 10⁻⁵, kötü); MS skoru +69,9 ± 20,0, İY/MS, 2Y skoru, gol aralığı,
MS + 1.5 anlamlı kötü. Tek çarpan takımı zaten yeterli; dilimlere bölmek gürültü ekliyor.

### Aday 3 — beklenen toplam gole göre İY gol payı (reddedildi)

Önceki sezonlarda İY payı / genel pay oranı beş toplam gol diliminde yalnız %±2 oynuyor ve sezondan sezona tutarsız.
Toplam +86,8 ± 78,5 (kötü); "En çok gol yarı" +18,2 ± 7,9, İY KG Var ve İY skoru 1-1 anlamlı kötü.

### Yan ölçüm — marj arındırma yöntemi

Arşivde (41.989 Pinnacle maçı) power yöntemi en iyi: MS'te çarpımsal +0,00042, odds-ratio +0,00012, Shin +0,00007
(sınırda) daha kötü; 2.5'te farklar ≤ +0,0001. Aday değil.

## Tur 2 (hiçbir aday geçmedi)

### Aday 1 — skor çarpanı öncülü ve geçmiş penceresi (`scripts/skor_oncul_olcum.py`, reddedildi)

Seçenekler: iki öncül × 0,5 / 2 / 4, yalnız son üç sezon. Dürüst ölçüt iç içe seçim (her sezon için yalnız önceki test
sezonlarında en iyi seçenek; 2021/22'den sonra hep × 4 seçildi): toplam −21,0 ± 34,5 (× 10⁻⁵, anlamsız), MS skoru
−5,2 ± 5,1; İY/MS, 2Y skoru, MS X + KG/1.5/2.5/3.5 Üst gibi 12 pazar anlamlı kötü. Sabit × 2 MS skorunda −12,7 ± 4,5
iyi ama 2Y skoru ve MS + 2.5 grupları anlamlı kötü (üstelik test döneminde seçilmiş olur). × 0,5 ve pencere3 kötü.

### Aday 2 — Yarı Motoru tablosunun büzülmesi (`scripts/yari_oncul_olcum.py`, reddedildi)

`kappa`, `htft_prior`, `league_prior_goals` ayrı ayrı × 0,5 / 2 / 4. İç içe seçim: toplam +11,1 ± 20,5 (anlamsız),
"En çok gol Eşit", "İki yarıda 1.5 Üst", "Her iki yarıda gol" anlamlı kötü. En iyi sabit seçenek (lig İY payı
öncülü × 2) −13,5 ± 21,1, anlamsız.

### Aday 3 — 6+ gol / 5.5 Üst kuyruğu (`scripts/kuyruk_olcum.py`, reddedildi)

Teşhis (arşiv, 50.193 maç, gerçek oran %5,70, motor ortalaması %5,74): kuyruk zaten kalibre.

| Bant | n | tahmin | gerçek | Wilson %95 |
|---|---:|---:|---:|---|
| %0-5 | 25.308 | 0,0344 | 0,0337 | [0,0316, 0,0360] |
| %5-10 | 20.341 | 0,0686 | 0,0689 | [0,0655, 0,0725] |
| %10-20 | 4.272 | 0,1278 | 0,1266 | [0,1170, 0,1369] |
| %20+ | 272 | 0,2468 | 0,2390 | [0,1921, 0,2931] |

Lig başına gözlenen/beklenen: ki-kare 31,2 / 22 lig (p ≈ 0,09; en uçlar F2 z = +2,6, E1 z = −2,1), yani lig farkı
zayıf. Deneme: toplam ≥ 6 skor hücrelerine önceki sezonlardan uydurulan çarpan, tablo 1X2 / 2.5 / KG'ye geri
oturtuldu. 5.5 Üst log-loss 0,20938 (temel); genel çarpan +0,00002 [−0,00004, +0,00008], lig çarpanı (a = 30/100/300)
+0,00014 / +0,00004 / +0,00002, hepsi iyileşme yok; iç içe seçim her sezon temeli seçti. Genel çarpanla İY ve kombine
pazarlarda 23 anlamlı kötüleşme. İleri kayıtta Nesine "6+ Gol" (94 maç, gerçek %9,6): motor %8,4, Nesine marjsız %9,0,
log-loss farkı −0,0016 [−0,0059, +0,0038], fark yok. 6+ gol için mevcut motor ölçülebilir biçimde en iyi seçenek.

### Yan ölçüm — Pinnacle ile Bet365 / en yüksek oran karışımı

MS'te log-doğrusal karışım, ağırlık yalnız önceki sezonlardan: 2022'den sonra ağırlık hep 0 (yalnız Pinnacle);
fark +0,00005 [−0,00002, +0,00011]. Aday değil.

## Tur 3 (aday geçmedi, durma kuralı)

### Aday — yalnız maç skoru tablosunun çarpan öncülü (`skor_oncul_olcum.py --secenek ms_oncul_x2 ms_oncul_x4`, reddedildi)

Tur 2'de öncül × 2 MS skorunu iyileştirip 2Y skorunu bozduğu için yalnız maç sonu pazarlarının öncülü büyütüldü
(yarı çarpanı aynı). İç içe seçim (2022/23'ten sonra hep × 4): toplam −8,2 ± 22,1 (anlamsız), MS skoru −4,5 ± 8,0
(anlamsız), MS + 2.5 grubu +2,0 ± 1,6 ve 8 pazar anlamlı kötü. Sabit × 2: MS skoru −12,7 ± 9,0 iyi ama MS + 2.5 grubu
anlamlı kötü. Kural geçmedi. (Tur 2'deki Pinnacle × diğer bürolar karışımı da bu turun ikinci olumsuz adayı sayılır.)

## Sonuç

Tur 2 ve tur 3'te hiçbir aday kuralı geçmediği için durduruldu. Tek canlı değişiklik tur 1'deki veri tazeliği
(Nesine satırı taze keskin fiyatla yenilenir, MS −0,0020). Arşivde motorun çarpanları ve büzülme ayarları iç içe
seçimle de iyileşmiyor; kuyruk (6+ gol) ve devig zaten en iyi durumda. Arşivde Pinnacle kapanışına kalan ~+0,0025 fark
zamanlamadır (toplanma anı fiyatı) ve geçmiş veride kapatılamaz. Kalan fikirler: ileri kayıt büyüdükçe (özellikle kesin
skor, 49 maç) Nesine karşılaştırmasını yinelemek; fiyatı olmayan maçların İlk Motor yolunu (`fiyatsiz_tablo.md`) ayrı
ölçmek; `ileri-kayit` çalışmasını maç başlangıcına daha yakın tetiklemek (zamanlama kazancını büyütür).

## Piyasa verimsizliği araştırması (18 Aralık 2026, olumsuz)

Soru: motorun Pinnacle kapanışından ölçülebilir biçimde daha iyi olduğu bir lig ya da segment var mı?

* Arşiv (`scripts/piyasa_verimsizligi.py`, ayrıntı `piyasa_verimsizligi.md`), geniş kapsam: 2020-07 – 2026-12, 38 lig,
  81.042 maç; MS'te 79.612 maç keskin referanslı (Pinnacle kapanışı 67.934, Betfair borsa kapanışı 11.792; Betfair
  dosyasının %99,99'u eşlendi), 2.5'te 49.662 (yalnız 22 ana lig). Lig grupları (Avrupa dışı ve takvim-yılı ligleri
  dahil), Pinnacle marj dilimleri. Doğrulamada genel fark MS +0,0022 [+0,0016, +0,0029], 2.5 +0,0023 [+0,0015, +0,0030].
  MS'te tek geçen NOR (−0,0023 [−0,0039, −0,0006], Holm p 0,023; tüm dönem BH q 0,059), ama orada motor girdisi
  ortalama kapanıştır (16 ek ligde açılış oranı yok), yani bu motorun bilgisi değil iki kapanış fiyatının farkı; ayrıca
  tamamen 2025 yazından sonraki Pinnacle kapanışlarından geliyor (o dönem çıkarılınca −0,0005 [−0,0019, +0,0007]),
  ve o dönemde arşivdeki Pinnacle kapanışı ortalama kapanıştan iki kat fazla ayrışıyor (veri kalitesi şüphesi).
  Açılış fiyatlı ana liglerde hiçbir segment geçmedi; ClubElo sinyali de kapanış hareketini göstermiyor.
* İleri kayıt, ilk 11 zamanlaması (`scripts/ilk11_zamanlama_olcum.py`, `reports/ileri_kayit/ILK11_ZAMANLAMA.md`,
  haftalık yenilenir): 230 maç. Güncellemenin yönü kapanış hareketiyle uyuşuyor (MS 1 korelasyon +0,28 [+0,17, +0,39])
  ama büyüklüğü yaklaşık iki kat fazla (eğim 0,49 [0,28, 0,71]); kapanışa uzaklık MS'te değişmiyor
  (+0,00006 [−0,00010, +0,00022]), 2.5'te kötüleşiyor (+0,00025 [+0,00009, +0,00043]). Sonuca göre log-loss farkı
  anlamsız (MS +0,0008 [−0,0028, +0,0045], n = 198). Örneklem küçük; canlı kural değiştirilmedi.

Sonuç: motorun bilgisiyle başarı ölçütünü geçen segment yok (NOR biçimsel olarak geçti ama motor girdisi kapanış ve sonuç tek döneme dayanıyor); ileri kayda ek izleme satırı eklenmedi.
