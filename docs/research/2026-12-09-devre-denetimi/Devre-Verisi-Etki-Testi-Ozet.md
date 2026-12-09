# Ek devre verisinin tahminlere etkisi

**Karar:** Ek veri ana motora alınmadı. Daha çok maça tahmin üretilebildi, ancak aynı maçlarda güvenilir bir doğruluk artışı gösterilemedi.

Klasik arşiv ile düzeltilmiş ek devre kayıtlarının kullanıldığı ayrı bir deneme seti, 1 Ocak–30 Kasım 2026 döneminde karşılaştırıldı. Bilinen 10 play-off kaydı deneme girdisinden çıkarıldı. Her günün tahminleri o günün sonuçları eklenmeden önce üretildi ve bahis oranları kullanılmadı. Bu, geriye dönük bir testtir; canlı bir doğrulama değildir.

| Sonuç | Klasik log kaybı | Ek veriyle |
| --- | ---: | ---: |
| İlk yarı beraberlik | 0,672744 | 0,673734 |
| İlk yarı 1,5 üst | 0,636392 | 0,636100 |
| İki yarıda da karşılıklı gol | 0,227848 | 0,227256 |

Log kaybında düşük değer daha iyidir. Tablo **3.268 ortak maça** dayanır. Üç farkın da %95 güven aralığı sıfırı içerdi. Ek veriyle tahmin üretilebilen maç sayısı **3.419** oldu (**+151**). Sabit eğitim kesimiyle yapılan kontrol ana sonucu değiştirmedi.

Veri doğrulama yöntemi ve kaynaklar: [Devre skorları doğrulama özeti](Devre-Skorlari-Dogrulama-Ozet.md). Maç bazında etiketler ve olasılıklar bu özete dahil değildir.
