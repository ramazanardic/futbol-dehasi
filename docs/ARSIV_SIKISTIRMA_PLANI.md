# Maç arşivi: sıkıştırmaya geçiş

**Durum:** Boyut ve kayıpsızlık denendi; üretimde biçim henüz değiştirilmedi. Ham defterler silinmez veya yeniden yazılmaz.

## Ölçüm (16 Aralık 2026)

- `data/matches.csv`: 252.673 veri satırı, 54.337.559 bayt (51,82 MiB).
- Aynı baytların gzip (seviye 6) çıktısı 16.238.339 bayt (15,49 MiB). Açılan dosyanın SHA-256 özeti özgün CSV ile aynı. Deneme yalnız bellekte yapıldı.
- CSV'de tam maç skoru eksik dört satır; `data/arsiv/maclar.csv.gz` içinde 826.648 satırdan 136.570'i tarihsiz. Eksik tarihe veya skora temsili değer yazılmaz. Geçersiz kayıtlar ham kaynakta kalır; eğitim, araştırma geçmişi ve Elo girdileri doğrulanmış kronolojik kayıt kullanır.
- GitHub iş akışı dosya boyutunu denetliyor. Mevcut uyarı veri kaybı değildir, ancak büyümeyi izlemek gerekir.

## Geçiş ve geri dönüş

1. **Uyumluluk:** CSV ve CSV.GZ'yi aynı şema ile açan ortak okuyucuyu ekle. Hem pandas hem standart CSV okuyan betikleri, doğrudan dosya kullanan iş akışlarını ve arşiv yazıcılarını taşı. İki dosya birden varsa tekini kullan; satırları birleştirme.
2. **Gölge doğrulama:** Sabit bir kaynak anlık görüntüsünde sütun sırası, satır sayısı, ayrıştırılan değerler ve açılmış içerik özeti birebir eşleşmeli. Aynı girdide motor, Elo ve ileri kayıt çıktıları değişmemeli. Temiz Windows ve Linux kopyalarında hem okuma hem güncelleme çalışmalı.
3. **Yayın:** Önce iki biçimi destekleyen okuyucuları dağıt. Ardından aynı işlemde doğrulayan ve atomik yazan üreticiyi etkinleştir. Referanslar ve yazıcılar doğrulanmadan düz CSV'yi kaldırma. Git geçmişini yeniden yazma.
4. **Geri dönüş:** Uyuşmazlıkta yazıcıyı durdur ve önceki CSV destekli sürüme dön. İlk yayında açılmış gzip çıktısının önceki CSV ile aynı özeti verdiğini yeniden doğrula; yeni gelen maçları arşivden silme.

İleri kayıt raporları kadın maçlarını ortak kapsam filtresiyle dışarıda tutar. Doğrulanmış erkek U21 ve diğer erkek genç ligleri topluca kapsam dışı değildir; yalnız kıdemli Elo gibi kendine özgü kapsamı olan işlerde ayrı işlenir.
