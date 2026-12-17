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
