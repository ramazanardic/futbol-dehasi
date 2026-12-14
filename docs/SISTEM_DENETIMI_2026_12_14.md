# Futbol Dehası (QuantFoot Pro) – Sistem Denetimi ve Geliştirme Raporu

**Tarih:** 14 Aralık 2026  
**İncelenen Taban Sürüm:** `dcc530d` / `90c00c73` (`origin/main`)

Bu rapor yalnızca belirtilen taban sürümün tarihsel denetimidir; sonraki `main` değişikliklerini veya güncel CI durumunu kapsamaz.

---

## 1. Onarılan Doğrulanmış Kod Hataları

### Hata 1 — Mükerrer Nesine Kodu Sayımı (`scripts/motor_kanit.py`)
- **Neden:** `forward()` fonksiyonunda anahtar `index = (row["nesine_kod"], ko, market)` olarak ham değerle kuruluyordu; sayısal `12` ve metinsel `"12"` ayrı anahtar üretiyordu.
- **Geçmiş Arşiv Denetimi:** `data/ileri_kayit/*/nesine.jsonl` dosyalarındaki mevcut kayıtların tamamında `nesine_kod` tipi `int` olarak kontrol edildi (`types = {'int'}`); bu nedenle geçmiş `nesine_130.csv` sayımlarında mükerrer şişme oluşmamıştı.
- **Uygulanan Çözüm:** `_norm_nesine_kod()` yardımcısı eklenerek `None`/`bool` elendi, tüm geçerli kodlar boşluktan arındırılmış metin (`str`) olarak tekilleştirildi.
- **Regresyon Testi:** `tests/test_motor_kanit.py::test_forward_standardizes_int_and_str_nesine_kod`.

### Hata 2 — Bozuk Tarih ve Bozuk JSONL Koruması (`scripts/motor_kanit.py`)
- **Neden:** `forward()` içinde `ik.utc(row["kickoff_utc"])`, `ik.utc(row["kayit_utc"])` ve `results` döngüsü `try/except` koruması dışındaydı; `nesine_check()` içindeki `json.loads()` korumalı değildi. Boş veya bozuk tek satır tüm analizi `ValueError` ile durduruyordu.
- **Uygulanan Çözüm:** `results`, `snapshots` ve JSONL okuma döngüleri `try/except (KeyError, TypeError, ValueError)` korumasına alındı; geçersiz kayıtlar `errors` listesinde toplanıp `reports/research/motor_kor_test/nesine_hatalar.json` hata günlüğüne yazılır hale getirildi (mevcut arşivde `bozuk_kayit_sayisi: 0`).
- **Regresyon Testi:** `tests/test_motor_kanit.py::test_forward_handles_corrupt_dates_and_logs_errors`.

---

## 2. Kritik Mimari İyileştirmeler

1. **Motor Bağımsızlığı ve Veri Kaynağı (Provenance) Takibi:**
   - `src/quantfoot/models/yari_motoru.py` içine herhangi bir `(11, 11)` maç skoru tablosundan çalışan `predict_from_grid()` eklendi.
   - `src/quantfoot/data/engine_archive.py` içine `estimate_with_halves()` ve `compare_halves()` eklendi; böylece İlk Motor (yerel arşiv + Elo) keskin fiyattan tamamen bağımsız olarak tam maç (`MS`, `2.5`, `KG`) ve yarı (`İY`, `2Y`, `İY/MS`) olasılıkları üretebilir hale geldi.
   - `scripts/gunun_maclari.py` `report_match()` çıktısına `veri_kaynaklari` eklendi: Kapanış Motoru ile Yarı Motoru'nun aynı `piyasa` oy grubunda olduğu ve `bagimsiz_uc_motor_onayi_sayilir_mi: false` olduğu açıkça kaydedildi; `st_ilk_motor` satırlarına da `"istatistik"` grubu ve arşiv kaynağı (`veri_kaynagi`) eklendi.
   - `scripts/motor_kanit.py` `error_correlations()` ile `İlk Motor vs Kapanış Motoru` (Pearson r ≈ `0,98–0,99` olasılık hatası uyumu), `Yarı İstatistik vs Yarı Piyasa` (r ≈ `0,99`) ve `Kapanış MS 1 vs Yarı Piyasa İY 1` (ortak piyasa girdisi bağımlılığı r ≈ `0,45`) korelasyonları `hata_korelasyonu.csv` dosyasında ölçülüyor.

2. **`MarketBook` Günlük Entegrasyonu ve Nesine Kapsam Artışı:**
   - `src/quantfoot/markets/market_book.py` içine `build_market_book_from_joint()` (kalibre LightGBM v2 korner/kart beklentilerini ve çizgi olasılıklarını ezmeden korur), `flatten_nesine_goals()` ve `summarize_market_book()` eklendi; `scripts/gunun_maclari.py` (`st_yari`, `st_korner_kart`) akışına bağlandı.
   - `src/quantfoot/markets/nesine_deger.py` `extended_markets()` içine CCAll.min.js (`nesine_pazarlar.json`) ve canlı oranlarla doğrulanmış `0.5`, `İY 0.5/2.5`, `Ev/Dep 0.5/2.5`, `İY/2Y KG`, `Toplam Gol Aralığı` (`MTID 43`), `En Çok Gol Olacak Yarı` (`MTID 48`), `MS + KG` (`MTID 414`), `Avrupa Handikabı` (`MTID 6, 268`), `Doğru Skor` (`MTID 777, 779` — `ON` etiketi mevcutsa) ve `Korner Alt/Üst` (`MTID 216`) pazarları eklendi.
   - `Çifte Şans (MTID 3, 8, 10)` ve `Tek/Çift (MTID 49, 450)` hem `extended_markets()` hem `kapanis_motoru.select_picks()` hem `report_match()` içinde kesin yasaklı tutuldu.
   - `engine_archive.py` `LEAGUES` sözlüğü 30'dan **89** Nesine erkek lig eşlemesine çıkarıldı; `"Haftalık/Özel Bahisler"` için `ozel_bahis` ayıracı eklendi.

3. **İleriye Dönük Piyasa Performansı ve 20 Bahis Ailesi Denetimi:**
   - `src/quantfoot/evaluation/ileri_kayit.py` (`outcome()`) ve `src/quantfoot/evaluation/ileri_piyasa.py` (`MARKETS`) 5 pazardan **18 tam sonuç-uzayı pazarına** (`1.5`, `3.5`, `4.5`, `KG`, `İY 1.5`, `2Y 1.5`, `Ev 1.5`, `Dep 1.5`, `İY KG`, `2Y KG`, `Gol Aralığı`, `En Çok Gol Yarı`, `MS & 2.5`, `MS & KG`, `2.5 & KG`, `Hnd(-1)`, `Hnd(+1)`) genişletildi; `scripts/ileri_kayit.py` yeni ek gol/yarı oranlarını da zaman damgasıyla arşivler hale getirildi.
   - 20 bahis ailesinin tamamı `scripts/pazar_kapsami_denetimi.py` ile tarandı ve [docs/PAZAR_KAPSAMI_20_AILE.md](PAZAR_KAPSAMI_20_AILE.md) içinde raporlandı (**1.042** erkek Nesine maçı, **148.482** seçenek gözleminin **47.823** adedi — **%32,2**; oyuncu/kart/yasaklılar hariç gol+yarı çekirdek pazarlarının büyük bölümü — doğrudan eşleştirildi).

---

## 3. 13 Risk Maddesi Denetim Sonuçları

| No | Risk Alanı | Kod/Veri Denetim Bulgusu | Durum |
|---|---|---|---|
| 1 | Geçmiş maçlarla takım adlarının eşleşmemesi | `engine_archive.py` lig kilidi + `fixture_identity.py` adaş/kadın/altyapı korumaları (`similarity >= 0.90`, `gap >= 0.05`). | Korunuyor |
| 2 | Lig ve sezon eşleştirme hataları | `LEAGUES` haritası 89 doğrulanan erkek ligine çıkarıldı; belirsiz/özel haftalık ligler `ozel_bahis` / `lig_yok` ile atlanır. | Korunuyor |
| 3 | Aynı maçın farklı kaynaklarda tekrar kaydedilmesi | `Ledger.nesine_identities()` ve `gunun_maclari.py` `group_references()` aynı `nesine_kod` / `fixture_key` ile tekilleştirir. | Korunuyor |
| 4 | Gelecek bilgilerinin geçmiş tahminlere sızması | `engine_archive.rates` yalnız `g[0] < day`; `gunun_maclari.py` `stamp < ctx.day` Elo kapısı; `motor_kanit.freeze_days` aynı gün öncesi dondurur. | Korunuyor |
| 5 | Açılış ve kapanış oranlarının karıştırılması | `ileri_kayit.closing_prices()` yalnız `seen <= recorded < kickoff` ve son zaman damgalı satırı kapanış alır; tarihsel CSV'de tek anlık fiyat vardır (CLV `NaN`). | Korunuyor |
| 6 | Eksik kadro bilgilerinin güven puanına etkisi | `st_sakatlar` yalnız İngiltere FPL takımlarında çalışır; `arastirma.json` diğer liglerde boş başlık sayısını `Eksik kalanlar` altında açıkça raporlar. | Şeffaf |
| 7 | Eski oranlarla tahmin üretilmesi | `TAZE_FIYAT_SA = 2.0` saat üstündeki keskin fiyatlarda `onayli_secimler = []`, `karar = "PAS"`, `fiyat_eski = True`; değer listesine girmez. | Engellendi |
| 8 | Piyasa ağırlığının diğer modelleri baskılaması | `MOTOR_KARSILASTIRMA.md` (2025/26 & 2026/27): İlk Motor ağırlığı eklemek Brier'i düşürmediği için karma pasiftir; İlk Motor ayrı raporlanır. | Kanıtlı |
| 9 | Düşük örneklemli pazarlarda aşırı güven | `ileri_kayit.SMALL_SAMPLE = 300`, `motor_kanit` 12 hafta altı `yetersiz` ve 33 kıyas için Bonferroni %95 güven bandı uygular. | Korunuyor |
| 10 | Türkiye saati (TSİ) ve UTC gün değişimi hataları | Tüm zaman damgaları `TSI = UTC+3` / `UTC` ayrımıyla `datetime` olarak saklanır (`nesine_deger._parse_time`, `gunun_maclari._utc`). | Korunuyor |
| 11 | Ertelenen/iptal edilen maçların yanlış sonuçlandırılması | `settlement.py` `_UNSETTLED` durumlarını reddeder; çelişkili skorlar `result_conflict` / `None` olarak dışlanır. | Korunuyor |
| 12 | Kullanılmayan eski kodlar ve çakışan hesaplamalar | `gunun_maclari.py` ve `st_rapor` Nesine açık bülten filtresi `arastirma.json` ve `rapor.md` için tek akışta hizalandı; `MarketBook` merkezileştirildi. | Hizalandı |
| 13 | GitHub Actions görevlerinin düzenli çalışması | `ci-tests`, `ileri-kayit`, `global-odds`, `ilk11-guncelle`, `haftalik-karne` yeşil; `cron_yedek.py` geciken cron işlerini yedekler. `.github/workflows/haftalik-karne.yml` yeni CSV çıktılarıyla güncellendi. | Yeşil |
