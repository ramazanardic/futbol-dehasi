# Motor ve Nesine: aynı maç, aynı kayıt

Her pazar ve dönem için bir maç bir kez, ilk tam uygun satırla sayılır. Motor olasılıkları ve Nesine oranları aynı kayıt satırından alınır. Oranların marjı Power yöntemiyle arındırılır. İsabet en yüksek olasılıklı seçimin tutma oranıdır; log-loss ve Brier'da düşük değer daha iyi.

Zamanı doğrulanmış bölümde motorun kullandığı MS ve varsa 2.5 girdi fiyatı en fazla 2 saat, Nesine bülteni en fazla 5 dakika eski olabilir. Eski kayıtlarda girdi saati kanıtlanmadığı için ayrıca gösterilir. Kıyas motorun piyasa bilgisi kullandığını değiştirmez; bağımsız tahmin veya getiri kanıtı değildir.

2Y, sadece ikinci yarıda atılan gollere göredir. Tam 2Y (1X2) oranı yoksa kıyas yapılmaz; motorun tek başına ölçümü [GENEL.md](GENEL.md) dosyasındadır.

## Zamanı doğrulanmış maç önü kayıtları

| Pazar | Ortak maç | İsabet: motor / piyasa | Log-loss: motor / piyasa | Brier: motor / piyasa |
|---|---:|---:|---:|---:|
| MS | 1 | 100.0% / 100.0% | 0.7038 / 0.6594 | 0.3852 / 0.3517 |
| 2.5 | 1 | 100.0% / 100.0% | 0.5145 / 0.4643 | 0.3235 / 0.2759 |
| İY | 1 | 0.0% / 0.0% | 1.0258 / 1.0486 | 0.6522 / 0.6830 |
| 2Y | 0 | — | — | — |
| İY/MS | 1 | 100.0% / 100.0% | 1.2326 / 1.1737 | 0.5942 / 0.5711 |

## Ön inceleme: kaynak zamanı eksik eski kayıtlar

| Pazar | Ortak maç | İsabet: motor / piyasa | Log-loss: motor / piyasa | Brier: motor / piyasa |
|---|---:|---:|---:|---:|
| MS | 29 | 51.7% / 51.7% | 1.0069 / 1.0209 | 0.6044 / 0.6107 |
| 2.5 | 27 | 63.0% / 66.7% | 0.6262 / 0.6070 | 0.4368 / 0.4221 |
| İY | 26 | 46.2% / 46.2% | 0.9918 / 0.9814 | 0.6021 / 0.5987 |
| 2Y | 0 | — | — | — |
| İY/MS | 26 | 50.0% / 50.0% | 1.8176 / 1.7994 | 0.7552 / 0.7435 |

## Doğrulanmış kayıtlarda motor güveni

Küçük gruplarda oran oynaktır; bu tablo gelecekte aynı sonucu garanti etmez.

| Pazar | Güven bandı | Maç | Ortalama tahmin | Gerçek isabet |
|---|---|---:|---:|---:|
| MS | %40–50 | 1 | 49.5% | 100.0% |
| 2.5 | %50–60 | 1 | 59.8% | 100.0% |
| İY | %40–50 | 1 | 45.3% | 0.0% |
| İY/MS | %20–30 | 1 | 29.2% | 100.0% |
