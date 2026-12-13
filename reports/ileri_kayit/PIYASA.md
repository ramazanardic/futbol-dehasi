# Motor ve Nesine: aynı maç, aynı kayıt

Her pazar ve dönem için bir maç bir kez, ilk tam uygun satırla sayılır. Motor olasılıkları ve Nesine oranları aynı kayıt satırından alınır. Oranların marjı Power yöntemiyle arındırılır. İsabet en yüksek olasılıklı seçimin tutma oranıdır; log-loss ve Brier'da düşük değer daha iyi.

Zamanı doğrulanmış bölümde motorun kullandığı MS ve varsa 2.5 girdi fiyatı en fazla 2 saat, Nesine bülteni en fazla 5 dakika eski olabilir. Eski kayıtlarda girdi saati kanıtlanmadığı için ayrıca gösterilir. Kıyas motorun piyasa bilgisi kullandığını değiştirmez; bağımsız tahmin veya getiri kanıtı değildir.

2Y, sadece ikinci yarıda atılan gollere göredir. Tam 2Y (1X2) oranı yoksa kıyas yapılmaz; motorun tek başına ölçümü [GENEL.md](GENEL.md) dosyasındadır.

## Zamanı doğrulanmış maç önü kayıtları

| Pazar | Ortak maç | İsabet: motor / piyasa | Log-loss: motor / piyasa | Brier: motor / piyasa |
|---|---:|---:|---:|---:|
| MS | 120 | 52.5% / 51.7% | 0.9709 / 0.9712 | 0.5792 / 0.5793 |
| 2.5 | 121 | 56.2% / 57.0% | 0.6712 / 0.6737 | 0.4790 / 0.4817 |
| İY | 111 | 36.9% / 36.9% | 1.0732 / 1.0844 | 0.6518 / 0.6587 |
| 2Y | 0 | — | — | — |
| İY/MS | 111 | 29.7% / 29.7% | 1.8465 / 1.8554 | 0.8060 / 0.8106 |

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
| MS | %30–40 | 21 | 37.9% | 42.9% |
| MS | %40–50 | 41 | 45.4% | 36.6% |
| MS | %50–60 | 30 | 55.3% | 63.3% |
| MS | %60–70 | 20 | 64.9% | 75.0% |
| MS | %70–80 | 8 | 74.3% | 62.5% |
| 2.5 | %50–60 | 95 | 54.2% | 52.6% |
| 2.5 | %60–70 | 20 | 64.7% | 65.0% |
| 2.5 | %70–80 | 3 | 72.3% | 66.7% |
| 2.5 | %80–90 | 3 | 80.5% | 100.0% |
| İY | %30–40 | 22 | 38.6% | 31.8% |
| İY | %40–50 | 82 | 43.3% | 37.8% |
| İY | %50–60 | 7 | 53.8% | 42.9% |
| İY/MS | %20–30 | 56 | 24.9% | 21.4% |
| İY/MS | %30–40 | 35 | 34.3% | 34.3% |
| İY/MS | %40–50 | 18 | 43.7% | 44.4% |
| İY/MS | %50–60 | 2 | 52.8% | 50.0% |
