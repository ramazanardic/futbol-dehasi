# Lisans notu

**Karar (17 Aralık 2026, Ramazan):** Depo herkese açık kalır. Kullanım şimdilik ticari değildir: satış, ücretli üyelik ya da reklam geliri yok.

**Ücretli yayından önce yapılacak iş:** App Store, Google Play ya da başka bir ücretli ürüne geçmeden önce aşağıdaki iki kaynak ticari yapıdan çıkarılmalıdır. Bu notta yazılı iş tamamlanmadan ücretli yayın yapılmaz.

## Ticari kullanıma izin vermeyen kaynaklar

1. **Open Matchday** (`github.com/oladeeayo/open-matchday`). Şartı: ticari olmayan kullanım ve atıf (kaynağın `DISCLAIMER.md` dosyası). Ham CSV'ler depoya konmaz (`data/cache`, git-ignored), ama bu veriden türeyen çıktılar depodadır.
   - Kod: `src/quantfoot/data/open_matchday.py`, `src/quantfoot/data/recent_form.py`, `src/quantfoot/data/web_research.py`.
   - Türeyen veri: `data/form/takim_son120_form.csv` ve panel tahminleri.
2. **Nesine oranları ve sonuçları.** Siteden toplanıyor, kullanım izni yok.
   - Kod: `src/quantfoot/data/ev_toplama.py`, `src/quantfoot/markets/nesine_deger.py`, `src/quantfoot/markets/nesine_uyari.py`, `src/quantfoot/data/recent_form.py` (sonuç havuzu), ilgili script'ler ve `.github/workflows` işleri.
   - Veri: `data/nesine_kayit/`, `data/ev_toplama/nesine_sonuc/`, `data/ileri_kayit/` içindeki Nesine satırları, `reports/ileri_kayit/nesine_hareket/`.

## Ücretli yayın öncesi kontrol listesi

1. Open Matchday yerine ticari kullanıma izin veren bir kaynak koy ya da bu kaynağa bağlı pazarları kapat; `takim_son120_form.csv` dosyasını yalnız izinli kaynaklarla yeniden üret.
2. Nesine verisini ürünün içinden çıkar. Oranlar ücretli üründe gösterilecekse izin alınmış ya da lisanslı bir kaynaktan gelmeli.
3. Ham veriyi ürün paketine ve herkese açık depoya koyma; gerekirse özel bir depoya taşı.
4. `data/arsiv/BENIOKU.md` içindeki CC BY-SA satırları (`kaynak=jfjelstul`, `kaynak=wikipedia`) dağıtılırsa atıf ve aynı lisans şartı geçerlidir; ürün bu satırları yeniden dağıtıyorsa atıf ekranı ekle ya da satırları çıkar.
5. Bu listeyi bitirince bu dosyadaki kararı güncelle.

Diğer kaynakların lisansları için: [`data/arsiv/BENIOKU.md`](../data/arsiv/BENIOKU.md) (Kaynaklar ve lisans).
