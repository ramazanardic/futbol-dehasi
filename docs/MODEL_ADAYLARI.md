# Model adayları (Faz 7, 29 Kas 2026)

Amaç: literatürde ve pratikte işe yaradığı iddia edilen model iyileştirmelerini incelemek; **yalnız** sabit holdout walk-forward'da 95 % CI log-loss kazancı < 0 **ve** Brier ile (varsa) banko dilimi kötüleşmeyen adayları üretime almak. Ölçülmeyen aday üretime girmez.

Bu kural `scripts/kabul_kapisi.py` ve `src/quantfoot/evaluation/kabul_kapisi.py` içinde kodludur. Yalnız özet istatistik varsa güven aralığı kurulamaz; terfi yoktur.

## Daha önce ölçülmüş (üretime alınmayan)

| Aday | Kanıt | Karar |
|---|---|---|
| GFI / form katmanı | Mevcut repo ölçümü: kalibre P'ye anlamlı katkı yok; varsayılan kapalı | Kapalı bırakıldı |
| Araştırma notu (`--not-yaz`) P'ye karışması | Notlar veto / uyarıdır; P değişmez (kasıtlı) | P'ye karıştırılmaz |
| Web araştırması / API-Football kadro | Faz 4: yalnız veto / uyarı; bütçe 60 istek/gün | P'ye karıştırılmaz |

## Literatür taraması — bu turda kodlanmayanlar

| Aday | İddia | Neden şimdi yok |
|---|---|---|
| Dixon–Coles (zaman ağırlıklı Poisson, düşük skor düzeltmesi) | Klasik, birçok açık uygulamada 1X2 log-loss'u hafifçe düşürür | Mevcut hat zaten keskin fiyat + kalibrasyon üzerine kurulu; kısa WF bu turda koşulmadı. Fiyatı olmayan pazarlarda aday olabilir; banko diliminde keskin fiyattan sapma riski var |
| Bivariate Poisson / copula bağımlılığı | Ev-dep golleri bağımsız değil | Aynı gerekçe; ek parametre, banko diliminde kanıt yok |
| Club Elo / piyasa-dışı Elo karışımı | Bazı bloglar 1X2'de küçük kazanç yazar | Club Elo sık 502; mevcut kodda zaten yedek. Karışım oranı WF'siz P'ye girmez |
| Oyuncu düzeyi (sakatlık, ilk 11, xG zinciri) | Marjinal P kayması iddiası | Serbest, tarihli, yeniden üretilebilir oyuncu-maç verisi yok (FBref/Understat yasak; API-Football arşiv bütçesi yetersiz). Kadro kontrolü zaten not/veto |
| Sıralı / harmanlanmış piyasalar (Heckman, implied-prob shrinkage) | Kalibrasyonu sıkılaştırabilir | Mevcut kalibrasyon + market reliability ayrı duruyor; dokunulmadı (`pazar_guvenilirlik` bu fazın dışı) |
| Sinir ağı / gradient boosting ham özellik | Bazı yarışmalarda log-loss düşer | Sızıntısız kısa WF + banko dilimi şart; bu turda eğitilmedi. Overfit riski yüksek |
| Asya alt ligleri (HK / IDN / KOR / TPE / J2) modele | Kapsam artar | Temiz tarihli otomatik kaynak yoktu (Faz 6). Toplanırsa **yalnız son 2 sezon**, modele ancak walk-forward sonrası |


## 29 Kas 2026 — kabul kapısı ve yarı KG walk-forward

| Aday | Kanıt | Karar |
|---|---|---|
| GFI öncül karışımları (`p_lig`, `p_form`, `p_lig_gol`, `p_lig_w08`) | Mevcut `gfi_etki_2026-11-28.json` özeti, kapıya verildi. Dördünde de banko dilimi (P≥0,70) log-loss kötüleşiyor | **Ret** (üretime alınmadı; bayrak kapalı kaldı) |
| 2Y KG / iki yarıda KG: yarı-Poisson ve EB karışımı, gün-bazlı sızıntısız WF | `reports/research/yari_kg_walkforward_2026-11-29.md`. Holdout 2026, n=9.376. En yakın aday (iki yarıda KG, EB): log-loss farkı −0,000794, GA [−0,001739, +0,000221] (sıfırı kesiyor). 2Y KG Poisson ligden biraz kötü; EB'nin farkı −0,000214 ve GA sıfırı kesiyor | **Ret** — üretime alınmadı |

Lig/yıl envanteri: `reports/research/lig_yil_envanter_2026-11-29.md`. Takım adı kuyruğu (220 eşleşmeyen yazım): `data/quarantine/`.

## Ne zaman yeniden bakılır

Temiz, tarihli bir özellik kaynağı veya kısa (dakikalar mertebesi) walk-forward iskeleti hazırsa: 95 % CI log-loss farkı < 0 ve banko dilimi eşit veya daha iyi olmadan kod birleştirilmez. Retler dürüstçe bu dosyada kalır.

Yeni, maç öncesi kanıt şartlı GitHub yayın kontrolü: [Model yayın kapısı](MODEL_YAYIN_KAPISI.md).
