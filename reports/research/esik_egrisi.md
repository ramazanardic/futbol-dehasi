# Nesine değer eşiği eğrisi (17 Ara 2026)

Soru: değer önerileri neden bu kadar az (8 günde ~4) ve eşiği düşürmek ya da pazarı genişletmek kârı bozmadan sayıyı
artırır mı? Ölçüm: `python scripts/esik_egrisi.py` (11-18 Ara, 578 maç, ileri kayıt). CLV = Nesine oranı x kapanıştaki
keskin fiyattan motor olasılığı - 1; hata payı maç kümeli.

| Kapsam | Eşik | Günde öneri | CLV |
|---|---|---|---|
| Bugünkü (MS, 2.5, İY, İY/MS) | +%4 | 0,5 | -%9 ± 9 |
| Bugünkü | %0 | 0,9 | -%15 ± 6 |
| Bugünkü | -%10 | 7,8 | -%16 ± 2 |
| Tüm pazarlar (kombine dahil) | +%4 | 2,6 | -%21 ± 2 |
| Tüm pazarlar | %0 | 4,4 | -%20 ± 2 |
| Tüm pazarlar | -%10 | 22,4 | -%18 ± 2 |
| En olası seçim listesi (`en_guvenli`) | - | ~87 | ROI -%23 ± 3 (693 sonuç) |

Neden: Nesine'nin payı neredeyse her pazarda ~%25 (MS, KG, 2.5, İY, Tek/Çift ~%24,7; handikap ve MS+gol kombineleri
~%30). Bir seçimin değerli olması için Nesine'nin kendi fiyatından ~%30 sapması gerekir. Kayıt anında eşiği geçen
fırsatların çoğu ince borsa fiyatındaki (çoğu Smarkets) oynamadan geliyor; kapanışta geri dönüyor. Geriye dönük en iyi
durumda bile (kapanış fiyatını bilerek) 578 maçın yalnız 24'ünde Nesine bir an +%4'ün üstündeydi ve bu fırsatlar
maçtan saatler önce bilinemeyen büyük piyasa hareketlerinden (kadro haberi) doğuyordu.

Sonuç: eşik ve pazar değişikliği yapılmadı; ikisi de kapanışa göre %10-20 zarar demek. Genişletilmiş pazarların
`ileri_kayit.py` değer taramasına girmemesi bu yüzden koruyucu. Maça yakın 10 dakikalık tarama `nesine_uyari.py`
(`--ek-pazarlar`) zaten çalışıyor. Veri büyüdükçe bu ölçüm yeniden çalıştırılmalı.

## Düşük eşikli ayrı liste (17 Ara, Ramazan: "Eşiği düşür")

`scripts/ileri_kayit.py` artık değer listesinin yanına ayrı `dusuk_esik` türünde seçim yazar: MS, 2.5, İY ve İY/MS'de
EV'si -%8 ile pazarın değer eşiği arasında kalanlar. Değerli seçim sayılarına, hata analizine ve motor kanıtına girmez;
haftalık karnede ve ileri kayıt raporunda kendi satırıyla ölçülür.

Eşik seçimi (bugünkü kapsam, değer eşiğinin altındakiler): -%3'te günde 1,1 öneri ve kapanışa göre -%14; -%5'te 1,8
ve -%15; -%8'de 3,9 ve -%17 ± 2; -%10'da 7,5 ve -%16; -%15'te 96 ve -%15. Kayıp her eşikte aynı bantta, günde birkaç
öneri veren -%8 seçildi.

Fiyat kaynağı: motor olasılığı zaten global borsa fiyatlarından (Matchbook, Smarkets, varsa Pinnacle/Betfair) payı
temizlenerek hesaplanıyor; MS ve 2,5'te motor ile doğrudan payı temizlenmiş borsa fiyatı arasındaki fark medyanda
sıfır. Bu yüzden üç yol aynı sonucu verdi (MS ve 2,5, -%8 eşik, kapanış borsa fiyatına göre): yalnız motor günde
2,0 öneri ve -%13 ± 3; doğrudan global fiyat farkı 1,5 ve -%11 ± 4; ikisinin ortalaması 1,5 ve -%11 ± 4. Farklar hata
payı içinde. Zararın kaynağı fiyat kaynağı değil, Nesine'nin payı.
