# 14 Aralık 2026 maç önü araştırma arşivi

14 Aralık **10.46.44 TSİ** Nesine görüntüsündeki başlamamış **76 erkek futbolu maçı**. Bu sabit bir araştırma kaydıdır; canlı program, kapanış fiyatı veya motor onayı değildir.

| Dosya | İçerik |
|---|---|
| [arastirma.json](arastirma.json) | Nesine kodu, zaman, maç, kaynaklı bulgular, açık başlıklar. Her bulgunun bağlantıları `kanitlar` altında. |
| [kapsam.json](kapsam.json) | Yayımlanan dosyadaki eksik başlıkların sayımı ve fikstür çelişkisi. |
| [TimesFM pilotu](../../research/timesfm_pilot_2026_12_14.md) | Ayrı deney; maç araştırması veya motor onayı değildir. |

**Oyuncu verisi:** 75 maçta her iki takım için kaynaklı oyuncu bilgisi var. Bazı liglerde sezon istatistiği yerine geçmiş tek bir maçın doğrulanmış gol olayları bulunuyor; bunlar birbirine çevrilmedi. Altı Suudi 2. Lig eşleşmesinin maç olayları [SAFF+](https://saffplus.sa/ar) federasyon sayfalarından, Hadiya Hossana'nın golü [24 Ekim maç kaydından](https://www.sofascore.com/football/match/hadiya-hossana-fasil-ketema/vrjcsylKc) doğrulandı. Dakika, asist ve kaleci kapsamı her takımda tam değil. İlk 11 kapsam dışı.

**Açık fikstür:** UD Leiria U23–Braga U23 için [ev sahibi kulüp](https://www.uniaodeleiria.pt/uniaodeleiria-sub23/) 15 Aralık, [433Portugal](https://433portugal.com/jogo/1598776/) 14 Aralık gösteriyor. Nesine zamanı yalnızca görüntüdeki değerdir. Bu kayıt motor araştırma alanlarına doldurulmadı ve olası tercihlerin önünü açmıyor.

### Kullanım ve kapsam

- Kısa olgusal araştırma notları ve kaynak bağlantıları arşivlendi. Ham bülten, üçüncü taraf sayfa dökümleri, ücretli/yeniden dağıtımı belirsiz veri setleri, model ağırlıkları veya özel kayıtlar yayımlanmadı.
- `arastirma` alanı günlük betiğin tanıdığı başlıkları kullanır. `kanitlar` alanında ikinci öncelik notları, kısmi bilgiler ve çelişkiler ayrıca görünür. Boş alan, sıfır veya olumsuz sonuç değildir. xG, şut, sezon sayacı ve tek maç örneklemi birbirinden ayrıdır.
- Önceki çalışma kapsamı ile bu arşivdeki alan sayıları birebir olmak zorunda değil: tekil kaynak bağlantısı doğrulanamayan bulgular çapraz kontrol adayı olarak işaretlendi, doğrulanmış alanlara yazılmadı.
- Bu dosyalar özgün arşiv CSV’lerini, motor kurallarını, eğitim verisini ve canlı tahminleri değiştirmez. Günlük betik dosyanın bir çalışma kopyasını `--arastirma` parametresiyle tanır; otomatik ekleme adımı çalışma kopyasına yazabilir. eski bir bülteni bugünün fikstürü olarak kullanmayın.
