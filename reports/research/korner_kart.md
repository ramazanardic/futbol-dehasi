# Az izlenen pazarlar: korner, kart ve alt ligler

İlk yarı pazarları ayrı bir çalışmada ele alınıyor; burada yok.

## Korner ve kart: piyasa bilgili model

Kod: `src/quantfoot/markets/korner_kart_piyasa.py`, ölçüm ve canlı komut: `scripts/korner_kart_olcum.py`,
model dosyaları: `data/calibration/korner_kart/`, sayılar: `korner_kart.json`.

Fikir: korner ve kart sayısı yalnız takımların geçmişine değil, maçın oranlarına da bağlı. Favori takım daha çok
korner kazanır; gol beklentisi yüksek maçta korner artar. Model, maç oranlarından çıkan olasılıkları (Pinnacle,
yoksa Bet365) ve maç dengesini (`abs_sup`, `closeness`) takımların önceki maçlardaki üstel korner, kart, şut,
isabetli şut ve faul ortalamalarıyla, iç/dış saha ayrık üstel korner/kart ortalamalarıyla ve lig ortalamalarıyla
birleştirir (30 özellik). Takım başına LightGBM Poisson regresyonu; korner negatif binom (aşırı yayılım ~1,40,
toplam korner ~1,14), kart Poisson. Test 2023-07+ (24.805 maç), her sezon başında o güne kadarki veriyle yeniden eğitildi.

Log-loss (düşük iyi). Lig oranları ve yeni liglerin taban oranı yalnız eğitim verisinden hesaplandı.

| Çizgi | Lig oranı | Model |
| --- | --- | --- |
| Korner 8.5 Üst | 0,65869 | 0,65201 |
| Korner 9.5 Üst | 0,69144 | 0,68511 |
| Korner 10.5 Üst | 0,67014 | 0,66383 |
| Ev Korner 4.5 Üst | 0,68205 | 0,64989 |
| Dep Korner 4.5 Üst | 0,68483 | 0,65206 |
| Korner 1 | 0,69059 | 0,64262 |
| Kart 3.5 Üst | 0,66661 | 0,64265 |
| Kart 4.5 Üst | 0,68131 | 0,65521 |
| Ev Kart 1.5 Üst | 0,67216 | 0,65236 |

Model bu geçmiş testte dokuz çizginin tamamında lig ortalamasını geçti. Bu, canlı doğruluğun arttığı anlamına gelmez.

Sınır: arşivde korner ve kart oranı yok. Bu yüzden piyasaya karşı kâr ölçülemedi; çıktılar kurallara göre
"Model tahmini" olarak gösterilmeli. Bahis için bültendeki oranın adil orandan belirgin yüksek olması gerekir.

## Alt ligler: Pinnacle daha mı zayıf?

Kod: `scripts/alt_lig_olcum.py`, sayılar: `alt_lig.json`. Eğitim 2019-22, test 2023+.

| Kademe | Pinnacle marjı | Birleşim − Pinnacle (log-loss) | %2+ değer seçimi | Getiri | CLV |
| --- | --- | --- | --- | --- | --- |
| Üst (5 büyük lig) | %3,4 | -0,00004 ±0,0010 | 1.189 | -%2,8 ±9,5 | +%2,8 ±0,6 |
| Orta | %4,0 | +0,0015 ±0,0012 | 739 | -%3,4 ±12,9 | +%2,1 ±0,8 |
| Alt (2.–4. kademe) | %4,1 | +0,0010 ±0,0012 | 852 | +%7,0 ±10,2 | +%2,2 ±0,5 |

Birleşim: Pinnacle erken fiyatı + Bet365 sapması + Elo farkı (lojistik). Pinnacle'ın marjı alt liglerde daha
yüksek, ama ücretsiz sinyallerle kurulan birleşim hiçbir kademede Pinnacle'ı geçmedi. Alt liglerde değer
seçimlerinin getirisi pozitif görünüyor ama aralık sıfırı içeriyor; CLV diğer kademelerden farklı değil. Yani bu
veriyle alt ligler kendiliğinden daha kârlı değil. Ayrı bir alt lig modeli eklenmedi.
