# Skor tahmini ve beraberlik: zamana göre ayrık test (11 Aralık 2026)

Komut: `python scripts/skor_tahmin_olcum.py` (sonuç `skor_tahmini.json`). Veri: `data/matches.csv` içinde Pinnacle
kapanış 1X2 ve 2.5 fiyatı olan maçlar. Eğitim 2019-2022 (30 bin maç), test 2023+ sezonları (18.381 maç). Skor hücresi
çarpanı, İY tablosu ve yeni katsayılar yalnız eğitim döneminden kuruldu.

## Neden bakıldı

11 Aralık'ta biten 9 maçta en olası MS skoru 3 kez tuttu (şansla ~1,1 beklenir), ilk 3 skordan biri 6 kez. 9 maçın
5'inin 2.5 Üst bitmesi beklenirken 2'si öyle bitti. Soru: gol modeli sistematik olarak fazla mı, beraberlik az mı?

## Bulgular

| Skor tablosu (test) | MS skor log-loss | En olası skor tuttu | İlk 3 skor | Beklenen gol (gerçek 2,73) | İY en olası | İY ilk 2 |
| --- | --- | --- | --- | --- | --- | --- |
| 2.5 fiyatı var | 2,869 | %13,6 | %34,7 | 2,71 | %30,0 | %51,6 |
| 2.5 fiyatı yok, eski kural (sabit 2,65 gol) | 2,898 | %13,0 | %34,1 | 2,63 | %29,7 | %51,6 |
| 2.5 fiyatı yok, yeni kural (MS fiyatından) | **2,876** | **%13,5** | **%34,6** | 2,69 | **%30,0** | %51,7 |

1. **2.5 fiyatı olan maçlarda gol fazlalığı yok.** Tahmin 2,71 gol, gerçek 2,73. 2.5 Üst olasılığı da test döneminde
   biraz düşük kalıyor (%50,9 tahmin, %51,7 gerçek). 11 Aralık'taki 9 maçlık sapma bu büyüklükte örnekte şansla
   açıklanabilir; ileri kayıt birkaç hafta izlenmeli.
2. **Asıl zayıflık 2.5 fiyatı olmayan maçlardı.** Toplam gol her maçta 2,65 sayılıyordu. Yeni kural 2.5 Üst
   olasılığını MS fiyatından okur: beraberlik ne kadar olasıysa maç o kadar az gollü, maç ne kadar tek taraflıysa o
   kadar gollü (`kapanis_motoru.implied_over25`). Test log-loss'u 2,898'den 2,876'ya iner, gerçek 2.5 fiyatıyla
   (2,869) aradaki farkın dörtte üçü kapanır. 2.5 Üst log-loss: sabit 0,690, türetilen 0,678, gerçek fiyat 0,675.
3. **Beraberlik piyasa kadar iyi.** MS beraberlik test ortalaması %25,7 tahmin, %26,3 gerçek; İY beraberlik %40,7
   tahmin, %40,6 gerçek. %28-31 beraberlik diliminde gerçek oran 2 puan yüksek, ama eğitim döneminde öğrenilen
   beraberlik düzeltmesi testte MS log-loss'u anlamlı iyileştirmedi (piyasa 0,99638; sabit kaydırma 0,99636, fark
   0,00003; lojistik kalibrasyon 0,99642, daha kötü). Çarpımsal marj ayırma beraberliği %26,0 yapıyor ama log-loss'u kötüleştiriyor (0,99667).
   Ayrı bir "beraberlik motoru" piyasanın kapanış fiyatını geçmiyor; değişiklik yapılmadı.

## Denenip açılmayanlar

- Dixon-Coles rho -0,12 / -0,09 / -0,03 / 0: test log-loss 2,8730 / 2,8719 / 2,8707 / 2,8704; skor çarpanlı üretim
  tablosu (2,8687) daha iyi.
- Beklenen gol ve favori gücüne göre 9 dilimli skor çarpanı: 2,8688-2,8692, tek çarpandan iyi değil.
- 2.5 fiyatı yokken lig ortalaması gol: 2,8981, sabitten farksız. MS fiyatı + lig 2.5 oranı birlikte: 2,8766, yalnız
  MS fiyatından iyi değil.

## Tercih tarafındaki iki hata (11 Aralık, Majadahonda)

- Seçim sabahki fiyatla yapıldı (MS 1 1,95 → kapanış 2,91). Artık fiyatı 2 saatten eski maçta tercih verilmiyor ve
  değer listesi yalnız 2 saatten taze keskin fiyatla kuruluyor (`gunun_maclari.py`, `eleme` adımı).
- Araştırma motorla çelişti, seçim düşmedi. Araştırma kaydına `celisen_secimler` alanı eklendi; orada yazan seçim
  (ya da "hepsi") tercihten ve değer listesinden çıkarılır, raporda nedeniyle gösterilir.

Olasılıklar garanti değildir. En olası skor bile maçların yalnız yaklaşık %13-14'ünde tutar; bu, piyasanın da sınırı.
