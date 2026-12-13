# Motor ve Nesine: aynı maç, aynı kayıt

Her pazar ve dönem için bir maç bir kez, ilk tam uygun satırla sayılır. Motor olasılıkları ve Nesine oranları aynı kayıt satırından alınır. Oranların marjı Power yöntemiyle arındırılır. İsabet en yüksek olasılıklı seçimin tutma oranıdır; log-loss ve Brier'da düşük değer daha iyi.

Zamanı doğrulanmış bölümde motorun kullandığı MS ve varsa 2.5 girdi fiyatı en fazla 2 saat, Nesine bülteni en fazla 5 dakika eski olabilir. Eski kayıtlarda girdi saati kanıtlanmadığı için ayrıca gösterilir. Kıyas motorun piyasa bilgisi kullandığını değiştirmez; bağımsız tahmin veya getiri kanıtı değildir.

2Y, sadece ikinci yarıda atılan gollere göredir. Tam 2Y (1X2) oranı yoksa kıyas yapılmaz; motorun tek başına ölçümü [GENEL.md](GENEL.md) dosyasındadır.

## Zamanı doğrulanmış maç önü kayıtları

| Pazar | Ortak maç | İsabet: motor / piyasa | Log-loss: motor / piyasa | Brier: motor / piyasa |
|---|---:|---:|---:|---:|
| MS | 253 | 52.2% / 52.6% | 0.9756 / 0.9760 | 0.5815 / 0.5825 |
| 2.5 | 229 | 57.6% / 59.0% | 0.6565 / 0.6549 | 0.4650 / 0.4639 |
| İY | 153 | 39.9% / 39.2% | 1.0703 / 1.0780 | 0.6494 / 0.6538 |
| 2Y | 0 | — | — | — |
| İY/MS | 153 | 31.4% / 31.4% | 1.8370 / 1.8406 | 0.7993 / 0.8016 |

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
| MS | %40–50 | 79 | 44.8% | 38.0% |
| MS | %50–60 | 69 | 55.0% | 59.4% |
| MS | %60–70 | 37 | 64.6% | 67.6% |
| MS | %70–80 | 22 | 73.7% | 77.3% |
| 2.5 | %50–60 | 164 | 54.3% | 51.2% |
| 2.5 | %60–70 | 47 | 64.3% | 68.1% |
| 2.5 | %70–80 | 15 | 74.6% | 86.7% |
| 2.5 | %80–90 | 3 | 80.5% | 100.0% |
| İY | %30–40 | 34 | 38.5% | 38.2% |
| İY | %40–50 | 108 | 43.4% | 39.8% |
| İY | %50–60 | 11 | 53.4% | 45.5% |
| İY/MS | %20–30 | 73 | 24.8% | 20.5% |
| İY/MS | %30–40 | 53 | 34.4% | 39.6% |
| İY/MS | %40–50 | 24 | 43.7% | 41.7% |
| İY/MS | %50–60 | 3 | 52.4% | 66.7% |
