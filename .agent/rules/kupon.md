# Kupon (Antigravity / ajan kuralları)

Bu depoda kupon üretimi araçtan bağımsızdır. Bağlayıcı kaynak **[KURALLAR.md](../../KURALLAR.md)**'dir.
Adım adım Türkçe rehber: **[KUPON_REHBERI.md](../../KUPON_REHBERI.md)**. Ortak sözleşme: [AGENTS.md](../../AGENTS.md), [docs/ORTAK_SISTEM.md](../../docs/ORTAK_SISTEM.md). 29 Kas (Ramazan): **çifte şans, 0.5 Alt ve 1.5 Alt** (maç, İY/2Y, Ev/Dep, kombine parça) sistemden tamamen kalktı; pazar eşikleri `data/calibration/pazar_politikasi.json` (3.5 Alt banko P ≥ 0,75, korner Alt banko'da yok). Tekli liste: `python scripts/kupon_kur.py --tekli --min-oran 1.50 --adet 5`.

Tek komut:

```bash
export QUANTFOOT_AI=antigravitytahmin   # veya geminitahmin
python scripts/gunluk_kupon.py --tarih YYYY-AA-GG
```

Çıkış 1 ise kupon önerilmez (kural ihlali, sert başarısızlık). Çıkış 0 temiz kupon veya dürüst "kupon yok" demektir; kuralları gevşetme. Yalnız `tahminler/antigravitytahmin/` (veya senin `QUANTFOOT_AI` klasörün) senindir. Kendi sonucunu yazma. Kullanıcı onaylamadan bahis oynama.
