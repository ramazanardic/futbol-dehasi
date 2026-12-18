# Polymarket maç önü deneyi

Maç önü kayıt: 34.
Son taramada Polymarket referansı: 182. Yeni birebir eşleşme: 2.

Çizgi, takım sırası ve başlama saati eşit. İki kaynak en fazla 30 dakika aralıklı, 45 dakikadan taze. Kayıt maçtan en az 30 dakika önce. Canlı kararları değiştirmez.
İlk iki kol: mevcut fiyat modeli ve %20 Polymarket fiyatı içeren karışım. Akış grubunda üç kol aynı maçlarda kıyaslanır. İşaret yalnız aynı 1X2 tarafındaki büyük YES işlemleri ve aynı yönlü taze fiyat hareketinden gelir; tüm para akışı değildir.
2,5 golde yönlü işlem kanıtı kullanılmadığı için sadece fiyat kıyaslanır. Likidite kolu (v2): Polymarket ağırlığı spread, derinlik ve hacimden gelen likidite ağırlığıyla ölçeklenir (en çok %40, sığ piyasada 0); yalnız v2 kayıtlarında vardır.
Düşük log-loss daha iyi; küçük örneklemle üstünlük veya kâr çıkarılmaz.

| Pazar | Maç | Mevcut | + Poly fiyatı | + Akış | + Likidite |
|---|---:|---:|---:|---:|---:|
| 1X2 | 11 | 0.91868 | 0.91727 | - | - |
| MS X | 11 | 0.68134 | 0.67969 | - | - |
| 1X2 + akış | 0 | - | - | - | - |
| MS X + akış | 0 | - | - | - | - |
| 1X2 + likidite | 1 | 1.23125 | 1.22914 | - | 1.23065 |
| 2.5 | 7 | 0.60571 | 0.60626 | - | - |
