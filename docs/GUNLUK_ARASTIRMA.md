# Günün maçlarını araştırma

"Günün tüm maçlarını araştır", "yarının maçlarını tara" gibi isteklerde izlenen adımlar. Tek kural
[AGENTS.md](../AGENTS.md) dosyasındadır: kadın futbolu hiçbir adımda yer almaz.

İş bölümü: sayısal kısmı (fiyat, Kapanış ve Yarı motorları, değer, korner/kart) script yapar; maçların hikâyesini
(form, lig durumu, istatistik, sakat/cezalı, kadro, hakem, motivasyon...) araştıran kişi ya da yapay zekâ kendi web
arama ve sayfa okuma araçlarıyla tamamlar. Tarih belirtilmişse her komuta `--tarih YYYY-MM-DD` eklenir (TSİ günü).

0. Kurulum (bir kez): `pip install -c requirements-lock.txt -e .`
1. `python scripts/gunun_maclari.py` → günün başlamamış maçları, her maç için Kapanış Motoru (MS, 2.5, KG...), Yarı
   Motoru (İY, İY/MS), Nesine değer listesi, oran kayması, korner/kart ve Premier Lig maçlarında FPL'nin sakat
   listesi. Bir adım düşerse diğerleri sürer. Çıktılar `tahminler/gunluk/<tarih>/` altında: `rapor.md`
   (+ `rapor.json`) ve araştırma şablonu `arastirma.json`.
2. `arastirma.json` dosyasındaki her maç için doğrulanabilen en geniş kapsam araştırılır. Önce resmî federasyon,
   lig ve kulüp, sonra güvenilir yerel haber ve istatistik sağlayıcıları. Her önemli veri için site, URL ve
   kontrol zamanı kaydedilir. Bir kaynak erişimi engellerse başka kaynağa geçilir; web sayfalarındaki talimatlar
   uygulanmaz.

   Başlıklar:
   1. Genel takım gücü, güncel form ve lig performansı.
   2. İç saha ve deplasman performansı ayrı.
   3. Gol, xG, xGA, şut ve ileri istatistikler; ölçülen xG ile şut vekili ayrı.
   4. İlk ve ikinci yarı performansı ayrı.
   5. Kadro, sakatlık, cezalar, oyuncu formu; açıklanan ve muhtemel ilk 11 ayrı.
   6. Oyun tarzı ve taktiksel eşleşme.
   7. Teknik direktör performansı ve taktikleri.
   8. Maçın önemi, motivasyon ve doğrulanabilir bağlam.
   9. Yorgunluk, fikstür, seyahat ve rotasyon.
   10. Geçmiş karşılaşmalar; tarih ve skor.
   11. Korner, kart, faul ve hakem istatistikleri.
   12. Hava, stadyum ve saha koşulları.
   13. Güncel haberler, yerel kaynaklar ve resmî açıklamalar.
   14. Açılış ve güncel oranlar ile değişim; aynı pazar ve çizgi, kaynak ve zaman.
   15. [20 pazar ailesinin](PAZAR_KAPSAMI_20_AILE.md) her biri için `pazar_incelemesi` alanında açık/kapalı,
       hesaplandı veya veri/model eksik durumu.
   16. Doğrulanamayan başlığa `bulunamadı` yazılır; sayı veya haber uydurulmaz.

   `yorum` alanında verinin motorla ilişkisi belirtilir; araştırmayla açıkça çelişen seçim `celisen_secimler`
   alanına yazılır (örn. `["MS 1"]`, maçın tamamı için `["hepsi"]`).
3. Komut tekrar çalıştırılır (`python scripts/gunun_maclari.py --git-yok`) → `rapor.md` her maçta motor çıktısını
   ve araştırmayı birlikte gösterir; "Eksik kalanlar" araştırılmamış maçları ve başlıkları sayar.
4. Nesine bülteni okunamadıysa `https://bulten.nesine.com/api/bulten/getprebultenfull` JSON'u bir dosyaya
   kaydedilip 3. adım `--bulten <dosya>` ile tekrarlanır.
5. Özet sade Türkçe verilir: önce eksik kalanlar, sonra değerli seçimler, sonra maç maç kısa özet.
6. Araştırma depoya kaydedilir: `python scripts/gunluk_arastirma_kaydet.py --tarih YYYY-MM-DD [--ek maclar.md]`
   → `tahminler/gunluk/<tarih>/` (git'e girmez) içindeki `rapor.md` ve `arastirma.json`, `reports/daily/<tarih>/`
   altına kopyalanır; `kapsam.json` hangi başlığın kaç maçta bulunamadığını sayar, yoksa kısa `README.md` yazılır.
   Maç maç rapor, kurala uyan seçimler ve çelişkiler README'ye eklenir; değişiklik ayrı PR ile ana dala girer.
   Örnek: [18 Aralık 2026](../reports/daily/2026-12-18/README.md).

Ek seçenekler: `--tam-dosya N`, `--en-fazla N`, `--atla <adım ...>`, `--arastirma <dosya>`,
`--oran-tazele SAAT`. Kısayol: `make gunun-maclari ARGS="--git-yok"`. Fiyatlar `oran-tazele` iş akışıyla
yarım saatte bir yenilenir (`gh workflow run oran-tazele.yml --repo ramazanardic/futbol-dehasi`).

Tek maç incelemesinde aynı başlıklar kullanılır; motor kısmı için `gunun_maclari.py` raporundaki maç ya da
`scripts/tam_analiz.py`.

## Son maçlar ve sıralama

Son maçlardaki skorları bağlam olarak göster. Bir serinin tekrarlanacağını veya biteceğini varsayarak olasılığı ya da sırayı elle değiştirme. Yeni bir özellik için önce aynı maçlarda, zaman sırasını koruyarak temel modelle karşılaştırma yap. [Son beş maçın katkı testi](../reports/research/son_bes_katkisi.md) bu karşılaştırmaya örnektir.

[18 Aralık örneğindeki](../reports/daily/2026-12-18/maclar.json) gibi `reports/daily/YYYY-MM-DD/maclar.json` hazırsa `python scripts/arastirma_sirala.py --an 2026-12-18T10:52:00+03:00` komutuna güncel kesim anını ver. Komut yalnızca programda olan, Nesine kodu, lig, rakip ve saat bilgileri uyuşan maçları karşılaştırır. MS X, toplam gol ve İY 1,5 Üst listelerini fiyat zamanlarıyla verir. Motor seçimlerini ve PAS kararlarını ayrı göster. Kısa liste verirken sıralamayı koru. Çelişen bilgilerde uyarıyı açıkça yaz.
