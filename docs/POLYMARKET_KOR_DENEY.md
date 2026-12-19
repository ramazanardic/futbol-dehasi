# Polymarket: tarama sağlığı ve maç önü kıyası

> **Not (Aralık 2026):** Bu radar (`poly-para-akisi` işi, `scripts/poly_kor.py`) sadeleştirmede kaldırıldı;
> aşağısı tarihsel kayıttır, `data/poly_radar/` arşivde kalır.

- Radarın son **deneme saati ve sonucu** `data/poly_radar/status.json`, son **boş olmayan tarama** `latest.json`. Boş yanıt ve kaynak hatası ayrıdır. İkisi de eski fiyatları yeniymiş gibi yayımlamaz.
- Radar normalde yarım saatte bir zamanlanır. Gecikirse `oran-tazele` döngüsü son koşuya bakar; son 30 dakika içinde başlatılmış ya da hâlâ sırada/çalışan radar varsa ikinci kez tetiklemez. GitHub yoğunken bu bir yedek tetiktir, tam dakikasında çalışma garantisi değildir.
- Ayrı veri toplama `scripts/poly_kor.py` canlı seçimlere ve global oran çıktısına yazmaz. Kaynağı aynı olan, takım sırası veya başlama saati belirsiz, eski, geniş makaslı veya sığ kayıtlar deneyden elenir. Deneme aksi kanıtlanmadıkça mevcut motoru değiştirmez.
- Sabit ön kollar: Polymarket dışı fiyat modeli; ona yüzde 20 Polymarket fiyatı eklenen model; ayrıca aynı 1X2 tarafında taze fiyatla aynı yöndeki büyük YES taker işlemlerini kullanan kol. Üçlü kıyas kendi ortak maç grubunda yapılır. 2,5 golde yalnız fiyat kıyaslanır. 30 dakikalık maç önü koşulu, karşılıklı fiyatların en fazla 30 dakika aralıklı olması ve 45 dakikalık fiyat yaşı üst sınırı uygulanır.
- İşlem verisi [Data API v2](https://docs.polymarket.com/migrate/data-api-v1-to-v2) üzerinden gelir. Bu ölçüm işlem bandındaki büyük YES alım/satımlarının örneğidir; toplam hacim veya kullanıcı pozisyonu değildir.
- Kör rapor (`data/poly_radar/kor_rapor.md`) ilk iş akışı çalışınca yazılır. Hiçbir yere mesaj gönderilmez.
