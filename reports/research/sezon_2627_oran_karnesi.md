# 2026/27 maç sonu 1X2 oran karnesi

2026-07-31 – 2026-12-26 · 3486 maç · 22 lig. Son dönem 2026-11-01 tarihinde başlar.

Oran bantları Bet365 açılış fiyatıdır (alt sınır dahil). Piyasa kıyası marjı temizlenmiş ortalama açılıştır. Konsensüs bunu varsa Betfair Exchange açılışıyla eşit log ağırlığında birleştirir. Form adayı geçmiş maçların beklenenden sapmasını kullanır (60 günlük yarı ömür, 20 maçlık öncül). Aynı günün tüm tahminleri günün sonuçlarından önce üretilir.

## İlk dönem · 2158 maç

| Oran | Sonuç adayı | İsabet | Piyasa Brier | Konsensüs Brier | Form Brier | Form − piyasa %95 aralık |
|---|---:|---:|---:|---:|---:|---|
| 1–1.8 | 783 | 64.9% | 0.21806 | 0.21933 | 0.21903 | [-0.00103, +0.00304] |
| 1.8–2.5 | 1233 | 45.8% | 0.24715 | 0.24734 | 0.24700 | [-0.00135, +0.00121] |
| 2.5–3.5 | 1973 | 29.4% | 0.20727 | 0.20780 | 0.20806 | [-0.00008, +0.00174] |
| 3.5–5 | 1813 | 23.0% | 0.17610 | 0.17645 | 0.17640 | [-0.00050, +0.00099] |
| 5–inf | 672 | 12.9% | 0.11109 | 0.11117 | 0.11107 | [-0.00097, +0.00097] |

1,80–5,00 aralığında beklenen getirisi pozitif en iyi tek seçim/maç. Kapanış değeri, alınan açılış oranı × marjsız ortalama kapanış olasılığı − 1.

| Seçim yöntemi | Seçim | İsabet | Birim getiri | Getiri %95 aralığı (ondalık) | Kapanış değeri (n) |
|---|---:|---:|---:|---|---:|
| Piyasa | 20 | 35.0% | +24.0% | [-0.40914, +1.08104] | -4.5% (20) |
| Sezon formu | 216 | 31.9% | -13.8% | [-0.29743, +0.02152] | -4.8% (216) |

## Son dönem · 1328 maç

| Oran | Sonuç adayı | İsabet | Piyasa Brier | Konsensüs Brier | Form Brier | Form − piyasa %95 aralık |
|---|---:|---:|---:|---:|---:|---|
| 1–1.8 | 518 | 67.8% | 0.21164 | 0.21227 | 0.21325 | [-0.00038, +0.00313] |
| 1.8–2.5 | 733 | 43.1% | 0.24371 | 0.24343 | 0.24363 | [-0.00160, +0.00127] |
| 2.5–3.5 | 1023 | 30.8% | 0.21179 | 0.21214 | 0.21187 | [-0.00106, +0.00121] |
| 3.5–5 | 1246 | 23.2% | 0.17614 | 0.17668 | 0.17686 | [-0.00005, +0.00213] |
| 5–inf | 464 | 12.3% | 0.10586 | 0.10562 | 0.10562 | [-0.00102, +0.00041] |

1,80–5,00 aralığında beklenen getirisi pozitif en iyi tek seçim/maç. Kapanış değeri, alınan açılış oranı × marjsız ortalama kapanış olasılığı − 1.

| Seçim yöntemi | Seçim | İsabet | Birim getiri | Getiri %95 aralığı (ondalık) | Kapanış değeri (n) |
|---|---:|---:|---:|---|---:|
| Piyasa | 16 | 18.8% | -39.8% | [-1.00000, +0.38250] | +0.0% (16) |
| Sezon formu | 162 | 30.9% | -12.1% | [-0.43527, +0.16195] | -5.7% (162) |

## Bağımsız takım gücü deneyi · 1,80 ≤ oran < 5,00

Pi reytingi her ligde sezon başında sıfırdan başlar ve sadece önceki günlerin skorlarını kullanır. Karma tahmin, açılış piyasasına %10 Pi ağırlığı ekler (logaritmik havuz). Brier ve piyasa farkı aynı sonuç adaylarından hesaplanır. Getiri için maç başına en fazla bir seçim, beklenen getiri aralığı [4%, 50%). Kapanış yalnızca ölçümde kullanılır.

| Dönem | Model | Brier | Fark %95 aralık | Seçim | İsabet | Getiri | Kapanış değeri |
|---|---|---:|---|---:|---:|---:|---:|
| İlk | Piyasa | 0.205809 | — | 0 | — | — | — |
| İlk | Pi | 0.211668 | [+0.00340, +0.00878] | 1343 | 25.5% | -9.7% | -9.5% (1343) |
| İlk | Karma | 0.205962 | [-0.00010, +0.00044] | 10 | 20.0% | -9.2% | -3.4% (10) |
| Son | Piyasa | 0.204790 | — | 2 | 0.0% | -100.0% | -2.2% (2) |
| Son | Pi | 0.209479 | [+0.00348, +0.00648] | 859 | 23.6% | -16.3% | -9.7% (859) |
| Son | Karma | 0.204850 | [-0.00008, +0.00025] | 6 | 0.0% | -100.0% | -7.6% (6) |

## Sabit ağırlıklı modelin dönem dışı testi

Eğitim 2158 maç, test 1328 maç. Eğitimde log-loss en düşük olacak şekilde %5 adımlarla seçilen ağırlıklar: piyasa %80, form %20, Pi %0. Test döneminde bu ağırlıklar sabit kalır. Takım formu ve Pi reytingleri yalnız önceki günlerin sonuçlarıyla güncellenir.

| Model | Maç | MS isabeti | Brier (1X2) | Log-loss |
|---|---:|---:|---:|---:|
| Açılış piyasası | 1328 | 52.3% | 0.58248 | 0.97899 |
| Öğrenilmiş karışım | 1328 | 52.2% | 0.58254 | 0.97906 |

Brier düşük oldukça olasılıklar daha isabetlidir. Bant isabeti o banttaki tüm sonuçların gerçekleşme sıklığıdır. Kısa dönem haftalık aralıklar keşif amaçlıdır. Arşiv açılış fiyatlarının eşzamanlı alınabildiği ve işlemin gerçekleştiği doğrulanmamıştır.
