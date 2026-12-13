# Sonuç ve devre denetimi

Günlük rapordaki `karar` alanı PAS veya DEĞER olur. JSON tüketicileri sadece
`onayli_secimler` listesini kullanır. En olası fiyat karşılaştırması bir kontrol
satırıdır. Geçmiş kayıtlarda `tur=en_guvenli` her zaman pas kabul edilir.

Yeni ilk tahmin için referans fiyatının yaşı en fazla iki saattir.
Kayıt uzadığında son saat yeniden kontrol edilir. Daha önce izlemeye alınmış
maçların eski model fiyatına denk gelen bülten değişiklikleri korunur. Bu
satırlarda `fiyat_eski` işaretlenir ve model olasılığı ile getiri boş kalır.

Takım adları, başlama anı ve bilinen kimlikler uyumlu olduğunda aynı fikstürün
farklı yazımları tek maç sayılır. Ham defter değişmez. ESPN eşleşmesi olmayan
maçlarda ikincil kaynak LiveScore'dur. Tek bir ev/deplasman çifti, aynı saat,
FT durumu ve tutarlı ilk yarı skoru gerekir. Belirsiz, ertelenmiş veya
uzatmaya gitmiş kayıtlar bu yolla sonuçlandırılmaz. İlk doğrulanan sonuç
korunur. Eksik kart veya korner sayısı sıfır sayılmaz.

## Tekrar üretim

```bash
python scripts/beraberlik_devre_testi.py
python scripts/beraberlik_devre_testi.py --borsa-2627
python scripts/yari_tahmin.py --pinnacle 1.85 3.60 4.40 --pinnacle-ou25 1.90 1.95 --devre 2 0
```

Son satır örnek girdidir. Devre arasında kullanılan dağılım, maç öncesi ortak
skor tablosunda gözlenen ilk yarı hücresine koşullanır. Yalnız kalan goller
karşılaştırılır. Kırmızı kart, değişiklik ve canlı şut verisi eklenmez.
Önceden üretilen tahminin üzerine yazılmaz.

## 13 Aralık 2026 ölçümü

Sezon başlangıcı temmuzdur. Yalnız önceki sezonlar eğitimde kullanılır.
Kayıp ölçüsü doğal logaritma ile log-loss, düşük değer daha iyi. MS X ikili,
ikinci yarı ise üç sonuçludur. Sütunlar yalnız kendi çiftleri içinde kıyaslanır.

| Sezon | Maç | MS X | MS X düzeltme | 2Y maç önü | 2Y devre arası |
|---|---:|---:|---:|---:|---:|
| 2021 | 7804 | 0.568644 | 0.568633 | 1.047367 | 1.044208 |
| 2022 | 7767 | 0.563202 | 0.563267 | 1.048895 | 1.046581 |
| 2023 | 7742 | 0.568463 | 0.568357 | 1.04523 | 1.041757 |
| 2024 | 7645 | 0.569643 | 0.569528 | 1.050935 | 1.046763 |
| 2025 | 2921 | 0.575605 | 0.575356 | 1.052833 | 1.049201 |

İlk beş satır Pinnacle fiyatı olan 33.879 karşılaşmayı kapsar. Arşivde
fiyatı olmayan maçlar ölçüme girmez. MS X için önceki sezonların gerçekleşen
beraberlik oranı ile tahmin ortalaması arasındaki fark 500 maçlık sıfır
öncülüne doğru küçültüldü. Ortalama kayıp 0,568181'den 0,568121'e indi.
Fark çok küçük olduğu için bu düzeltme sadece deneyde kaldı. İkinci yarı
hatası devre skoru bilindiğinde 1,048505'ten 1,045199'a indi. Ek bilgi
kullanıldığı için bu sonuç maç öncesi iyileşme olarak yorumlanamaz.

2026/27 sezonunda 3.000 karşılaşmada beraberlik kaybı 0,548774’ten
0,548932’ye yükseldi. Devre bilgisiyle 2Y kaybı 1,048919’dan 1,046348’e
indi. Bu sonuçlar 13 Aralık 2026 anlık görüntüsüne aittir.

2026/27 çalışması güncellenen season_2627 arşivinden BFE fiyat
görüntülerini kullanır. Kaynak değiştiğinden ayrı ölçülür. Arşivdeki
kapanış sütunları kullanılmaz. Bu kıyaslar kârlılık ölçmez.
