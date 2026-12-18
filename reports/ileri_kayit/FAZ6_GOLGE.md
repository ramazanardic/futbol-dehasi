# Faz 6 fiyatsız maç motoru · canlı gölge kaydı

faz6-dcgbm-v1 · 5 maç kaydı · 3 maç doğrulanmış sonuçla eşleşti.

Deney motorudur: seçim, onay ya da olasılık düzeltmesi üretmez. Yalnız maç öncesinde dondurulan ilk kayıt ölçülür. Karşılaştırma, ilgili bütün motorların kaydı olan ortak maçlarda yapılır. Log-loss ve Brier'de küçük değer daha iyidir. Üretime alma kararı en az 300 ortak maçtan sonra ve yalnız insan onayıyla verilir.

## MS 1X2

| Kıyas kümesi | Maç | Motor | Log-loss | Brier |
|---|---:|---|---:|---:|
| dc + dc_gbm | 3 | dc | 0.9719 | 0.5815 |
| dc + dc_gbm | 3 | dc_gbm | 0.9502 | 0.5706 |
| dc + dc_gbm + pro + kapanis | 3 | dc | 0.9719 | 0.5815 |
| dc + dc_gbm + pro + kapanis | 3 | dc_gbm | 0.9502 | 0.5706 |
| dc + dc_gbm + pro + kapanis | 3 | pro | 0.9973 | 0.5910 |
| dc + dc_gbm + pro + kapanis | 3 | kapanis | 1.0161 | 0.6281 |

## 2,5 Üst

| Kıyas kümesi | Maç | Motor | Log-loss | Brier |
|---|---:|---|---:|---:|
| dc + dc_gbm | 3 | dc | 0.6921 | 0.5026 |
| dc + dc_gbm | 3 | dc_gbm | 0.7604 | 0.5682 |
| dc + dc_gbm + kapanis | 3 | dc | 0.6921 | 0.5026 |
| dc + dc_gbm + kapanis | 3 | dc_gbm | 0.7604 | 0.5682 |
| dc + dc_gbm + kapanis | 3 | kapanis | 0.7235 | 0.5345 |
