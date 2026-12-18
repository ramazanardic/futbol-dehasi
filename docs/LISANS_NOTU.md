# Lisans notu

**Karar (17 Aralık 2026, Ramazan):** Depo her zaman herkese açık kalır ve kaynaklar asla çıkarılmaz. Kullanım ticari değildir: satış, ücretli üyelik ya da reklam geliri yok.

Bu karar, aşağıdaki iki kaynağın şartlarıyla uyumludur: ikisi de ticari olmayan kullanımda kalıyor.

## Ticari olmayan kullanım şartıyla kullanılan kaynaklar

1. **Open Matchday** (`github.com/oladeeayo/open-matchday`). Şartı: ticari olmayan kullanım ve atıf (kaynağın `DISCLAIMER.md` dosyası). Ham CSV'ler depoya konmaz (`data/cache`, git-ignored); bu veriden türeyen çıktılar depodadır.
   - Kod: `src/quantfoot/data/open_matchday.py`, `src/quantfoot/data/recent_form.py`, `src/quantfoot/data/web_research.py`.
   - Türeyen veri: `data/form/takim_son120_form.csv` ve panel tahminleri.
2. **Nesine oranları ve sonuçları.** Siteden toplanıyor.
   - Kod: `src/quantfoot/data/ev_toplama.py`, `src/quantfoot/markets/nesine_deger.py`, `src/quantfoot/markets/nesine_uyari.py`, `src/quantfoot/data/recent_form.py` (sonuç havuzu), ilgili script'ler ve `.github/workflows` işleri.
   - Veri: `data/nesine_kayit/`, `data/ev_toplama/nesine_sonuc/`, `data/ileri_kayit/` içindeki Nesine satırları, `reports/ileri_kayit/nesine_hareket/`.

## Sürekli geçerli kurallar

1. Open Matchday için atıf bu dosyada ve kaynak kodunda kalır.
2. Ham Open Matchday CSV'leri depoya eklenmez.
3. `data/arsiv/BENIOKU.md` içindeki CC BY-SA satırları (`kaynak=jfjelstul`, `kaynak=wikipedia`) atıf ve aynı lisans şartıyla dağıtılır.

Diğer kaynakların lisansları için: [`data/arsiv/BENIOKU.md`](../data/arsiv/BENIOKU.md) (Kaynaklar ve lisans).
