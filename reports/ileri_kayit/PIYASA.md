# Motor ve Nesine: aynı maç, aynı kayıt

Her pazar ve dönem için bir maç bir kez, ilk tam uygun satırla sayılır. Motor olasılıkları ve Nesine oranları aynı kayıt satırından alınır. Oranların marjı Power yöntemiyle arındırılır. İsabet en yüksek olasılıklı seçimin tutma oranıdır; log-loss ve Brier'da düşük değer daha iyi.

Zamanı doğrulanmış bölümde motorun kullandığı MS ve varsa 2.5 girdi fiyatı en fazla 2 saat, Nesine bülteni en fazla 5 dakika eski olabilir. Eski kayıtlarda girdi saati kanıtlanmadığı için ayrıca gösterilir. Kıyas motorun piyasa bilgisi kullandığını değiştirmez; bağımsız tahmin veya getiri kanıtı değildir.

2Y, sadece ikinci yarıda atılan gollere göredir. Tam 2Y (1X2) oranı yoksa kıyas yapılmaz; motorun tek başına ölçümü [GENEL.md](GENEL.md) dosyasındadır.

## Zamanı doğrulanmış maç önü kayıtları

| Pazar | Ortak maç | İsabet: motor / piyasa | Log-loss: motor / piyasa | Brier: motor / piyasa |
|---|---:|---:|---:|---:|
| MS | 105 | 54.3% / 53.3% | 0.9675 / 0.9656 | 0.5769 / 0.5764 |
| 2.5 | 105 | 52.4% / 53.3% | 0.6864 / 0.6944 | 0.4935 / 0.5007 |
| İY | 96 | 37.5% / 37.5% | 1.0669 / 1.0748 | 0.6487 / 0.6539 |
| 2Y | 0 | — | — | — |
| İY/MS | 96 | 32.3% / 32.3% | 1.8351 / 1.8367 | 0.8001 / 0.8019 |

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
| MS | %30–40 | 19 | 37.9% | 47.4% |
| MS | %40–50 | 35 | 45.6% | 42.9% |
| MS | %50–60 | 27 | 55.1% | 59.3% |
| MS | %60–70 | 17 | 64.8% | 70.6% |
| MS | %70–80 | 7 | 73.8% | 71.4% |
| 2.5 | %50–60 | 84 | 54.1% | 50.0% |
| 2.5 | %60–70 | 16 | 64.7% | 56.2% |
| 2.5 | %70–80 | 3 | 72.3% | 66.7% |
| 2.5 | %80–90 | 2 | 80.5% | 100.0% |
| İY | %30–40 | 20 | 38.6% | 30.0% |
| İY | %40–50 | 70 | 43.2% | 38.6% |
| İY | %50–60 | 6 | 53.0% | 50.0% |
| İY/MS | %20–30 | 48 | 25.0% | 25.0% |
| İY/MS | %30–40 | 31 | 34.1% | 35.5% |
| İY/MS | %40–50 | 16 | 43.7% | 43.8% |
| İY/MS | %50–60 | 1 | 51.7% | 100.0% |
