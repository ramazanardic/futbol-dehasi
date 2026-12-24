# 24 Aralık 2026 maç araştırması

41 erkek futbolu maçı. Bu sabit bir araştırma kaydıdır; maç sonrası güncellenmez.

| Dosya | İçerik |
|---|---|
| [maclar.md](maclar.md) | 41 maç tek tek: olasılık, yorum, form, eksikler, hakem, kaynaklar ve bulunamayanlar. |
| [rapor.md](rapor.md) | Motor çıktısı ve araştırma; Nesine bülteniyle eşleşen 17 maç. |
| [arastirma.json](arastirma.json) | Araştırma notları, makinenin okuyacağı biçimde. 46 kayıt var; 5'i aynı maçın ikinci adıdır. |
| [kapsam.json](kapsam.json) | Hangi başlığın kaç kayıtta bulunamadığı. |

Verilerin alındığı saatler (TSİ): Nesine oranları 09:40 (rapor.md 09:55), global fiyatlar 05:18–09:32, web araştırması 09:30–09:52.

## Değerli seçimler

Nesine'de eşiği geçen seçim yok. Raporda gösterilen 12 en olası seçenekte beklenen getiri %-17 ile %-21 arasında.

## Bulunamayanlar

- Resmî ilk 11 hiçbir maçta açıklanmamıştı; yazılan kadrolar muhtemel kadrodur.
- 41 maçın 19'unda global fiyat yok, bu yüzden motor olasılık hesaplamadı.
- El Ittihad – ZED, Sharjah – Al Ain, Beşiktaş – Eskişehirspor ve Petrojet – Modern Sport fiyatları çalıştırma anında 2 saatten eskiydi.
- Gol beklentisi (xG) hiçbir maçta yok; Göztepe – Çorum FK'da yalnız şut sayısı var.
- S. Qeshm – Ario için oran dışında bilgi bulunamadı.

## Çelişkiler

- Baku Sporting – Cabrayil: lig programında rakip Gəncəbasar. Cabrayil satırının seçimleri kullanılmamalı.
- Keçiörengücü – Kocaelispor: bir muhtemel kadro Metehan'ı yazıyor, başka bir kaynağa göre oyuncu kafilede yok.
- Ceramica – Al Ahly: Karim El Debes bir listede eksik, başka bir metinde kadroda.
- Raja – Wydad: puan tabloları farklı (Raja 8. ya da 11., Wydad 3. ya da 6.); maçın hakemi resmî kaynaktan doğrulanamadı.
- Al Talaba – Erbil ve Karbala – Diala: haberlerde 24 Aralık, lig sitesinde 25 Aralık.
- Khaitan – Al Tadamon ve Al Kuwait – Al Fahaheel: başlama saatleri Nesine ve Mackolik'te farklı.

## Veri notu

Otomatik doldurma adımı bazı maçlara benzer adlı başka takımların verisini yazdı: Mısır'daki Al Ittihad'a Suudi Al-Ittihad, Modern Sport'a Brezilya'daki Sport, Telecom Egypt'e Mısır millî takımı, Suudi Al Rayan'a Katar'daki Al-Rayyan. Bu bilgiler çıkarıldı ve rapor `--atla oto_arastirma` ile üretildi.
