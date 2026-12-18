# Son beş maç, piyasanın verdiği bilgiye ne katıyor?

18 Aralık 2026 • Veri sürümü [37e70efd](https://github.com/ramazanardic/futbol-dehasi/tree/37e70efda17092c3ad96cb852c94fcc47f517574)

**Karar** — İncelenen dört pazarda son beş maçtaki gerçekleşme sıklığının ek katkısı belirsiz. Bu nedenle seriye dayanarak olasılığı artırmıyoruz ve sıralamayı değiştirmiyoruz.

| Pazar | Maç | Temel Brier | Formlu Brier | Fark ve %95 aralık | Log-loss farkı |
|---|---:|---:|---:|---:|---:|
| MS X | 29790 | 0.190064 | 0.190089 | +0.000025 [-0.000017, +0.000067] | +0.000075 |
| 2.5 Üst | 29790 | 0.241711 | 0.241707 | -0.000004 [-0.000045, +0.000040] | -0.000007 |
| 3.5 Üst | 29790 | 0.202060 | 0.202074 | +0.000014 [-0.000012, +0.000040] | +0.000032 |
| İY 1.5 Üst | 29635 | 0.221956 | 0.221950 | -0.000007 [-0.000036, +0.000022] | -0.000011 |

### İki takımın da önceki ikişer maçında ilk yarıda en az iki gol

450 maçta 168 isabet (%37.33). Temel model ortalaması %38.66. Fark -1.33 yüzde puan (%95 aralık -5.82 ile +2.96).

Dört farklı geçmiş maç aranır. İki takımın yakın tarihli birbiriyle yaptığı maç iki kez sayılmaz. Bu alt grup kullanıcının sorusundan sonra incelendi. Sonuç keşif amaçlıdır. Bu oran tek bir maçın olasılığı olarak kullanılamaz.

## Karşılaştırma

- Kaynak `data/matches.csv`. 2020’den başlayan arşivde 18 Aralık 2026 öncesi maçlar kullanıldı. Model her yıl yalnız daha eski yıllarla eğitildi. Test yılları 2023, 2024, 2025 ve kısmi 2026. Her maç öncesinde geçmişe yeni sonuçlar eklenir.
- Temel lojistik regresyon lig, marjı alınmış MS ve 2,5 gol fiyatlarından türetilen beraberlik ve üst logitleri, ev sahibi olasılığı ve iki tarafın güç farkını kullanır. İkinci modele iki takımın aynı ligdeki önceki beş maçında ilgili olayın gerçekleşme oranları ayrı ayrı eklenir. Diğer özellikler, eğitim ve sınama maçları aynıdır.
- Piyasa verisi OddHome, OddDraw, OddAway, Over25 ve Under25 alanlarından gelir. Devre ve 3,5 gol için de bu girdiler kullanıldı. Arşivde doğrudan ilk yarı fiyatıyla karşılaştırma yapılmadı. Günlük Nesine sıralaması ayrı bir hesaplamadır.
- Eksik oranlar, tekrarlı maç anahtarları ve geçersiz skorlar elenir. Aynı gün bir takım için birden fazla karşılaşma varsa o günün formu kullanılmaz. Eksik devre skoru sıfır sayılmaz. Yeterli geçmişi olmayan takımlar o pazarda kıyaslanmaz.
- Fark, form eklenmiş modelin kaybından temel kaybın çıkarılmasıyla bulunur. Negatif daha iyi. Brier, tahmin ile 0/1 sonuç arasındaki farkın karesinin ortalamasıdır. Yüzde 95 aralıkları aynı haftadaki maçlar birlikte tutularak 2.000 kez örneklenmiştir. Katsayı belirsizliği ve haftalar arası bağımlılık tam kapsanmaz.
- Sonuç ligler arasında birleşiktir. Her takım ve lig için ayrı ayrı doğrulanmış değildir. Arşiv fiyatlarının kesin yayın zamanı bilinmiyor. Bu çalışma kârlılık testi değildir ve kadro, teknik direktör ya da rakip gücüne göre düzeltilmiş xG gibi farklı özellikleri sınamaz.

## Yeniden çalıştırma

```sh
python scripts/son_bes_katkisi.py 2026-12-18
python scripts/arastirma_sirala.py --an 2026-12-18T10:52:00+03:00
```

[18 Aralık sıralaması](../daily/2026-12-18/siralama.md)
