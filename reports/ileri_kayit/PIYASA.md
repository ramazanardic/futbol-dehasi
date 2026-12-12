# Motor ve Nesine: aynı maç, aynı kayıt

Her pazar ve dönem için bir maç bir kez, ilk tam uygun satırla sayılır. Motor olasılıkları ve Nesine oranları aynı kayıt satırından alınır. Oranların marjı Power yöntemiyle arındırılır. İsabet en yüksek olasılıklı seçimin tutma oranıdır; log-loss ve Brier'da düşük değer daha iyi.

Zamanı doğrulanmış bölümde motorun kullandığı MS ve varsa 2.5 girdi fiyatı en fazla 2 saat, Nesine bülteni en fazla 5 dakika eski olabilir. Eski kayıtlarda girdi saati kanıtlanmadığı için ayrıca gösterilir. Kıyas motorun piyasa bilgisi kullandığını değiştirmez; bağımsız tahmin veya getiri kanıtı değildir.

2Y, sadece ikinci yarıda atılan gollere göredir. Tam 2Y (1X2) oranı yoksa kıyas yapılmaz; motorun tek başına ölçümü [GENEL.md](GENEL.md) dosyasındadır.

## Zamanı doğrulanmış maç önü kayıtları

| Pazar | Ortak maç | İsabet: motor / piyasa | Log-loss: motor / piyasa | Brier: motor / piyasa |
|---|---:|---:|---:|---:|
| MS | 16 | 50.0% / 50.0% | 0.9838 / 0.9926 | 0.5952 / 0.6000 |
| 2.5 | 16 | 68.8% / 68.8% | 0.6706 / 0.6710 | 0.4764 / 0.4748 |
| İY | 15 | 40.0% / 46.7% | 0.9822 / 0.9635 | 0.6048 / 0.5982 |
| 2Y | 0 | — | — | — |
| İY/MS | 15 | 40.0% / 40.0% | 1.8108 / 1.8006 | 0.7852 / 0.7812 |

## Ön inceleme: kaynak zamanı eksik eski kayıtlar

| Pazar | Ortak maç | İsabet: motor / piyasa | Log-loss: motor / piyasa | Brier: motor / piyasa |
|---|---:|---:|---:|---:|
| MS | 44 | 52.3% / 50.0% | 1.0040 / 1.0183 | 0.6052 / 0.6124 |
| 2.5 | 42 | 71.4% / 66.7% | 0.6398 / 0.6290 | 0.4486 / 0.4400 |
| İY | 40 | 45.0% / 45.0% | 0.9893 / 0.9759 | 0.6032 / 0.5983 |
| 2Y | 0 | — | — | — |
| İY/MS | 40 | 45.0% / 45.0% | 1.8295 / 1.8164 | 0.7706 / 0.7624 |

## Doğrulanmış kayıtlarda motor güveni

Küçük gruplarda oran oynaktır; bu tablo gelecekte aynı sonucu garanti etmez.

| Pazar | Güven bandı | Maç | Ortalama tahmin | Gerçek isabet |
|---|---|---:|---:|---:|
| MS | %30–40 | 2 | 37.5% | 0.0% |
| MS | %40–50 | 5 | 45.4% | 80.0% |
| MS | %50–60 | 6 | 55.4% | 33.3% |
| MS | %60–70 | 2 | 64.6% | 100.0% |
| MS | %70–80 | 1 | 72.3% | 0.0% |
| 2.5 | %50–60 | 15 | 55.2% | 73.3% |
| 2.5 | %60–70 | 1 | 68.4% | 0.0% |
| İY | %30–40 | 3 | 38.9% | 33.3% |
| İY | %40–50 | 11 | 42.8% | 45.5% |
| İY | %50–60 | 1 | 54.5% | 0.0% |
| İY/MS | %20–30 | 7 | 25.5% | 42.9% |
| İY/MS | %30–40 | 5 | 34.0% | 20.0% |
| İY/MS | %40–50 | 3 | 44.3% | 66.7% |
