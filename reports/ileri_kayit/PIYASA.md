# Motor ve Nesine: aynı maç, aynı kayıt

Her pazar ve dönem için bir maç bir kez, ilk tam uygun satırla sayılır. Motor olasılıkları ve Nesine oranları aynı kayıt satırından alınır. Oranların marjı Power yöntemiyle arındırılır. İsabet en yüksek olasılıklı seçimin tutma oranıdır; log-loss ve Brier'da düşük değer daha iyi.

Zamanı doğrulanmış bölümde motorun kullandığı MS ve varsa 2.5 girdi fiyatı en fazla 2 saat, Nesine bülteni en fazla 5 dakika eski olabilir. Eski kayıtlarda girdi saati kanıtlanmadığı için ayrıca gösterilir. Kıyas motorun piyasa bilgisi kullandığını değiştirmez; bağımsız tahmin veya getiri kanıtı değildir.

2Y, sadece ikinci yarıda atılan gollere göredir. Tam 2Y (1X2) oranı yoksa kıyas yapılmaz; motorun tek başına ölçümü [GENEL.md](GENEL.md) dosyasındadır.

## Zamanı doğrulanmış maç önü kayıtları

| Pazar | Ortak maç | İsabet: motor / piyasa | Log-loss: motor / piyasa | Brier: motor / piyasa |
|---|---:|---:|---:|---:|
| MS | 97 | 53.6% / 52.6% | 0.9615 / 0.9573 | 0.5718 / 0.5701 |
| 2.5 | 96 | 52.1% / 53.1% | 0.6910 / 0.7007 | 0.4977 / 0.5060 |
| İY | 89 | 36.0% / 37.1% | 1.0748 / 1.0832 | 0.6530 / 0.6579 |
| 2Y | 0 | — | — | — |
| İY/MS | 89 | 31.5% / 31.5% | 1.8433 / 1.8463 | 0.8006 / 0.8018 |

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
| MS | %40–50 | 30 | 45.4% | 40.0% |
| MS | %50–60 | 26 | 55.3% | 57.7% |
| MS | %60–70 | 17 | 64.8% | 70.6% |
| MS | %70–80 | 6 | 74.2% | 83.3% |
| 2.5 | %50–60 | 79 | 54.2% | 50.6% |
| 2.5 | %60–70 | 13 | 65.1% | 53.8% |
| 2.5 | %70–80 | 3 | 72.3% | 66.7% |
| 2.5 | %80–90 | 1 | 80.7% | 100.0% |
| İY | %30–40 | 16 | 38.7% | 18.8% |
| İY | %40–50 | 68 | 43.2% | 38.2% |
| İY | %50–60 | 5 | 53.4% | 60.0% |
| İY/MS | %20–30 | 44 | 24.8% | 22.7% |
| İY/MS | %30–40 | 29 | 34.3% | 34.5% |
| İY/MS | %40–50 | 15 | 43.5% | 46.7% |
| İY/MS | %50–60 | 1 | 51.7% | 100.0% |
