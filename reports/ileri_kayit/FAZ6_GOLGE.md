# Faz 6 fiyatsız maç motoru · canlı gölge kaydı

faz6-dcgbm-v1 · 5 maç kaydı · 1 maç doğrulanmış sonuçla eşleşti.

Deney motorudur: seçim, onay ya da olasılık düzeltmesi üretmez. Yalnız maç öncesinde dondurulan ilk kayıt ölçülür. Karşılaştırma, ilgili bütün motorların kaydı olan ortak maçlarda yapılır. Log-loss ve Brier'de küçük değer daha iyidir. Üretime alma kararı en az 300 ortak maçtan sonra ve yalnız insan onayıyla verilir.

## MS 1X2

| Kıyas kümesi | Maç | Motor | Log-loss | Brier |
|---|---:|---|---:|---:|
| dc + dc_gbm | 1 | dc | 1.4271 | 0.9031 |
| dc + dc_gbm | 1 | dc_gbm | 1.3775 | 0.8947 |
| dc + dc_gbm + pro + kapanis | 1 | dc | 1.4271 | 0.9031 |
| dc + dc_gbm + pro + kapanis | 1 | dc_gbm | 1.3775 | 0.8947 |
| dc + dc_gbm + pro + kapanis | 1 | pro | 1.4193 | 0.8740 |
| dc + dc_gbm + pro + kapanis | 1 | kapanis | 1.6800 | 1.1449 |

## 2,5 Üst

| Kıyas kümesi | Maç | Motor | Log-loss | Brier |
|---|---:|---|---:|---:|
| dc + dc_gbm | 1 | dc | 0.8965 | 0.7009 |
| dc + dc_gbm | 1 | dc_gbm | 0.9940 | 0.7935 |
| dc + dc_gbm + kapanis | 1 | dc | 0.8965 | 0.7009 |
| dc + dc_gbm + kapanis | 1 | dc_gbm | 0.9940 | 0.7935 |
| dc + dc_gbm + kapanis | 1 | kapanis | 1.0145 | 0.8126 |
