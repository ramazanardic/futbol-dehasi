# Motor ve Nesine: aynı maç, aynı kayıt

Her pazar ve dönem için bir maç bir kez, ilk tam uygun satırla sayılır. Motor olasılıkları ve Nesine oranları aynı kayıt satırından alınır. Oranların marjı Power yöntemiyle arındırılır. İsabet en yüksek olasılıklı seçimin tutma oranıdır; log-loss ve Brier'da düşük değer daha iyi.

Zamanı doğrulanmış bölümde motorun kullandığı MS ve varsa 2.5 girdi fiyatı en fazla 2 saat, Nesine bülteni en fazla 5 dakika eski olabilir. Eski kayıtlarda girdi saati kanıtlanmadığı için ayrıca gösterilir. Kıyas motorun piyasa bilgisi kullandığını değiştirmez; bağımsız tahmin veya getiri kanıtı değildir.

2Y, sadece ikinci yarıda atılan gollere göredir. Tam 2Y (1X2) oranı yoksa kıyas yapılmaz; motorun tek başına ölçümü [GENEL.md](GENEL.md) dosyasındadır.

## Zamanı doğrulanmış maç önü kayıtları

| Pazar | Ortak maç | İsabet: motor / piyasa | Log-loss: motor / piyasa | Brier: motor / piyasa |
|---|---:|---:|---:|---:|
| MS | 24 | 50.0% / 50.0% | 0.9485 / 0.9456 | 0.5672 / 0.5648 |
| 2.5 | 24 | 66.7% / 66.7% | 0.6466 / 0.6433 | 0.4540 / 0.4505 |
| İY | 21 | 47.6% / 57.1% | 0.9590 / 0.9339 | 0.5848 / 0.5723 |
| 2Y | 0 | — | — | — |
| İY/MS | 21 | 33.3% / 33.3% | 1.7527 / 1.7284 | 0.7734 / 0.7665 |

## Ön inceleme: kaynak zamanı eksik eski kayıtlar

| Pazar | Ortak maç | İsabet: motor / piyasa | Log-loss: motor / piyasa | Brier: motor / piyasa |
|---|---:|---:|---:|---:|
| MS | 52 | 51.9% / 50.0% | 0.9839 / 0.9929 | 0.5902 / 0.5945 |
| 2.5 | 50 | 70.0% / 64.0% | 0.6351 / 0.6256 | 0.4441 / 0.4369 |
| İY | 46 | 47.8% / 50.0% | 0.9775 / 0.9599 | 0.5940 / 0.5857 |
| 2Y | 0 | — | — | — |
| İY/MS | 46 | 41.3% / 41.3% | 1.7997 / 1.7812 | 0.7668 / 0.7579 |

## Doğrulanmış kayıtlarda motor güveni

Küçük gruplarda oran oynaktır; bu tablo gelecekte aynı sonucu garanti etmez.

| Pazar | Güven bandı | Maç | Ortalama tahmin | Gerçek isabet |
|---|---|---:|---:|---:|
| MS | %30–40 | 3 | 37.5% | 0.0% |
| MS | %40–50 | 7 | 44.3% | 57.1% |
| MS | %50–60 | 9 | 54.1% | 44.4% |
| MS | %60–70 | 4 | 65.6% | 100.0% |
| MS | %70–80 | 1 | 72.3% | 0.0% |
| 2.5 | %50–60 | 21 | 54.9% | 66.7% |
| 2.5 | %60–70 | 2 | 66.9% | 50.0% |
| 2.5 | %70–80 | 1 | 70.8% | 100.0% |
| İY | %30–40 | 5 | 38.6% | 20.0% |
| İY | %40–50 | 14 | 42.7% | 57.1% |
| İY | %50–60 | 2 | 53.3% | 50.0% |
| İY/MS | %20–30 | 10 | 24.9% | 30.0% |
| İY/MS | %30–40 | 7 | 33.4% | 14.3% |
| İY/MS | %40–50 | 4 | 44.7% | 75.0% |
