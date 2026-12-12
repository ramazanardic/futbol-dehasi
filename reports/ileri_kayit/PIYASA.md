# Motor ve Nesine: aynı maç, aynı kayıt

Her pazar ve dönem için bir maç bir kez, ilk tam uygun satırla sayılır. Motor olasılıkları ve Nesine oranları aynı kayıt satırından alınır. Oranların marjı Power yöntemiyle arındırılır. İsabet en yüksek olasılıklı seçimin tutma oranıdır; log-loss ve Brier'da düşük değer daha iyi.

Zamanı doğrulanmış bölümde motorun kullandığı MS ve varsa 2.5 girdi fiyatı en fazla 2 saat, Nesine bülteni en fazla 5 dakika eski olabilir. Eski kayıtlarda girdi saati kanıtlanmadığı için ayrıca gösterilir. Kıyas motorun piyasa bilgisi kullandığını değiştirmez; bağımsız tahmin veya getiri kanıtı değildir.

2Y, sadece ikinci yarıda atılan gollere göredir. Tam 2Y (1X2) oranı yoksa kıyas yapılmaz; motorun tek başına ölçümü [GENEL.md](GENEL.md) dosyasındadır.

## Zamanı doğrulanmış maç önü kayıtları

| Pazar | Ortak maç | İsabet: motor / piyasa | Log-loss: motor / piyasa | Brier: motor / piyasa |
|---|---:|---:|---:|---:|
| MS | 74 | 52.7% / 51.4% | 0.9745 / 0.9743 | 0.5803 / 0.5803 |
| 2.5 | 76 | 52.6% / 53.9% | 0.6853 / 0.6931 | 0.4929 / 0.5008 |
| İY | 71 | 38.0% / 40.8% | 1.0532 / 1.0548 | 0.6395 / 0.6399 |
| 2Y | 0 | — | — | — |
| İY/MS | 71 | 32.4% / 32.4% | 1.8243 / 1.8196 | 0.7919 / 0.7899 |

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
| MS | %30–40 | 12 | 37.8% | 33.3% |
| MS | %40–50 | 26 | 45.7% | 46.2% |
| MS | %50–60 | 19 | 55.3% | 57.9% |
| MS | %60–70 | 14 | 65.0% | 71.4% |
| MS | %70–80 | 3 | 73.2% | 66.7% |
| 2.5 | %50–60 | 61 | 54.5% | 50.8% |
| 2.5 | %60–70 | 12 | 65.3% | 50.0% |
| 2.5 | %70–80 | 2 | 70.6% | 100.0% |
| 2.5 | %80–90 | 1 | 80.7% | 100.0% |
| İY | %30–40 | 12 | 38.6% | 25.0% |
| İY | %40–50 | 55 | 43.5% | 38.2% |
| İY | %50–60 | 4 | 54.2% | 75.0% |
| İY/MS | %20–30 | 35 | 25.0% | 20.0% |
| İY/MS | %30–40 | 22 | 34.5% | 36.4% |
| İY/MS | %40–50 | 13 | 43.8% | 53.8% |
| İY/MS | %50–60 | 1 | 51.7% | 100.0% |
