# Ortak skor deneyi ve geleceğe dönük ölçüm — 2 Aralık 2026

**Karar: Üretime alma.** Adayın tutarlı olasılıklar üretmesi, daha iyi tahmin
verdiği anlamına gelmiyor. 1,20 standart alt sınırı veya diğer kupon kuralları
bu çalışmayla değişmiyor. Aday aktif seçime, modele veya kalibrasyona dokunmaz.

## Eşleşmiş geçmiş test

22 lig, ilk ve son skoru geçerli aynı 17.992 maç; 26 Temmuz 2024 – 25 Kasım
2026. Haftalık takım özellikleri ve aylık kalibrasyonlar yalnız önceki
gözlemlerden hesaplandı. Aday kendi İY/MS, İY ve MS skorları, ikinci yarı KG,
iki yarıda KG ve 6+ olaylarını aynı dağılımdan çıkarıyor. Devre durumuna bağlı
model ailesine örnek: [Dixon–Robinson çizgisini tartışan dinamik model araştırması](https://www.sciencedirect.com/science/article/pii/S0169207025001025).

| Pazar (log loss; düşük daha iyi) | Ayrı kalibrasyon | Ortak aday | Piyasa türevi | Basit takım |
|---|---:|---:|---:|---:|
| Maç sonucu 1X2 | 0,99903 | 0,99972 | 1,00060 | 1,01962 |
| İlk yarı skoru | 1,91337 | 1,91363 | 1,91338 | 1,92811 |
| Maç sonu skoru | 2,79651 | 2,79764 | 2,79908 | 2,83526 |
| İY/MS (9 sonuç) | 1,88508 | 1,88579 | 1,88812 | 1,90909 |
| İkinci yarı KG | 0,57641 | 0,57652 | 0,57652 | 0,58038 |
| İki yarıda da KG (974 gerçekleşme) | — | 0,20905 | 0,20900 | 0,21157 |
| 6+ gol (1.059 gerçekleşme) | — | 0,21505 | 0,21501 | 0,21908 |

Doğrudan marjsız arşiv 1X2 log loss: 0,99935.

MS skorunda ilk tahmin isabeti ayrı kalibrasyon %13,19, aday %13,27. Bu küçük isabet
artışına rağmen adayın tüm MS skor olasılıkları daha zayıf: log loss farkı
+0,00113, maç haftası bloklarına göre %95 aralık [+0,00033; +0,00189].
Diğer eşleşmiş farklar, Brier skorları, ilk 3 isabeti ve 9 İY/MS olay frekansı
[makine çıktısında](ortak_skor_deneyi_2026-12-02.json).

Arşivdeki 1X2/2,5 fiyatları canlı karar saati fiyatı değildir ve ileri
pazarların kendi fiyatları yoktur. Piyasa türevi sütunu, arşiv fiyatlarından
üretilmiş bir dağılımdır; doğrudan kesin skor piyasası değildir. Ayrı
kalibrasyon sütunu, mevcut yüksek-oran araştırma tarifinin kronolojik
benzetimidir; canlı hattın bütün bileşenleri değildir. Tarih aralığı daha
önceki sistem incelemeleriyle örtüşür. Canlı üstünlük veya ROI kanıtı değildir.

## Canlı seçimi etkileyemeyen kayıt ve karne

- CLV defteri, yalnız bültende aynı maç, pazar anahtarı, seçim ve fiyat
  doğrulanabiliyor ve maç başlamamışsa ilk gözlemi dondurur. Bülten en fazla
  15 dakika yaşında olmalıdır. Açılış için doğrudan keskin referans gerekir;
  model olasılığı veya kaynağı belirsiz birleştirilmiş oran açılış fiyatı olmaz.
- Kapanış, aynı kaynak ve piyasanın kayıttan sonra görülen, son 30 dakikadaki
  en yeni maç önü gözlemidir. O pencereyi gözlemediysek CLV yok. Bir kaydın
  insan tarafından ne zaman görüldüğünü veya bir fiyatın işleminin yapıldığını
  dosya ispatlamaz. Eski/kanıtsız satırlar silinmez, ölçüme katılmaz.
- Ortak günlük analiz isteğe bağlı çalıştırıldığında uygun maç başına ilk
  ortak-model ve mevcut ham skor dağılımlarını kendi AI alanında dondurur.
  Kimlik, başlama ve veri zamanı, kaynaklar, kullanılan girdiler ve içerik
  özeti kayıtta kalır. Bu dosyalar yerel kanıttır; harici zaman damgası değildir.
  Gölge aday yalnız kayıt üretir; kupon/tahmin seçimini değiştirmez.
- Sonuç karnesi, aynı resmi tamamlanmış maçları iki modele de verir. Eksik
  veya tutarsız sonuçlar notlanmaz. Birden çok `--tarih` seçilebilir:

```bash
python scripts/ortak_skor_deneyi.py --out /tmp/ortak_skor.json
QUANTFOOT_AI=chatgbttahmin python scripts/skor_golge_karne.py --tarih YYYY-MM-DD
QUANTFOOT_AI=chatgbttahmin python scripts/clv_defteri.py --sonuclandir --ozet --tarih YYYY-MM-DD
```

Geleceğe dönük veri yokken yeni modeli seçmek için gerekçe yoktur. Yeni bir
adayın canlıya alınması için en azından önceden belirlenen örnek sayısında
aynı maç ve aynı karar saatinde log loss/Brier, tam skor isabeti, nadir olay
kalibrasyonu ve log loss farkının maç bloklarına göre belirsizliği görülmeli.
