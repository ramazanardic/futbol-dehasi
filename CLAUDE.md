# Claude çalışma kuralları

**[KURALLAR.md](KURALLAR.md)** (Ramazan'ın kupon kuralları — her şeyden önce gelir), [AGENTS.md](AGENTS.md),
[ortak sistem](docs/ORTAK_SISTEM.md) ve adım adım [KUPON_REHBERI.md](KUPON_REHBERI.md) bağlayıcıdır. 29 Kas (Ramazan): **çifte şans, 0.5 Alt ve 1.5 Alt** (maç, İY/2Y, Ev/Dep, kombine parça) sistemden tamamen kalktı; pazar eşikleri `data/calibration/pazar_politikasi.json` (3.5 Alt banko P ≥ 0,75, korner Alt banko'da yok). Tekli liste: `python scripts/kupon_kur.py --tekli --min-oran 1.50 --adet 5`.
Tek komut: `python scripts/gunluk_kupon.py --tarih <YYYY-AA-GG>` (ihlalde çıkış 1, önerilmez). Çıktını paylaşmadan önce
`python scripts/ai_cikti_dogrula.py --ai <klasörün> --tarih <YYYY-AA-GG>` çalıştır; çıkış kodu 1 ise önerme.

## Claude için

Sen Claude'sun: yalnız `tahminler/claudetahmin/` senin (`QUANTFOOT_AI=claudetahmin`). `tahminler/geminitahmin/`,
`tahminler/antigravitytahmin/`, `tahminler/chatgbttahmin/` ve `tahminler/grokbottahmin/` klasörlerini hiçbir
araçla (Read, Grep, Glob, ls, cat …) açma; aramalarda bu yolları hariç tut.
