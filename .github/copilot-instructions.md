# GitHub Copilot çalışma kuralları

**[KURALLAR.md](../KURALLAR.md)**, [AGENTS.md](../AGENTS.md), [ortak sistem](../docs/ORTAK_SISTEM.md) ve adım adım [KUPON_REHBERI.md](../KUPON_REHBERI.md) bağlayıcıdır. Tek komut: `python scripts/gunluk_kupon.py --tarih YYYY-AA-GG` (ihlalde çıkış 1). 29 Kas (Ramazan): **çifte şans, 0.5 Alt ve 1.5 Alt** (maç, İY/2Y, Ev/Dep, kombine parça) sistemden tamamen kalktı; pazar eşikleri `data/calibration/pazar_politikasi.json` (3.5 Alt banko P ≥ 0,75, korner Alt banko'da yok). Tekli liste: `python scripts/kupon_kur.py --tekli --min-oran 1.50 --adet 5`. 29 Kas (Ramazan onayı): **Ev/Dep 0.5/1.5/2.5 Üst** kuponlara açık — her modda P ≥ 0,70, banko oranı 1,20–1,80, `pazar_politikasi.json` eşik/kapalı lig (Ev 1.5 Üst G1; Dep 1.5 Üst F1/G1/SC0). Takım golü Alt, Gol Atar/Atamaz, İY takım golü, kombine parça, KG Yok ve diğer yasaklar aynen. 29 Kas (t287u): **KG Var** banko DIŞI (hedef oranlı kupon, tekli liste) P ≥ 0,60 ile açık; banko'da yasak. KG Yok, kombine parça olarak KG ve diğer yasaklar aynen.

## GitHub Copilot / Codex / ChatGPT / Grok Bot için

Yalnız kendi `QUANTFOOT_AI` klasörüne yaz (`chatgbttahmin` / `grokbottahmin` / ilgili AI klasörü); öteki
`tahminler/*tahmin/` klasörlerini hiçbir araçla açma. Tüm tahmin, kupon, kasa koruma ve öz-denetim akışını
`docs/ORTAK_SISTEM.md`, `scripts/gunluk_tahmin.py` ve `scripts/kasa_koruma.py` üzerinden yürüt.
