# 9 Aralık 2026 | Futbol Dehası maç önü tahmin ekleri

TSİ (UTC+3). Bu dizin, gün içinde gerçekten üretilen maç önü çalışmalarını arşivler; maç sonuçlarına göre yeniden tahmin üretmez. Üst dizindeki ilk `mac_tahminleri.csv` olduğu gibi korundu. Aynı maç farklı çalışma ve motorlarda bulunabilir; aşağıdaki satır sayıları birbirine eklenerek benzersiz maç sayısı çıkarılmaz. CSV olasılıkları 0–1 aralığındadır.

| Kesim / çalışma | Dosya | Kapsam |
|---|---|---|
| 11.13 · Genel maç dosyaları | [CSV](genel-1113.csv) | 237 fikstür kaydı, 184 model tahmini. Düzeltilen Ukrayna maçları bu kesimde. Boş değer tahmin yok demektir. |
| 14.20 · UEFA | [CSV](uefa-1420.csv) | 9 Şampiyonlar Ligi ve 18 Gençlik Ligi fikstürü, toplam 26 tahmin. |
| 14.20 · Kadro duyarlılığı | [CSV](uefa-eksik-senaryosu-1420.csv) | 9 A takım maçı; kesin kadro değil, ayrı eksik senaryosu. |
| 14.43 · UEFA 21 aile | [CSV](uefa-21-aile-1443.csv) | 9 maç × 21 aile; her ailede seçilen senaryo. |
| 15.11 · İlk yarı 1,5 üst | [CSV](ilk-yari-15-ust-1511.csv) | 125 maç; repo Dixon–Coles devre katmanı. |
| 15.17 · İki yarıda da KG | [CSV](iki-yarida-kg-1517.csv) | 122 maç; her iki takım da her iki yarıda gol atar. |
| 15.23 · İlk yarı / maç sonucu 1/2 ve 2/1 | [CSV](iy-ms-donus-1523.csv) | 120 maç; devre ve maç sonucu birlikte hesaplandı. |
| Video seçimleri | [CSV](video-tahminleri.csv) | Daha önce hazırlanan iki videoda kullanılan 9 seçim. |

UEFA ana analizinde kullanılan repo kodu: `f5a2832650e8d425c1465e2ecdbd9c5fb9d9afeb`. 21 aile, iki yarıda KG ve 1/2–2/1 hesaplarında gol olayları için maç başına 100.000 repo simülasyonu kullanıldı. 21 ailede korner ve kart, 99 geçmiş ESPN maç istatistiğiyle güncellenen ve takım başına 5 maçlık veri kullanan ayrı modelden geldi. Piyasa oranları model ağırlığına katılmadı. Kesin ilk 11’ler modelde yok. Olasılıklar garanti değildir.
