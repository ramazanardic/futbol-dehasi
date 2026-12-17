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

Sonuç: etki gerçek ama küçük bir maç dilimine ait; tek bir kaydırma skor tablosunun kuyruğunu bozuyor ve toplam
kazanç bütün pazarların gürültüsü içinde anlamlı çıkmıyor. Canlı motor değişmedi. Bir sonraki deneme: KG'yi
kaydırırken 5.5/6.5 çizgilerini de sabit tutmak ya da etkiyi yalnız KG ve 2.5 pazarlarının seçim eşiğinde
kullanmak.
