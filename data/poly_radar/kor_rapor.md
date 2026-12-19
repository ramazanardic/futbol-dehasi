# Polymarket maç önü deneyi

Maç önü kayıt: 64.
Son taramada Polymarket referansı: 172. Yeni birebir eşleşme: 3.

Çizgi, takım sırası ve başlama saati eşit. İki kaynak en fazla 30 dakika aralıklı, 45 dakikadan taze. Kayıt maçtan en az 30 dakika önce. Canlı kararları değiştirmez.
İlk iki kol: mevcut fiyat modeli ve %20 Polymarket fiyatı içeren karışım. Akış grubunda üç kol aynı maçlarda kıyaslanır. İşaret yalnız aynı 1X2 tarafındaki büyük YES işlemleri ve aynı yönlü taze fiyat hareketinden gelir; tüm para akışı değildir.
2,5 golde yönlü işlem kanıtı kullanılmadığı için sadece fiyat kıyaslanır. Likidite kolu (v2): Polymarket ağırlığı spread, derinlik ve hacimden gelen likidite ağırlığıyla ölçeklenir (en çok %40, sığ piyasada 0); yalnız v2 kayıtlarında vardır.
Düşük log-loss daha iyi; küçük örneklemle üstünlük veya kâr çıkarılmaz.

| Pazar | Maç | Mevcut | + Poly fiyatı | + Akış | + Likidite |
|---|---:|---:|---:|---:|---:|
| 1X2 | 27 | 1.03764 | 1.03691 | - | - |
| MS X | 27 | 0.61613 | 0.61527 | - | - |
| 1X2 + akış | 0 | - | - | - | - |
| MS X + akış | 0 | - | - | - | - |
| 1X2 + likidite | 2 | 1.31670 | 1.31355 | - | 1.31506 |
| 2.5 | 15 | 0.63131 | 0.63115 | - | - |
