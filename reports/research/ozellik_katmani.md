# Faz 5 özellik katmanı (2026-12-16)

83992 maç, 140 özellik (134 tanesi T-60 uyumlu), üretim 435 sn.

Kapsama: maçların yüzde kaçında değer var (bir takımın ilk maçlarında form boş kalır; gol dakikası yalnız eşleşen liglerde; kadro/hakem/hava yalnız canlı tahminde).

| Katman | Özellik | Ort. kapsama | En düşük kapsama |
|---|---:|---:|---:|
| guc | 12 | 99.5% | 98.6% (`gc_hucum_dep`) |
| form | 73 | 81.9% | 58.6% (`fm_cf_10_dep`) |
| yari | 16 | 67.9% | 40.6% (`yr_erken_gf_ev`) |
| lig | 21 | 98.4% | 94.1% (`lg_dinlenme_fark`) |
| kadro_hakem_hava | 6 | 0.0% | 0.0% (`kh_eksik_kilit_ev`) |
| piyasa | 12 | 83.8% | 53.0% (`pz_hareket_ust25`) |

Seçili özelliklerin kapsaması:

| Özellik | Kapsama |
|---|---:|
| `gc_elo_fark` | 100.0% |
| `gc_glicko_belirsizlik` | 100.0% |
| `gc_hucum_ev` | 98.6% |
| `fm_xgf_10_ev` | 66.0% |
| `fm_cf_10_ev` | 58.6% |
| `fm_guclu_rakip_ga_dep` | 94.2% |
| `yr_h2_gf_ev` | 95.2% |
| `yr_erken_gf_ev` | 40.6% |
| `lg_sira_oran_ev` | 98.9% |
| `lg_hedefsiz_ev` | 98.9% |
| `lg_mac_7g_ev` | 99.7% |
| `lg_dinlenme_ev` | 96.7% |
| `pz_ac_1` | 99.7% |
| `pz_ac_ust25` | 62.4% |
| `pz_kp_1` | 84.6% |
