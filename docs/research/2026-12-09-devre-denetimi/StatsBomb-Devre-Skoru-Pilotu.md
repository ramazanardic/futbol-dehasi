# StatsBomb: Premier Lig 2015/16 devre skoru pilotu

Kaynak: **StatsBomb** — https://github.com/hudl/open-data/tree/4b73468fc5b0f1950f9f66fada70ad3a4f9327cb
![StatsBomb logosu](https://static.hudl.com/craft/productAssets/statsbomb_icon.svg)

Bu rapor araştırma sonuçlarını paylaşır; StatsBomb ham olay verileri ve maç bazlı türetilmiş veri dosyaları bu yayına dahil değildir. [StatsBomb Open Data kullanım koşulları](https://github.com/hudl/open-data/blob/master/LICENSE.pdf).

- İki devre, dakika eşiği ile değil olayın period alanıyla ayrıldı. Kendi kalesine goller Own Goal For / Against çifti doğrulanarak bir kez sayıldı. İki takımın her devre sonu işareti arandı; toplam skor fikstür dosyasına karşı doğrulandı.
- Eşleştirme aynı lig ve sezon içinde tarih + ev + deplasman ile, açık takım adı eşlemelerinden sonra bire bir yapıldı. Belirsiz veya benzer isim tahminiyle eşleşme yok.
- 380 maçın 78'inde ilk yarı KG, 104'ünde ikinci yarı KG, 24'ünde (%6,32) ikisi birden. RICH arşivindeki 380 maçın devre ve maç sonu skorları etkinlik hesabıyla birebir aynı.
- OpenFootball_JSON 380 fikstür, 32 devre skoru eksik. GLOBAL 170 fikstür, bunların 15'inde devre skoru eksik; 210 fikstür bu kopyada yok. GLOBAL ile OpenFootball_JSON aynı sağlayıcının türevleridir, bağımsız kaynaklar değildir.
- Bu çalışma yalnızca geçmiş maç sonuç etiketlerini doğrular; model performansı veya diğer ligler için çıkarım yapılmaz. Motorlar, maç tahmin kayıtları ve arşiv CSV'leri değiştirilmedi.

## Tekrar çalıştırma (PowerShell, proje kökünde)

    .\Calistirma\.venv\Scripts\python.exe -I -B -X utf8 .\Calistirma\Arastirma\StatsBomb_Pilotu\statsbomb_indir.py
    .\Calistirma\.venv\Scripts\python.exe -I -B -X utf8 .\Calistirma\Arastirma\StatsBomb_Pilotu\test_statsbomb_kontrol.py
    .\Calistirma\.venv\Scripts\python.exe -I -B -X utf8 .\Calistirma\Arastirma\StatsBomb_Pilotu\statsbomb_kontrol.py

Yalnızca belirtilen sezonun herkese açık skor ve olay JSON dosyaları geçici önbelleğe alınır. Çıktılar `ozet.json` (SHA-256 kaynak izleri dahil), `devre_skorlari.csv` ve `arsiv_farklari.csv`.
