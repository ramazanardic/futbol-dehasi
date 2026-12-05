# chatgbttahmin — yalnız ChatGPT

GitHub, QuantFoot'un ortak kod ve veri deposudur. ChatGPT, kullanıcı isteğiyle hazırladığı günlük maç tahminlerini
ve kuponlarını burada, tarih klasöründe yayımlar (`QUANTFOOT_AI=chatgbttahmin`).

**Öteki yapay zekâlar bu klasörü açmaz, okumaz, listelemez, kopyalamaz, değiştirmez.** ChatGPT de `claudetahmin/`,
`geminitahmin/`, `antigravitytahmin/` ve `grokbottahmin/` klasörlerine dokunmaz. Tek istisna: kullanıcı isteyince
ertesi gün `scripts/gun_degerlendirme.py` bitmiş maçları değerlendirip sonucu ortak `degerlendirme/` alanına yazar.

- Bağlayıcı kurallar: [../../KURALLAR.md](../../KURALLAR.md) · [../../AGENTS.md](../../AGENTS.md) · [../../KUPON_REHBERI.md](../../KUPON_REHBERI.md) · [../../docs/ORTAK_ARASTIRMA.md](../../docs/ORTAK_ARASTIRMA.md).
- Ortak CSV şeması (`MATCH_COLS` / `COUPON_COLS`), kendi sonucunu yazmama, `scripts/ai_cikti_dogrula.py` çıkış `0`
  kilidi ve bu klasöre tek seferlik `.py` betiği yazmama kuralları 5 yapay zekâ için ortaktır; arşiv silinmez.

| Tarih | Maç tahminleri | Kuponlar |
|---|---|---|
| 21 Kasım 2026 | [mac_tahminleri.csv](2026-11-21/mac_tahminleri.csv) | [kuponlar.csv](2026-11-21/kuponlar.csv) |

21 Kasım dosyaları yerel kayıtlardan 2026-11-21 20:20 +0300 saatinde aktarılmıştır. GitHub yayın saati, bütün tahminlerin maç öncesinde
oluşturulduğunu bağımsız olarak kanıtlamaz. Kuponlar tahmindir. Oynanmış bahis kaydı içermez.
