# Pazar politikası ve güncel bilgi (29 Kasım 2026 · 4 Aralık güncellemesi)

> **4 Aralık 2026 güncellemesi ([KURALLAR.md](../KURALLAR.md)):** Bahis ailesi bazında yasak ve kapalı lig vetosu
> kaldırılmıştır (`user_removed_reason` ve `kapali_ligler` artık eleme yapmaz); fiyatı ve verisi doğrulanabilen tüm
> futbol bahis aileleri değerlendirilir. Ölçüme dayalı sayısal olasılık eşikleri (`banko_min_p`, `hedef_min_p`; banko
> modu hedef eşiğinden daha gevşek olamaz) yürürlükte kalır. Aşağıdaki §1–§2c bölümleri 29 Kasım ölçüm arşivini belgelemek
> için saklanmıştır.

Ramazan'ın 29 Kas istekleri (t277u, t278u, t279u, t281u). Rakamlar: `reports/research/pazar_politikasi_2026-11-29.md`
ve `reports/research/form_etki_2026-11-29.md`.

## 1. Tarihsel not: 29 Kasım'da kaldırılıp 4 Aralık'ta yeniden açılan pazarlar

Çifte şans (ÇŞ 1X/12/X2, İY ÇŞ, `DEĞİL(MS x)`), **0.5 Alt** ve **1.5 Alt** (maç, İY, 2Y, Ev/Dep, kombine parça) 29 Kasım
kararıyla kapatılmış, 4 Aralık'ta `KURALLAR.md` ile yeniden değerlendirmeye açılmıştır (`pazar_politikasi.user_removed_reason`
artık `None` döner).

## 2. Ölçüme dayalı eşikler

`scripts/pazar_politikasi_olcum.py` → `data/calibration/pazar_politikasi.json`. Kaynak: üretim fiyatlama hattının
2024-07-01 .. 2026-11-16 arası 16.786 arşiv maçı için verdiği P ve gerçek sonuç. Eşik 2024/25'te seçilir, 2025-07+'da
doğrulanır (iki dönemde de P ≥ eşik diliminde n ≥ 150 ve gerçekleşen ≥ tahmin − 2 puan). Politika yalnız sıkılaştırır.

- **3.5 Alt:** banko P ≥ 0,75, hedef P ≥ 0,70; banko'da yalnız arşivde ölçülen liglerde; P1, SP2, SC0'da kapalı.
- **Korner Alt (10.5–13.5):** banko'da yok. 12.5/13.5 Alt hedef kuponda P ≥ 0,80. Korner Üst (6.5/7.5/8.5) P ≥ 0,70.
- 2.5 Üst banko P ≥ 0,75; MS 1 & 1.5 Üst banko P ≥ 0,75; 2.5 Alt hedef P ≥ 0,65; MS 2 hedef P ≥ 0,65.
- Ölçülemeyen (örnek az) seçimlerde mevcut kural (banko 0,70, hedef 0,60).

## 2b. Takım golü Üst açıldı (29 Kas, Ramazan onayı)

Ev/Dep 0.5/1.5/2.5 Üst: her modda P ≥ 0,70; ölçülen eşik ve kapalı lig (Ev 1.5 Üst G1; Dep 1.5 Üst F1, G1, SC0).
Ölçüm (2025-07+, P ≥ 0,70): Ev 0.5 Üst 7626 / %81,1 (+0,7), Ev 1.5 Üst 444 / %78,1 (+1,3), Dep 0.5 Üst 4610 / %78,6 (+0,7),
Dep 1.5 Üst 123 / %71,5 (−3,4). Ev/Dep 2.5 Üst örnek az → mevcut kural. Takım golü Alt ve diğer yasaklar aynen.

## 2c. Tarihsel not: KG Var banko dışı açıldı (29 Kas, t287u; 4 Ara ile banko yasağı kaldırıldı)

29 Kasım ölçümünde hedef oranlı kupon ve tekli listede P ≥ 0,60 (doğrulama 1469 / %61,8 / −1,6), bankoda yasak olarak kaydedilmişti (P ≥ 0,70: 50 / %58 / −14,2). **4 Aralık güncellemesiyle** bahis ailesi bazında yasaklar kaldırıldığından KG Var banko havuzunda da sayısal kalibrasyon ve eşik kontrolüyle değerlendirilir.
Not: KG Var "zor pazar" sayılır; doğrudan fiyatlıysa havuza girmesi için kalibre fiyat üstünde +%3 marj ister (21 Kas kuralı).

## 3. Güncel bilgi mi, arşiv mi? (sade dille)

Bir maçın P'si **o günün piyasa fiyatlarından** (keskin bürolar/borsalar) hesaplanır. Piyasa fiyatı sakatlığı, formu,
motivasyonu ve kadroyu zaten içerir; fiyat maç saatine kadar güncellenir. Arşiv yalnız **iki iş** için kullanılır:
(1) bu fiyattan çıkan P'nin geçmişte gerçekten tutup tutmadığını ölçmek (kalibrasyon), (2) hangi pazar/lig/eşikte
güvenilir olduğunu bulmak (bu politika). Yani karar mantığı maç gününün bilgisidir; arşiv bekçidir.

Maç günü katmanları:

| Katman | Durum | Etki |
|---|---|---|
| Sakat/ceza/kadro (`kadro_karar`, API-Football + ücretsiz kaynaklar) | **açık** | kesin kritik eksikte bacak **elenir** (veto), belirsizde uyarı |
| Araştırma notu (muhtemel 11, motivasyon, zemin, hakem; `mac_web_arastirma.py`) | **açık** | veto/uyarı |
| Ölü maç / motivasyon (`dead_rubber`, `assess_motivation_risk`) | **açık** | teşhis kalkanı (P düşürür ya da eler) |
| Son-120-gün form öncülü (`QF_RECENT_FORM`) | kapalı | 18–28 Kas ölçümünde kazanç yok |
| Sezon içi son-6 maç formu (bu PR'da yeniden test) | **eklenmedi** | aşağıda |

**Sezon içi son-6 maç formu testi** (`scripts/form_etki_olcum.py`, 14.391 maç; kurulum 2024/25, test 2025-07+):
14 pazarın **hiçbirinde** formu eklemek log-loss'u anlamlı iyileştirmedi (%95 GA hep sıfırı kesiyor). 3.5 Alt'ta form
katsayısı ters yönde (+0,13): son maçlarında çok gol olan takımların maçında 3.5 Alt piyasanın dediğinden **biraz daha
sık** tuttu (ortalamaya dönüş). Yani "son 6 maç çok gollü, 3.5 Alt oynama" kuralı veride doğrulanmadı. Bu yüzden form
ağırlığı artırılmadı; form rakamları kupon/tekli listede **bilgi notu** olarak yazılır. Motivasyon ve kadro arşivde
ölçülemez (geçmiş maçlar için kayıt yok); canlıda 50+ sonuçlu bacak birikince `scripts/arastirma_etki_olcumu.py` ile ölçülür.

## 4. Tekli liste

`python scripts/kupon_kur.py --tekli --min-oran 1.50 --adet 5 --tarih YYYY-AA-GG` → `tahminler/<ai>/<gün>/tekli_<oran>_<adet>.md`.
Her maçta oranı ≥ min-oran olan izinli bütün pazar ve kombinasyonlar arasından en yüksek kalibre P'li tek seçim (P ≥ 0,60);
maçlar P'ye göre sıralanır. Satırda P, oran, aynı maçtaki en iyi 3 alternatif, form ve kadro/motivasyon notu yazılır.
Kombinasyon P'si ortak skor dağılımından gelir (çarpım değil), hiçbir bileşenden yüksek olamaz.
