# 90 dakika gol pazarları: üçlü pilot

Ayrı araştırma kapsamı: 2,5 alt/üst ve maç geneli KG Var/Yok. İlk yarı,
2. yarı, başka çizgiler ya da iki yarıda KG bu pilotta yer almaz.
Aynı maçın üç tahmini ancak aynı karar penceresi ve doğrulanmış iki taraflı
piyasa kanıtı varsa kaydedilir; gol/korner pazarı birbirinin yerine kullanılmaz.

Oransız kol, 1X2 pilotunun tarihsel gol beklentisini kullanır. Mevcut kol
anlık analizdeki iki karşıt olasılığı, piyasa kolu tek keskin sağlayıcıdan
doğrudan alınan iki ham decimal fiyatı kullanır. Aynı yüzdeleri veren
mevcut model ile piyasa bağımsız başarı gibi gösterilmez.

Mevcut kayıt komutuna `--gol-piyasa DOĞRUDAN_FIYATLAR.json` ekleyin.
Dosya aşağıdaki gibi nesnelerden oluşan bir listedir; örnek değerler temsili:

```json
[
  {
    "code": "1234", "home": "A", "away": "B",
    "kickoff_iso": "2026-12-05T18:00:00+03:00",
    "market": "ft_ou_2_5", "source": "Smarkets (borsa)",
    "origin": "direct_two_way",
    "quote_at": "2026-12-05T16:59:00+03:00",
    "captured_at": "2026-12-05T16:59:05+03:00",
    "odds": [1.93, 2.02]
  }
]
```

Sıra 2,5 için [üst, alt], `ft_btts` için [var, yok]. Yerel veri
dosyasında sözleşmeyi doldurmak, fiyatın gerçekten kaynaktan alındığının
harici kanıtı değildir; veri toplama adımı ve kaynak dökümü muhafaza
edilmelidir. BTTS ve 2,5 için bağımsız ham fiyat dosyası yoksa 1X2
oranlarından türetmeyin. Bu seçenek otomatik veri sağlayıcısı eklemez.

`olc` gol kaydını ayrı puanlar; 1X2 ile aynı dosya grubunda birleştirmeyin.
Kesin maç sonuçlarıyla kapsam, doğru sayısı, log loss, Brier ve güven
dilimleri gösterilir. Sonuçlar deneysel, tekli/kupon önerisi değildir.
