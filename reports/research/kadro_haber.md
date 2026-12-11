# Kadro haber katmanı: sakatlık haberi fiyata yansımadan yakalanabilir mi?

Üretim: `python scripts/kadro_haber_olcum.py` → `kadro_haber.json`. Canlı kullanım: `python scripts/kadro_haber.py`.
Tahminleri değiştirmez, bahis tavsiyesi değildir.

## Kısa sonuç

- **Geçmişe dönük ölçüm yapılamıyor denecek kadar az veri var.** Ücretsiz kaynaklar haberin ne zaman çıktığını
  saklamıyor. Repodaki tek zaman damgalı kayıt, git'e işlenen Transfermarkt görüntüleri (`data/sakatlar`, 3 Aralık
  2026'dan beri 10 görüntü) ve keskin fiyat görüntüleri (`references.json`, 19 Kasım'dan beri ~105 görüntü).
  Bunlardan yalnızca **19 takım haberi / 27 seçim** ölçülebildi.
- Bu küçük örnekte piyasa, haberin beklediğimiz yönüne **gitmedi**: beklenen kayma ortalama +1,21 puan, haberden
  önceki fiyattan kapanışa gerçekleşen −0,37 puan (%95 aralık −1,11 … +0,27). Haberi gördükten sonraki ilk fiyattan
  kapanışa −0,31 puan (−0,91 … +0,20). Yani elimizdeki veride "haber var, piyasa sonra yetişti" deseni yok.
- Bu bir "işe yaramaz" kanıtı değil; örnek çok küçük. Ama kazanç iddiası da kurulamaz.
- Önceki ilk 11 araştırması (`ilk11_piyasa.md`) aynı sonuca daha büyük örnekle varmıştı: kapanış fiyatı kadroyu
  tamamen fiyatlıyor; değer yalnızca açılış fiyatına karşı ve zamanlamada (yaklaşık açılış→kapanış iyileşmesinin
  %23'ü).

## Ne kuruldu

`src/quantfoot/markets/kadro_haber.py`

- Transfermarkt mevkisi → GK/DEF/MID/FWD; önem etiketi (GK1, CORE, ROT, BENCH) → "düzenli oyuncu" ağırlığı.
- Etki büyüklükleri `ilk11_piyasa.json` açılış ölçümünden, standart hataya göre küçültülerek: kaleci eksikse rakip
  golü ≈ +%5,5, düzenli defans eksikse ≈ +%3; orta saha ve forvet etkileri küçük.
- Fiyatın ima ettiği gol oranları bu etkilerle kaydırılır; yeni 1X2 ve 2,5 olasılığı ile gereken en düşük oran
  çıkar.
- **Doğrulama kuralı:** Transfermarkt listesi görüntüden görüntüye oynuyor; yeni görünen eksiklerin yaklaşık üçte
  biri (319'da 114) bir sonraki görüntüde yoktu. Bu yüzden bir eksik, iki ardışık görüntüde görünmeden haber
  sayılmaz. Bu, gürültüyü keser ama haberi bir görüntü geç yakalar.
- Takım adı eşlemesinde aynı ligdeki başka kulübe daha çok benzeyen adlar reddedilir ("FC Zürich" ile
  "Grasshopper Club Zürich" karışmasın).

`scripts/kadro_haber.py` (canlı): son 36 saatte doğrulanan haberler ve 72 saat içindeki maçlar için, fiyatın haberden
**önce** mi **sonra** mı alındığını gösterir. Ağdan indirmez; `git pull` sonrası repodaki dosyaları okur.

## Sınırlar

- Transfermarkt haberi resmi açıklamadan sonra, bazen bir gün geç işliyor; bizim "haber anı" Transfermarkt'ın
  güncellendiği andır, haberin çıktığı an değil.
- Önem etiketi yalnızca kulübün kadro istatistiği dosyası (`data/sakatlar/kadro/`) varsa var; yoksa oyuncu yarım
  ağırlıkla sayılır.
- ESPN, FPL ve API-Football ilk 11'leri bu ortamdan erişilemedi; geçmiş ilk 11 testi önceki araştırmadaki sonuçtur.
- Ölçüm her `sakatlar` ve `global-odds` güncellemesiyle kendiliğinden büyür: aynı komut birkaç ay sonra yeniden
  çalıştırılırsa yüzlerce haberle anlamlı bir sonuç verir.
