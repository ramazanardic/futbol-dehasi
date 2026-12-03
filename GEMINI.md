# Gemini ve Antigravity çalışma kuralları

**[KURALLAR.md](KURALLAR.md)** (Ramazan'ın kupon kuralları — her şeyden önce gelir), [AGENTS.md](AGENTS.md),
[ortak sistem](docs/ORTAK_SISTEM.md) ve adım adım [KUPON_REHBERI.md](KUPON_REHBERI.md) bağlayıcıdır. 29 Kas (Ramazan): **çifte şans, 0.5 Alt ve 1.5 Alt** (maç, İY/2Y, Ev/Dep, kombine parça) sistemden tamamen kalktı; pazar eşikleri `data/calibration/pazar_politikasi.json` (3.5 Alt banko P ≥ 0,75, korner Alt banko'da yok). Tekli liste: `python scripts/kupon_kur.py --tekli --min-oran 1.50 --adet 5`. 29 Kas (Ramazan onayı): **Ev/Dep 0.5/1.5/2.5 Üst** kuponlara açık — her modda P ≥ 0,70, banko oranı 1,20–1,80, `pazar_politikasi.json` eşik/kapalı lig (Ev 1.5 Üst G1; Dep 1.5 Üst F1/G1/SC0). Takım golü Alt, Gol Atar/Atamaz, İY takım golü, kombine parça, KG Yok ve diğer yasaklar aynen. 29 Kas (t287u): **KG Var** banko DIŞI (hedef oranlı kupon, tekli liste) P ≥ 0,60 ile açık; banko'da yasak. KG Yok, kombine parça olarak KG ve diğer yasaklar aynen.
Tek komut: `python scripts/gunluk_kupon.py --tarih <YYYY-AA-GG>` (ihlalde çıkış 1, önerilmez). Çıktını paylaşmadan önce
`python scripts/ai_cikti_dogrula.py --ai <klasörün> --tarih <YYYY-AA-GG>` çalıştır; çıkış kodu 1 ise önerme.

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
- Çifte şans, handikap, KG, takım golü Alt / İY takım golü (Ev/Dep 0.5/1.5/2.5 Üst hariç), İY/MS, skor ve 1,80 üstü oranlı bacak banko kupona girmez.
  Kupon 2–5 bacak, toplam oran < 20. Kurulamazsa "kupon yok" de.
