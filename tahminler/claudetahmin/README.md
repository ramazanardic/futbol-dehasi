# claudetahmin — yalnız Claude

Bu klasör **yalnız Claude'nin** tahmin klasörüdür. Claude analizini, tahminlerini ve kuponlarını yalnız buraya yazar ve
buradan devam eder (`QUANTFOOT_AI=claudetahmin`).

**Öteki yapay zekâlar bu klasörü açmaz, okumaz, listelemez, kopyalamaz, değiştirmez.** Claude de `geminitahmin/`,
`antigravitytahmin/`, `chatgbttahmin/` ve `grokbottahmin/` klasörlerine dokunmaz. Tek istisna: kullanıcı isteyince
ertesi gün `scripts/gun_degerlendirme.py` bitmiş maçları değerlendirip sonucu ortak `degerlendirme/` alanına yazar.

- Bağlayıcı kurallar: [../../KURALLAR.md](../../KURALLAR.md) · [../../AGENTS.md](../../AGENTS.md) · [../../KUPON_REHBERI.md](../../KUPON_REHBERI.md) · [../../docs/ORTAK_ARASTIRMA.md](../../docs/ORTAK_ARASTIRMA.md).
- Ortak CSV şeması (`MATCH_COLS` / `COUPON_COLS`), kendi sonucunu yazmama, `scripts/ai_cikti_dogrula.py` çıkış `0`
  kilidi ve bu klasöre tek seferlik `.py` betiği yazmama kuralları 5 yapay zekâ için ortaktır. İçerik yalnız Claude'nin
  çalıştığı ortamda tutulur, izinsiz GitHub'a gönderilmez; arşiv silinmez.
