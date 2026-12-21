# 2026/27 maç sonu 1X2 oran karnesi

2026-07-31 – 2026-12-16 · 3286 maç · 22 lig. Son dönem 2026-11-01 tarihinde başlar.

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

## Son dönem · 1128 maç

| Oran | Sonuç adayı | İsabet | Piyasa Brier | Konsensüs Brier | Form Brier | Form − piyasa %95 aralık |
|---|---:|---:|---:|---:|---:|---|
| 1–1.8 | 447 | 67.3% | 0.21355 | 0.21482 | 0.21566 | [+0.00024, +0.00356] |
| 1.8–2.5 | 617 | 43.3% | 0.24433 | 0.24411 | 0.24449 | [-0.00150, +0.00191] |
| 2.5–3.5 | 872 | 30.7% | 0.21126 | 0.21174 | 0.21170 | [-0.00082, +0.00168] |
| 3.5–5 | 1054 | 23.0% | 0.17518 | 0.17588 | 0.17604 | [-0.00005, +0.00250] |
| 5–inf | 394 | 12.7% | 0.10870 | 0.10863 | 0.10853 | [-0.00106, +0.00058] |

1,80–5,00 aralığında beklenen getirisi pozitif en iyi tek seçim/maç. Kapanış değeri, alınan açılış oranı × marjsız ortalama kapanış olasılığı − 1.

| Seçim yöntemi | Seçim | İsabet | Birim getiri | Getiri %95 aralığı (ondalık) | Kapanış değeri (n) |
|---|---:|---:|---:|---|---:|
| Piyasa | 16 | 18.8% | -39.8% | [-1.00000, +0.38250] | +0.0% (16) |
| Sezon formu | 139 | 29.5% | -16.2% | [-0.47886, +0.16609] | -6.1% (139) |

## Bağımsız takım gücü deneyi · 1,80 ≤ oran < 5,00

Pi reytingi her ligde sezon başında sıfırdan başlar ve sadece önceki günlerin skorlarını kullanır. Karma tahmin, açılış piyasasına %10 Pi ağırlığı ekler (logaritmik havuz). Brier ve piyasa farkı aynı sonuç adaylarından hesaplanır. Getiri için maç başına en fazla bir seçim, beklenen getiri aralığı [4%, 50%). Kapanış yalnızca ölçümde kullanılır.

| Dönem | Model | Brier | Fark %95 aralık | Seçim | İsabet | Getiri | Kapanış değeri |
|---|---|---:|---|---:|---:|---:|---:|
| İlk | Piyasa | 0.205809 | — | 0 | — | — | — |
| İlk | Pi | 0.211668 | [+0.00340, +0.00878] | 1343 | 25.5% | -9.7% | -9.5% (1343) |
| İlk | Karma | 0.205962 | [-0.00010, +0.00044] | 10 | 20.0% | -9.2% | -3.4% (10) |
| Son | Piyasa | 0.204332 | — | 2 | 0.0% | -100.0% | -2.2% (2) |
| Son | Pi | 0.208820 | [+0.00301, +0.00634] | 730 | 24.4% | -13.5% | -9.8% (730) |
| Son | Karma | 0.204356 | [-0.00014, +0.00023] | 6 | 0.0% | -100.0% | -7.6% (6) |

## Sabit ağırlıklı modelin dönem dışı testi

Eğitim 2158 maç, test 1128 maç. Eğitimde log-loss en düşük olacak şekilde %5 adımlarla seçilen ağırlıklar: piyasa %80, form %20, Pi %0. Test döneminde bu ağırlıklar sabit kalır. Takım formu ve Pi reytingleri yalnız önceki günlerin sonuçlarıyla güncellenir.

| Model | Maç | MS isabeti | Brier (1X2) | Log-loss |
|---|---:|---:|---:|---:|
| Açılış piyasası | 1128 | 52.3% | 0.58324 | 0.98022 |
| Öğrenilmiş karışım | 1128 | 52.3% | 0.58344 | 0.98051 |

Brier düşük oldukça olasılıklar daha isabetlidir. Bant isabeti o banttaki tüm sonuçların gerçekleşme sıklığıdır. Kısa dönem haftalık aralıklar keşif amaçlıdır. Arşiv açılış fiyatlarının eşzamanlı alınabildiği ve işlemin gerçekleştiği doğrulanmamıştır.
