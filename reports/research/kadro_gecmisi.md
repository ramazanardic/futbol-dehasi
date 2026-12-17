# Kadro ve xG geçmişi: fiyata bilgi ekliyor mu? (17 Ara 2026)

Betik: `scripts/kadro_gecmisi_testi.py` → `reports/research/kadro_gecmisi.json`.

## Veri

* `data/arsiv/kadro/`: ESPN `/summary` maç kadroları ve oyuncu istatistikleri, 31 erkek ligi, 2019/20–2025/26,
  67.975 maç, yaklaşık 2,2 milyon oyuncu satırı. Kadın maçları elendi. Önceki ilk 11 çalışması 5 lig ve
  2019/20–2024/25 ile sınırlıydı.
* xG: `data/xg/understat_maclar.csv.gz` (6 lig, 2019/20–Eylül 2025) ve `data/xg/fd_xg_maclar.csv.gz` (2026/27).
  ESPN xG vermiyor. 2025/26'nın kalanı için izinli ücretsiz xG kaynağı bulunamadı.
* 59.169 maç football-data satırıyla (tarih ±1 gün, skor, takım adı benzerliği) eşleşti. Öğrenme 2023-07-01 öncesi,
  sınama sonrası (yaklaşık 16.100 maç; xG'li sınama 3.990 maç).

## Özellikler (hepsi yalnız maçtan önceki bilgiyle)

1. Rotasyon: son 10 ilk 11'e göre eksik düzenli oyuncu (kaleci, defans, orta saha, forvet), `ilk11_piyasa_testi.py` tanımlarıyla.
2. Oyuncu kalitesi: ilk 11'in maç başına (gol + asist + 0,3 × isabetli şut) değeri, 5 maçlık önsel ile küçültülmüş,
   takımın kendi ortalamasından sapma.
3. xG formu: takımın önceki maçlarındaki xG farkının üstel ortalaması (yarı ömür 8 maç), ev − deplasman.

Sınama: Pinnacle açılış (`PS*`) ve kapanış (`PSC*`) 1X2 olasılıklarına logit kaydırması, RPS ve log-loss farkı,
gün kümelenmiş bootstrap ile %95 aralık. Negatif fark = fiyattan iyi.

## Sonuçlar

| Özellik | Açılış RPS farkı | Kapanış RPS farkı | Kapanış log-loss farkı |
|---|---|---|---|
| Rotasyon | −0,00011 [−0,00035, +0,00011] | 0,00000 [−0,00009, +0,00009] | −0,00001 |
| Oyuncu kalitesi | 0,00000 | +0,00002 [−0,00002, +0,00006] | +0,00006 |
| Rotasyon + kalite | −0,00009 [−0,00033, +0,00014] | +0,00003 [−0,00007, +0,00013] | +0,00008 |
| xG formu | −0,00044 [−0,00072, −0,00016] | −0,00034 [−0,00056, −0,00012] | −0,00136 [−0,00216, −0,00059] |

* Kadro ve oyuncu kalitesi kapanış fiyatına bir şey eklemiyor; açılışta da aralık sıfırı kesiyor. Piyasa kadroyu zaten fiyatlıyor.
* Gol pazarında (2,5 alt/üst fiyatından türetilen gol oranları) kadro etkisi açılışta +0,00015, kapanışta −0,00031 log-olabilirlik; ikisi de anlamsız.
* Üretimdeki ilk 11 etkileri (5 lig) ile 31 ligden yeniden öğrenilen etkilerin farkı açılış gol pazarında +0,00018 [−0,00054, +0,00093]:
  anlamsız, `reports/research/ilk11_piyasa.json` değiştirilmedi.
* xG formu kapanışa küçük ama anlamlı bilgi ekliyor. Ayrıntı (tüm `matches.csv`, kapanış, yarı ömür 8):
  yarı ömür 4/8/16 hepsi anlamlı (RPS −0,0002 civarı). Katkı İtalya ve İspanya'dan geliyor; Almanya, Fransa ve Rusya'da işaret yok.
  Sezon sezon: 2021/22 ve 2022/23'te yok, 2023/24 ve 2024/25'te anlamlı, 2025/26'da veri az (873 maç) ve aralık sıfırı kesiyor.
  Eski `xg_etki.md` sonucu (karışım ağırlığı 0) farklı bir sınamaydı (modelle karışım); burada fiyata doğrudan kaydırma ölçüldü.

## Düzeltilen hata

İlk çalıştırmada xG formu maça yalnız lig + tarih + skorla bağlanıyordu; aynı gün aynı skorla biten maçlarda başka maçın değeri
geliyordu ve etki şişik çıkıyordu (kapanış RPS −0,00094). Anahtar Pinnacle fiyatlarıyla genişletildi, belirsiz eşleşmeler boş bırakıldı.

## Sonuç ve sonraki adım

Üretim kodu değişmedi, bu yüzden pazar karnesi değişmez. xG formunun kapanış fiyatına kaydırma olarak eklenmesi ayrı bir iş:
etki küçük (log-loss −0,0014), iki ligden geliyor ve 2025/26 için xG eksik. Bağlanacaksa yalnız xG'si olan ligler için,
pazar karnesi öncesi/sonrası ölçümüyle yapılmalı.
