# Motor ve Nesine: aynı maç, aynı kayıt

Her pazar ve dönem için bir maç bir kez, ilk tam uygun satırla sayılır. Motor olasılıkları ve Nesine oranları aynı kayıt satırından alınır. Oranların marjı Power yöntemiyle arındırılır. İsabet en yüksek olasılıklı seçimin tutma oranıdır; log-loss ve Brier'da düşük değer daha iyi.

Zamanı doğrulanmış bölümde motorun kullandığı MS ve varsa 2.5 girdi fiyatı en fazla 2 saat, Nesine bülteni en fazla 5 dakika eski olabilir. Eski kayıtlarda girdi saati kanıtlanmadığı için ayrıca gösterilir. Kıyas motorun piyasa bilgisi kullandığını değiştirmez; bağımsız tahmin veya getiri kanıtı değildir.

2Y, sadece ikinci yarıda atılan gollere göredir. Tam 2Y (1X2) oranı yoksa kıyas yapılmaz; motorun tek başına ölçümü [GENEL.md](GENEL.md) dosyasındadır.

## Zamanı doğrulanmış maç önü kayıtları

| Pazar | Ortak maç | İsabet: motor / piyasa | Log-loss: motor / piyasa | Brier: motor / piyasa |
|---|---:|---:|---:|---:|
| MS | 65 | 52.3% / 50.8% | 0.9691 / 0.9666 | 0.5753 / 0.5737 |
| 2.5 | 65 | 52.3% / 53.8% | 0.6959 / 0.7051 | 0.5025 / 0.5107 |
| İY | 62 | 40.3% / 43.5% | 1.0423 / 1.0401 | 0.6319 / 0.6297 |
| 2Y | 0 | — | — | — |
| İY/MS | 62 | 32.3% / 32.3% | 1.8128 / 1.8036 | 0.7863 / 0.7826 |

## Ön inceleme: kaynak zamanı eksik eski kayıtlar

| Pazar | Ortak maç | İsabet: motor / piyasa | Log-loss: motor / piyasa | Brier: motor / piyasa |
|---|---:|---:|---:|---:|
| MS | 92 | 54.3% / 52.2% | 0.9785 / 0.9787 | 0.5828 / 0.5823 |
| 2.5 | 90 | 55.6% / 53.3% | 0.6774 / 0.6803 | 0.4851 / 0.4886 |
| İY | 86 | 44.2% / 44.2% | 1.0221 / 1.0136 | 0.6196 / 0.6146 |
| 2Y | 0 | — | — | — |
| İY/MS | 86 | 37.2% / 37.2% | 1.8185 / 1.8033 | 0.7778 / 0.7705 |

## Doğrulanmış kayıtlarda motor güveni

Küçük gruplarda oran oynaktır; bu tablo gelecekte aynı sonucu garanti etmez.

| Pazar | Güven bandı | Maç | Ortalama tahmin | Gerçek isabet |
|---|---|---:|---:|---:|
| MS | %30–40 | 11 | 37.9% | 27.3% |
| MS | %40–50 | 22 | 45.6% | 45.5% |
| MS | %50–60 | 17 | 54.8% | 58.8% |
| MS | %60–70 | 12 | 64.8% | 75.0% |
| MS | %70–80 | 3 | 73.2% | 66.7% |
| 2.5 | %50–60 | 55 | 54.7% | 52.7% |
| 2.5 | %60–70 | 9 | 64.8% | 44.4% |
| 2.5 | %70–80 | 1 | 70.8% | 100.0% |
| İY | %30–40 | 11 | 38.5% | 18.2% |
| İY | %40–50 | 47 | 43.3% | 42.6% |
| İY | %50–60 | 4 | 54.2% | 75.0% |
| İY/MS | %20–30 | 30 | 24.8% | 16.7% |
| İY/MS | %30–40 | 20 | 34.1% | 40.0% |
| İY/MS | %40–50 | 11 | 44.0% | 54.5% |
| İY/MS | %50–60 | 1 | 51.7% | 100.0% |
