# Futbol Dehası • 2026/27 motor sınaması

14 Aralık 2026 tarihli ilk ölçümde hiçbir motor için sürekli bahis getirisi veya piyasaya üstünlük doğrulanmadı. Önceki sezonun lig sıklığına göre en tutarlı farklar maç sonucu ve kornerde görüldü.

| Model | Test | Önceki lig sıklığını geçti | Daha güçlü referans |
|---|---|---:|---|
| İlk Motor, arşiv formu | 2.786 ortak maç, beş sonuç | 2/5 | Basit piyasa beşinde de daha iyi |
| Kapanış | Aynı karşılaşmalar | 5/5 | Basit piyasaya fark beşinde de belirsiz |
| Yarı | 3.000 maç, iki devre ayrı | 2/2 | Binom dağılımına fark ikisinde de belirsiz |
| Korner | 2.746 maç | 6/6 | Doğrulanmış korner fiyatları eksik |
| Kart | Aynı 2.746 maç | 1/3 | Doğrulanmış kart fiyatları eksik |

Maç kümeleri kesişir. İlk Motor'un olumlu sonuçları MS 1 ve MS 2'de, kart modelininki ev sahibi 1,5 kart üstünde. Kart tanımı arşivde takımın sarı ve kırmızı kart toplamıdır. Bahis sağlayıcısının kart puanı hesabıyla eşdeğer kabul edilmez.

## Yöntem

Haftalık güncelleme komutu `python scripts/motor_kor_test.py --kanit`. [Güncel karşılaştırmalar](../reports/research/motor_kor_test/kanit.csv), Nesine sonuçları (`reports/research/motor_kor_test/nesine_tum.csv`), [10 ölçütlü detaylı motor metrikleri](../reports/research/motor_kor_test/detay_metrikler.csv), [A–F oran bantları](../reports/research/motor_kor_test/oran_gruplari_af.csv), [hata korelasyonları](../reports/research/motor_kor_test/hata_korelasyonu.csv) ve [veri hata günlüğü](../reports/research/motor_kor_test/nesine_hatalar.json) her çalışmada yeniden hesaplanır. Bu sayfadaki sayılar ilk ölçüme aittir.

* Her motor için `detay_metrikler.csv` içinde 10 ölçüt (İsabet oranı, seçili/pasif ROI, Brier Score, Log Loss, RPS, ECE kalibrasyon hatası, canlı ileri CLV, Maksimum düşüş, örneklem büyüklüğü ve %95 Brier güven aralığı) 2025/26 ve 2026/27 sezonları için ayrı ayrı raporlanır; ayrıca Yarı Motoru'nun piyasa tablosundan bağımsız İlk Motor istatistiksel tablosuyla üretilen çıktısı (`Yarı Motoru (İstatistik)`) ile `Yarı Motoru (Piyasa)` ayrı ölçülür ve motorlar arası `(p - y)` hata korelasyonu `hata_korelasyonu.csv` dosyasına yazılır.
* `oran_gruplari_af.csv` tüm teklifleri altı oran grubunda (`A: 1.01–1.49`, `B: 1.50–1.69`, `C: 1.70–1.99`, `D: 2.00–2.49`, `E: 2.50–2.99`, `F: 3.00+`) sezonlara göre ayrı değerlendirir.
* `nesine_hatalar.json` ise `nesine_kod` (`int`/`str` standartlaştırılmış) tekilleştirme sonrasında bozuk tarih veya JSON satırı nedeniyle atlanan kayıtların dökümünü tutar.

* Tam maç karşılaştırmasında her sonuç ayrı bir ikili hedeftir. Aynı maçlarda Betfair Exchange'in maç öncesi bütün fiyatları kullanılır (eski çalıştırmalar 1,25 ve üzeriydi). Basit piyasa referansı ters oranların toplamlarına bölünmesidir. Kapanış Motoru aynı fiyatlara kendi marj düzeltmesini uygular. İlk Motor'un tarihsel hesabında bugünkü Elo kullanılmaz. [Önceki testin kapsamı](MOTOR_KARSILASTIRMA.md).
* Devre sonuçlarında üç sınıf birlikte değerlendirilir. İkinci yarıda sadece devre sonrasındaki goller sayılır. Basit binom modeli aynı maç önü gol tablosunu sabit payla ikiye böler. Yarı modelinin parametreleri sezon öncesine kadar eğitilir.
* Korner ve kartta LightGBM 1 Temmuz 2026 öncesindeki verilerle yeniden eğitilir. Önceki sezon erken durdurma için kullanılır. Aynı gün içinde lig ortalamaları gün başındaki değerlerde tutulur. Aynı takıma aynı gün birden çok maç yazılan satırlar elenir. Doğrulanmış yarı ve korner/kart fiyatları tarihsel örneklemde bulunmadığından bu alanlarda oran filtresi yoktur.
* Tüm gruplarda referanslardan biri 2025/26 lig sıklığıdır. Brier hatası küçüldükçe olasılık tahmini iyileşir. Fark model eksi referanstır. İkili hedef ile üç sınıflı hedefin büyüklükleri karşılaştırılmaz.
* Aynı karşılaşmaların eşleştirilmiş farkları pazartesi–pazar haftalarına ayrılır. 20 hafta, 30.000 tekrarlı blok bootstrap, sabit tohum ve 33 kıyas için Bonferroni düzeltmeli yaklaşık %95 aile güven düzeyi kullanıldı. Üst sınır sıfırın altındaysa daha iyi, alt sınır sıfırın üstündeyse daha kötü kabul edilir. Aksi halde sonuç belirsizdir. 12 haftadan az veriyle karar verilmez. Az sayıda hafta, haftalar arası bağımlılık ve sezon boyunca tekrarlanan incelemeler yorumu sınırlar. Bu geriye dönük ölçüm bağımsız bir dış denetim değildir.

## Nesine'de gerçek oranlı teklifler

Sabit alt oran kuralı yoktur; günlük seçimleri beklenen değer filtresi belirler. Aşağıdaki tablo 24 Aralık 2026 ölçümüdür; güncel hali her pazartesi [`nesine_tum.csv`](../reports/research/motor_kor_test/nesine_tum.csv) dosyasına yazılır (defterin sıkıştırılmış günleri dahil).

Yalnız maç öncesi kaydedilmiş, girdi saatleri doğrulanmış tam pazarların ilk satırı kullanılır. Model referansı en fazla iki saat, bülten en fazla beş dakika eski olabilir. MS dışındaki karşılaştırmalarda gol fiyatı da gerekir. Her maç ve pazarda gerçek oranı olan en yüksek model olasılığı, aynı tekliflerden en düşük oranı seçme kuralıyla karşılaştırılır. Birer birimlik varsayımsal net getiri ölçülür. Gerçek bahis veya başlangıçta onaylanmış kupon kaydı değildir. Bir maç birkaç pazarda yer alabilir.

| Pazar | Motor isabeti | En düşük oran isabeti | Modelin net getirisi |
|---|---:|---:|---:|
| MS | 437/868 | 438/868 | −%20,3 |
| 2,5 gol | 464/799 | 461/799 | −%18,2 |
| Karşılıklı gol | 321/555 | 316/555 | −%17,6 |
| İlk yarı | 174/402 | 174/402 | −%18,2 |
| İkinci yarı | 246/531 | 247/531 | −%15,2 |
| İlk yarı/maç sonucu | 121/402 | 123/402 | −%27,5 |

Pazara göre 11–13 gün gözlendi. Motorun seçimi ile en düşük oranı seçmek arasında fark yok; ikisi de Nesine payı kadar kaybediyor. Ölçüm otomatik seçim veya model ağırlığı değişikliği yapmaz.
