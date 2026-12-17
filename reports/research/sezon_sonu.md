# Sezon sonu gol etkisi

Soru: motorun yanlış bildiği maçlarda sistematik bir neden var mı? `scripts/arsiv_hata_taramasi.py` 525 grup
testinde (2020/21-2026/27, 50.193 maç, sızıntısız) tek tutarlı gol sapmasını ligin son üç haftasında buldu.

## Bulgu

Takımların ligde en çok üç maçı kaldığında (3.058 maç; `quantfoot.features.sezon_sonu.kalan_mac`):

- KG Var: tahmin %54,0, gerçek %57,8, sapma -3,8 puan (z -4,7), altı sezonun altısında aynı yön.
- 2.5 Üst: sapma -2,8 puan (z -3,3), altı sezonun beşinde aynı yön (2025/26 ters: +1,8, yedek fiyatlı sezon).
- 1.5 Üst -2,5, 3.5 Üst -2,0 puan. MS 1X2 ve yarı beraberlikleri sapmasız.
- Pinnacle fiyatıyla aynı maçlarda 2.5 Üst sapması: maç öncesi -3,6 ± 1,0, kapanış -2,6 ± 1,0, Bet365 -3,5 ± 1,0
  (sezonun geri kalanında üçü de sıfıra yakın). Yani piyasanın kendisi son haftalarda golü az fiyatlıyor.
- Bu maçlarda 2.5 Üst getirisi (Pinnacle fiyatlı 2.299 maç): Bet365 oranıyla +1,3 ± 1,9 (sezonun geri kalanında
  -6,2 ± 0,5), piyasanın en yüksek oranıyla +5,2 ± 2,0. Fark anlamlı, mutlak getiri Bet365'te sıfırdan ayrışmıyor.

## Motora koyma denemesi (`pazar_karnesi.py --sezon-sonu`, `karne_kiyas.py`)

Her sezonun kaydırması yalnız önceki sezonların sezon sonu maçlarından öğrenildi (logit kaydırma ~0,06-0,14).

1. 2.5 Üst'ü kaydırıp tabloyu yeni toplamla kurmak: toplam -55 ± 103 (×1e-5, anlamlı değil); KG grupları
   iyileşti (MS + KG -9,1 ± 4,2, 1.5 + KG -10,2 ± 4,7) ama 6.5 Üst +8,6 ± 2,7, MS skoru 1-1, İY/MS 1/0 ve
   2.5 Alt + KG Var kötüleşti. Kural geçmedi.
2. Yalnız KG'yi kaydırmak (1X2 ve 1.5-4.5 çizgileri sabit): KG Var -12,5 ± 5,9 iyileşti, toplam -10,9 ± 83,2
   (anlamlı değil); MS skoru 1-0 +3,5 ± 1,2, 6.5 Üst +2,4 ± 0,7 ve dört pazar daha kötüleşti. Kural geçmedi.

3. Yalnız tek gol pazarlarını kaydırmak (KG Var/Yok, 1.5/2.5/3.5 Alt/Üst; tablo ve kombine pazarlar sabit,
   `pazar_karnesi.py --sezon-sonu`). Karne karşılaştırmasında artık grubu olmayan tek pazarlar da toplama girer
   (önceden yalnız gruplu pazarlar sayılıyordu). Sonuç (2.547 sezon sonu maçı, ×1e-5): KG Var -12,1 ± 6,2,
   1.5 Üst -6,8 ± 4,2, 2.5 Üst -5,8 ± 5,5, 3.5 Üst -1,6 ± 5,6; hiçbir pazar kötüleşmedi ama toplam -26,3 ± 32,9,
   anlamlı değil. Kural geçmedi. (Kaydırmayı yerinde güncelleyen hatalı bir taslak -29,7 ± 24,5 ile geçiyordu;
   doğru sürüm bu değil, seçilmedi.)

Sonuç: etki gerçek ama küçük bir maç dilimine ait ve toplam kazanç henüz anlamlı değil. Canlı adım hazır
(`gunun_maclari.py` `sezon_sonu`, `ileri_kayit.py`), ama `data/calibration/sezon_sonu.json` depoda olmadığı için
kapalı. Yeni sezon sonları birikince deneme 3 yeniden ölçülür; kuralı geçerse
`pazar_karnesi.py --sezon-sonu --sezon-sonu-kaydet` dosyayı yazar ve kaydırma açılır.

## Bahis olarak (zaman bölmeli, `2.5 Üst`)

Arşivde KG fiyatı ve geçmiş Nesine Alt/Üst fiyatı yok; yalnız 2.5 Üst ölçüldü. Eşik (ligde en çok K maç kaldı)
2020-2022 sezonlarında seçildi (K = 4; eğitim ROI Pinnacle kapanış +1,6 ± 2,1, en yüksek oran +4,9 ± 2,2), test
2023 ve sonrası:

- Pinnacle açılış -1,5 ± 1,8, Pinnacle kapanış -0,5 ± 2,6 (1.421 maç), bahisçi oranı -2,6 ± 1,8, piyasanın en
  yüksek oranı -0,0 ± 1,9 (2.208 maç). Aynı test sezonlarında kalan maçı 8'den çok olanlar: -2,0 / -4,3 / -1,7.
- Model seçimi (kaydırma 0,125, beklenen değer eşiği eğitimde seçildi): bahisçi -1,6 ± 5,0, en yüksek oran
  +1,1 ± 2,3. 2025 sezon sonu tek başına -5,4.
- Pinnacle kapanışına göre sapma sezon sonunda +2,62 ± 0,84 puan (3.326 maç), geri kalanında +0,05 ± 0,26.

Sonuç: piyasanın sezon sonu sapması gerçek, ama örneklem dışında marjı yenmiyor (getiri sıfır civarı). Nesine'nin
~%25 marjı hiç yenilmiyor. Ayrı bir öneri kuralı eklenmedi.

## Benzer takvim etkileri (63 test, BH yanlış keşif düzeltmesi)

Sezon açılışı, milli ara ve lig arası dönüşü, yoğun fikstür, kupa arası, hedefi kalmamış takımlar; 7 pazar.

- Düzeltmeden sağ çıkan: sezon sonu (KG +3,8, 1.5 Üst +2,5, 2.5 Üst +2,8 puan) ve 12-25 günlük lig arası dönüşü
  1.5 Üst +2,8 ± 0,9 puan (z 3,0, 7 sezonun 7'si, 1.603 maç).
- Anlamlı çıkmayan: iki takımın da hedefi kalmamışsa MS 1 -3,5 (z -2,4); yalnız ev sahibinin hedefi yoksa MS 1
  -3,8; sezon açılışı KG -1,4; yoğun fikstür beraberlik +0,8.
- Lig arası dönüşü için yalnız 1.5 Üst kaydırması: toplam -4,8 ± 6,7 (1.5 Üst -3,2 ± 1,7), kural geçmedi.
