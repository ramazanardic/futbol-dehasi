# İlk Motor ve piyasa karşılaştırması

> **Not (17 Aralık 2026):** Kadın futbolu dışlaması dışındaki seçim kuralları (1,25 oran alt sınırı, %4/%5 eşik, 2 saat fiyat yaşı, Çifte Şans/Tek-Çift yasağı, Pas, çeyrek Kelly ve tavanlar) kaldırıldı. Bu belgede geçen kurallar geçmiş kayıttır; güncel değerler [`selection_policy.py`](../src/quantfoot/markets/selection_policy.py) dosyasındadır (şu an nötr).

Günlük tarama için `python scripts/gunun_maclari.py --git-yok --tarih 2026-12-14` çalıştırılır. Tarihi güncel bültene göre değiştirin. Geçmiş bülteni yeniden oynatırken ilgili tarihe ait fiyat dosyasını ve karar saatini kullanın. Mevcut saatten önce başlamış maçlar atlanır.

## Eşleştirme

* Varsayılan tarama açık fiyatı bulunan bütün uygun Nesine kayıtlarını kontrol eder. Sınır yalnızca açıkça `--en-fazla N` verilirse uygulanır. Kadın futbolu kapsam dışındadır.
* Lig adı, yerel lig koduna çevrilir. Kimlik araması o ligde kalır. İkinci adayla benzerlik farkı 0,05'ten az olan yaklaşık eşleşmeler elenir. Danimarka Kupası için iki takım da DEN arşivinde bulunursa lig performansı kullanılır.
* Bağlanan yerel kaynaklar `matches.csv`, güncel sezon dosyaları, ek lig dosyaları, `arsiv/maclar.csv.gz` ve `arsiv/eksik_ligler_son_2_sezon.csv.gz` dosyalarıdır. Sonuncu iki kaynakta sadece tanımlı liglerin FT kayıtları alınır. Her iki takım için maç gününden önce en az dört sonuç gerekir.
* `rapor.json` içinde `ilk_motor_atlanan` her eksik kaydın nedenini gösterir. `ilk_motor_maclar` alanında arşiv kimliği, iki takımın son maç tarihlerinden daha eskisi ve karşılaştırma yer alır. 90 günü aşan geçmişle üretilen tahminler tanısal amaçlıdır. Karşılaştırmaya katılmazlar. Bu süre veri kalitesi için seçilmiş bir sınırdır.
* Karşılaştırmada aynı pazarın tüm açık sonuçları aranır. Güncel oran eşiği 1,25 her sonuç için ayrıca işaretlenir. İki saatten eski, gelecekte tarihli veya birden çok eşleşmesi olan referanslar uzlaşma üretmez. Yarı sonuçları ayrı hedeflerdir ve piyasa girdisini paylaşırlar. Aynı tercih tek başına bahis onayı vermez.

## 14 Aralık 2026 kontrolü

07.49 TSİ civarındaki bültende 75 uygun kayıt kontrol edildi. İlk Motor 26 hesap üretti. Altısının son verisi eskiydi. 43 kayıtta lig, altı kayıtta takım çifti doğrulanamadı. Güncel karşılaştırmada MS için 18 maçın 14'ünde, 2,5 gol için 16 maçın 13'ünde, karşılıklı gol için 16 maçın yedisinde en olası sonuç aynıydı. Bu sayılar isabet ölçmez ve alt oran sınırı uygulanmadan önceki karşılaştırmayı gösterir.

## Aynı maçlarda geçmiş testi

`python scripts/motor_kor_test.py` ile yeniden üretilir. Günlük kodun eski hali fiyatlı maçlarda İlk Motor'u çağırmıyordu. Bu nedenle fiyatlı ortak örnekte eski karar referansı Kapanış olasılığıdır. Yeni aday bu olasılıkla takım formunu birleştirir. Bu deney, ek arşivde fiyatı bulunmayan maçların başarısını ölçmez.

2023/24 sezonundan itibaren yalnız önceki günlerin skorları kullanılır. Güncel Elo geçmişe taşınmaz. Her takımın son 25 maçı ve ligin son 400 sonucu kullanılır. 1,25 ve üzeri fiyatlarda her pazar için önceki sezonlardaki Brier hatasını en aza indiren İlk Motor ağırlığı hesaplanır. Ağırlık 0 ile 0,50 arasında kalır ve 100 gözlemden az veri varsa sıfırdır. Deneyde Nesine yerine 2025/26 için Pinnacle, 2026/27 için Betfair Exchange maç öncesi sütunları kullanıldı.

| Sezon | Ortak maç | Sonuç seçeneği | İlk Motor | Kapanış | Karma |
|---|---:|---:|---:|---:|---:|
| 2025/26 | 2.703 | 13.436 | 0,228941 | 0,219063 | 0,219068 |
| 2026/27, kısmi | 2.787 | 13.679 | 0,220673 | 0,213599 | 0,213599 |

Brier puanında düşük değer iyidir. Bir maçtan birden çok bağımlı seçenek gelebilir. Ağırlıklandırma iyileşme sağlamadı ve canlı kararları değiştirmiyor. Kârlılık sonucu çıkarılamaz.

* [Lig, pazar ve oran aralığı](../reports/research/motor_kor_test/hata.csv) ve [pazar özeti](../reports/research/motor_kor_test/pazar.csv) ikili sonuçları ölçer. Yanlış sayısı %50 eşiğiyle sınıflandırılan seçeneklere aittir. Sapma ortalama tahmin eksi gerçekleşmedir. Ağırlık sütunu yalnız karma modelin hesabını tarif eder.
* [Yarı denetimi](../reports/research/motor_kor_test/yari.csv) önceki sezonlara uyarlanan yarı dağılımını kullanır. Yanlış sayısı devrenin en olası 1X2 sonucuna göre hesaplanır. Üç sınıflı Brier puanı ikili puanlarla karşılaştırılmaz. Geçmiş yarı fiyatı bulunmadığı için burada oran sınırı uygulanmaz.
* Yerel çalıştırma ayrıca satır bazlı `denemeler.csv.gz` üretir. Haftalık karne özetleri yeniler. Küçük gruplarda farklar kalıcı üstünlük olarak yorumlanmamalıdır.
