# Motor ve Nesine: aynı maç, aynı kayıt

Her pazar ve dönem için bir maç bir kez, ilk tam uygun satırla sayılır. Motor olasılıkları ve Nesine oranları aynı kayıt satırından alınır. Oranların marjı Power yöntemiyle arındırılır. İsabet en yüksek olasılıklı seçimin tutma oranıdır; log-loss ve Brier'da düşük değer daha iyi.

Zamanı doğrulanmış bölümde motorun kullandığı MS ve varsa 2.5 girdi fiyatı en fazla 2 saat, Nesine bülteni en fazla 5 dakika eski olabilir. Eski kayıtlarda girdi saati kanıtlanmadığı için ayrıca gösterilir. Kıyas motorun piyasa bilgisi kullandığını değiştirmez; bağımsız tahmin veya getiri kanıtı değildir.

2Y, sadece ikinci yarıda atılan gollere göredir. Tam 2Y (1X2) oranı yoksa kıyas yapılmaz; motorun tek başına ölçümü [GENEL.md](GENEL.md) dosyasındadır.

## Zamanı doğrulanmış maç önü kayıtları

| Pazar | Ortak maç | İsabet: motor / piyasa | Log-loss: motor / piyasa | Brier: motor / piyasa |
|---|---:|---:|---:|---:|
| MS | 246 | 52.0% / 52.4% | 0.9785 / 0.9789 | 0.5832 / 0.5843 |
| 2.5 | 222 | 57.2% / 58.6% | 0.6608 / 0.6604 | 0.4690 / 0.4688 |
| İY | 149 | 39.6% / 38.9% | 1.0741 / 1.0824 | 0.6520 / 0.6567 |
| 2Y | 0 | — | — | — |
| İY/MS | 149 | 30.9% / 30.9% | 1.8498 / 1.8553 | 0.8040 / 0.8071 |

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
| MS | %40–50 | 77 | 44.9% | 39.0% |
| MS | %50–60 | 67 | 55.1% | 58.2% |
| MS | %60–70 | 37 | 64.6% | 67.6% |
| MS | %70–80 | 19 | 74.0% | 78.9% |
| 2.5 | %50–60 | 161 | 54.3% | 51.6% |
| 2.5 | %60–70 | 45 | 64.3% | 66.7% |
| 2.5 | %70–80 | 13 | 74.4% | 84.6% |
| 2.5 | %80–90 | 3 | 80.5% | 100.0% |
| İY | %30–40 | 33 | 38.6% | 39.4% |
| İY | %40–50 | 106 | 43.4% | 39.6% |
| İY | %50–60 | 10 | 53.1% | 40.0% |
| İY/MS | %20–30 | 71 | 24.8% | 21.1% |
| İY/MS | %30–40 | 52 | 34.5% | 38.5% |
| İY/MS | %40–50 | 24 | 43.7% | 41.7% |
| İY/MS | %50–60 | 2 | 52.8% | 50.0% |
