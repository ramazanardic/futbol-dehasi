# Lig bazlı kalibrasyon deneyi (2026-12-16)

Test: 2022-01-01 sonrası 48430 maç, aylık yeniden kestirim, 730 gün pencere.

| Kol | Log-loss | Fark (ham) | Brier | RPS |
|---|---:|---:|---:|---:|
| ham | 0.997788 | +0.000000 | 0.596423 | 0.202602 |
| genel | 0.997747 | -0.000041 | 0.596430 | 0.202605 |
| lig | 0.997867 | +0.000079 | 0.596492 | 0.202616 |
| lig_kucultulmus | 0.997640 | -0.000148 | 0.596359 | 0.202573 |

Küçültülmüş lig düzeltmesi 38 ligin 16 tanesinde hamdan iyi (≥300 test maçı).
