# Faz 4: Açık kaynak kıyası ve quant deneyleri (2026-12-16)

Bütün ölçümler zamana göre ayrılmıştır: modeller yalnız tahmin anından önceki maçlarla eğitilir ve
`egitim_kesimi_dogrula` bunu her yeniden eğitimde denetler. Rastgele eğitim/test bölmesi kullanılmaz.

## 1. Açık kaynak kıyası (`scripts/kiyas_acik_kaynak.py`)

penaltyblog 1.13.2 (Dixon-Coles, Poisson, Negatif Binom, Bivariate Poisson) ile depodaki Dixon-Coles,
Bivariate ve Pi modelleri aynı 5.222 maçta karşılaştırıldı. Kurulum: E0, SP1, D1, I1, F1, T1 ligleri,
2023-07 sonrası, haftalık yeniden eğitim ve 730 günlük pencere.

Sonuç: depodaki modeller penaltyblog'dan biraz iyi ya da onunla eşit. 1X2 log-loss değerleri:

| Model | 1X2 log-loss |
|---|---:|
| qf Dixon-Coles | 0,9848 |
| pb Dixon-Coles | 0,9891 |

Hiçbir takım gücü modeli Pinnacle kapanışına (0,9532) yaklaşamıyor. Bu, Kapanış Motoru'nun fiyatlı maçlarda
birincil olmasını doğruluyor. penaltyblog bağımlılık olarak **eklenmedi**: ölçülmüş bir fayda yok.

Rapor: `reports/research/kiyas_acik_kaynak.md`.

## 2. Konformal tahmin kümeleri (`quantfoot.evaluation.konformal`, `scripts/konformal_olcum.py`)

Yöntem LAC split-conformal ve kayan pencere kullanır. Gün kapanmadan o günün sonuçları eşiğe girmez.
Pinnacle kapanışı üzerinde kapsama hedefe oturuyor:

| Pazar | Hedef | Gerçekleşen kapsama | Ort. küme | Tek sonuçlu küme | Tek sonuç isabeti |
|---|---:|---:|---:|---:|---:|
| 1X2 | %90 | %90,0 | 2,39 | %18,8 | %70,7 |
| 1X2 | %80 | %80,0 | 1,98 | %37,4 | %63,2 |
| 2,5 | %80 | %80,2 | 1,48 | %51,9 | %61,8 |

Lig bazlı (Mondrian) eşik ölçülebilir fayda vermedi; genel eşik kullanılır. Tek sonuçlu küme, Faz 6 güven
kademesinin (Tier) ölçülmüş tabanı olacak. Modül üretim seçimlerini henüz değiştirmez.

Rapor: `reports/research/konformal_olcum.md`.

## 3. Lig bazlı kalibrasyon (`scripts/lig_kalibrasyon_olcum.py`)

Pinnacle kapanışına lig başına sıcaklık, ev ve beraberlik kayması denendi. Kurulum: aylık yeniden kestirim,
2022 sonrası 48.430 maç. Kollar ve hamdan farkları:

| Kol | Log-loss farkı |
|---|---:|
| genel | −0,00004 |
| lig | +0,00008 (kötüleşme) |
| küçültülmüş lig | −0,00015 |

Kazanç 0,0002'nin altında, yani gürültü düzeyinde. Küçültülmüş lig kolu 38 ligin yalnız 16'sında iyi.
Karar: piyasa olasılığına lig düzeltmesi **eklenmedi**. Keskin kapanış lig bazında da kalibre.

Rapor: `reports/research/lig_kalibrasyon_olcum.md`.

## Sonuç

Üretime alınan tek parça, test edilmiş konformal modüldür. Henüz bir seçimi etkilemiyor; bağlantısı Faz 6'da.
Ölçülmüş faydası olmayan iki fikir (penaltyblog, lig düzeltmesi) kayıtlı olarak reddedildi.
