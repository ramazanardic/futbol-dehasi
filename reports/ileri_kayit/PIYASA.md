# Motor ve Nesine: aynı maç, aynı kayıt

Her pazar ve dönem için bir maç bir kez, ilk tam uygun satırla sayılır. Motor olasılıkları ve Nesine oranları aynı kayıt satırından alınır. Oranların marjı Power yöntemiyle arındırılır. İsabet en yüksek olasılıklı seçimin tutma oranıdır; log-loss ve Brier'da düşük değer daha iyi.

Zamanı doğrulanmış bölümde motorun kullandığı MS ve varsa 2.5 girdi fiyatı en fazla 2 saat, Nesine bülteni en fazla 5 dakika eski olabilir. Eski kayıtlarda girdi saati kanıtlanmadığı için ayrıca gösterilir. Kıyas motorun piyasa bilgisi kullandığını değiştirmez; bağımsız tahmin veya getiri kanıtı değildir.

2Y, sadece ikinci yarıda atılan gollere göredir. Tam 2Y (1X2) oranı yoksa kıyas yapılmaz; motorun tek başına ölçümü [GENEL.md](GENEL.md) dosyasındadır.

## Zamanı doğrulanmış maç önü kayıtları

| Pazar | Ortak maç | İsabet: motor / piyasa | Log-loss: motor / piyasa | Brier: motor / piyasa |
|---|---:|---:|---:|---:|
| MS | 90 | 55.6% / 54.4% | 0.9564 / 0.9509 | 0.5677 / 0.5648 |
| 2.5 | 89 | 51.7% / 53.9% | 0.6935 / 0.7045 | 0.5002 / 0.5096 |
| İY | 83 | 34.9% / 37.3% | 1.0778 / 1.0856 | 0.6543 / 0.6582 |
| 2Y | 0 | — | — | — |
| İY/MS | 83 | 32.5% / 32.5% | 1.8450 / 1.8465 | 0.7997 / 0.7995 |

## Ön inceleme: kaynak zamanı eksik eski kayıtlar

| Pazar | Ortak maç | İsabet: motor / piyasa | Log-loss: motor / piyasa | Brier: motor / piyasa |
|---|---:|---:|---:|---:|
| MS | 101 | 54.5% / 52.5% | 0.9826 / 0.9834 | 0.5863 / 0.5862 |
| 2.5 | 101 | 57.4% / 54.5% | 0.6662 / 0.6671 | 0.4748 / 0.4772 |
| İY | 95 | 42.1% / 43.2% | 1.0272 / 1.0198 | 0.6234 / 0.6193 |
| 2Y | 0 | — | — | — |
| İY/MS | 95 | 36.8% / 36.8% | 1.8279 / 1.8157 | 0.7830 / 0.7770 |

## Doğrulanmış kayıtlarda motor güveni

Küçük gruplarda oran oynaktır; bu tablo gelecekte aynı sonucu garanti etmez.

| Pazar | Güven bandı | Maç | Ortalama tahmin | Gerçek isabet |
|---|---|---:|---:|---:|
| MS | %30–40 | 17 | 37.8% | 47.1% |
| MS | %40–50 | 28 | 45.7% | 42.9% |
| MS | %50–60 | 23 | 55.4% | 60.9% |
| MS | %60–70 | 16 | 64.7% | 68.8% |
| MS | %70–80 | 6 | 74.2% | 83.3% |
| 2.5 | %50–60 | 73 | 54.4% | 50.7% |
| 2.5 | %60–70 | 12 | 65.3% | 50.0% |
| 2.5 | %70–80 | 3 | 72.3% | 66.7% |
| 2.5 | %80–90 | 1 | 80.7% | 100.0% |
| İY | %30–40 | 15 | 38.8% | 20.0% |
| İY | %40–50 | 63 | 43.3% | 36.5% |
| İY | %50–60 | 5 | 53.4% | 60.0% |
| İY/MS | %20–30 | 42 | 24.7% | 23.8% |
| İY/MS | %30–40 | 26 | 34.5% | 34.6% |
| İY/MS | %40–50 | 14 | 43.8% | 50.0% |
| İY/MS | %50–60 | 1 | 51.7% | 100.0% |
