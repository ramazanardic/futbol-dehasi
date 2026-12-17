# Futbol Dehası (QuantFoot Pro)

Saf olasılık odaklı futbol maçı tahmin motoru. Motorlar ve hangisinin hangi maçta çalıştığı:
[docs/SISTEM_HARITASI.md](docs/SISTEM_HARITASI.md). Ayrıntılı belgeler: [docs/REHBER.md](docs/REHBER.md),
[docs/MIMARI_VE_MODELLER.md](docs/MIMARI_VE_MODELLER.md). Günün maçlarını araştırma adımları:
[docs/GUNLUK_ARASTIRMA.md](docs/GUNLUK_ARASTIRMA.md).

Bu dosya araçtan bağımsızdır (Claude, Codex, Gemini, Cursor, Copilot ya da elle çalışan bir kişi); `CLAUDE.md`
ve `GEMINI.md` yalnızca buraya yönlendirir.

## Tek kural

Kadın futbolu hiçbir zaman tahmin edilmez ve incelenmez.

Veri çekme, arşiv, analiz, tahmin, kupon, uyarı, ölçüm ve günlük maç araştırmasının hiçbirine kadın futbolu
girmez; "tüm maçlar" isteklerinde de. Lig, takım, maç adı ve sağlayıcının kategori bilgisi araştırmadan önce
kontrol edilir; kadın maçı olma ihtimali doğrulanamıyorsa maç dışarıda bırakılır. Kod tarafında bu kural
`src/quantfoot/data/fixture_scope.py` filtresidir (`excluded`, `kadin_disi`) ve
`tests/test_kadin_futbolu_kurali.py` ile denetlenir.

Bunun dışında elle konmuş sabit kural yoktur. Seçim ve eşikler ölçüme dayanır; bir pazarın geçmiş isabeti
`python scripts/pazar_karnesi.py` ile ölçülür.
