# Fiyatsız maç gol beklentisi (2026-12-24)

81496 test maçı, 205 lig, 2024-07-01 … 2026-12-22. Model her altı aylık blokta yalnız önceki maçlardan öğrenilir. Sütunlar log-loss (küçük iyi): yalnız doğrusal Poisson, ağaç düzeltmeli model, güncel gol seviyesi ve KG düzeltmesi eklenmiş son model. Kazanç = ağaç − son (artı iyi); aralık haftalık yeniden örneklemeyle %95.

| Ligler | Pazar | Maç | Doğrusal | Ağaç | Son | Kazanç [%95] | İsabet ağaç → son |
|---|---|---:|---:|---:|---:|---|---|
| Fiyatı genelde olan ana ligler | MS | 30176 | 1.0203 | 1.0118 | 1.0118 | +0.00002 [-0.00008, +0.00012] | %50.0 → %50.0 |
| Fiyatı genelde olan ana ligler | 2.5 Alt/Üst | 30176 | 0.6805 | 0.6774 | 0.6770 | +0.00035 [+0.00002, +0.00068] | %56.9 → %57.0 |
| Fiyatı genelde olan ana ligler | KG | 30176 | 0.6859 | 0.6840 | 0.6835 | +0.00053 [+0.00022, +0.00089] | %55.4 → %55.3 |
| Öbür ligler | MS | 51320 | 1.0194 | 1.0174 | 1.0175 | -0.00002 [-0.00010, +0.00006] | %48.7 → %48.7 |
| Öbür ligler | 2.5 Alt/Üst | 51320 | 0.6697 | 0.6688 | 0.6685 | +0.00037 [+0.00002, +0.00071] | %58.5 → %58.5 |
| Öbür ligler | KG | 51320 | 0.6839 | 0.6839 | 0.6832 | +0.00073 [+0.00041, +0.00108] | %55.2 → %55.4 |

## Ortalama olasılık ile gerçekleşen

Sapma: modelin ortalama olasılığı − gerçekleşen oran (puan). Eksi = model az söylüyor.

| Dönem | Maç | 2.5 Üst gerçek | ağaç | son | KG Var gerçek | ağaç | son |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2024 ikinci yarı | 18489 | %47.3 | +0.3 | -0.1 | %49.7 | -0.1 | +0.4 |
| 2025 ilk yarı | 20189 | %47.0 | -0.6 | -0.9 | %49.6 | -1.0 | -0.5 |
| 2025 ikinci yarı | 16552 | %48.8 | -0.7 | +0.0 | %51.8 | -1.6 | -0.4 |
| 2026 ilk yarı | 16358 | %49.4 | -1.9 | -1.5 | %52.3 | -2.6 | -1.4 |
| 2026 ikinci yarı | 9908 | %54.0 | -2.3 | -0.9 | %55.1 | -2.2 | -0.4 |
| Toplam | 81496 | %48.8 | -0.9 | -0.7 | %51.3 | -1.4 | -0.5 |
