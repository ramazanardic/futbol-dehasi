# Kupon (Antigravity / ajan kuralları)

Bu depoda kupon üretimi araçtan bağımsızdır. Bağlayıcı kaynak **[KURALLAR.md](../../KURALLAR.md)**'dir.
Adım adım Türkçe rehber: **[KUPON_REHBERI.md](../../KUPON_REHBERI.md)**. Ortak sözleşme: [AGENTS.md](../../AGENTS.md), [docs/ORTAK_SISTEM.md](../../docs/ORTAK_SISTEM.md). 29 Kas (Ramazan): **çifte şans, 0.5 Alt ve 1.5 Alt** (maç, İY/2Y, Ev/Dep, kombine parça) sistemden tamamen kalktı; pazar eşikleri `data/calibration/pazar_politikasi.json` (3.5 Alt banko P ≥ 0,75, korner Alt banko'da yok). Tekli liste: `python scripts/kupon_kur.py --tekli --min-oran 1.50 --adet 5`. 29 Kas (Ramazan onayı): **Ev/Dep 0.5/1.5/2.5 Üst** kuponlara açık — her modda P ≥ 0,70, banko oranı 1,20–1,80, `pazar_politikasi.json` eşik/kapalı lig (Ev 1.5 Üst G1; Dep 1.5 Üst F1/G1/SC0). Takım golü Alt, Gol Atar/Atamaz, İY takım golü, kombine parça, KG Yok ve diğer yasaklar aynen. 29 Kas (t287u): **KG Var** banko DIŞI (hedef oranlı kupon, tekli liste) P ≥ 0,60 ile açık; banko'da yasak. KG Yok, kombine parça olarak KG ve diğer yasaklar aynen.

Tek komut:

```bash
export QUANTFOOT_AI=antigravitytahmin   # veya geminitahmin
python scripts/gunluk_kupon.py --tarih YYYY-AA-GG
```

Çıkış 1 ise kupon önerilmez (kural ihlali, sert başarısızlık). Çıkış 0 temiz kupon veya dürüst "kupon yok" demektir; kuralları gevşetme. Yalnız `tahminler/antigravitytahmin/` (veya senin `QUANTFOOT_AI` klasörün) senindir. Kendi sonucunu yazma. Kullanıcı onaylamadan bahis oynama.
