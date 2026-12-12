# Pro: doğrulanabilir ek lig verisi

2026-12-12 denetimi: normal ileri kayıt, lig kodu ve `season_<sezon>/<lig>.csv`
ister. [Football-Data ek lig arşivi](https://football-data.co.uk/all_new_data.php)
ayrıca Arjantin Liga Profesional ve MLS skorlarını sağlıyor, ama bu iki takvim
yılı ligi normal Pro yoluna ulaşmıyordu.

- Mevcut arşiv aynı şekilde üretilir; yeni kod yalnız mevcut dosyayı okur.
  Maç, aynı kaynağın lig adı ve zamanlı fikstürüyle, mevcut maç kimliğiyle eşleşir.
  Belirsiz eşleşme ve çelişkili tarihî skor reddedilir.
- Yalnız o takvim yılının gözlem gününden **önceki** skorları alınır. Her iki
  takımın en az beş sonucu ve son 21 gün içinde bir sonucu gerekir. Doğrulanan
  satıra kaynak gözlemi, dosya SHA-256, eğitim son tarihi ve tahmin saati yazılır.
- Çıktı `pro_golge.jsonl` adlı **ayrı**, sonradan değiştirilmez deftere
  gider. Bugünkü Pro veya kupon motoru bu kayıtları okumaz. İlk 11, oyuncu verisi,
  sakat/cezalı bilgisi, devre şut ve xG burada yoktur. Tarafsız saha da bu kaynakta
  doğrulanamadığından final tahmini canlı seçime yükseltilmez.
- Aynı maç ve aynı maç önü kesiminde ileri testten önce mevcut Pro ayarları
  değiştirilmez. Kayıt sayısı performans değildir; kalibrasyonla birlikte,
  doğrulanmış 90 dakika sonuçları ve eşzamanlı marjsız piyasa olasılıkları gerekir.

Diğer ek liglerin sezon biçimleri tek tip değil ve kadın/erkek turnuvaları ayrı
kaynak ister. Bu değişiklik bu kapsam için doğrulanmış iki lige sınırlıdır.
