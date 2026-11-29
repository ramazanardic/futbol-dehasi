# Model adayları (Faz 7, 29 Kas 2026)

Amaç: literatürde ve pratikte işe yaradığı iddia edilen model iyileştirmelerini incelemek; **yalnız** kısa walk-forward'da 95 % CI log-loss kazancı < 0 **ve** banko dilimi (P ≥ 0,70, oran 1,20–1,80) kötüleşmeyen adayları koda almak. Ölçülmeyen aday üretime girmez.

Bu turda ağır walk-forward koşulmadı (kısa hesap bütçesi; mevcut ölçümler ve literatür taraması yeterli ret/bekletme kararı verdi). Hiçbir aday `matches.csv` eğitim setine veya canlı P hattına eklenmedi.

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

## Ne zaman yeniden bakılır

Temiz, tarihli bir özellik kaynağı veya kısa (dakikalar mertebesi) walk-forward iskeleti hazırsa: 95 % CI log-loss farkı < 0 ve banko dilimi eşit veya daha iyi olmadan kod birleştirilmez. Retler dürüstçe bu dosyada kalır.
