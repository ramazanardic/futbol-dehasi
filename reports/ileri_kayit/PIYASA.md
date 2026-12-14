# Motor ve Nesine: aynı maç, aynı kayıt

Her pazar ve dönem için bir maç bir kez, ilk tam uygun satırla sayılır. Motor olasılıkları ve Nesine oranları aynı kayıt satırından alınır. Oranların marjı Power yöntemiyle arındırılır. İsabet en yüksek olasılıklı seçimin tutma oranıdır; log-loss ve Brier'da düşük değer daha iyi.

Zamanı doğrulanmış bölümde motorun kullandığı MS ve varsa 2.5 girdi fiyatı en fazla 2 saat, Nesine bülteni en fazla 5 dakika eski olabilir. Eski kayıtlarda girdi saati kanıtlanmadığı için ayrıca gösterilir. Kıyas motorun piyasa bilgisi kullandığını değiştirmez; bağımsız tahmin veya getiri kanıtı değildir.

2Y, sadece ikinci yarıda atılan gollere göredir. Tam 2Y (1X2) oranı yoksa kıyas yapılmaz; motorun tek başına ölçümü [GENEL.md](GENEL.md) dosyasındadır.

## Zamanı doğrulanmış maç önü kayıtları

| Pazar | Ortak maç | İsabet: motor / piyasa | Log-loss: motor / piyasa | Brier: motor / piyasa |
|---|---:|---:|---:|---:|
| MS | 258 | 52.7% / 53.1% | 0.9720 / 0.9720 | 0.5787 / 0.5794 |
| 1.5 | 0 | — | — | — |
| 2.5 | 233 | 57.5% / 58.8% | 0.6574 / 0.6561 | 0.4659 / 0.4650 |
| 3.5 | 0 | — | — | — |
| 4.5 | 0 | — | — | — |
| KG | 2 | 50.0% / 50.0% | 0.7204 / 0.7504 | 0.5267 / 0.5550 |
| İY | 154 | 40.3% / 39.6% | 1.0689 / 1.0760 | 0.6484 / 0.6524 |
| 2Y | 2 | 50.0% / 50.0% | 0.9699 / 0.9780 | 0.5830 / 0.5902 |
| İY/MS | 154 | 31.2% / 31.2% | 1.8373 / 1.8407 | 0.7997 / 0.8019 |
| İY 1.5 | 2 | 100.0% / 100.0% | 0.4587 / 0.3807 | 0.2708 / 0.2006 |
| 2Y 1.5 | 0 | — | — | — |
| Ev 1.5 | 2 | 100.0% / 100.0% | 0.6559 / 0.6599 | 0.4628 / 0.4668 |
| Dep 1.5 | 0 | — | — | — |
| İY KG | 2 | 100.0% / 100.0% | 0.2510 / 0.1035 | 0.0986 / 0.0194 |
| 2Y KG | 2 | 50.0% / 50.0% | 0.8034 / 0.9428 | 0.5991 / 0.6973 |
| Gol Aralığı | 0 | — | — | — |
| En Çok Gol Yarı | 0 | — | — | — |
| MS & 2.5 | 0 | — | — | — |
| MS & KG | 0 | — | — | — |
| 2.5 & KG | 0 | — | — | — |
| Hnd(-1) | 2 | 50.0% / 50.0% | 0.9903 / 1.0126 | 0.5930 / 0.6183 |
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
| MS | %70–80 | 22 | 73.7% | 77.3% |
| 2.5 | %50–60 | 168 | 54.3% | 51.2% |
| 2.5 | %60–70 | 47 | 64.3% | 68.1% |
| 2.5 | %70–80 | 15 | 74.6% | 86.7% |
| 2.5 | %80–90 | 3 | 80.5% | 100.0% |
| KG | %50–60 | 2 | 58.2% | 50.0% |
| İY | %30–40 | 34 | 38.5% | 38.2% |
| İY | %40–50 | 109 | 43.4% | 40.4% |
| İY | %50–60 | 11 | 53.4% | 45.5% |
| 2Y | %30–40 | 1 | 39.0% | 0.0% |
| 2Y | %40–50 | 1 | 41.2% | 100.0% |
| İY/MS | %20–30 | 74 | 24.8% | 20.3% |
| İY/MS | %30–40 | 53 | 34.4% | 39.6% |
| İY/MS | %40–50 | 24 | 43.7% | 41.7% |
| İY/MS | %50–60 | 3 | 52.4% | 66.7% |
| İY 1.5 | %60–70 | 2 | 63.2% | 100.0% |
| Ev 1.5 | %50–60 | 2 | 51.9% | 100.0% |
| İY KG | %70–80 | 2 | 77.8% | 100.0% |
| 2Y KG | %70–80 | 2 | 70.7% | 50.0% |
| Hnd(-1) | %50–60 | 2 | 52.1% | 50.0% |
