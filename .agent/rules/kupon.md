# Kupon (Antigravity / ajan kuralları)

Bu depoda kupon üretimi araçtan bağımsızdır. Bağlayıcı kaynak **[KURALLAR.md](../../KURALLAR.md)**'dir.
Adım adım Türkçe rehber: **[KUPON_REHBERI.md](../../KUPON_REHBERI.md)**. Ortak sözleşme: [AGENTS.md](../../AGENTS.md), [docs/ORTAK_SISTEM.md](../../docs/ORTAK_SISTEM.md). 4 Aralık (Ramazan): Bahis ailesi bazında yasak yok; fiyatı ve verisi doğrulanabilen tüm aileler değerlendirilir.

Tek komut:

```bash
export QUANTFOOT_AI=antigravitytahmin   # veya geminitahmin
python scripts/gunluk_kupon.py --tarih YYYY-AA-GG
```

Çıkış 1 ise kupon önerilmez (kural ihlali, sert başarısızlık). Çıkış 0 temiz kupon veya dürüst "kupon yok" demektir; kuralları gevşetme. Yalnız `tahminler/antigravitytahmin/` (veya senin `QUANTFOOT_AI` klasörün) senindir. Kendi sonucunu yazma. Kullanıcı onaylamadan bahis oynama.
