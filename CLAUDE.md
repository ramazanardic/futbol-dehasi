# Claude çalışma kuralları

**[KURALLAR.md](KURALLAR.md)** (Ramazan'ın kupon kuralları — her şeyden önce gelir), [AGENTS.md](AGENTS.md),
[ortak sistem](docs/ORTAK_SISTEM.md), adım adım [KUPON_REHBERI.md](KUPON_REHBERI.md) ve ortak maç araştırması
[docs/ORTAK_ARASTIRMA.md](docs/ORTAK_ARASTIRMA.md) bağlayıcıdır.

- **Tek komut:** `QUANTFOOT_AI=claudetahmin python scripts/gunluk_kupon.py --tarih <YYYY-AA-GG>` (çıkış `1` ise önerme).
- **Zorunlu doğrulama:** Paylaşmadan önce `python scripts/ai_cikti_dogrula.py --ai claudetahmin --tarih <YYYY-AA-GG>`
  (çıkış `1` ise önerme) ve ortak araştırma yazıldıysa `python scripts/ortak_arastirma_dogrula.py --tarih <YYYY-AA-GG> --ai claudetahmin`
  çalıştır.
- **Ortak şema zorunlu:** `scripts/ai_tahmin.py` `MATCH_COLS` / `COUPON_COLS`. Her bacağa `olasilik` (0–1) yaz.
- **Kendi sonucunu yazma yasak:** `bacak_sonucu`, `kupon_sonucu`, `ana_sonuc`, `ms_skoru`, `iy_skoru` veya KAZANDI/KAYBETTİ
  yazma; tek geçerli karne `scripts/gun_degerlendirme.py`'dir.
- **4–5 Aralık kuralları:** Bahis ailesi bazında yasak yok; fiyatı ve verisi doğrulanabilen tüm aileler değerlendirilir.
  Banko oranı ≥ 1,20 (bacak ve toplam oran tavanı yok), `2–5` bacak (gerekçeliyse en çok `6`), banko yoksa dürüst ret.
  **FotMob** proje genelinde kapalıdır. Arşiv silmek yasaktır. Kullanıcı onayı olmadan bahis oynanmaz.
- **Klasör disiplini:** `tahminler/claudetahmin/` içine tek seferlik `.py` betiği yazma; yeni ortak araçları `scripts/`
  altına ekle.

## Claude için

Sen Claude'sun: yalnız `tahminler/claudetahmin/` senin (`QUANTFOOT_AI=claudetahmin`). `tahminler/geminitahmin/`,
`tahminler/antigravitytahmin/`, `tahminler/chatgbttahmin/` ve `tahminler/grokbottahmin/` klasörlerini hiçbir
araçla (Read, Grep, Glob, ls, cat …) açma; aramalarda bu yolları hariç tut.

## v35 araştırma modu

Beş yapay zekânın tamamı [ortak maç önü araştırma protokolünü](docs/ORTAK_SISTEM.md#v35-arastirma)
uygular. Bu protokol yalnız gölge araştırmadır; günlük üretimi, mevcut kupon
kurallarını veya yapay zekâ klasör izolasyonunu değiştirmez.
