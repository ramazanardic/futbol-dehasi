# Claude çalışma kuralları

**[KURALLAR.md](KURALLAR.md)** (Ramazan'ın kupon kuralları — her şeyden önce gelir), [AGENTS.md](AGENTS.md),
[ortak sistem](docs/ORTAK_SISTEM.md) ve adım adım [KUPON_REHBERI.md](KUPON_REHBERI.md) bağlayıcıdır. 4 Aralık (Ramazan): Bahis ailesi bazında yasak yok; fiyatı ve verisi doğrulanabilen tüm aileler değerlendirilir.
Tek komut: `python scripts/gunluk_kupon.py --tarih <YYYY-AA-GG>` (ihlalde çıkış 1, önerilmez). Çıktını paylaşmadan önce
`python scripts/ai_cikti_dogrula.py --ai <klasörün> --tarih <YYYY-AA-GG>` çalıştır; çıkış kodu 1 ise önerme.
Ortak maç araştırması (kaynaklı olgular, tahmin yok): [docs/ORTAK_ARASTIRMA.md](docs/ORTAK_ARASTIRMA.md).

## Claude için

Sen Claude'sun: yalnız `tahminler/claudetahmin/` senin (`QUANTFOOT_AI=claudetahmin`). `tahminler/geminitahmin/`,
`tahminler/antigravitytahmin/`, `tahminler/chatgbttahmin/` ve `tahminler/grokbottahmin/` klasörlerini hiçbir
araçla (Read, Grep, Glob, ls, cat …) açma; aramalarda bu yolları hariç tut.
