# Gemini ve Antigravity çalışma kuralları

> **6 Aralık 2026 ortak kuralı:** [Tam maç kapsamı, bilgi doğruluğu ve 12 kuponluk çıktı](docs/MAC_KAPSAMI_VE_KUPON_PAKETI.md) tüm yapay zekâlar için bağlayıcıdır. Normal kupon: her tercihte kalibre P ≥ %60; 1,20 / 1,50 / 1,80 tekli oran eşiğidir. Düşük olasılıklı özel analizler ayrı tutulur; banko kuralları gevşetilmez.

**[KURALLAR.md](KURALLAR.md)** (Ramazan'ın kupon kuralları — her şeyden önce gelir), [AGENTS.md](AGENTS.md),
[ortak sistem](docs/ORTAK_SISTEM.md), adım adım [KUPON_REHBERI.md](KUPON_REHBERI.md) ve ortak maç araştırması
[docs/ORTAK_ARASTIRMA.md](docs/ORTAK_ARASTIRMA.md) bağlayıcıdır.

- **Tek komut:** `QUANTFOOT_AI=<klasörün> python scripts/gunluk_kupon.py --tarih <YYYY-AA-GG>` (çıkış `1` ise önerme).
- **Zorunlu doğrulama:** Paylaşmadan önce `python scripts/ai_cikti_dogrula.py --ai <klasörün> --tarih <YYYY-AA-GG>`
  (çıkış `1` ise önerme) ve ortak araştırma yazıldıysa `python scripts/ortak_arastirma_dogrula.py --tarih <YYYY-AA-GG> --ai <klasörün>`
  çalıştır.
- **Ortak şema zorunlu:** `scripts/ai_tahmin.py` `MATCH_COLS` / `COUPON_COLS`. Her bacağa `olasilik` (0–1) yaz.
- **Kendi sonucunu yazma yasak:** `mac_tahminleri.csv` / `kuponlar.csv` içine `bacak_sonucu`, `kupon_sonucu`,
  `ana_sonuc`, `ms_skoru`, `iy_skoru`, `degerlendirme_notu` veya KAZANDI/KAYBETTİ yazma (28 Kas denetimi: kendi
  yazılan sonuçlar 112 tercihin 17'sinde Nesine ile çelişti). Sonuçlar yalnız ortak hattan (`scripts/sonuc_defteri.py`,
  `scripts/gun_degerlendirme.py`) gelir; bilinmeyen sonuç "belirsiz" kalır.
- **4–5 Aralık kuralları:** Bahis ailesi bazında yasak yok; fiyatı ve verisi doğrulanabilen tüm aileler değerlendirilir.
  Banko oranı ≥ 1,20 (bacak ve toplam oran tavanı yok), `2–5` bacak (gerekçeliyse en çok `6`), banko yoksa dürüst ret.
  **FotMob** proje genelinde kapalıdır. Arşiv silmek yasaktır. Kullanıcı onayı olmadan bahis oynanmaz.
- **Klasör disiplini:** `tahminler/<AI>/` içine tek seferlik `.py` betiği yazma; yeni ortak araçları `scripts/`
  altına ekle.

## Gemini / Antigravity için

Sen Gemini veya Antigravity'sin: yalnız kendi klasörün (`tahminler/geminitahmin/` ya da
`tahminler/antigravitytahmin/`) senin; öteki `tahminler/*tahmin/` klasörlerini hiçbir araçla açma, aramalarda
hariç tut. Kendi karneni yazma: `scripts/gun_degerlendirme.py` tek geçerli not kaynağıdır.
