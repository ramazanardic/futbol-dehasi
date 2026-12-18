# Faz 6 fiyatsız maç motoru · canlı gölge kaydı

faz6-dcgbm-v1 · 5 maç kaydı · 2 maç doğrulanmış sonuçla eşleşti.

Deney motorudur: seçim, onay ya da olasılık düzeltmesi üretmez. Yalnız maç öncesinde dondurulan ilk kayıt ölçülür. Karşılaştırma, ilgili bütün motorların kaydı olan ortak maçlarda yapılır. Log-loss ve Brier'de küçük değer daha iyidir. Üretime alma kararı en az 300 ortak maçtan sonra ve yalnız insan onayıyla verilir.

## MS 1X2

| Kıyas kümesi | Maç | Motor | Log-loss | Brier |
|---|---:|---|---:|---:|
| dc + dc_gbm | 2 | dc | 1.1756 | 0.7323 |
| dc + dc_gbm | 2 | dc_gbm | 1.1329 | 0.7083 |
| dc + dc_gbm + pro + kapanis | 2 | dc | 1.1756 | 0.7323 |
| dc + dc_gbm + pro + kapanis | 2 | dc_gbm | 1.1329 | 0.7083 |
| dc + dc_gbm + pro + kapanis | 2 | pro | 1.1371 | 0.6896 |
| dc + dc_gbm + pro + kapanis | 2 | kapanis | 1.2273 | 0.7914 |

## 2,5 Üst

| Kıyas kümesi | Maç | Motor | Log-loss | Brier |
|---|---:|---|---:|---:|
| dc + dc_gbm | 2 | dc | 0.6358 | 0.4483 |
| dc + dc_gbm | 2 | dc_gbm | 0.6882 | 0.4978 |
| dc + dc_gbm + kapanis | 2 | dc | 0.6358 | 0.4483 |
| dc + dc_gbm + kapanis | 2 | dc_gbm | 0.6882 | 0.4978 |
| dc + dc_gbm + kapanis | 2 | kapanis | 0.6697 | 0.4832 |
