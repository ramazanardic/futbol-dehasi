# Eksik oyuncunun önemi: fiyata bir şey katıyor mu?

Sonuç: Kilit oyuncu eksikliği kapanış fiyatına bilgi eklemiyor. Erken fiyattan kapanışa olan hareketi bir ölçüde
önceden gösteriyor, ama bunu para kazandıran bir uyarıya çeviremedik. Ölçü yalnız deneme olarak kalıyor, değer
listesine bağlanmadı.

## Veri

- Kadro ve değer: transfermarkt-datasets (CC0, ücretsiz): maçlar, ilk 11'ler, oyuncu süreleri, tarihli piyasa değerleri.
  Ham dosyalar `data/cache/tm_datasets/` altında önbellekte durur, repoya girmez.
- Fiyat: `data/matches.csv` Pinnacle erken (`PS*`) ve kapanış (`PSC*`) oranları.
- 13 lig (E0, SP1, I1, D1, F1, N1, P1, B1, T1, SC0, G1, RUS, DEN), 2013/14 – Mayıs 2026; 48.366 maç, 48.100'ü fiyatla eşleşti.
- Öğrenme 2021-07-01 öncesi, ölçüm sonrası (yaklaşık 14.700 maç).

## Ölçü (`src/quantfoot/markets/kadro_onem.py`)

Her takım için son 10 lig maçındaki süre payı (yakın maç ağırlıklı) ile düzenli oyuncular bulunur. İlk 11'de olmayan
düzenli oyuncuların payı mevki grubuna göre (kaleci, defans, orta saha, forvet) toplanır:

- `sure`: yalnız süre payı (önceki ilk 11 işinin ölçüsüne yakın).
- `sure_deger`: aynı, ek olarak eksik oyuncunun piyasa değerinin takımın en değerli 11 düzenli oyuncusuna oranı,
  kaleci değişimi ve en önemli üç oyuncudan biri eksik mi.

## Sonuçlar (ölçüm dönemi)

| Soru | sure | sure_deger |
|---|---|---|
| Erken fiyata göre gol log-olabilirliği | +0,0009 (güven aralığı 0,0000 – 0,0019) | +0,0006 (aralık sıfırı içeriyor) |
| Erken fiyata göre 1X2 RPS | fark yok | fark yok |
| Kapanış fiyatına göre gol ve RPS | fark yok | fark yok |
| Erken → kapanış hareketi, örneklem dışı R² | 0,070 | 0,080 |
| Değer uyarısı (erken fiyattan %3+ değer) | 1.725 seçim, kapanışa göre −%1,2, getiri −%0,9 | 2.269 seçim, −%1,1, getiri −%1,6 |
| Hareket uyarısı (tahmini hareketin en büyük %10'u) | 1.402 seçim, yön %71 tuttu, kapanışa göre +%1,5, getiri −%7,8 | 1.423 seçim, yön %73, +%1,9, getiri −%3,8 |

Okuma:

1. Kapanış fiyatı kadro bilgisini zaten içeriyor; üstüne düzeltme eklemek tahmini iyileştirmiyor.
2. Piyasa değeri, yalnız süreye göre hareketi biraz daha iyi tahmin ediyor (R² 0,070 → 0,080).
3. Hareket uyarısında erken fiyat kapanışı ortalama %1,9 geçiyor, ama gerçek getiri eksi ve örnek gürültülü.
   Daha önemlisi, football-data'nın erken fiyatı ilk 11'ler açıklanmadan alınmış. İlk 11 maçtan yaklaşık bir saat
   önce açıklandığında fiyatın ne kadarının hâlâ hareket etmediğini bu veriyle ölçemiyoruz. Yani yakalanabilir bir
   fırsat olduğu kanıtlanmadı.
4. "En önemli üç oyuncudan biri eksik" tanımı maçların %67'sinde doğru çıkıyor; bu kadar geniş bir tanım tek başına
   uyarı olarak işe yaramaz.

## Ne yapıldı, ne yapılmadı

- Ölçü ve ölçüm betiği eklendi (`scripts/kadro_onem_olcum.py`, sonuç `reports/research/kadro_onem.json`).
- Değer listesine ve uyarılara bağlanmadı; günlük tahminler değişmedi.
- İleride sınanabilir: ilk 11 işi (`kadro.jsonl`) zaten ilk 11 açıklandığı andaki fiyatı kaydediyor. Yeterli maç
  birikince "ilk 11 açıklandıktan sonra fiyat eksik oyuncu yönünde kıpırdıyor mu" doğrudan ölçülebilir.
