# Motor ve Nesine: aynı maç, aynı kayıt

Her pazar ve dönem için bir maç bir kez, ilk tam uygun satırla sayılır. Motor olasılıkları ve Nesine oranları aynı kayıt satırından alınır. Oranların marjı Power yöntemiyle arındırılır. İsabet en yüksek olasılıklı seçimin tutma oranıdır; log-loss ve Brier'da düşük değer daha iyi.

Zamanı doğrulanmış bölümde motorun kullandığı MS ve varsa 2.5 girdi fiyatı en fazla 2 saat, Nesine bülteni en fazla 5 dakika eski olabilir. Eski kayıtlarda girdi saati kanıtlanmadığı için ayrıca gösterilir. Kıyas motorun piyasa bilgisi kullandığını değiştirmez; bağımsız tahmin veya getiri kanıtı değildir.

2Y, sadece ikinci yarıda atılan gollere göredir. Tam 2Y (1X2) oranı yoksa kıyas yapılmaz; motorun tek başına ölçümü [GENEL.md](GENEL.md) dosyasındadır.

## Zamanı doğrulanmış maç önü kayıtları

| Pazar | Ortak maç | İsabet: motor / piyasa | Log-loss: motor / piyasa | Brier: motor / piyasa |
|---|---:|---:|---:|---:|
| MS | 10 | 70.0% / 70.0% | 0.8715 / 0.8645 | 0.5136 / 0.5056 |
| 2.5 | 10 | 70.0% / 70.0% | 0.6668 / 0.6659 | 0.4720 / 0.4679 |
| İY | 10 | 50.0% / 60.0% | 0.9430 / 0.9159 | 0.5798 / 0.5684 |
| 2Y | 0 | — | — | — |
| İY/MS | 10 | 60.0% / 60.0% | 1.6052 / 1.5628 | 0.7133 / 0.6974 |

## Ön inceleme: kaynak zamanı eksik eski kayıtlar

| Pazar | Ortak maç | İsabet: motor / piyasa | Log-loss: motor / piyasa | Brier: motor / piyasa |
|---|---:|---:|---:|---:|
| MS | 38 | 57.9% / 55.3% | 0.9784 / 0.9900 | 0.5859 / 0.5906 |
| 2.5 | 36 | 66.7% / 66.7% | 0.6358 / 0.6224 | 0.4450 / 0.4341 |
| İY | 35 | 48.6% / 48.6% | 0.9791 / 0.9631 | 0.5959 / 0.5894 |
| 2Y | 0 | — | — | — |
| İY/MS | 35 | 51.4% / 51.4% | 1.7749 / 1.7536 | 0.7484 / 0.7362 |

## Doğrulanmış kayıtlarda motor güveni

Küçük gruplarda oran oynaktır; bu tablo gelecekte aynı sonucu garanti etmez.

| Pazar | Güven bandı | Maç | Ortalama tahmin | Gerçek isabet |
|---|---|---:|---:|---:|
| MS | %30–40 | 1 | 37.3% | 0.0% |
| MS | %40–50 | 4 | 46.6% | 100.0% |
| MS | %50–60 | 2 | 56.1% | 50.0% |
| MS | %60–70 | 2 | 64.6% | 100.0% |
| MS | %70–80 | 1 | 72.3% | 0.0% |
| 2.5 | %50–60 | 9 | 57.1% | 77.8% |
| 2.5 | %60–70 | 1 | 68.4% | 0.0% |
| İY | %30–40 | 3 | 38.9% | 33.3% |
| İY | %40–50 | 6 | 43.7% | 66.7% |
| İY | %50–60 | 1 | 54.5% | 0.0% |
| İY/MS | %20–30 | 5 | 26.7% | 60.0% |
| İY/MS | %30–40 | 2 | 33.5% | 50.0% |
| İY/MS | %40–50 | 3 | 44.3% | 66.7% |
