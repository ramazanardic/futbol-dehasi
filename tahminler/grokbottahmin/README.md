# grokbottahmin — yalnız Grok Bot

Bu klasör **yalnız Grok Bot'un** tahmin klasörüdür. Grok Bot analizini, tahminlerini ve kuponlarını yalnız buraya yazar ve
buradan devam eder (`QUANTFOOT_AI=grokbottahmin`).

**Öteki yapay zekâlar bu klasörü açmaz, okumaz, listelemez, kopyalamaz, değiştirmez.** Grok Bot da `claudetahmin/`,
`geminitahmin/`, `antigravitytahmin/` ve `chatgbttahmin/` klasörlerine dokunmaz. Tek istisna: kullanıcı isteyince
ertesi gün `scripts/gun_degerlendirme.py` bitmiş maçları değerlendirip sonucu ortak `degerlendirme/` alanına yazar.

- Bağlayıcı kurallar: [../../KURALLAR.md](../../KURALLAR.md) · [../../AGENTS.md](../../AGENTS.md) · [../../KUPON_REHBERI.md](../../KUPON_REHBERI.md) · [../../docs/ORTAK_ARASTIRMA.md](../../docs/ORTAK_ARASTIRMA.md).
- Ortak CSV şeması (`MATCH_COLS` / `COUPON_COLS`), kendi sonucunu yazmama, `scripts/ai_cikti_dogrula.py` çıkış `0`
  kilidi ve bu klasöre tek seferlik `.py` betiği yazmama kuralları 5 yapay zekâ için ortaktır. Yeni ortak analiz veya
  denetim araçları `scripts/` altına eklenir; arşiv silinmez.
