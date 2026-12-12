# Motor ve Nesine: aynı maç, aynı kayıt

Her pazar ve dönem için bir maç bir kez, ilk tam uygun satırla sayılır. Motor olasılıkları ve Nesine oranları aynı kayıt satırından alınır. Oranların marjı Power yöntemiyle arındırılır. İsabet en yüksek olasılıklı seçimin tutma oranıdır; log-loss ve Brier'da düşük değer daha iyi.

Zamanı doğrulanmış bölümde motorun kullandığı MS ve varsa 2.5 girdi fiyatı en fazla 2 saat, Nesine bülteni en fazla 5 dakika eski olabilir. Eski kayıtlarda girdi saati kanıtlanmadığı için ayrıca gösterilir. Kıyas motorun piyasa bilgisi kullandığını değiştirmez; bağımsız tahmin veya getiri kanıtı değildir.

2Y, sadece ikinci yarıda atılan gollere göredir. Tam 2Y (1X2) oranı yoksa kıyas yapılmaz; motorun tek başına ölçümü [GENEL.md](GENEL.md) dosyasındadır.

## Zamanı doğrulanmış maç önü kayıtları

| Pazar | Ortak maç | İsabet: motor / piyasa | Log-loss: motor / piyasa | Brier: motor / piyasa |
|---|---:|---:|---:|---:|
| MS | 69 | 53.6% / 52.2% | 0.9622 / 0.9582 | 0.5701 / 0.5675 |
| 2.5 | 70 | 50.0% / 51.4% | 0.6999 / 0.7106 | 0.5065 / 0.5160 |
| İY | 66 | 40.9% / 43.9% | 1.0393 / 1.0367 | 0.6301 / 0.6277 |
| 2Y | 0 | — | — | — |
| İY/MS | 66 | 33.3% / 33.3% | 1.8102 / 1.8010 | 0.7842 / 0.7798 |

## Ön inceleme: kaynak zamanı eksik eski kayıtlar

| Pazar | Ortak maç | İsabet: motor / piyasa | Log-loss: motor / piyasa | Brier: motor / piyasa |
|---|---:|---:|---:|---:|
| MS | 96 | 55.2% / 53.1% | 0.9737 / 0.9721 | 0.5791 / 0.5774 |
| 2.5 | 95 | 54.7% / 51.6% | 0.6799 / 0.6843 | 0.4876 / 0.4927 |
| İY | 90 | 44.4% / 44.4% | 1.0208 / 1.0121 | 0.6187 / 0.6137 |
| 2Y | 0 | — | — | — |
| İY/MS | 90 | 37.8% / 37.8% | 1.8162 / 1.8012 | 0.7766 / 0.7689 |

## Doğrulanmış kayıtlarda motor güveni

Küçük gruplarda oran oynaktır; bu tablo gelecekte aynı sonucu garanti etmez.

| Pazar | Güven bandı | Maç | Ortalama tahmin | Gerçek isabet |
|---|---|---:|---:|---:|
| MS | %30–40 | 12 | 37.8% | 33.3% |
| MS | %40–50 | 24 | 45.6% | 45.8% |
| MS | %50–60 | 17 | 54.8% | 58.8% |
| MS | %60–70 | 13 | 64.9% | 76.9% |
| MS | %70–80 | 3 | 73.2% | 66.7% |
| 2.5 | %50–60 | 58 | 54.6% | 50.0% |
| 2.5 | %60–70 | 10 | 64.9% | 40.0% |
| 2.5 | %70–80 | 2 | 70.6% | 100.0% |
| İY | %30–40 | 12 | 38.6% | 25.0% |
| İY | %40–50 | 50 | 43.3% | 42.0% |
| İY | %50–60 | 4 | 54.2% | 75.0% |
| İY/MS | %20–30 | 33 | 24.8% | 18.2% |
| İY/MS | %30–40 | 20 | 34.1% | 40.0% |
| İY/MS | %40–50 | 12 | 43.9% | 58.3% |
| İY/MS | %50–60 | 1 | 51.7% | 100.0% |
