# 14 Aralık 2026 sonuç denetimi

11–13 Aralık kayıtlarında ilk incelemede 586 satırın 394'ünde sonuç vardı.
Aynı saat ve aynı takım çiftine ait dokuz mükerrer tahmin tekilleştirildi.
167 LiveScore sonucu ve iki bağlantıyla kontrol edilen 12 sonuç eklendi.
Ham tahminler değiştirilmedi. Kapsama oranı tahmin isabetini ölçmez.

| Gün (TSİ) | Tekil maç | Doğrulanan | Açık |
|---|---:|---:|---:|
| 11 Aralık | 58 | 58 | 0 |
| 12 Aralık | 301 | 298 | 3 |
| 13 Aralık | 218 | 217 | 1 |
| Toplam | 577 | 573 | 4 |

## Açık maçlar

LiveScore günlük kayıtlarında Stranraer – Forfar, Zamora – Barakaldo ve
Jablonec – Bohemians ertelenmiş göründü. FC Osaka – Sagamihara için
tahmin saati 06.00 UTC, kaynak saati 06.30 UTC. Bu dört maça skor atanmadı.
Yeni tarihte oynanan bir maç eski tahminle otomatik eşleştirilmemeli.

Günlük kaynaklar [11 Aralık](https://prod-public-api.livescore.com/v1/api/app/date/soccer/20261211/3?MD=1),
[12 Aralık](https://prod-public-api.livescore.com/v1/api/app/date/soccer/20261212/3?MD=1)
ve [13 Aralık](https://prod-public-api.livescore.com/v1/api/app/date/soccer/20261213/3?MD=1).
Sonuç satırları sağlayıcı olay kimliğini veya elle doğrulamanın bağlantılarını taşır.
[Haftalık karne](../reports/ileri_kayit/haftalik/2026-H50.md) ilk tahminleri değerlendirir.

## Araştırma dalları

| Dal | Bulgular ve karar |
|---|---|
| research/advanced-ml (#213) | 17.447 maç ve 430 seçenek. Üretimdeki lojistik modele üstünlük gösterilmedi. CatBoost aynı maçlarla yeniden karşılaştırılmalı. |
| research/form-model-shadow (#214) | 15.044 doğrulama ve 2.966 test maçı. Amaç fonksiyonunda yaklaşık %0,59 iyileşme görüldü. İleriye dönük test bekleniyor. |
| research/timesfm-shadow (#210) | 174 grubun 17'si iki karşılaştırmayı da geçti. Pilot olarak kalsın. |
| research/light-meta-archive | Sabit politika arşivi korundu. scripts/README.md çakışması nedeniyle birleştirilmedi. |

Dokuz yardımcı betiğin bağımsız kullanım amacı var. Otomatik akıştan
çağrılmamaları silme gerekçesi sayılmadı. data/matches.csv yaklaşık
51,8 MiB ile 50 MiB uyarı eşiğini aştı. 90 MiB sınırından önce sezonlara
ayırma denenmeli ve okuyucuların aynı satırları ürettiği kontrol edilmeli.
