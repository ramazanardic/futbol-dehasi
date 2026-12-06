# Maç önü üçlü karşılaştırma: araştırma pilotu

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

```sh
python scripts/mac_onu_uc_karsilastirma.py kaydet --analiz CANLI_ANALIZ.json --arsiv data/arsiv/maclar.csv.gz --revizyon TAM_GIT_SHA --kayit YENI_PILOT.json
python scripts/mac_onu_uc_karsilastirma.py olc --kayit YENI_PILOT.json --nesine
```

Ortak hatla kayıt: `python scripts/gunluk_tahmin.py --yalniz bulten --model-gozlem`.
Pilot yalnız yeni bültenle çalışır. Tahmin veya arşiv kodu Git'e işlenmemişse
kayıt atlanır; normal hat devam eder. Kayıt, o AI'ın gün klasöründe
`uclu_1x2_*.json` olarak saklanır. Eşleşen maç yoksa sıfır, başarı değildir.
`--t60` ile saat filtresi kullanılabilir; bu tek başına resmi kadro teyidi veya
sert T−60 dakikası kanıtı değildir.

Karne örneklem ve kapsama sayılarını, isabet, log loss, Brier ve güven dilimlerini
her üçüne **aynı sonuç kümesinde** yazar. Mevcut model ve piyasanın fiilen aynı
yüzdeleri verdiği maçlar ayrıca sayılır. Başlamış maçlar geriye dönük eklenmez.
Yerel kayıt özeti değişikliği saptamaya yarar; bağımsız zaman damgası değildir.
Gerçek model terfisi için ortak yayın kapısı ve dokunulmamış ileri tarihli kanıt gerekir.
2,5 gol ve KG bu ilk pilotun kapsamında değildir.
