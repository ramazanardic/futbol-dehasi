# Ortak maç araştırması — her yapay zekâ için protokol

> **6 Aralık 2026 ortak kuralı:** [Tam maç kapsamı, bilgi doğruluğu ve 12 kuponluk çıktı](MAC_KAPSAMI_VE_KUPON_PAKETI.md) tüm yapay zekâlar için bağlayıcıdır. Normal kupon: her tercihte kalibre P ≥ %60; 1,20 / 1,50 / 1,80 tekli oran eşiğidir. Düşük olasılıklı özel analizler ayrı tutulur; banko kuralları gevşetilmez.

Claude, Gemini, Antigravity, ChatGPT/Codex ve Grok Bot bir maçı araştırdığında bulduğu **olguları** günün tarihiyle
ortak alana yazar; diğerleri okuyup denetler. Ortak alana **tercih, yüzde, olasılık, oran yazılmaz** ("Ortak alanlara
tahmin yazılmaz"). Kupon kuralları değişmez ([KURALLAR.md](../KURALLAR.md)); ortak araştırma P'yi değiştirmez, yalnız
veto/uyarı kalkanlarını besler.

## Mutlak kural: kaynak uydurulmaz

- Her olgu için sayfayı **gerçekten aç** (WebSearch/WebFetch, tarayıcı). Olguya o sayfanın adresini (`kaynak_url`) ve
  sayfadaki **birebir** metin parçasını (`alinti`, 20–400 karakter) yaz. Hatırladığın, tahmin ettiğin ya da arama
  sonucu özetinden çıkardığın bilgi olgu değildir.
- Bulamadığın alanı `bulunamayan_alanlar` listesine yaz. "Bulunamadı" dürüst cevaptır; uydurma değildir.
- "Tüm maçları araştır" denirse `--liste` çıktısındaki **her** maç tek tek, aşağıdaki kontrol listesinin tamamıyla
  araştırılır; hiçbir maç atlanmaz, hiçbir alan tahminle doldurulmaz.
- Doğrulayıcı her alıntıyı sayfada arar. Sayfada olmayan alıntı `alinti_bulunamadi` (kırmızı, uydurma şüphesi) olur
  ve birleştirmeye **alınmaz**.

## Dosya ve komutlar

Dosya: `arastirma/ortak/<YYYY-AA-GG>/<nesine_kodu>/<ai>.json` (`ai` = `QUANTFOOT_AI`). Her yapay zekâ yalnız kendi
dosyasını yazar; yazma aracı başkasının dosyasını reddeder. Bu alan `tahminler/` klasörlerinden ayrıdır; diğer
yapay zekâların tahmin klasörlerini açma kuralı aynen geçerlidir.

```bash
python scripts/ortak_arastirma.py --tarih D --liste [--oncelik]      # günün bütün maçları + ortak durum
QUANTFOOT_AI=<klasörün> python scripts/ortak_arastirma.py --tarih D --yaz olgular.json
python scripts/ortak_arastirma_dogrula.py --tarih D --ai <klasörün>   # sayfaları indirip alıntıları doğrular
python scripts/ortak_arastirma.py --tarih D --durum                   # gün özeti
```

`--liste` durumları: `arastirilmadi` · `kismen` · `tam` · `celiski`. `--oncelik` keskin/global fiyatlı ve banko adayı
fiyatı olan maçları öne alır (`*`). Doğrulayıcı çıkış kodu 1 ise (şema hatası ya da alıntı bulunamadı) önce dosyanı düzelt.
`--cevrimdisi` yalnız şema/tarih/URL denetler; olgular `dogrulanmadi` kalır ve hatta kullanılmaz.

## Şema

```json
{
 "surum": 1, "tarih": "2026-12-05", "ai": "claudetahmin", "olusturma_zamani": "2026-12-05T10:00:00+03:00",
 "mac": {"nesine_kodu": 3400001, "ev": "Alfa FK", "deplasman": "Beta SK",
         "kickoff_iso": "2026-12-05T20:00:00+03:00", "lig": "..."},
 "olgular": [
  {"alan": "eksik_oyuncu", "takim": "ev",
   "deger": {"oyuncu": "Ahmet Yılmaz", "durum": "oynamiyor", "rol": "GK", "onem": 3, "dakika_payi": 95, "neden": "sakatlık"},
   "kaynak_url": "https://...", "alinti": "sayfadaki birebir cümle ...", "erisim_zamani": "2026-12-05T09:40:00+03:00",
   "yayin_zamani": "2026-12-05T08:00:00+03:00"}
 ],
 "bulunamayan_alanlar": ["hakem", "hava_zemin"]
}
```

- `alan`: `eksik_oyuncu`, `supheli_oyuncu`, `kaleci_durumu`, `tahmini_ilk11`, `kesin_ilk11`, `takim_istatistik`,
  `son_maclar`, `puan_durumu_motivasyon`, `avrupa_kupa_yuku`, `teknik_direktor`, `hakem`, `hava_zemin`,
  `iki_ayak_ilk_mac`, `mac_onemi`, `diger`. `takim`: `ev` · `dep` · `mac`.
- Oyuncu alanları: `deger.oyuncu` zorunlu; `durum` ∈ `oynamiyor` · `supheli` · `oynuyor` (varsayılan: eksik →
  oynamiyor, şüpheli → supheli); `onem` 1–3 ve `dakika_payi` 0–100 isteğe bağlı.
- İlk 11 alanları: `deger.oyuncular` (isim listesi). `avrupa_kupa_yuku`: `deger.yarisma` zorunlu, `mac_tarihi`
  (YYYY-AA-GG) varsa dinlenme günü hesaplanır. `hakem`: `deger.ad`. Diğer alanlar metin ya da nesne.
- `erisim_zamani` maç gününden en çok 7 gün önce olabilir, gelecekte olamaz. `yayin_zamani` isteğe bağlıdır.
- Yasak anahtarlar (belgenin hiçbir yerinde; maç kimliğindeki `ev` hariç): `tercih`, `olasilik`, `oran`,
  `ev_kazanir`, `tahmin`, `p`, `ev` (beklenen değer), `odds`, `prob`, `secim`, `kupon`, `yuzde` ... Doğrulayıcı reddeder.

## Maç başı kontrol listesi (her alan için aranacaklar)

| Alan | Önerilen aramalar |
|---|---|
| eksik / şüpheli oyuncu, kaleci | `"<takım> injury news"`, `"<takım> team news"`, `"<takım> sakat cezalı"`, `"<takım> kadro durumu"`, transfermarkt sakatlık sayfası, kulüp sitesi |
| tahmini / kesin ilk 11 | `"<takım> predicted lineup"`, `"<takım> muhtemel 11"`, `"<ev> vs <dep> confirmed lineup"`, kulüp ve lig resmî hesapları |
| takım istatistiği, son maçlar | lig resmî sitesi, `"<takım> son maçlar"`, `"<takım> form"`, fbref/soccerway sayfaları |
| puan durumu / motivasyon, maç önemi | lig puan tablosu, `"<takım> relegation"`, `"<takım> title race"`, `"<ev> <dep> preview"` |
| Avrupa/kupa yükü | `"<takım> fixtures"`, UEFA/kupa fikstürü (son maç tarihi ve yarışma) |
| teknik direktör | `"<takım> manager sacked"`, `"<takım> teknik direktör"`, kulüp duyuruları |
| hakem | `"<ev> <dep> referee"`, `"<ev> <dep> hakem"`, federasyon atama listesi |
| hava / zemin | şehir hava durumu sayfası, `"<stadyum> pitch"` |
| iki ayaklı eşleşmede ilk maç | `"<ev> <dep> first leg result"`, `"<ev> <dep> ilk maç"` |

Güvenilir kaynaklar: lig/federasyon resmî siteleri, kulüp siteleri, transfermarkt, büyük spor haber siteleri. Her
olgu, açtığın sayfadan birebir alıntıyla yazılır.

## Birleştirme ve hatta etkisi

- Yalnız `dogrulandi` olgular birleşir. Aynı olgu ≥2 farklı alan adından ya da ≥2 yapay zekâdan doğrulanmışsa
  `teyitli`, aksi halde `tek_kaynak`. Aynı oyuncu için 6 saat içinde çelişen durum (oynuyor/oynamıyor) `celiski`;
  daha eski haber yenisine yenilir (`yayin_zamani`, yoksa `erisim_zamani`).
- `erisilemedi` (403, JS sayfası, zaman aşımı) olgular "doğrulanamadı" diye ayrı tutulur: yalnız uyarı, tek başına veto yok.
- Hat (`arastirma_notu.load_day`, kod: `src/quantfoot/data/ortak_arastirma.py`) birleşik özeti araştırma notuna işler:
  oynamıyor → `kesin_eksik`; şüpheli ya da çelişkili → `supheli`; kaleci → rol GK; Avrupa/kupa → `rotasyon`; ilk 11
  kaynakları → `muhtemel_11`. Sabah kadro filtresi (`kadro_kontrol.sabah_kadro_riski`) bunlardan veto/uyarı üretir.
- Maç ancak doğrulanmış olgu varsa **ve** çekirdek alanların (eksik, şüpheli, kaleci, ilk 11, Avrupa/kupa) her biri
  doğrulanmış olguyla ya da `bulunamayan_alanlar` ile kapsanmışsa "araştırıldı" sayılır. Boş kabuk sayılmaz.
