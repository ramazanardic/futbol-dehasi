# Motor ve Nesine: aynı maç, aynı kayıt

Her pazar ve dönem için bir maç bir kez, ilk tam uygun satırla sayılır. Motor olasılıkları ve Nesine oranları aynı kayıt satırından alınır. Oranların marjı Power yöntemiyle arındırılır. İsabet en yüksek olasılıklı seçimin tutma oranıdır; log-loss ve Brier'da düşük değer daha iyi.

Zamanı doğrulanmış bölümde motorun kullandığı MS ve varsa 2.5 girdi fiyatı en fazla 2 saat, Nesine bülteni en fazla 5 dakika eski olabilir. Eski kayıtlarda girdi saati kanıtlanmadığı için ayrıca gösterilir. Kıyas motorun piyasa bilgisi kullandığını değiştirmez; bağımsız tahmin veya getiri kanıtı değildir.

2Y, sadece ikinci yarıda atılan gollere göredir. Tam 2Y (1X2) oranı yoksa kıyas yapılmaz; motorun tek başına ölçümü [GENEL.md](GENEL.md) dosyasındadır.

## Zamanı doğrulanmış maç önü kayıtları

| Pazar | Ortak maç | İsabet: motor / piyasa | Log-loss: motor / piyasa | Brier: motor / piyasa |
|---|---:|---:|---:|---:|
| MS | 77 | 54.5% / 53.2% | 0.9605 / 0.9576 | 0.5706 / 0.5689 |
| 2.5 | 78 | 52.6% / 53.8% | 0.6860 / 0.6937 | 0.4935 / 0.5013 |
| İY | 73 | 38.4% / 41.1% | 1.0491 / 1.0494 | 0.6370 / 0.6366 |
| 2Y | 0 | — | — | — |
| İY/MS | 73 | 32.9% / 32.9% | 1.8168 / 1.8108 | 0.7895 / 0.7869 |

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
| MS | %30–40 | 13 | 37.8% | 38.5% |
| MS | %40–50 | 26 | 45.7% | 46.2% |
| MS | %50–60 | 20 | 55.3% | 60.0% |
| MS | %60–70 | 14 | 65.0% | 71.4% |
| MS | %70–80 | 4 | 74.4% | 75.0% |
| 2.5 | %50–60 | 63 | 54.4% | 50.8% |
| 2.5 | %60–70 | 12 | 65.3% | 50.0% |
| 2.5 | %70–80 | 2 | 70.6% | 100.0% |
| 2.5 | %80–90 | 1 | 80.7% | 100.0% |
| İY | %30–40 | 12 | 38.6% | 25.0% |
| İY | %40–50 | 57 | 43.4% | 38.6% |
| İY | %50–60 | 4 | 54.2% | 75.0% |
| İY/MS | %20–30 | 36 | 24.9% | 19.4% |
| İY/MS | %30–40 | 23 | 34.4% | 39.1% |
| İY/MS | %40–50 | 13 | 43.8% | 53.8% |
| İY/MS | %50–60 | 1 | 51.7% | 100.0% |
