# İlk 11 güncellemesi geçmişte tahmini iyileştirir miydi?

> **Denetim notu:** Bu arşiv raporu eski maç eşleştirmesiyle üretildi. İlk yarı sayıları, düzeltilen eşleştirmeyle yeniden ölçülene dek doğrulanmış performans olarak kullanılmamalı.

Üretim: `python scripts/ilk11_guncelleme_dogrulama.py` → sayılar `ilk11_guncelleme.json`. Canlı işin
(`scripts/ilk11_guncelle.py`) kullandığı kodun kendisi (düzenli oyuncu tanımı, eksik hesabı, gol oranı kaydırma,
Kapanış ve Yarı Motoru) geçmişe uygulandı.

## Yöntem

- **Örneklem:** ESPN'den 5 büyük lig (D1, E0, F1, I1, SP1), 2019/20–2024/25, 10.266 maçın iki ilk 11'i.
- **Eğitim:** Eksik etkileri yalnız 2022-07-01 öncesindeki 5.009 maçta, açılış fiyatına (Pinnacle `PS*`) karşı
  Poisson modeliyle öğrenildi ve canlı işteki gibi küçültüldü. Sonrası modelin görmediği veridir.
- **Test:** 2022-07-01 sonrası ~5.180 maç. Her maçta tahmin önce fiyattan, sonra ilk 11 eksikleriyle kaydırılmış
  fiyattan üretildi. Fark = log-kayıp(sonra) − log-kayıp(önce); **eksi iyileşme demek.** Aralıklar %95, güne göre
  kümelenmiş bootstrap.
- İki fiyatla ayrı ölçüldü: açılış (ilk 11'den önce alınmış fiyatın yerini tutar; canlı işin düzelttiği durum) ve
  kapanış (ilk 11'den sonra; canlı iş bu durumda dokunmaz, karşılaştırma için).

## Öğrenilen etkiler (açılış fiyatına göre, rakibin / kendi gol oranına etkisi)

- Rakip kalecisi eksik: rakibe karşı atılan gol **+%7,0 ± 3,1** (küçültülmüş hali +%5,9).
- Rakip düzenli defansı eksik: **+%2,7 ± 1,3** (küçültülmüş +%2,3).
- Rakip forveti eksik: −%3,6 ± 1,9 (küçültülmüş −%2,8; mantıksız yönde, gürültü olabilir).
- Takımın kendi eksikleri: hepsi sıfırdan ayırt edilemiyor.

## Sonuç (test dönemi, eksi = iyileşme)

| Pazar | Açılışa karşı | %95 aralık | Kapanışa karşı | %95 aralık |
|---|---|---|---|---|
| Maç sonucu | −0,00018 | [−0,00090, +0,00058] | +0,00005 | [−0,00071, +0,00082] |
| 2.5 Üst/Alt | −0,00064 | [−0,00135, +0,00003] | −0,00045 | [−0,00117, +0,00025] |
| KG Var/Yok | −0,00054 | [−0,00093, −0,00013] | −0,00049 | [−0,00090, −0,00009] |
| İlk yarı 1X2 | +0,00022 | [−0,00034, +0,00080] | +0,00034 | [−0,00026, +0,00090] |

## Değerlendirme

**İlk 11 güncellemesinin tahmini iyileştirdiğine dair kanıt çıkmadı.**

- Maç sonucu tahmini değişmiyor; aralık sıfırı rahatça içeriyor.
- İlk yarı tahmini hafifçe kötüleşiyor (anlamsız).
- 2.5 gol pazarında küçük bir iyileşme var ama sıfırı kıl payı içeriyor.
- KG Var'daki küçük iyileşme anlamlı görünüyor, ama **kapanış fiyatına karşı da neredeyse aynı**. Kapanış fiyatı
  ilk 11'i zaten içerdiği için bu kazanç ilk 11 bilgisinden değil, genel bir gol dağılımı sapmasından geliyor.
  Yani ilk 11'e bağlanamaz.
- Test maçlarının neredeyse hepsinde (5.165 / 5.178) en az bir düzenli oyuncu eksik çıkıyor; tek tek etkiler
  çok küçük olduğu için kaydırmalar çoğunlukla 1 puanın altında kalıyor.

Önceki araştırma (`ilk11_piyasa.md`) açılış fiyatına karşı kaleci ve defans eksiğinde gerçek bir sinyal bulmuştu.
Bu test, aynı sinyalin canlı işin kuralıyla tahmine çevrildiğinde ölçülebilir bir kazanca dönüşmediğini gösteriyor.

## Karar

Canlı iş çalışmaya devam ediyor ama güncellenmiş tahmin **deneme** olarak kalıyor: resmi tahmin ve seçimler ilk
tahminden gelir, güncel tahmin yalnız `data/ileri_kayit/<ay>/kadro.jsonl`'e yazılır ve `reports/ileri_kayit/GENEL.md`
"İlk 11 güncellemesi" bölümünde gerçek sonuçlarla ilk tahminle karşılaştırılır. Orada belirgin bir iyileşme
görülmeden seçimlere bağlanmaz.
