# Faz 6 fiyatsız maç motoru · canlı gölge kaydı

faz6-dcgbm-v1 · 49 maç kaydı · 5 maç doğrulanmış sonuçla eşleşti.

Deney motorudur: seçim, onay ya da olasılık düzeltmesi üretmez. Yalnız maç öncesinde dondurulan ilk kayıt ölçülür. Karşılaştırma, ilgili bütün motorların kaydı olan ortak maçlarda yapılır. Log-loss ve Brier'de küçük değer daha iyidir. Üretime alma kararı en az 300 ortak maçtan sonra ve yalnız insan onayıyla verilir.

## MS 1X2

| Kıyas kümesi | Maç | Motor | Log-loss | Brier |
|---|---:|---|---:|---:|
| dc + dc_gbm | 5 | dc | 0.8051 | 0.4635 |
| dc + dc_gbm | 5 | dc_gbm | 0.7665 | 0.4394 |
| dc + dc_gbm + pro + kapanis | 5 | dc | 0.8051 | 0.4635 |
| dc + dc_gbm + pro + kapanis | 5 | dc_gbm | 0.7665 | 0.4394 |
| dc + dc_gbm + pro + kapanis | 5 | pro | 0.8296 | 0.4710 |
| dc + dc_gbm + pro + kapanis | 5 | kapanis | 0.8320 | 0.4898 |

## 2,5 Üst

| Kıyas kümesi | Maç | Motor | Log-loss | Brier |
|---|---:|---|---:|---:|
| dc + dc_gbm | 5 | dc | 0.8017 | 0.5990 |
| dc + dc_gbm | 5 | dc_gbm | 0.8962 | 0.6857 |
| dc + dc_gbm + kapanis | 5 | dc | 0.8017 | 0.5990 |
| dc + dc_gbm + kapanis | 5 | dc_gbm | 0.8962 | 0.6857 |
| dc + dc_gbm + kapanis | 5 | kapanis | 0.8469 | 0.6389 |
