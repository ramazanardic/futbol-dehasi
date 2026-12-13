# Motor ve Nesine: aynı maç, aynı kayıt

Her pazar ve dönem için bir maç bir kez, ilk tam uygun satırla sayılır. Motor olasılıkları ve Nesine oranları aynı kayıt satırından alınır. Oranların marjı Power yöntemiyle arındırılır. İsabet en yüksek olasılıklı seçimin tutma oranıdır; log-loss ve Brier'da düşük değer daha iyi.

Zamanı doğrulanmış bölümde motorun kullandığı MS ve varsa 2.5 girdi fiyatı en fazla 2 saat, Nesine bülteni en fazla 5 dakika eski olabilir. Eski kayıtlarda girdi saati kanıtlanmadığı için ayrıca gösterilir. Kıyas motorun piyasa bilgisi kullandığını değiştirmez; bağımsız tahmin veya getiri kanıtı değildir.

2Y, sadece ikinci yarıda atılan gollere göredir. Tam 2Y (1X2) oranı yoksa kıyas yapılmaz; motorun tek başına ölçümü [GENEL.md](GENEL.md) dosyasındadır.

## Zamanı doğrulanmış maç önü kayıtları

| Pazar | Ortak maç | İsabet: motor / piyasa | Log-loss: motor / piyasa | Brier: motor / piyasa |
|---|---:|---:|---:|---:|
| MS | 139 | 54.0% / 53.2% | 0.9721 / 0.9720 | 0.5792 / 0.5792 |
| 2.5 | 141 | 56.7% / 57.4% | 0.6624 / 0.6651 | 0.4702 / 0.4720 |
| İY | 129 | 38.8% / 38.8% | 1.0766 / 1.0868 | 0.6538 / 0.6597 |
| 2Y | 0 | — | — | — |
| İY/MS | 129 | 30.2% / 30.2% | 1.8451 / 1.8512 | 0.8065 / 0.8106 |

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
| MS | %30–40 | 25 | 38.0% | 48.0% |
| MS | %40–50 | 43 | 45.3% | 37.2% |
| MS | %50–60 | 40 | 55.4% | 62.5% |
| MS | %60–70 | 22 | 64.7% | 72.7% |
| MS | %70–80 | 9 | 74.0% | 66.7% |
| 2.5 | %50–60 | 103 | 54.2% | 50.5% |
| 2.5 | %60–70 | 27 | 64.5% | 70.4% |
| 2.5 | %70–80 | 8 | 74.9% | 75.0% |
| 2.5 | %80–90 | 3 | 80.5% | 100.0% |
| İY | %30–40 | 28 | 38.5% | 39.3% |
| İY | %40–50 | 92 | 43.3% | 39.1% |
| İY | %50–60 | 9 | 53.3% | 33.3% |
| İY/MS | %20–30 | 62 | 24.8% | 21.0% |
| İY/MS | %30–40 | 45 | 34.5% | 37.8% |
| İY/MS | %40–50 | 20 | 43.9% | 40.0% |
| İY/MS | %50–60 | 2 | 52.8% | 50.0% |
