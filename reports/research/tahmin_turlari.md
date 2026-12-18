# Tahmin kalitesi turları (Aralık 2026)

Amaç yalnız olasılık kalitesi (log-loss, düşük iyi); kâr hedeflenmez. Önceki tur: `tahmin_teshis.md` (PR #357).

Canlıya alma kuralı: hedef pazarda log-loss farkının %95 aralığı sıfırın altında ve diğer ana pazarlarda (MS, 2.5, KG,
İY, İY/MS, skor grupları) anlamlı kötüleşme yok. Test sezonu/günü hiçbir uydurmaya girmez. Durma: üst üste iki turda
hiçbir aday geçmezse.

Ölçüm kurulumları:

* Arşiv: `pazar_karnesi.py` A bölümüyle aynı sızıntısız ileri-yürüyen kurulum (50.193 maç, 2020/21–2026/27). Denemeler
  `scripts/baglam_carpani_olcum.py` ile; temel tahmin `pazar_karnesi.py --tahmin-kaydet` çıktısıyla bire bir aynı
  (en büyük fark 0). Eşli kıyas `scripts/karne_kiyas.py` (fark × 100.000, gün kümeli SH, ±2 SH).
* İleri kayıt: Nesine'nin tüm seçeneklerini listelediği aileler, aile içinde normalleştirilmiş log-loss, maç kümeli
  %95 bootstrap.

## Tur 1

### Aday 1 — zamanlama (canlıya alındı)

Pazar karnesi C her maçın başlamadan önceki son Nesine satırındaki motor olasılığını kullanır. Bu satır yalnız Nesine
oranı değişince yazıldığından, motorun girdisi olan keskin fiyat 575 maçın 197'sinde maç öncesi son keskin fiyattan
eskiydi (fiyat yaşı maç başına göre: medyan 0,69 sa, %90'lık dilim 5,45 sa; son keskin fiyatta 0,54 ve 0,94 sa).
`scripts/zamanlama_olcum.py` iki tahmini de bugünkü kodla üretir, yalnız girdi fiyatının zamanı farklıdır
(`zamanlama.md`).

| Aile | n | geç − erken %95 |
|---|---:|---|
| MS | 553 | −0,0020 [−0,0041, −0,0003] (anlamlı iyi) |
| 2.5 Alt/Üst | 482 | −0,0004 [−0,0014, +0,0004] |
| KG | 160 | −0,0015 [−0,0050, +0,0006] |
| İY | 250 | +0,0001 [−0,0007, +0,0009] |
| İY/MS | 249 | −0,0008 [−0,0021, +0,0006] |
| Kesin skor | 49 | −0,0000 [−0,0001, +0,0000] |
| İY skoru | 48 | −0,0001 [−0,0004, +0,0000] |
| tüm aileler | 3750 | −0,0007 [−0,0018, +0,0001] |

Ana pazarlarda anlamlı kötüleşme yok. 31 aileden yalnız "Dep 0.5 Alt/Üst" (86 maç, yalnız 5'inde fiyat yenilenmiş)
+0,0024 [+0,0002, +0,0062]; bu kadar aile arasında tek sınırda sonuç şans düzeyinde.

Değişiklik (`scripts/ileri_kayit.py`, `kaydet`): taze keskin fiyatla hesaplanan motor olasılığı önceki Nesine
satırından farklıysa, Nesine oranı aynı kalsa da yeni `nesine.jsonl` satırı yazılır. Böylece maç öncesi son satır en
taze fiyatla hesaplanmış olur. Model değişmez; yalnız veri tazeliği.

### Aday 2 — favori dengesine göre skor çarpanları (reddedildi)

Skor hücresi çarpanları P(ev) − P(dep)'in üç dilimi için ayrı öğrenildi (sınırlar ve çarpanlar yalnız önceki
sezonlardan, aynı öncüller). Toplam +272 ± 185 (× 10⁻⁵, kötü); MS skoru +69,9 ± 20,0, İY/MS, 2Y skoru, gol aralığı,
MS + 1.5 anlamlı kötü. Tek çarpan takımı zaten yeterli; dilimlere bölmek gürültü ekliyor.

### Aday 3 — beklenen toplam gole göre İY gol payı (reddedildi)

Önceki sezonlarda İY payı / genel pay oranı beş toplam gol diliminde yalnız %±2 oynuyor ve sezondan sezona tutarsız.
Toplam +86,8 ± 78,5 (kötü); "En çok gol yarı" +18,2 ± 7,9, İY KG Var ve İY skoru 1-1 anlamlı kötü.

### Yan ölçüm — marj arındırma yöntemi

Arşivde (41.989 Pinnacle maçı) power yöntemi en iyi: MS'te çarpımsal +0,00042, odds-ratio +0,00012, Shin +0,00007
(sınırda) daha kötü; 2.5'te farklar ≤ +0,0001. Aday değil.
