# Pazar pazar kör test

Maç öncesi dondurulan: **260**. Zamanı ve sonucu doğrulanan: **0**.
Ölçülen motor-seçim satırı: **0**.

Yalnız ilk uygun maç önü kayıtları kullanılır; eski maçlara tahmin yazılmaz.
Gol ve skor pazarları 90 dakika üzerinden; ilk yarı doğrulanmadıysa İY, 2Y ve İY/MS sayılmaz.
Bir motorun olasılık üretmesi o pazarın Nesine'de açık olduğunu veya oynanabilir fiyat olduğunu göstermez.
Bu rapor bahis getirisi ya da Nesine üstünlüğü ölçmez; [eşzamanlı fiyat kıyası](PIYASA.md) ayrıdır.
Korner ve kart yalnız maç önü model kaydı ve doğrulanmış 90 dakika sayımı varsa ölçülür.
Asya çizgilerinde iade, yarım sonuç ve tam sonuç ayrı olaylar olarak ölçülür.
Oyuncu olayları ve gol dakikası henüz bu raporda ölçülmez.
Nadir seçimlerde gerçekleşen adet ve Brier/log-loss, 0,50 eşikli doğruluk sayısından daha önemlidir.

## Kesin skor: ilk tahmin ve ilk üç

Sıralama yalnız maç öncesinde kaydedilen olasılıklara göre yapılır. Eşitlikte sayısal skor sırası kullanılır. «Diğer» tam skor değildir.
İkinci yarı skoru, yalnız ikinci yarıda atılan golleri sayar. Devre skoru doğrulanamayan maç yalnız maç sonu satırına girebilir.

Henüz bu ölçüm için doğrulanmış ortak maç yok.

