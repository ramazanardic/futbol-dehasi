# 20 Bahis Ailesi – Sistem Geneli Pazar ve Seçenek Kapsamı

> **Not (17 Aralık 2026):** Kadın futbolu dışlaması dışındaki seçim kuralları (1,25 oran alt sınırı, %4/%5 eşik, 2 saat fiyat yaşı, Çifte Şans/Tek-Çift yasağı, Pas, çeyrek Kelly ve tavanlar) kaldırıldı. Bu belgede geçen kurallar geçmiş kayıttır; güncel değerler [`selection_policy.py`](../src/quantfoot/markets/selection_policy.py) dosyasındadır (şu an nötr).

- Taranan benzersiz erkek Nesine karşılaşması: **1042**
- Açık görülen benzersiz Nesine pazar anahtarı: **184** (**127** farklı `MTID`)
- Toplam Nesine seçenek gözlemi (maç × açık seçenek): **148,482**
- Günlük + MarketBook + Korner motorlarıyla doğrudan hesaplanan seçenek gözlemi: **47,831** (**%32.2**)

| No | Bahis Ailesi | Nesine Maç | MTID | Nesine Seçenek | Hesaplanan Seçenek | MarketBook Kapasitesi | Politika |
|---:|---|---:|---:|---:|---:|---:|---|
| 1 | Maç Sonucu | 1040 | 2 | 3,055 | 2,922 | 3 | Resmî kasa onayı (≥1.25, %4–%50 EV) |
| 2 | Çifte Şans | 995 | 4 | 3,912 | 0 | 3 | YASAKLI (AGENTS.md: Çifte Şans önerilmez) |
| 3 | Beraberlikte İade | 0 | 0 | 0 | 0 | 2 | Bilgi / model desteği |
| 4 | Alt/Üst | 1003 | 7 | 4,059 | 3,472 | 12 | Resmî kasa onayı (2.5) / Model tahmini |
| 5 | Toplam Gol Aralığı | 420 | 1 | 1,680 | 1,680 | 6 | Günlük MarketBook + İleri ölçüm aktif |
| 6 | Tek/Çift | 994 | 3 | 3,258 | 0 | 4 | Tercih dışı (yazı-tura / değer üretmez) |
| 7 | Karşılıklı Gol | 998 | 7 | 5,671 | 3,554 | 7 | Günlük + İleri piyasa ölçümü aktif |
| 8 | Avrupa Handikabı | 988 | 2 | 4,205 | 3,912 | 18 | Model tahmini (kasa onayı yok) |
| 9 | Asya Handikabı / Asya Alt-Üst | 0 | 0 | 0 | 0 | 76 | Model desteği var, Nesine'de kapalı |
| 10 | Doğru Skor | 231 | 2 | 17,325 | 6,468 | 50 | Günlük rapor Top-3/Top-2 + İleri izleme |
| 11 | İlk Yarı | 641 | 8 | 6,300 | 4,572 | 26 | Resmî kasa onayı (≥%5 EV) / Model tahmini |
| 12 | İkinci Yarı | 637 | 2 | 1,910 | 1,905 | 9 | Günlük + İleri piyasa (MTID 9) aktif |
| 13 | İY/MS | 239 | 1 | 2,151 | 2,043 | 9 | Resmî kasa onayı (≥%5 EV) |
| 14 | Takım Golleri | 993 | 21 | 10,484 | 4,918 | 28 | Günlük MarketBook + İleri piyasa aktif |
| 15 | Gol Zamanı | 416 | 6 | 4,429 | 1,221 | 29 | Yalnız En Çok Gol Yarı ileri ölçümde |
| 16 | Golcü | 135 | 12 | 13,554 | 0 | 0 | VERİ EKSİK — otomatik uydurma yapılmaz |
| 17 | Oyuncu Özel | 73 | 10 | 35,328 | 0 | 0 | VERİ EKSİK — otomatik uydurma yapılmaz |
| 18 | Korner | 162 | 12 | 6,927 | 918 | 74 | Yalnız Model tahmini (resmî kasa onayı yok) |
| 19 | Kart | 77 | 4 | 897 | 0 | 51 | Yalnız Model tahmini (birim farkı uyarısı) |
| 20 | Kombine Bahisler | 421 | 23 | 23,337 | 10,246 | 62 | Günlük Model tahmini + İleri piyasa aktif |

## Kök Neden Notları (Neden Bazı Aileler Kasa Onayında Değil?)

- **16. Golcü ve 17. Oyuncu Özel:** Nesine bu pazarları maça özel dinamik oyuncu adlarıyla (`ad` alanı) ve çoğunlukla uzatma dahil (`Uzt. Dahil`) olarak açar. Ücretsiz kaynaklarda maç önü kesinleşmiş ilk 11 + şut/dakika payı, oyuncu bazlı keskin piyasa referansı ve `sonuclar.jsonl` içinde oyuncu gol/kart/pas sonuçlandırması yoktur; veri yokken tahmin uydurulmaz (`MarketBook` yalnız açık `PlayerProfile` verildiğinde hesaplar).
- **19. Kart:** Nesine ana kart pazarını `MTID 301` (`Kart Puanı Alt/Üst`, İddaa'nın 1/2 kart puanı ölçeği: sarı=1, kırmızı=2, çizgiler 3.5/4.5/5.5) ile açarken arşiv `matches.csv` ham kart adedini (`HY+HR`), `CardDistribution` ise İngiliz `10/25` kart puanı ölçeğini (`15.5–75.5`) kullanır ve keskin kart referansı yoktur; bu nedenle günlük sistemde yalnız açık `Model tahmini` etiketiyle sunulur.
- **2. Çifte Şans & 6. Tek/Çift:** `AGENTS.md` kuralı gereği Çifte Şans önerilmez; Tek/Çift ise değer üretmediği için tercih kapsamı dışındadır (`MarketBook` yalnız iç dağılım tutarlılığı için hesaplar).
- **15. Gol Zamanı:** Dakika bazlı gol sonuçlandırması `sonuclar.jsonl`'da yoktur; yalnız İY/MS skorundan kesin sonuçlanan `En Çok Gol Olacak Yarı` (`MTID 48`) ölçülür.
