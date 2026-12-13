# Motor ve Nesine: aynı maç, aynı kayıt

Her pazar ve dönem için bir maç bir kez, ilk tam uygun satırla sayılır. Motor olasılıkları ve Nesine oranları aynı kayıt satırından alınır. Oranların marjı Power yöntemiyle arındırılır. İsabet en yüksek olasılıklı seçimin tutma oranıdır; log-loss ve Brier'da düşük değer daha iyi.

Zamanı doğrulanmış bölümde motorun kullandığı MS ve varsa 2.5 girdi fiyatı en fazla 2 saat, Nesine bülteni en fazla 5 dakika eski olabilir. Eski kayıtlarda girdi saati kanıtlanmadığı için ayrıca gösterilir. Kıyas motorun piyasa bilgisi kullandığını değiştirmez; bağımsız tahmin veya getiri kanıtı değildir.

2Y, sadece ikinci yarıda atılan gollere göredir. Tam 2Y (1X2) oranı yoksa kıyas yapılmaz; motorun tek başına ölçümü [GENEL.md](GENEL.md) dosyasındadır.

## Zamanı doğrulanmış maç önü kayıtları

| Pazar | Ortak maç | İsabet: motor / piyasa | Log-loss: motor / piyasa | Brier: motor / piyasa |
|---|---:|---:|---:|---:|
| MS | 133 | 53.4% / 52.6% | 0.9705 / 0.9699 | 0.5783 / 0.5779 |
| 2.5 | 135 | 57.8% / 58.5% | 0.6629 / 0.6658 | 0.4706 / 0.4725 |
| İY | 124 | 37.9% / 37.9% | 1.0775 / 1.0879 | 0.6548 / 0.6611 |
| 2Y | 0 | — | — | — |
| İY/MS | 124 | 29.8% / 29.8% | 1.8514 / 1.8587 | 0.8088 / 0.8134 |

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
| MS | %30–40 | 23 | 38.0% | 43.5% |
| MS | %40–50 | 43 | 45.3% | 37.2% |
| MS | %50–60 | 37 | 55.2% | 64.9% |
| MS | %60–70 | 21 | 64.9% | 71.4% |
| MS | %70–80 | 9 | 74.0% | 66.7% |
| 2.5 | %50–60 | 98 | 54.3% | 52.0% |
| 2.5 | %60–70 | 26 | 64.5% | 69.2% |
| 2.5 | %70–80 | 8 | 74.9% | 75.0% |
| 2.5 | %80–90 | 3 | 80.5% | 100.0% |
| İY | %30–40 | 27 | 38.6% | 37.0% |
| İY | %40–50 | 88 | 43.3% | 38.6% |
| İY | %50–60 | 9 | 53.3% | 33.3% |
| İY/MS | %20–30 | 60 | 24.9% | 21.7% |
| İY/MS | %30–40 | 42 | 34.3% | 35.7% |
| İY/MS | %40–50 | 20 | 43.9% | 40.0% |
| İY/MS | %50–60 | 2 | 52.8% | 50.0% |
