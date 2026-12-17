# Futbol Dehası karar ve ölçüm kuralları

[İleriye dönük rapor](../reports/ileri_kayit/META_GOLGE.md) · [Piyasa kıyası](../reports/ileri_kayit/PIYASA.md) · [Hata analizi](../reports/ileri_kayit/HATALAR.md)

## Tahmin ile seçimi ayrı tut

1. Araştırma tüm uygun erkek futbolu maçlarını kapsar. Mevcut kapsam ve mükerrer kayıt filtreleri korunur.
2. Motor olasılıklarına oran veya günlük adet kotası uygulanmaz. Kullanıcıya sunulan tercihler için Nesine ve ortak pazar kuralları geçerlidir. Meta model seçim onayı vermez.
3. Pro'nun yalnız geçmiş maçlarla üretilen bağımsız MS kaydı kullanılır. Kapanış ve Yarı aynı skor dağılımından beslendiği için iki bağımsız oy sayılmaz. Nesine, karşılaştırma ve bant ölçümü içindir.
4. Eksik veri, belirsiz zaman veya çelişkili sonuç başarı sayılmaz. Sonuç bulunamayan satırlar ayrı tutulur. Kanıt azsa güven derecesi yükseltilmez.

## Saatlik çalışma

Mevcut ileri kayıt işi gerçek bültenle çalışınca meta-v1, 22 pazar ailesi için tam olasılık ve tam Nesine oranı arar. Listesi
[ileri_piyasa.py](../src/quantfoot/evaluation/ileri_piyasa.py) içindedir. Her ailede bütün seçeneklerin varlığı gerekir.
Korner, kart ve oyuncu istatistikleri bu deneye girmez. Bağımsız yarı olasılıkları çarpılarak yeni kombine üretilmez.

Yeni kayıt için fikstür, fiyat kaynağı ve Nesine başlama saatleri eşit olmalıdır.
Bülten en fazla 5 dakika, motor girdileri en fazla 2 saat eski olabilir. Kontrol kaydın sonunda tekrarlanır.
Yeni ama eksik bir fiyat satırı varsa eski bültene dönülmez. Aynı fiyat yeniden doğrulandığında bu turun yeni zaman damgası saklanır. Her maç ve pazarın ilk geçerli tahmini
aylık meta_golge.jsonl dosyasında saklanır. Atlanan maç kimlikleri calisma.jsonl içinde nedenlerine göre gruplanır.

İlk Motor, oran kullanmadan günlük arşiv motoruyla ve aynı gözlem anında hesaplanır.
Belirsiz takım eşleşmesi veya 90 günü aşan takım geçmişinde İlk Motor boş bırakılır.
İlk Motor ölçüme girer; meta ağırlıklarını ya da canlı seçimleri değiştirmez.
Gerçek Nesine oranı olan tercihlerde doğru, yanlış ve kapsama ayrı görünür. İlk ve Pro kıyasında, her iki motorun
en olası tercihinin gerçek oranı varsa aynı maçlar kullanılır; oranı olmayan tercih başka seçenekle ikame edilmez.

## Öğrenme ve bağımsız ölçüm

TSİ gün başlangıcından önce sonucu kaydedilmiş maçların ilk geçerli pazar gözlemi eğitime girer.
Eski eğitim kayıtlarının bir bölümünde bülten ve model başlama saatleri ayrı tutulmamıştır.
Bunlar ileriye dönük meta başarısı sayılmaz. Pro'lu ve Pro'suz karşılaştırma grupları ayrıdır.
İlk 50 ortak örneğe kadar temel dağılım aynen korunur. Pro grubu yetersizse yalnız temel modelin kalibrasyonu denenir.

Her pazar için temel dağılım ve 0,85 ile 1,15 kuvvetleriyle yeniden normalize edilmiş halleri karşılaştırılır.
MS için uygun olduğunda Pro eklenir. Ortalama log-loss hesabında ligin payı n/(n+200), kalanı genel örneklemdir.
Ağırlıklar kaybın negatifinin örnek sayısının karekökü ile çarpılıp üstel olarak normalize edilmesiyle bulunur.
Bu ayarlar ilk deneyin varsayımlarıdır. Yöntem değişirse model sürümü de değişmelidir.

## Üretime geçiş

Aynı pazar ve aynı Pro grubunda en az 1.000 sonuç ve en az 30 ayrı maç günü aranır.
Günleri bütün olarak yeniden örnekleyen 2.000 tekrarlı %95 aralığın üst ucu her referansa karşı sıfırdan küçük olmalı.
Ayrıca Brier düşmeli ve kalibrasyon hatası artmamalı. gerçek oranı olan en az 1.000 ortak,
30 farklı maç gününe yayılan örnekte isabet artmalı ve oran eşiğindeki kapsama referansın
altına düşmemeli. Geçenler yalnız elle inceleme adayıdır.
Pazarlar arasında çoklu deneme, lig yoğunlaşması, sezon değişimi ve yeni bağımsız zaman dilimi ayrıca incelenmeli.
Bantlardaki isabet ve fiyat avantajı ayrı ölçümlerdir. Hiçbiri garanti oluşturmaz.

Araştırma hatası mevcut kaydı veya sonuçlandırmayı durdurmaz. Uyarı çalışma çıktısında görünür.
Özeti yeniden üretmek için `python scripts/ileri_kayit.py --adim ozet` çalıştırılır.
Bu komut geçmiş tarihli meta tahmini oluşturmaz.
