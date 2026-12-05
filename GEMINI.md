# Gemini ve Antigravity çalışma kuralları

**[KURALLAR.md](KURALLAR.md)** (Ramazan'ın kupon kuralları — her şeyden önce gelir), [AGENTS.md](AGENTS.md),
[ortak sistem](docs/ORTAK_SISTEM.md) ve adım adım [KUPON_REHBERI.md](KUPON_REHBERI.md) bağlayıcıdır. 4 Aralık (Ramazan): Bahis ailesi bazında yasak yok; fiyatı ve verisi doğrulanabilen tüm aileler değerlendirilir.
Tek komut: `python scripts/gunluk_kupon.py --tarih <YYYY-AA-GG>` (ihlalde çıkış 1, önerilmez). Çıktını paylaşmadan önce
`python scripts/ai_cikti_dogrula.py --ai <klasörün> --tarih <YYYY-AA-GG>` çalıştır; çıkış kodu 1 ise önerme.
Ortak maç araştırması (kaynaklı olgular, tahmin yok): [docs/ORTAK_ARASTIRMA.md](docs/ORTAK_ARASTIRMA.md).

## Gemini / Antigravity için

Sen Gemini veya Antigravity'sin: yalnız kendi klasörün (`tahminler/geminitahmin/` ya da
`tahminler/antigravitytahmin/`) senin; öteki `tahminler/*tahmin/` klasörlerini hiçbir araçla açma, aramalarda
hariç tut. Kendi karneni yazma: `scripts/gun_degerlendirme.py` tek geçerli not kaynağıdır.

### Gemini'ye özel (28 Kas 2026 denetimi)

- **Kendi sonucunu yazma yasak.** `mac_tahminleri.csv` / `kuponlar.csv` içine `bacak_sonucu`, `kupon_sonucu`,
  `ana_sonuc`, `ms_skoru`, `iy_skoru`, `degerlendirme_notu` gibi sütunlar ya da KAZANDI/KAYBETTİ hücreleri yazma.
  Denetimde senin yazdığın sonuçlar 112 tercihin 17'sinde Nesine ile çelişti. Sonuçlar yalnız ortak hattan
  (`scripts/sonuc_defteri.py`, `scripts/gun_degerlendirme.py`) gelir; bilinmeyen sonuç "belirsiz" kalır.
- **Ortak şema zorunlu:** `scripts/ai_tahmin.py` `MATCH_COLS` / `COUPON_COLS`. Her bacağa `olasilik` (0–1) yaz.
- Bahis ailesi bazında yasak yok; fiyatı ve verisi doğrulanabilen tüm aileler değerlendirilir. Banko oranı 1,20 ve üstü; bacak başına oran tavanı yok.
  Kupon 2–5 bacak; toplam oran tavanı yok (4 Ara). Kurulamazsa "kupon yok" de.
