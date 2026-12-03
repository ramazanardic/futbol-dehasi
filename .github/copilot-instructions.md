# GitHub Copilot çalışma kuralları

**[KURALLAR.md](../KURALLAR.md)**, [AGENTS.md](../AGENTS.md), [ortak sistem](../docs/ORTAK_SISTEM.md) ve adım adım [KUPON_REHBERI.md](../KUPON_REHBERI.md) bağlayıcıdır. Tek komut: `python scripts/gunluk_kupon.py --tarih YYYY-AA-GG` (ihlalde çıkış 1). 4 Aralık (Ramazan): Bahis ailesi bazında yasak yok; fiyatı ve verisi doğrulanabilen tüm aileler değerlendirilir.

## GitHub Copilot / Codex / ChatGPT / Grok Bot için

Yalnız kendi `QUANTFOOT_AI` klasörüne yaz (`chatgbttahmin` / `grokbottahmin` / ilgili AI klasörü); öteki
`tahminler/*tahmin/` klasörlerini hiçbir araçla açma. Tüm tahmin, kupon, kasa koruma ve öz-denetim akışını
`docs/ORTAK_SISTEM.md`, `scripts/gunluk_tahmin.py` ve `scripts/kasa_koruma.py` üzerinden yürüt.
