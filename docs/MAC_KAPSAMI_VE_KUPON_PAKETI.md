# Maç kapsamı, bilgi doğruluğu ve 12 kuponluk çıktı

6 Aralık 2026. Bu kural, aynı depoyu kullanan Claude, Gemini, Antigravity, ChatGPT/Codex ve Grok Bot için bağlayıcıdır. [KURALLAR.md](../KURALLAR.md) içindeki fiyat, olasılık, veri, portföy ve doğrulama kapıları korunur. Ortak motor bu paketi varsayılan olarak uygular; kalibrasyon ve bahis oynama yetkisi değişmez.

## 1. Tüm kapsamı araştır, eksikliği görünür tut

- Başta tarih ve saat aralığını TSİ ile sabitle. Kullanıcı bir liste verdiyse listedeki her maçı; aksi durumda o kapsamda Nesine'nin açtığı tüm gerçek futbol maçlarını lig ayrımı yapmadan kayda al. Bülten kodu, takımlar, organizasyon, başlama saati ve maç durumuyla tekilleştir. Ertelenen, iptal edilen, başlayan ve saati/kimliği çelişen maçlar da sayımda yer alır; maç önü kuponuna girmez.
- Her maçı tek tek incele. Önce resmî federasyon, lig ve kulüp duyuruları; ayrıca izinli bülten ve bağımsız istatistik/sonuç kaynakları. Mevcut ve ilgili olduğu ölçüde puan durumu, rakip gücü, iç/dış saha formu, gol ve devre profili, şut/xG, oyuncu/kadro, eksik ve olası ikame, dinlenme ve fikstür, saha ve maç bağlamını kontrol et. Hakem ve hava etkisini yalnızca veriyle destekleniyorsa kullan. Eski veriyi güncel diye yazma, benzer isimli takım veya rezerv takımı birbirine karıştırma.
- Kaynak hata verirse sebebi kaydet, maç kodu ve takım adlarının alternatif yazımıyla yeniden eşleştir; başka izinli kaynaklar, federasyon arşivi ve kulüp sayfasını dene. Kaynak yoksa mevcut doğrulanmış arşivi kullan ama bunu güncel teyit olarak sunma. FotMob veya izin verilmeyen servisler kaynak yedeği değildir.
- Her maça `tam doğrulandı`, `kısmi`, `kaynak bulunamadı/çelişkili` veya `başladı/bitti/ertelendi/iptal` durumunu ve eksik alanı yaz. Kaynak hatası, boş şablon, tek fikstür satırı veya oran kontrolü derin araştırma yerine geçmez. Hiçbir maçı sessizce atlama. Kapsam sayımı, tekil maç kayıtları, denenen kaynaklar ve açık eksikler görünür olmadan “tümü eksiksiz araştırıldı” deme.

## 2. Genel doğruluk kuralı

- Sadece gerçekten okunan, elde edilen veya doğrulanan bilgiyi gerçek olarak yaz. Hiçbir AI kaynak, araştırma adımı, maç, sonuç, kadro, eksik, istatistik, oran, model çıktısı, test veya işlem uydurmaz. Bir kaynak açılmadıysa açıldı; kod koşmadıysa koştu; test yapılmadıysa geçti denmez.
- Her önemli olguyu kaynağı ve gerekiyorsa gözlem zamanı ile bağla. `Doğrulanmış veri`, `model tahmini`, `yorum/çıkarım` ve `teyit yok` ayrı belirtilir. Varsayımı gerçek diye yazma; erişilemeyen veya çelişkili veriyi başka bir sayıyla doldurma. Doğrulama sonradan değişirse önceki iddiayı ve yeni kaynağı açıkça düzelt.
- Tek büro oranını bağımsız futbol tahmini, sadece yerel fiyatı borsa teyidi sayma. Maç önü değerlendirmeye başlama sonrası sonuç/kadro/oran sızdırma. Model sürümünü, piyasa referansını, oran zamanını ve veri açığını ayır; doğrulanmayan seçim paylaşımda onaylı kupon gibi görünmez.

## 3. Her tam kupon çalıştırmasında 12 ayrı rapor satırı

| Sepet | Hedef adet | Kupon başına maç |
|---|---:|---:|
| Her tercihin Nesine oranı **> 1,20** | 2 | Tam 5 |
| Her tercihin Nesine oranı **> 1,50** | 2 | Tam 5 |
| Her tercihin Nesine oranı **> 1,80** | 2 | Tam 5 |
| İlk yarı beraberlik (İY X) | 1 | En çok 5 |
| 90 dakika beraberlik (MS X) | 1 | En çok 5 |
| İlk ve ikinci yarının ikisinde karşılıklı gol | 1 | En çok 5 |
| En çok gol beklenen maçlardan doğrulanmış toplam gol seçimleri | 1 | En çok 5 |
| İlk yarı/maç sonu dönüşü (1/2 veya 2/1) | 1 | En çok 5 |
| İlk yarı/maç sonu (1/1, 2/2, 0/2 veya 0/1) | 1 | En çok 5 |

- İlk üç grupta 21 bahis ailesi taranır; normal kupona uygun tercihlerden **iki ayrı kupon**, her kuponda **tam beş farklı maç** hedeflenir. 1,20 / 1,50 / 1,80 kupon toplamına değil **tek tek tercihlerin canlı Nesine oranına** uygulanır; eşitlik yeterli değildir (iki ondalıklı bültende ilk uygun değerler 1,21 / 1,51 / 1,81). Daha az maçla normal kuponu doldurma, aynı kuponu tekrarlama.
- **Normal kuponlarda her tercihin yuvarlanmamış, kalibre model olasılığı en az %60 olmalı.** Banko, pazar, fiyat, EV, portföy ve kanıt kontrollerinden daha sıkı olan uygulanır; %60 banko onayı değildir. Yüzdesi olmayan tercih uygun sayılmaz.
- **Özel ve ayrı raporlar:** İY/MS 1/2 ve 2/1, her iki yarıda KG Var, maçın net skoru ve 6+ gol (5,5 Üst) analizlerine normal kuponun %60 şartı uygulanmaz. Bu bir yayın muafiyeti değildir: kendi pazarının güvenlik/kanıt kuralları ve gerçek olasılığı korunur. Özel adayları normal kuponu doldurmak için düşük yüzdeyle taşıma. Net skorları, kaynaklı ve geçerli maçlar elverirse ayrı en çok beş tahmin olarak göster; 6+ golü düşük gol çizgileriyle karıştırma.
- 1/2 ev ilk yarıyı önde kapatır, deplasman maçı kazanır; 2/1 tersi. 0 kodu beraberliktir. İY X, MS X, iki yarıda KG ve İY/MS senaryoları birbirine karıştırılmaz. İY/MS olasılığı ilk yarı ve maç sonunun ortak dağılımından hesaplanır. “En çok gol” bölümünde modelin toplam gol beklentisi ile bültendeki gerçek gol çizgisini ve o çizgiye ait olasılığı ayır. Devre veya özel pazar verisi yetersizse tahmin zorlanmaz.
- Mevcut ortak model, ilgili pazar motoru, kalibrasyon ve doğrulanmış araştırma ile sırala. En yüksek oranı aramak yerine tutma olasılığını, fiyat değerini, veri kalitesini ve çeşitliliği birlikte değerlendir. Son fiyatı aynı maç ve aynı seçim anahtarıyla yeniden kontrol et. Her geçerli kupon için maç/saat/pazar, bacak oranı ve model olasılığı, toplam oran, ortak tutma tahmini ve varsayımları, beklenen getiri/kayıp ve kritik riski yaz.
- Hedef dolmazsa o satıra **Onaylı kupon yok** ve somut nedeni yaz; bahis türünü atlama, araştırma ve aday sıralamasını ayrı göster; oran, kanıt veya bacak uydurma, başlamış maçı ekleme, kuralları sessizce düşürme. “Garanti” yazma. Bu çıktı analiz ve taslaktır; yapay zekâ kullanıcı adına bahis oynamaz veya para işlemi yapmaz.

## 4. Ortak motorda çalıştırma

`python scripts/gunluk_kupon.py --tarih YYYY-AA-GG` tam çalıştırmada bu paketi dener. Yalnız bu çalıştırmada son canlı denetimi geçen kuponlar `kupon_paketi.md` dosyasına bağlanır. `--hedef` ile açıkça özel toplam oran istemek eski tek hedef davranışını korur. `--kuru` ağdan veri almadan hangi adımların çalışacağını gösterir.

## 5. Kupon çıkmasa da her türde aday araştırması

Beş AI aynı günlük hattan çalışır. En güçlü maçları her istenen bahis türünde ayrı sırala; kupon filtresinin dışında kalmak analizden atılma gerekçesi değildir. Tarih ve maç kimliği doğrulanmış, ilgili pazarın olasılığı bulunabilen maçları değerlendir. Doğrudan fiyatı ve kaynaklı maç/pazar geçmişi bulunan adayları öne al; sonra düzeltilmiş olasılığa göre sırala. En çok gol bölümünde aynı kanıt düzeyinde modelin toplam gol beklentisi önce gelir. 1/2, 2/1 ve iki yarıda KG için genel maç olasılığını o olayın olasılığı gibi kullanma.

Hazır notun boş olması araştırma değildir. Her maçın dosyasında gerçek kaynakları ve eksik alanları tut; kaynak hata verirse izinli alternatifleri dene. Kaynaksız adayları kanıtlı adaylarla bir tutma. Geçerli olasılık yoksa tür başlığını yine aç, hangi kanıtın bulunamadığını yaz; yüzde uydurma. Aday listesi onaylı kupon değildir; sayıyı tamamlamak için canlı fiyat, asgari maç veya diğer kupon koşullarını değiştirme.

Ortak hat `bahis_turu_adaylari.md` dosyasına tür başına en çok beş farklı maçı, `bahis_turu_arastirma_kapsami.json` dosyasına her maçın kapsam ve kanıt durumunu yazar. Üç normal grupta her tercih kendi oran ve %60 şartını karşılar; ayrı kuponlar yalnız asıl yayın kurallarını geçtiğinde listelenir. Özel 6+ gol ve net skor için ilgili gol/maç analizi çıktıları ayrı okunur.
