# Motor ve Nesine: aynı maç, aynı kayıt

Her pazar ve dönem için bir maç bir kez, ilk tam uygun satırla sayılır. Motor olasılıkları ve Nesine oranları aynı kayıt satırından alınır. Oranların marjı Power yöntemiyle arındırılır. İsabet en yüksek olasılıklı seçimin tutma oranıdır; log-loss ve Brier'da düşük değer daha iyi.

Zamanı doğrulanmış bölümde motorun kullandığı MS ve varsa 2.5 girdi fiyatı en fazla 2 saat, Nesine bülteni en fazla 5 dakika eski olabilir. Eski kayıtlarda girdi saati kanıtlanmadığı için ayrıca gösterilir. Kıyas motorun piyasa bilgisi kullandığını değiştirmez; bağımsız tahmin veya getiri kanıtı değildir.

2Y, sadece ikinci yarıda atılan gollere göredir. Tam 2Y (1X2) oranı yoksa kıyas yapılmaz; motorun tek başına ölçümü [GENEL.md](GENEL.md) dosyasındadır.

## Zamanı doğrulanmış maç önü kayıtları

| Pazar | Ortak maç | İsabet: motor / piyasa | Log-loss: motor / piyasa | Brier: motor / piyasa |
|---|---:|---:|---:|---:|
| MS | 249 | 51.8% / 52.2% | 0.9798 / 0.9811 | 0.5845 / 0.5861 |
| 2.5 | 224 | 57.6% / 58.9% | 0.6581 / 0.6571 | 0.4665 / 0.4658 |
| İY | 151 | 39.7% / 39.1% | 1.0722 / 1.0803 | 0.6505 / 0.6551 |
| 2Y | 0 | — | — | — |
| İY/MS | 151 | 31.1% / 31.1% | 1.8414 / 1.8457 | 0.8006 / 0.8032 |

## Ön inceleme: kaynak zamanı eksik eski kayıtlar

| Pazar | Ortak maç | İsabet: motor / piyasa | Log-loss: motor / piyasa | Brier: motor / piyasa |
|---|---:|---:|---:|---:|
| MS | 154 | 51.9% / 50.6% | 0.9979 / 0.9998 | 0.5976 / 0.5981 |
| 2.5 | 143 | 58.0% / 56.6% | 0.6677 / 0.6681 | 0.4762 / 0.4780 |
| İY | 103 | 41.7% / 42.7% | 1.0306 / 1.0244 | 0.6260 / 0.6230 |
| 2Y | 0 | — | — | — |
| İY/MS | 103 | 35.0% / 35.0% | 1.8453 / 1.8353 | 0.7901 / 0.7856 |

## Doğrulanmış kayıtlarda motor güveni

Küçük gruplarda oran oynaktır; bu tablo gelecekte aynı sonucu garanti etmez.

| Pazar | Güven bandı | Maç | Ortalama tahmin | Gerçek isabet |
|---|---|---:|---:|---:|
| MS | %30–40 | 46 | 37.9% | 41.3% |
| MS | %40–50 | 78 | 44.9% | 38.5% |
| MS | %50–60 | 67 | 55.1% | 58.2% |
| MS | %60–70 | 37 | 64.6% | 67.6% |
| MS | %70–80 | 21 | 73.9% | 76.2% |
| 2.5 | %50–60 | 161 | 54.3% | 51.6% |
| 2.5 | %60–70 | 46 | 64.3% | 67.4% |
| 2.5 | %70–80 | 14 | 74.5% | 85.7% |
| 2.5 | %80–90 | 3 | 80.5% | 100.0% |
| İY | %30–40 | 34 | 38.5% | 38.2% |
| İY | %40–50 | 106 | 43.4% | 39.6% |
| İY | %50–60 | 11 | 53.4% | 45.5% |
| İY/MS | %20–30 | 72 | 24.8% | 20.8% |
| İY/MS | %30–40 | 52 | 34.5% | 38.5% |
| İY/MS | %40–50 | 24 | 43.7% | 41.7% |
| İY/MS | %50–60 | 3 | 52.4% | 66.7% |
