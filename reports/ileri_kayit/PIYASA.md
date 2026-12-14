# Motor ve Nesine: aynı maç, aynı kayıt

Her pazar ve dönem için bir maç bir kez, ilk tam uygun satırla sayılır. Motor olasılıkları ve Nesine oranları aynı kayıt satırından alınır. Oranların marjı Power yöntemiyle arındırılır. İsabet en yüksek olasılıklı seçimin tutma oranıdır; log-loss ve Brier'da düşük değer daha iyi.

Zamanı doğrulanmış bölümde motorun kullandığı MS ve varsa 2.5 girdi fiyatı en fazla 2 saat, Nesine bülteni en fazla 5 dakika eski olabilir. Eski kayıtlarda girdi saati kanıtlanmadığı için ayrıca gösterilir. Kıyas motorun piyasa bilgisi kullandığını değiştirmez; bağımsız tahmin veya getiri kanıtı değildir.

2Y, sadece ikinci yarıda atılan gollere göredir. Tam 2Y (1X2) oranı yoksa kıyas yapılmaz; motorun tek başına ölçümü [GENEL.md](GENEL.md) dosyasındadır.

## Zamanı doğrulanmış maç önü kayıtları

| Pazar | Ortak maç | İsabet: motor / piyasa | Log-loss: motor / piyasa | Brier: motor / piyasa |
|---|---:|---:|---:|---:|
| MS | 259 | 52.9% / 53.3% | 0.9696 / 0.9691 | 0.5770 / 0.5774 |
| 1.5 | 0 | — | — | — |
| 2.5 | 234 | 57.7% / 59.0% | 0.6569 / 0.6553 | 0.4654 / 0.4643 |
| 3.5 | 0 | — | — | — |
| 4.5 | 0 | — | — | — |
| KG | 3 | 66.7% / 33.3% | 0.7110 / 0.7470 | 0.5175 / 0.5524 |
| İY | 154 | 40.3% / 39.6% | 1.0689 / 1.0760 | 0.6484 / 0.6524 |
| 2Y | 3 | 33.3% / 33.3% | 1.0551 / 1.0726 | 0.6715 / 0.6942 |
| İY/MS | 154 | 31.2% / 31.2% | 1.8373 / 1.8407 | 0.7997 / 0.8019 |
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
| MS | 154 | 51.9% / 50.6% | 0.9979 / 0.9998 | 0.5976 / 0.5981 |
| 1.5 | 0 | — | — | — |
| 2.5 | 143 | 58.0% / 56.6% | 0.6677 / 0.6681 | 0.4762 / 0.4780 |
| 3.5 | 0 | — | — | — |
| 4.5 | 0 | — | — | — |
| KG | 0 | — | — | — |
| İY | 103 | 41.7% / 42.7% | 1.0306 / 1.0244 | 0.6260 / 0.6230 |
| 2Y | 0 | — | — | — |
| İY/MS | 103 | 35.0% / 35.0% | 1.8453 / 1.8353 | 0.7901 / 0.7856 |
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
| MS | %30–40 | 46 | 37.9% | 41.3% |
| MS | %40–50 | 82 | 44.8% | 39.0% |
| MS | %50–60 | 70 | 55.0% | 60.0% |
| MS | %60–70 | 38 | 64.6% | 68.4% |
| MS | %70–80 | 23 | 73.6% | 78.3% |
| 2.5 | %50–60 | 169 | 54.3% | 51.5% |
| 2.5 | %60–70 | 47 | 64.3% | 68.1% |
| 2.5 | %70–80 | 15 | 74.6% | 86.7% |
| 2.5 | %80–90 | 3 | 80.5% | 100.0% |
| KG | %50–60 | 3 | 55.5% | 66.7% |
| İY | %30–40 | 34 | 38.5% | 38.2% |
| İY | %40–50 | 109 | 43.4% | 40.4% |
| İY | %50–60 | 11 | 53.4% | 45.5% |
| 2Y | %30–40 | 1 | 39.0% | 0.0% |
| 2Y | %40–50 | 1 | 41.2% | 100.0% |
| 2Y | %50–60 | 1 | 57.7% | 0.0% |
| İY/MS | %20–30 | 74 | 24.8% | 20.3% |
| İY/MS | %30–40 | 53 | 34.4% | 39.6% |
| İY/MS | %40–50 | 24 | 43.7% | 41.7% |
| İY/MS | %50–60 | 3 | 52.4% | 66.7% |
| İY 1.5 | %60–70 | 3 | 62.3% | 66.7% |
| Ev 1.5 | %50–60 | 2 | 51.9% | 100.0% |
| İY KG | %70–80 | 2 | 77.8% | 100.0% |
| 2Y KG | %70–80 | 3 | 72.1% | 33.3% |
| Hnd(-1) | %40–50 | 1 | 46.0% | 100.0% |
| Hnd(-1) | %50–60 | 2 | 52.1% | 50.0% |
