# Motor ve Nesine: aynı maç, aynı kayıt

Her pazar ve dönem için bir maç bir kez, ilk tam uygun satırla sayılır. Motor olasılıkları ve Nesine oranları aynı kayıt satırından alınır. Oranların marjı Power yöntemiyle arındırılır. İsabet en yüksek olasılıklı seçimin tutma oranıdır; log-loss ve Brier'da düşük değer daha iyi.

Zamanı doğrulanmış bölümde motorun kullandığı MS ve varsa 2.5 girdi fiyatı en fazla 2 saat, Nesine bülteni en fazla 5 dakika eski olabilir. Eski kayıtlarda girdi saati kanıtlanmadığı için ayrıca gösterilir. Kıyas motorun piyasa bilgisi kullandığını değiştirmez; bağımsız tahmin veya getiri kanıtı değildir.

2Y, sadece ikinci yarıda atılan gollere göredir. Tam 2Y (1X2) oranı yoksa kıyas yapılmaz; motorun tek başına ölçümü [GENEL.md](GENEL.md) dosyasındadır.

## Zamanı doğrulanmış maç önü kayıtları

| Pazar | Ortak maç | İsabet: motor / piyasa | Log-loss: motor / piyasa | Brier: motor / piyasa |
|---|---:|---:|---:|---:|
| MS | 93 | 53.8% / 52.7% | 0.9655 / 0.9619 | 0.5744 / 0.5729 |
| 2.5 | 92 | 52.2% / 53.3% | 0.6928 / 0.7038 | 0.4994 / 0.5089 |
| İY | 85 | 35.3% / 37.6% | 1.0795 / 1.0881 | 0.6554 / 0.6597 |
| 2Y | 0 | — | — | — |
| İY/MS | 85 | 31.8% / 31.8% | 1.8457 / 1.8474 | 0.8011 / 0.8015 |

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
| MS | %30–40 | 18 | 37.8% | 44.4% |
| MS | %40–50 | 29 | 45.6% | 41.4% |
| MS | %50–60 | 24 | 55.2% | 58.3% |
| MS | %60–70 | 16 | 64.7% | 68.8% |
| MS | %70–80 | 6 | 74.2% | 83.3% |
| 2.5 | %50–60 | 76 | 54.3% | 51.3% |
| 2.5 | %60–70 | 12 | 65.3% | 50.0% |
| 2.5 | %70–80 | 3 | 72.3% | 66.7% |
| 2.5 | %80–90 | 1 | 80.7% | 100.0% |
| İY | %30–40 | 15 | 38.8% | 20.0% |
| İY | %40–50 | 65 | 43.2% | 36.9% |
| İY | %50–60 | 5 | 53.4% | 60.0% |
| İY/MS | %20–30 | 43 | 24.8% | 23.3% |
| İY/MS | %30–40 | 27 | 34.3% | 33.3% |
| İY/MS | %40–50 | 14 | 43.8% | 50.0% |
| İY/MS | %50–60 | 1 | 51.7% | 100.0% |
