# Kurallar ve bulgular (sade özet)

Son güncelleme: 18 Aralık 2026. Bu dosya Ramazan'ın verdiği kuralları, ölçüm sonuçlarını ve günlük listelerin nerede
olduğunu kısaca anlatır. Ayrıntı her maddedeki rapor dosyasındadır.

## Değişmez kurallar

1. Kadın futboluna asla tahmin yapılmaz ve incelenmez (`AGENTS.md`, `src/quantfoot/data/fixture_scope.py`).
2. Hiçbir şeye para verilmez: yalnız ücretsiz kaynaklar ve ücretsiz planlar kullanılır.
3. 2020 öncesi veri depoya girmez.
4. Depo hep açık kalır, kaynaklar çıkarılmaz.
5. Her iyileştirme ayrı PR'dır. Testler geçer ve hiçbir pazar şans payını (~2 standart hata) aşacak kadar kötüleşmezse
   birleştirilir (`scripts/pazar_karnesi.py`, `scripts/karne_kiyas.py`).

## Nesine ile ilgili bulgular

- Nesine her seçimde adil oranın yaklaşık %80'ini ödüyor (`reports/research/nesine_marj.md`).
- 11-17 Aralık canlı kaydında 569 maçta 13.551 seçenek ölçüldü: ortalama beklenen getiri -%24,6, artıda kalan seçenek
  yok (`reports/research/guvenli_kupon.md`).
- En güvenilir seçimler (`scripts/guvenli_kupon.py`): arşivde günün ilk 5 seçimi tek tek %84 tuttu, 5'i birden
  günlerin %41'inde. Oranlar düşük olduğu için getiri eksi. Günlük liste üretimi kaldırıldı (Aralık 2026); ölçüm raporu kalır.
- 1,20-1,25 oran kuralı ölçüldü, komşu aralıklardan iyi değil; birleşik pazarlar (MS + Alt/Üst, MS + KG,
  handikap, İY/MS) tek MS'den biraz daha kötü. "MS + 1,5 marjı %6" bir kayıt eksikliğiydi
  (`reports/research/nesine_bant_ve_kombine.md`).
- Sonuç: Nesine'de uzun vadede kâr eden bir seçim kuralı bulunmadı.

## Zayıf pazarlar: denenip tutmayanlar (18 Aralık 2026)

Amaç: beraberlik (MS X, İY X, 2Y X), yarı gol pazarları (İY 0,5/1,5 Üst, İY KG, en çok gol olan yarı, her iki yarıda
gol), gol aralığı, KG Var, kesin skor ve seyrek İY/MS sonuçlarını (2/1, 1/2, 1/0, 2/0) daha isabetli yapmak.

Ölçüm: 2020-2026 arası 50.193 maç, her sezon yalnız önceki sezonlarla eğitilerek (`scripts/pazar_karnesi.py`), eşli
karşılaştırma `scripts/karne_kiyas.py` ile. Kural: hiçbir pazar şans payını aşacak kadar kötüleşmeyecek, toplam kazanç
anlamlı olacak. Aşağıdakilerin hiçbiri bu kuralı geçmedi, motorda değişiklik yapılmadı.

- Her pazarı ayrı ayrı geçmişe göre düzeltmek: çoğu pazarı kötüleştirdi. Tek tutarlı sapma "MS X + 2.5 Üst" ve "2-2"
  skorunun 2023'ten beri yarım puan kadar az tahmin edilmesi; tek başına düzeltildiğinde başka pazarlar bozuluyor.
- Beraberlik payını yakın sezonlara daha çok ağırlık vererek ayarlamak (5 farklı ağırlık): kazanç yok.
- İlk yarı gol payını maçın toplam gol beklentisine, güç farkına, aya ya da sezona göre değiştirmek: bu pay her
  durumda %44-45 civarında sabit, değiştirmek bir şey kazandırmıyor.
- Takıma özgü beraberlik/KG/İY eğilimi: bir sezondaki fazlalık sonraki sezona taşınmıyor (ilişki sıfıra yakın).
- Pinnacle fiyatını Bet365 ya da en yüksek fiyatla karıştırmak: kazanç yok. Yalnız maç başlarkenki son Pinnacle fiyatı
  daha iyi, ama o fiyat tahmin anında elde yok.
- Skor düzeltmelerini maç tipine (çok gollü/az gollü, favorili/dengeli) ya da lige göre ayırmak: kötüleştirdi ya da
  değiştirmedi.
- İY/MS tablosunu lige göre ayırmak, ev ve deplasman için ayrı ilk yarı payı, güç farkına göre İY/MS düzeltmesi:
  bazı tek pazarlar (İY/MS 2/2, İY skoru 0-1) iyileşti ama grup olarak kötüleşti.
- Birden çok özellikle birlikte düzeltme (KG, alt/üst, İY gol, 2Y beraberlik): hiçbiri anlamlı değil.
- İY/MS düzeltmesinin kaç sezona bakacağı ve ne kadar temkinli olacağı: şu anki ayar (son 3 sezon, temkin 50) en iyisi.
- Gol sayısının daha dağınık ve iki takımın gollerinin birlikte artıp azaldığı model ("ortak şok"): hafif hali
  değişiklik getirmedi, güçlü hali gol aralığı, kesin skor ve İY/MS pazarlarını kötüleştirdi.

Sonuç: ücretsiz fiyat verisiyle bu pazarlar piyasanın bildiğinin sınırında. Motorun şu anki ayarları ölçülen
seçenekler arasında en iyisi. Daha ileri gitmek için fiyattan bağımsız yeni bilgi gerekir (örneğin maç başlarken
kesinleşen ilk 11); bu bilgi ücretsiz ve zamanında bulunursa yeniden denenir.

## Global fiyat kuralı (Nesine dışında)

Kural (`src/quantfoot/markets/global_fiyat.py`):

1. Pinnacle'ın oranından marjı çıkarıp adil ihtimali bul.
2. Tutma ihtimali en az %55 olsun.
3. Piyasadaki en yüksek büro oranı en az 1,30 olsun ve Pinnacle'ın adil oranından yüksek olsun.

Arşiv ölçümü (`scripts/global_fiyat_karnesi.py`, rapor `reports/research/global_fiyat_karnesi.md`): kural 2020-2023
verisiyle kuruldu, 2023-07 – 2026-01 arasındaki hiç bakılmamış dönemde denendi. Yalnız Pinnacle fiyatı olan maçlar
sayılır (football-data bu fiyatı Ocak 2026'dan beri vermiyor).

- 3.444 seçim, %64 tuttu, ortalama oran 1,63.
- Her 100 birimde ortalama 2,7 birim kâr, şans payı ±2,7: aralık sıfırı içeriyor. **Kâr kanıtlı değil, yalnız olası.**
- Fark %2'den büyük seçimlerde kazanç görünmüyor (496 seçim, +%0,9 ± 7).
- Kural olmadan 1,30 üstü her seçim: 100 birimde 3,1 birim zarar.
- 24 Aralık 2026'ya kadar burada yazan "4.414 seçim, 3 birim kâr" sayısında beşte bir oranında Pinnacle dışı yedek fiyat
  vardı.

Bu kâr Nesine'ye taşınmaz. En yüksek oranlar yabancı bürolardan gelir; Türkiye'de bu bürolarda oynamak yasal değildir
ve kazanan hesaplar sınırlanır. Bu yüzden kural yalnız ölçüm içindir.

## Canlı ölçüm (her gün kendiliğinden)

- Fiyatlar: ücretsiz The Odds API planı, maçtan 2-45 dakika önce Pinnacle ve beş büro (`williamhill`, `onexbet`,
  `betsson`, `sport888`, `nordicbet`). Aynı istekte 10 büroya kadar ek kredi harcanmaz (aylık 500 kredi).
- Kayıt: `scripts/ileri_kayit.py` her saat çalışır (`.github/workflows/ileri-kayit.yml`, `oran-tazele.yml` döngüsü).
  Kurala uyan seçimler maç başlamadan `data/ileri_kayit/<AY>/global_secim.jsonl` dosyasına yazılır; dosyaya yalnız
  eklenir, eski satır değişmez.
- Karne: `scripts/global_secim_karnesi.py` sonuçlarla birleştirir, `reports/ileri_kayit/GLOBAL_SECIM.md` dosyasını yazar.

Karne nasıl okunur:

- "isabet": tutan seçimlerin payı. Arşivde %64.
- "ortalama oran": kaydedilen en yüksek oranların ortalaması. Arşivde 1,62.
- "getiri": her seçime 1 birim yatırılmış gibi ortalama kâr ya da zarar. Arşivde +%3.
- "± puan": şans payı. Getiri bu aralığın içinde sıfıra değiyorsa sonuç henüz şanstan ayrılmıyor.
- Birkaç yüz seçim birikmeden karar verilmez.
