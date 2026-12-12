# ESPN sonucu: devre şutları ve oyuncu performansı

Yeni ve normal sürede bitmiş ESPN sonuçlarına `gecmis_performans` eklenebilir.
Bu alan maçtan sonra gözlenen **geçmiş maç** verisidir, o maçın maç önü girdisi
değildir. İleride tarihsel özellik olarak kullanılacaksa hem kaynak maçın
başlama tarihi hem gözlem zamanı hedef maçın bilgi kesiminden önce olmalıdır.

- Oyuncu ve takım için ESPN kimliği doğrulanır; yalnız maçta görev almış
  oyuncuların sağlayıcının açıkça sunduğu sayısal alanları tutulur. Belirsiz
  sayaçlar atlanır; yokluk 0 değildir.
- İlk ve ikinci yarı şutları, yalnız ESPN olay dizisinde açık dönem kodu
  varsa, iki takımın toplamları da resmî 90 dakika kutusuyla uyuşursa kaydedilir.
  Eksik bir olay dizisinden devre istatistiği üretilmez.
- Uzatma/penaltı, skor çelişkisi, başka etkinlik kimliği ve teyitsiz gözlem
  zamanı veri üretmez. Mevcut sonuç/tahmin satırları yeniden yazılmaz.
- Taramada 35 özet denendi; 25 yanıtın 25'inde kullanılabilir oyuncu
  istatistiği, 5'inde güvenilir devre şutu bulundu. Yanıtların hiçbirinde
  xG yoktu. Bu örnek lig genelinde tam kapsam anlamına gelmez.

Her kaynak alanının kadro/istatistik kapsamı lig ve sezon bazında
kontrol edilmelidir. Bu değişiklik model ağırlığı veya seçimleri değiştirmez.
