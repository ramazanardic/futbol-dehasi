# Motor ve Nesine: aynı maç, aynı kayıt

Her pazar ve dönem için bir maç bir kez, ilk tam uygun satırla sayılır. Motor olasılıkları ve Nesine oranları aynı kayıt satırından alınır. Oranların marjı Power yöntemiyle arındırılır. İsabet en yüksek olasılıklı seçimin tutma oranıdır; log-loss ve Brier'da düşük değer daha iyi.

Zamanı doğrulanmış bölümde motorun kullandığı MS ve varsa 2.5 girdi fiyatı en fazla 2 saat, Nesine bülteni en fazla 5 dakika eski olabilir. Eski kayıtlarda girdi saati kanıtlanmadığı için ayrıca gösterilir. Kıyas motorun piyasa bilgisi kullandığını değiştirmez; bağımsız tahmin veya getiri kanıtı değildir.

2Y, sadece ikinci yarıda atılan gollere göredir. Tam 2Y (1X2) oranı yoksa kıyas yapılmaz; motorun tek başına ölçümü [GENEL.md](GENEL.md) dosyasındadır.

## Zamanı doğrulanmış maç önü kayıtları

| Pazar | Ortak maç | İsabet: motor / piyasa | Log-loss: motor / piyasa | Brier: motor / piyasa |
|---|---:|---:|---:|---:|
| MS | 346 | 52.6% / 52.6% | 0.9805 / 0.9819 | 0.5845 / 0.5859 |
| 1.5 | 0 | — | — | — |
| 2.5 | 309 | 57.6% / 58.9% | 0.6584 / 0.6575 | 0.4668 / 0.4663 |
| 3.5 | 0 | — | — | — |
| 4.5 | 0 | — | — | — |
| KG | 3 | 66.7% / 33.3% | 0.7110 / 0.7470 | 0.5175 / 0.5524 |
| İY | 171 | 40.4% / 39.8% | 1.0659 / 1.0742 | 0.6462 / 0.6509 |
| 2Y | 3 | 33.3% / 33.3% | 1.0551 / 1.0726 | 0.6715 / 0.6942 |
| İY/MS | 171 | 33.3% / 33.3% | 1.8396 / 1.8437 | 0.7945 / 0.7957 |
| İY 1.5 | 3 | 66.7% / 66.7% | 0.6148 / 0.5924 | 0.4239 / 0.4050 |
| 2Y 1.5 | 0 | — | — | — |
| Ev 1.5 | 2 | 100.0% / 100.0% | 0.6559 / 0.6599 | 0.4628 / 0.4668 |
| Dep 1.5 | 0 | — | — | — |
| İY KG | 2 | 100.0% / 100.0% | 0.2510 / 0.1035 | 0.0986 / 0.0194 |
| 2Y KG | 3 | 33.3% / 33.3% | 0.9960 / 1.3094 | 0.7731 / 0.9698 |
| Gol Aralığı | 0 | — | — | — |
| En Çok Gol Yarı | 0 | — | — | — |
| MS & 2.5 | 0 | — | — | — |
| MS & KG | 0 | — | — | — |
| 2.5 & KG | 0 | — | — | — |
| Hnd(-1) | 3 | 66.7% / 66.7% | 0.9193 / 0.8986 | 0.5415 / 0.5322 |
| Hnd(+1) | 0 | — | — | — |

## Ön inceleme: kaynak zamanı eksik eski kayıtlar

| Pazar | Ortak maç | İsabet: motor / piyasa | Log-loss: motor / piyasa | Brier: motor / piyasa |
|---|---:|---:|---:|---:|
| MS | 198 | 52.0% / 51.5% | 0.9917 / 0.9923 | 0.5927 / 0.5931 |
| 1.5 | 0 | — | — | — |
| 2.5 | 182 | 59.9% / 58.2% | 0.6598 / 0.6574 | 0.4682 / 0.4670 |
| 3.5 | 0 | — | — | — |
| 4.5 | 0 | — | — | — |
| KG | 0 | — | — | — |
| İY | 116 | 42.2% / 43.1% | 1.0267 / 1.0218 | 0.6240 / 0.6226 |
| 2Y | 0 | — | — | — |
| İY/MS | 116 | 35.3% / 35.3% | 1.8619 / 1.8550 | 0.7936 / 0.7907 |
| İY 1.5 | 0 | — | — | — |
| 2Y 1.5 | 0 | — | — | — |
| Ev 1.5 | 0 | — | — | — |
| Dep 1.5 | 0 | — | — | — |
| İY KG | 0 | — | — | — |
| 2Y KG | 0 | — | — | — |
| Gol Aralığı | 0 | — | — | — |
| En Çok Gol Yarı | 0 | — | — | — |
| MS & 2.5 | 0 | — | — | — |
| MS & KG | 0 | — | — | — |
| 2.5 & KG | 0 | — | — | — |
| Hnd(-1) | 0 | — | — | — |
| Hnd(+1) | 0 | — | — | — |

## Doğrulanmış kayıtlarda motor güveni

Küçük gruplarda oran oynaktır; bu tablo gelecekte aynı sonucu garanti etmez.

| Pazar | Güven bandı | Maç | Ortalama tahmin | Gerçek isabet |
|---|---|---:|---:|---:|
| MS | %30–40 | 58 | 37.8% | 39.7% |
| MS | %40–50 | 116 | 44.6% | 43.1% |
| MS | %50–60 | 90 | 55.0% | 57.8% |
| MS | %60–70 | 51 | 64.2% | 62.7% |
| MS | %70–80 | 31 | 74.0% | 80.6% |
| 2.5 | %50–60 | 221 | 54.3% | 51.6% |
| 2.5 | %60–70 | 67 | 64.2% | 67.2% |
| 2.5 | %70–80 | 18 | 74.2% | 88.9% |
| 2.5 | %80–90 | 3 | 80.5% | 100.0% |
| KG | %50–60 | 3 | 55.5% | 66.7% |
| İY | %30–40 | 36 | 38.6% | 36.1% |
| İY | %40–50 | 122 | 43.3% | 40.2% |
| İY | %50–60 | 13 | 53.7% | 53.8% |
| 2Y | %30–40 | 1 | 39.0% | 0.0% |
| 2Y | %40–50 | 1 | 41.2% | 100.0% |
| 2Y | %50–60 | 1 | 57.7% | 0.0% |
| İY/MS | %20–30 | 80 | 24.9% | 22.5% |
| İY/MS | %30–40 | 61 | 34.5% | 41.0% |
| İY/MS | %40–50 | 26 | 43.7% | 42.3% |
| İY/MS | %50–60 | 4 | 52.7% | 75.0% |
| İY 1.5 | %60–70 | 3 | 62.3% | 66.7% |
| Ev 1.5 | %50–60 | 2 | 51.9% | 100.0% |
| İY KG | %70–80 | 2 | 77.8% | 100.0% |
| 2Y KG | %70–80 | 3 | 72.1% | 33.3% |
| Hnd(-1) | %40–50 | 1 | 46.0% | 100.0% |
| Hnd(-1) | %50–60 | 2 | 52.1% | 50.0% |
