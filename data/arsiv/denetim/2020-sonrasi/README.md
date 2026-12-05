# 2020 ve sonrası maç tarihi denetimi

Bu paket 2020 ve sonrasında başlayan sezonlara aittir. Eski sezonlar, tarihli satırlar, skorlar, kaynak etiketleri, maç durumları ve maç sırası değiştirilmedi. Toplam satır: **655,772**.

- 38,309 doğrulanmış tarih, kaynakları ve aktarım kararıyla birlikte `tarih_kararlari.csv.gz` içinde.
- 35,362 boş tarih alanı dolduruldu; aynı skorla zaten tarihli 2,905 karşılık tekrar eklenmedi.
- Başka bir günle çakışan 35 ve mevcut skorla çakışan 7 satır arşive işlenmedi. Mevcut tarihli satırlardaki değerler korunur.
- `tarih_atanmayan_282.csv`: Kaydı güvenle tek tarihe bağlanamayan 282 maç. 2.208 İngiltere National League North/South yinelenen satırına da tarih eklenmedi; 1.104 maç kimliği ve satır numaraları için bkz. ingiltere_1104_tekrar.csv.
- Doğrulanan tarihler maç yerinin yerel takvim tarihidir. Penaltı/uzatma satırlarının skor alanları ve maç durumu değiştirilmedi.
- `arsiv_satiri` bu arşiv sürümündeki 1 tabanlı veri satırı numarasıdır (başlık sayılmaz).
- Maç arşivi ve özeti güncellendi. Ana modelin `data/matches.csv` girdisi ile model ve tahmin dosyaları değiştirilmedi.

`python scripts/arsiv_ozet.py --kontrol` ile özet tutarlılığını denetleyin.
