# Motor ve Nesine: aynı maç, aynı kayıt

Her pazar ve dönem için bir maç bir kez, ilk tam uygun satırla sayılır. Motor olasılıkları ve Nesine oranları aynı kayıt satırından alınır. Oranların marjı Power yöntemiyle arındırılır. İsabet en yüksek olasılıklı seçimin tutma oranıdır; log-loss ve Brier'da düşük değer daha iyi.

Zamanı doğrulanmış bölümde motorun kullandığı MS ve varsa 2.5 girdi fiyatı en fazla 2 saat, Nesine bülteni en fazla 5 dakika eski olabilir. Eski kayıtlarda girdi saati kanıtlanmadığı için ayrıca gösterilir. Kıyas motorun piyasa bilgisi kullandığını değiştirmez; bağımsız tahmin veya getiri kanıtı değildir.

2Y, sadece ikinci yarıda atılan gollere göredir. Tam 2Y (1X2) oranı yoksa kıyas yapılmaz; motorun tek başına ölçümü [GENEL.md](GENEL.md) dosyasındadır.

## Zamanı doğrulanmış maç önü kayıtları

| Pazar | Ortak maç | İsabet: motor / piyasa | Log-loss: motor / piyasa | Brier: motor / piyasa |
|---|---:|---:|---:|---:|
| MS | 116 | 51.7% / 50.9% | 0.9830 / 0.9849 | 0.5881 / 0.5892 |
| 2.5 | 116 | 54.3% / 55.2% | 0.6787 / 0.6838 | 0.4861 / 0.4907 |
| İY | 107 | 36.4% / 36.4% | 1.0813 / 1.0933 | 0.6565 / 0.6635 |
| 2Y | 0 | — | — | — |
| İY/MS | 107 | 29.9% / 29.9% | 1.8625 / 1.8710 | 0.8098 / 0.8135 |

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
| MS | %30–40 | 21 | 37.9% | 42.9% |
| MS | %40–50 | 40 | 45.5% | 37.5% |
| MS | %50–60 | 30 | 55.3% | 63.3% |
| MS | %60–70 | 17 | 64.8% | 70.6% |
| MS | %70–80 | 8 | 74.3% | 62.5% |
| 2.5 | %50–60 | 92 | 54.2% | 51.1% |
| 2.5 | %60–70 | 19 | 64.8% | 63.2% |
| 2.5 | %70–80 | 3 | 72.3% | 66.7% |
| 2.5 | %80–90 | 2 | 80.5% | 100.0% |
| İY | %30–40 | 22 | 38.6% | 31.8% |
| İY | %40–50 | 78 | 43.1% | 37.2% |
| İY | %50–60 | 7 | 53.8% | 42.9% |
| İY/MS | %20–30 | 55 | 25.0% | 21.8% |
| İY/MS | %30–40 | 34 | 34.2% | 35.3% |
| İY/MS | %40–50 | 16 | 43.7% | 43.8% |
| İY/MS | %50–60 | 2 | 52.8% | 50.0% |
