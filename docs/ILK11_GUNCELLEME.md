# İlk 11 açıklanınca tahmin güncellemesi

`scripts/ilk11_guncelle.py` (GitHub işi: `.github/workflows/ilk11-guncelle.yml`, 15 dakikada bir).

## Ne yapar

1. İleri kayıt defterinde (`data/ileri_kayit`) başlamasına 100 dakikadan az kalan maçları seçer.
2. ESPN'den (ücretsiz, anahtarsız) iki takımın kesin ilk 11'ini okur. Açıklanmamışsa sonraki çalışmaya bırakır.
3. Her takımın son 10 lig maçının ilk 11'inden "düzenli oyuncu"ları çıkarır (yakın maç daha ağır; ağırlıklı payı
   %50 ve üstü). Bugünkü ilk 11'de olmayanlar eksik sayılır; kaleci / defans / orta saha / forvet diye ayrılır.
4. Kural (`src/quantfoot/markets/ilk11_guncelleme.py`):
   - Fiyat ilk 11'den **önce** alınmışsa: ölçülen eksik etkisi fiyatın ima ettiği gol oranlarına uygulanır, Kapanış
     ve Yarı Motoru yeniden çalışır.
   - Fiyat ilk 11'den **sonra** alınmışsa: tahmin değişmez (piyasa kadroyu zaten fiyatlıyor); eksikler yalnız yazılır.
   - İlk 11'in açıklandığı an temkinli alınır: ilk görüldüğü an ile başlamadan 75 dakika öncesinden erken olanı.
5. Sonuç `data/ileri_kayit/<ay>/kadro.jsonl`'e maç başına bir kez eklenir; `reports/ileri_kayit/GENEL.md`'deki
   "İlk 11 güncellemesi" bölümü güncel tahminin ilk tahminden iyi olup olmadığını sonuçlarla ölçer.

## Kanıt

- `reports/research/ilk11_piyasa.md`: açılış fiyatına karşı kaleci eksiği rakibin gol oranını ≈ %6, düzenli defans
  eksiği ≈ %3 artırıyor; orta saha / forvet eksiği anlamsız; kapanış fiyatına karşı katkı yok.
- `reports/research/ilk11_guncelleme.md`: üretim kodunun kendisiyle, etkiler yalnız 2022 öncesinde öğrenilip
  sonrasında uygulanarak yapılan geçmiş testi. **Sonuç: kanıt çıkmadı.** Maç sonucu tahmini değişmiyor, ilk yarı
  hafif kötüleşiyor (anlamsız); KG Var'daki küçük iyileşme kapanış fiyatına karşı da aynı çıktığı için ilk 11
  bilgisinden değil genel bir sapmadan geliyor.
- Bu yüzden güncellenmiş tahmin **deneme** olarak tutulur: resmi tahmin ve seçimler ilk tahminden gelir, güncel
  tahmin yalnız `kadro.jsonl`'e yazılır ve GENEL.md'de ilk tahminle karşılaştırılır. Gerçek maçlarda belirgin bir
  iyileşme görülmeden seçimlere bağlanmaz.

## Zamanlama ve yerel çalıştırma

GitHub zamanlanmış işleri yoğun saatlerde 1-2 saate kadar gecikebilir ya da hiç başlamaz (11 Ara: 15 dakikalık cron
80 dakikada bir kez bile başlamadı). Bu yüzden işi asıl `oran-tazele` döngüsü başlatır: 15 dakikada bir, bakılacak
maç varsa (`--bekleyen`). Döngü durursa ya da gecikirse, ilk 11 başlamadan yaklaşık 60 dakika önce
açıklandığı için gecikmeli bir çalışma bazı maçları kaçırır (maç başladıktan 10 dakika sonrasına kadar yine bakılır,
ama o zaman fiyat çoğunlukla ilk 11'den sonra alınmış olur ve tahmin değişmez). Kaçırmamak için aynı betik
bilgisayarda çalıştırılabilir:

```bash
python scripts/ilk11_guncelle.py --dongu 10 --git-pull   # 10 dakikada bir, her turda depoyu günceller; Ctrl+C
```

Yerel çalıştırma deftere yazmaz (`--defter` verilmedikçe); özet `tahminler/ilk11/<gün>.md`'ye ve ekrana yazılır.

## Kör test için maç önü veri kanıtı

`--defter` ile zaman damgalı gözlemler ayrıca `data/ileri_kayit/<ay>/mac_onu.jsonl` dosyasına **yalnızca eklenir**.
Başlamış maç veya cevabı başlama saatinden sonra dönen istek, maç önü gözlemi sayılmaz.

- **`ilk11`:** ESPN'de iki tam ilk 11'in gerçekten görüldüğü UTC an, kaynak maç kimliği, oyuncu kimliği/adı ve
  mevkii. Takım geçmişi ikinci aşamada sorgulanır; bu sorgu hata verse de ilk 11 kaybolmaz.
  Bir ilk 11 oyuncusu geçici olarak `SUB` veya boş mevkiyle gelebilir: ham kayıt ve oyuncu kimliği korunur,
  ancak bu etiketleri içeren takım geçmişi mevkiye göre eksik hesabına girmez. Genel rapor kadro kapsamını
  ESPN maç kimliği başına bir kez sayar, kullanılabilir mevki kapsamını ayrıca gösterir.
- **Fiyat kanıtı:** İlk 11 görülene kadar deftere girmiş, alış ve deftere giriş saati belli olan ilk/son fiyat
  (`fiyat_ilk`, `fiyat_son`, 1X2 ve aynı satırda varsa 2,5). İlk kayıt bayinin gerçek açılışı değildir;
  son kayıt da maçın kapanışı değil, kadro gözlemi anındaki en son doğrulanmış fiyattır.
- **`fpl_durum`:** Premier League'de, iki kulüp emin biçimde eşleştirilebilirse resmî FPL'den zaman damgalı
  sakat, cezalı, şüpheli veya uygun değil etiketleri ve gözlem anındaki oyuncu dakika/gol bilgisi.
  Başka ligde veri yoksa boş kalır. ESPN ilk 11'inde yer almamak tek başına sakatlık veya ceza sayılmaz.
- Eski `kadro.jsonl` dosyalarına geriye dönük zaman damgası yazılmaz.
  Yeni kayıtlarda `ilk11_gozlem_utc` gerçek gözlem, `ilk11_kabul_utc` ise fiyat karşılaştırması için kullanılan
  mevcut temkinli varsayımdır. İkisi aynı şey değildir; araştırma kaydı model ağırlıklarını değiştirmez.
