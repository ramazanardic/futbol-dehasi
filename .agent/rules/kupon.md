# Kupon (Antigravity / ajan kuralları)

> **6 Aralık 2026 ortak kuralı:** [Tam maç kapsamı, bilgi doğruluğu ve 12 kuponluk çıktı](../../docs/MAC_KAPSAMI_VE_KUPON_PAKETI.md) tüm yapay zekâlar için bağlayıcıdır. Normal kupon: her tercihte kalibre P ≥ %60; 1,20 / 1,50 / 1,80 tekli oran eşiğidir. Düşük olasılıklı özel analizler ayrı tutulur; banko kuralları gevşetilmez.

Bu depoda kupon üretimi araçtan bağımsızdır. Bağlayıcı kaynak **[KURALLAR.md](../../KURALLAR.md)**'dir.
Adım adım Türkçe rehber: **[KUPON_REHBERI.md](../../KUPON_REHBERI.md)**. Ortak sözleşme: [AGENTS.md](../../AGENTS.md),
[docs/ORTAK_SISTEM.md](../../docs/ORTAK_SISTEM.md) ve ortak maç araştırması [docs/ORTAK_ARASTIRMA.md](../../docs/ORTAK_ARASTIRMA.md).

Tek komut:

```bash
export QUANTFOOT_AI=antigravitytahmin   # veya geminitahmin
python scripts/gunluk_kupon.py --tarih YYYY-AA-GG
```

- **Zorunlu doğrulama:** Paylaşmadan önce `python scripts/ai_cikti_dogrula.py --ai $QUANTFOOT_AI --tarih YYYY-AA-GG`
  (çıkış `1` ise önerme) ve ortak araştırma yazıldıysa `python scripts/ortak_arastirma_dogrula.py --tarih YYYY-AA-GG --ai $QUANTFOOT_AI`
  çalıştır. Çıkış `0` temiz kupon veya dürüst "kupon yok" demektir; kuralları gevşetme.
- **Ortak şema zorunlu:** `scripts/ai_tahmin.py` `MATCH_COLS` / `COUPON_COLS`. Her bacağa `olasilik` (0–1) yaz.
- **Kendi sonucunu yazma yasak:** `bacak_sonucu`, `kupon_sonucu`, `ana_sonuc`, `ms_skoru`, `iy_skoru` veya KAZANDI/KAYBETTİ
  yazma; tek geçerli karne `scripts/gun_degerlendirme.py`'dir.
- **4–5 Aralık kuralları:** Bahis ailesi bazında yasak yok; fiyatı ve verisi doğrulanabilen tüm aileler değerlendirilir.
  Banko oranı ≥ 1,20 (bacak ve toplam oran tavanı yok), `2–5` bacak (gerekçeliyse en çok `6`), banko yoksa dürüst ret.
  **FotMob** proje genelinde kapalıdır. Arşiv silmek yasaktır. Kullanıcı onaylamadan bahis oynama.
- **Klasör disiplini:** Yalnız `tahminler/antigravitytahmin/` (veya senin `QUANTFOOT_AI` klasörün) senindir; öteki
  `tahminler/*tahmin/` klasörlerini açma. Klasörüne tek seferlik `.py` betiği yazma; yeni ortak araçları `scripts/`
  altına ekle.
