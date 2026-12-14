# Maç önü üçlü karşılaştırma: araştırma pilotu

> Arşiv notu. Aşağıdaki pilot betiği kaldırıldı. Güncel karşılaştırma için [motor kılavuzunu](../MOTOR_KARSILASTIRMA.md) kullanın.

Aynı maç, aynı karar saati ve aynı doğrulanmış 90 dakika sonucu kullanılır.
İlk pazar **1/X/2**. Bu pilot üretim tahmini, yayın kanıtı, kupon veya bahis değildir.

- **Oransız futbol tahmini:** Yalnız 90 dakikalık tarihsel gol ve takım/lig verisi.
  Son 365 gün; aynı takvim günü dahil değildir. Ev/deplasman hücum ve savunma
  oranları lig ortalamasına yaklaştırılır ve basit Poisson farkıyla sonuca çevrilir.
  Lig belirsizse, ligde 80 sonuç veya her iki ilgili saha örnekleminde 5 maç yoksa pas.
- **Mevcut model:** Aynı maç önü anlık çıktısındaki üç olasılık.
- **Piyasa:** En çok 15 dakikalık tek doğrulanmış keskin 1X2 kaynağının ham
  oranlarından Power yöntemiyle marj çıkarılır. Referans önce, Nesine gözlemi ve
  model kaydı sonra, hepsi maçtan önce olmalıdır. Aynı pazarı veya saati doğrulanamayan
  maç üçlü karşılaştırmaya dahil edilmez.

Bu pilotun eski kayıt/ölçüm betikleri artık depoda bulunmadığı için komut verilmiyor.

Karne örneklem ve kapsama sayılarını, isabet, log loss, Brier ve güven dilimlerini
her üçüne **aynı sonuç kümesinde** yazar. Mevcut model ve piyasanın fiilen aynı
yüzdeleri verdiği maçlar ayrıca sayılır. Başlamış maçlar geriye dönük eklenmez.
Yerel kayıt özeti değişikliği saptamaya yarar; bağımsız zaman damgası değildir.
Gerçek model terfisi için ortak yayın kapısı ve dokunulmamış ileri tarihli kanıt gerekir.
2,5 gol ve KG bu ilk pilotun kapsamında değildir.
