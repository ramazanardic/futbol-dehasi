# İlk 11: kapsama denetimi

16 Aralık 2026 tarihli ileri kayıt anlık görüntüsü: `737435f5`. Sayımlar `kadro_scores` ile tekil maç ve geçerli zaman sırası üzerinden yapıldı.

| Durum | Maç |
|---|---:|
| Doğrulanabilir maç önü kadro değerlendirmesi | 206 |
| Fiyatın kadro öncesine ait olduğu yeterince erken doğrulanmadı | 194 |
| İki takım için en az beş geçerli önceki ilk 11 yok | 6 |
| Var olan düzeltme uygulandı | 6 |
| Geç veya çelişkili zaman kanıtıyla ayrıca ölçüm dışında kalan | 18 |

194 kaydın 180'inde 1X2 oranı kadronun ilk görüldüğü andan daha eskiydi. Bu, oranın gerçek açıklamadan önce olduğu anlamına gelmez. Mevcut kural, fiilen görülen anla başlama saatinden 75 dakika öncesinin erken olanını kullanır. Sınır değiştirilmedi.

Bu grupta eski arşivden bakılınca, kesin kaynak-saati kanıtı ve güncellik şartlarını beraber sağlayan alternatif bir erken referans doğrulanamadı. Eski maçlara deneme kaydı eklenmez. Yeni maçlarda ayrı deneme, zaman damgalı aynı erken fiyatı alır ve kadro bilgisinin eklendiği tahminle eklenmediği tahmini eşler. Tarihi belli fakat geç gelen gol oranı kullanılmaz; erken 2,5 oranı yoksa o maç bu gol pazarı ölçümüne girmez. Bu deney en güncel zamanın fiyatına üstünlük veya bahis getirisi testi değildir.

İlk sonuçlar [ileri kayıt raporunda](../ileri_kayit/GENEL.md) görünecek. Mevcut altı maçta 1X2 log-loss farkı +0,00175 (kadro güncellemesi eksi önceki tahmin). Bu örnekle kadronun fayda veya zararına karar verilmez; canlı seçim kuralları değiştirilmedi.
