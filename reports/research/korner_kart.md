# Az izlenen pazarlar: korner, kart ve alt ligler

İlk yarı pazarları ayrı bir çalışmada ele alınıyor; burada yok.

## Korner ve kart: piyasa bilgili model

Kod: `src/quantfoot/markets/korner_kart_piyasa.py`, ölçüm ve canlı komut: `scripts/korner_kart_olcum.py`,
model dosyaları: `data/calibration/korner_kart/`, sayılar: `korner_kart.json`.

Fikir: korner ve kart sayısı yalnız takımların geçmişine değil, maçın oranlarına da bağlı. Favori takım daha çok
korner kazanır; gol beklentisi yüksek maçta korner artar. Model, maç oranlarından çıkan olasılıkları (Pinnacle,
yoksa Bet365) takımların önceki maçlardaki üstel korner/kart ortalamaları ve ligin ortalamasıyla birleştirir.
Takım başına LightGBM Poisson regresyonu; korner negatif binom (aşırı yayılım ~1,40, toplam korner ~1,15),
kart Poisson. Test 2023-07+ (24.145 maç), her sezon başında o güne kadarki veriyle yeniden eğitildi.

Log-loss (düşük iyi). "Mevcut" = repodaki takım rating'i (`evaluate_corner_card_models.py`, α=0,03, aynı test).

| Çizgi | Lig oranı | Mevcut | Yeni |
| --- | --- | --- | --- |
| Korner 8,5 Üst | 0,6586 | 0,6553 | 0,6520 |
| Korner 9,5 Üst | 0,6914 | 0,6893 | 0,6852 |
| Korner 10,5 Üst | 0,6697 | 0,6670 | 0,6637 |
| Ev Korner 4,5 Üst | 0,6820 | 0,6587 | 0,6498 |
| Dep Korner 4,5 Üst | 0,6847 | 0,6598 | 0,6520 |
| Korner 1 (ev daha çok) | 0,6905 | 0,6538 | 0,6429 |
| Kart 3,5 Üst | 0,6668 | 0,6490 | 0,6427 |
| Kart 4,5 Üst | 0,6811 | 0,6609 | 0,6552 |
| Ev Kart 1,5 Üst | 0,6726 | 0,6567 | 0,6531 |

Yeni model her çizgide hem lig ortalamasından hem mevcut rating'den iyi. Kalibrasyon: kornerde beşte birlik
dilimlerde tahmin ile gerçekleşen 1–2 puan içinde. Kartta model 1–2 puan düşük tahmin ediyor (kart sayısı son
sezonlarda artıyor); lig kart ortalaması bu yüzden daha hızlı güncelleniyor, fark tamamen kapanmadı.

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
