# Nesine oran gecikmesi: sessiz tekrar ölçümü

Günlük rapordaki tek gözlemli, sekiz saatlik hareket taramasından ayrıdır.
Yeni komut mevcut `nesine_history.jsonl` dosyalarını okur ve JSON'u standart
çıktıya verir. Dosyaları değiştirmez, ağa çıkmaz, bildirim göndermez, kupon üretmez.

```sh
python scripts/nesine_lag_shadow.py yol/nesine_history.jsonl
```

- Maç kodu, saat dilimli başlama saati, pazar-seçim anahtarı ve keskin kaynak
  aynı olmalıdır. Kaynağı belirsiz toplama ve arşiv fiyatları kullanılmaz.
- Karşılaştırma, önceki eşleşen gözleme göre yapılır (en çok 30 dakika).
  Keskin fiyat, önceki gözlemden sonra güncellenmiş ve en çok 10 dakikalık
  olmalıdır. Keskin olasılık en az 3 puan artarken Nesine fiyatı değişmemiş
  ve keskin fiyat karşısındaki teorik avantaj pozitif olmalıdır.
- 1–10 dakika sonraki ilk uygun maç önü gözleminde fark sürüyorsa
  `persistent`, oran ya da avantaj kaybolduysa `not_persistent`, uygun
  gözlem yoksa `unobserved` yazılır. Kapsama boşluğu pazarın kapandığını
  veya sinyalin yanlış olduğunu kanıtlamaz. Aynı kesintisiz hareket bir kez sayılır.
- Bu, kayıtlı fiyat kalıcılığıdır. Oynanabilirliği, gerçek getiriyi veya
  nedenselliği kanıtlamaz. Canlı pilot için sık ve bağımsız bülten okumaları,
  her iki fiyat için gözlem zamanları ve ayrı kapanış/CLV doğrulaması gerekir.
