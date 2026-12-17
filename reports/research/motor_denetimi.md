# Motor denetimi: futbol-dehası nerede hata yapıyordu?

Üretim: `python scripts/motor_denetimi.py` → `motor_denetimi.json`.

## Yöntem

- **Örneklem:** 2019/20–2025/26 arasında Pinnacle kapanış fiyatı olan 48.502 maç.
- **Girdi:** Her maçta tam motor (`predict_match`), canlıdaki gibi kapanış 1X2 ve 2.5 alt/üst fiyatıyla çalıştırıldı. Gol beklentisi de bu fiyatlardan türetildi.
- **Ayar ve doğrulama:** Ayarlar 2023-07-01 öncesindeki maçlara bakılarak seçildi. Önce/sonra karşılaştırması 2023-07-01 sonrasındaki 18.381 maçta (skor matrisi denemesi bunların 9.190'ında) yapıldı.
- **Ölçü:** Log-loss, düşük olan daha iyi. Aralıklar %95 eşleştirilmiş bootstrap.

## Bulunan hatalar ve düzeltmeler

### 1. Motor, kendisine verilen Pinnacle 1X2'sini bozuyordu (asıl hata)

- **Ne oluyordu:** Füzyon doğru 1X2'yi üretiyordu. Ama son skor matrisi bu 1X2'ye yalnızca iki gol beklentisiyle uyduruluyordu, ve iki sayı üç olasılığı aynı anda tutturamaz. Beraberliği matrisin şekli belirliyordu.
- **Örnek:** Pinnacle beraberliğe %28,3 verirken motor %27,4 yazıyordu.
- **Düzeltme:** Skor matrisi, yinelemeli orantılı uydurma (IPF) ile füzyonun 1X2'sine ve 2.5 alt/üst hedefine tam oturtuluyor (`predictor._rake_matrix`). Bu, matrisin şeklini en az bozan ölçekleme.

| 2023+ maçlar | Önce | Sonra | Pinnacle (power devig) |
|---|---|---|---|
| 1X2 log-loss | 0,99654 | **0,99640** | 0,99638 |
| 1X2 RPS | 0,20220 | **0,20217** | 0,20217 |

Motorun 1X2'si artık kendisine verilen fiyatla aynı. Tüm örneklemde log-loss 0,99901; aynı maçlarda power devig 0,99900, oransal devig 0,99930.

### 2. İlk yarı beraberliği şişikti

- **Ne oluyordu:** İlk yarı skorlarına tam maçın düşük skor düzeltmesinin 0,75 katı (rho × 0,75 = −0,075) uygulanıyordu.
- **Veride ne var:** İlk yarı gol payı 0,446, motordaki 0,44 değeri doğru. Ama ilk yarı için uydurulan rho ≈ 0,007, yani düzeltmeye gerek yok.
- **Düzeltme:** İlk yarı bağımsız Poisson.

| 2023+ maçlar | Önce | Sonra | Gerçek |
|---|---|---|---|
| İlk yarı beraberlik | %42,6 | **%41,1** | %40,6 |
| İlk yarı beraberlik log-loss | 0,67036 | **0,66953** | Δ −0,00084 [−0,00125, −0,00043] |

### 3. Füzyonda modele fazla pay vardı

- **Ne oluyordu:** Keskin fiyat varken modelin payı %10'du.
- **Ölçüm:** Model-piyasa raporu (15.445 maç) en iyi model payını 0,00, aralığını [0,00, 0,03] buluyor. İlk 11 raporu da (10.267 maç) kesin ilk 11'in kapanış fiyatına bilgi eklemediğini gösteriyor.
- **Düzeltme:** `FusionConfig.market_weight` 0,90 → **0,97**, yani aralığın üst sınırı. Terminal varsayılanı da 97.

### 4. Skor matrisinin şekli

1X2 artık doğrudan fiyata ayarlandığı için Dixon-Coles düşük skor düzeltmesinin beraberliği üretmesine gerek kalmadı. 2023+ maçlarda 9 farklı ayar denendi:

| rho | BP payı | Skor log-loss farkı (eski −0,10 / 0,60'a göre) |
|---|---|---|
| −0,10 | 0,00 | +0,00181 [+0,00059, +0,00311] (kötü) |
| 0,00 | 0,00 | −0,00148 [−0,00225, −0,00056] |
| **0,00** | **0,30** | **−0,00130 [−0,00181, −0,00080]** |
| 0,00 | 0,60 | −0,00070 [−0,00112, −0,00030] |

Seçilen ayar rho = 0 ile iki değişkenli Poisson (BP) payı 0,30. KG ve alt/üst log-loss'ları bu seçeneklerde 0,0003'ten az farklı. CLI ve API köprüsü de varsayılanı bu değerden alıyor. Uydurulmuş bir Dixon-Coles modelinin kendi rho'su verildiğinde o kullanılmaya devam ediyor.

### 5. Toplam gol dağılımı uçlarda genişti

- **Ne oluyordu:** Poisson şekilli skor matrisi 0 gole ve 6+ gole fazla, 2-3 gole az olasılık veriyordu. Fiyattan türetilen bağımsız Poisson da aynı hatayı yapıyor, yani gerçek goller verilen gol beklentisine göre Poisson'dan daha dar dağılıyor.
- **Sonuç:** 4.5 üst ve 5.5 üst yaklaşık 1 puan yüksek, KG ve takımların gol atma olasılığı düşük çıkıyordu.
- **Düzeltme:** Matris, IPF'den hemen önce toplam gole göre Conway-Maxwell-Poisson tarzı bir ağırlıkla daraltılıyor (`predictor._tilt_total_goals`, `MatchForecastInput.goal_dispersion`). Ardından IPF 1X2'yi ve 2.5 alt/üst hedefini eskisi gibi tam tutturuyor, yani fiyatı verilen pazarlar değişmiyor. 2.5 alt/üst fiyatı yoksa matrisin kendi 2.5 üst olasılığı korunuyor.
- **Ayar:** 0, 0,05, 0,08, 0,10, 0,12, 0,15, 0,20, 0,25, 0,30 ve 0,40 denendi. 2023-07-01 öncesindeki 30.121 maçta en iyisi 0,08 (0,10 neredeyse aynı); varsayılan bu.

| 2023+ maçlar (18.381) | Önce (0) | Sonra (0,08) | Fark [%95 GA] |
|---|---|---|---|
| Toplam gol (0…6+) log-loss | 1,79834 | **1,79709** | −0,00125 [−0,00189, −0,00061] |
| KG log-loss | 0,68390 | **0,68378** | −0,00012 [−0,00018, −0,00005] |
| Ev sahibi gol atar log-loss | 0,51052 | **0,51028** | −0,00024 [−0,00039, −0,00010] |
| Deplasman gol atar log-loss | 0,58631 | **0,58613** | −0,00018 [−0,00029, −0,00008] |
| 4.5 üst log-loss | 0,39293 | 0,39259 | −0,00033 [−0,00078, +0,00011] |
| 3.5 üst log-loss | 0,58764 | 0,58759 | −0,00005 [−0,00030, +0,00023] |
| 1X2 ve 2.5 üst log-loss | 0,99640 / 0,67450 | 0,99640 / 0,67450 | değişmedi |

Kazanç küçük ama yönü her gol pazarında aynı; 3.5 ve 4.5 üstte tek başına anlamlı değil. Ortalama olasılıklar artık gerçeğe yakın:

| 2023+ maçlar | 3.5 üst | 4.5 üst | 5.5 üst | KG |
|---|---|---|---|---|
| Önce | %29,9 | %15,1 | %6,9 | %52,0 |
| Sonra | %29,1 | %14,0 | %6,0 | %52,2 |
| Gerçek | %29,4 | %14,1 | %5,9 | %53,6 |

Tüm örneklemde (48.502 maç) toplam gol dağılımı:

| Toplam gol | 0 | 1 | 2 | 3 | 4 | 5 | 6+ |
|---|---|---|---|---|---|---|---|
| Önce | 7,9 | 18,1 | 24,2 | 20,8 | 14,6 | 7,9 | 6,5 |
| Sonra | 7,5 | 17,9 | 24,8 | 21,6 | 14,9 | 7,7 | 5,7 |
| Gerçek | 7,4 | 18,0 | 24,6 | 22,0 | 14,7 | 8,0 | 5,5 |

KG hâlâ yaklaşık 1,4 puan düşük. Toplam gol dağılımı daraltmayla düzeliyor ama golün iki takım arasında nasıl bölündüğü ayrı bir konu; bu düzeltme ona dokunmuyor.

Yeniden üretmek için: `python scripts/motor_denetimi.py` (yeni ayar) ve `python scripts/motor_denetimi.py --goal-dispersion 0` (eski davranış).

## Kapanış fiyatı canlıdan iyi bir girdi (denetim Y19)

Yukarıdaki denetim motora Pinnacle **kapanış** fiyatını veriyor. Canlı tahmin ise maçtan saatler önce yapılıyor ve kapanışı hiç görmüyor. Bu yüzden `--fiyat erken` seçeneği eklendi. Bu seçenek motora Pinnacle'ın daha erken fiyatını (football-data `PS*` sütunları, genelde maçtan bir iki gün önce) veriyor. İki çalıştırma aynı maçlarda puanlanıyor (iki fiyatı da olan maçlar).

2023-07-28 ile 2026-01-14 arası 18.304 maç (`--since 2023-07-01`):

| Log-loss | Kapanışla | Erken fiyatla | Fark |
|---|---|---|---|
| 1X2 motor | 0,99675 | 0,99991 | +0,00316 |
| 1X2 verilen fiyat (oransal devig) | 0,99699 | 1,00027 | +0,00328 |
| 2.5 Üst | 0,67459 | 0,67707 | +0,00248 |
| KG Var | 0,68374 | 0,68483 | +0,00109 |
| İY beraberlik | 0,66930 | 0,66994 | +0,00064 |

Diğer gol pazarları da 0,0011 ile 0,0023 arasında kötüleşiyor (`motor_denetimi_erken.json`).

Ne anlama geliyor:

- Kalibrasyon sonuçları değişmiyor. Ortalama tahminler iki fiyatta da gerçeğe aynı uzaklıkta: 2.5 Üst %50,9 / %51,0 (gerçek %51,7), KG %52,2 / %52,3 (gerçek %53,6). Yukarıdaki düzeltmeler erken fiyatla da geçerli.
- Mutlak isabet ise kapanışla iyimser. Bu denetimin log-loss değerleri canlı başarının üst sınırı. Canlıda beklenen değer erken fiyatla ölçülen değere daha yakın.
- Motor, erken fiyatla da kendisine verilen fiyattan kötü değil (0,99991 / 1,00027).

Yeniden üretmek için: `python scripts/motor_denetimi.py --since 2023-07-01 --fiyat erken`.

## Dünkü 17 kupa maçı hakkında

Avrupa ve Konferans Ligi maçlarında KG tahmini 17 maçın yalnızca 5'inde tuttu. Arşivde ise KG tahmini yaklaşık 1 puan içinde ayarlı: %51,3 tahmine karşı gerçek %52,3. 17 maçlık kötü sonuç şans payıyla açıklanıyor.
